#!/usr/bin/env python3
"""
Pre-Flight Viral & Prosody Script Auditor (4-Gate Viral Filter).

Scores any Remotion markdown script (`script.md`) plus optional `audio_timing.json`
against the 4-Gate Viral Filter and pacing/prosody guardrails.

Exits 0 if all 4 hard viral gates pass; exits 1 if any hard gate fails.
Supports human-readable report (default) and `--json` structured output.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

GREETING_PATTERNS = re.compile(
    r"^(hey\s+guys|hi\s+everyone|hello\s+everyone|welcome\s+back|what's\s+up\s+guys|in\s+this\s+video\s+i\s+will)",
    re.IGNORECASE,
)

GENERIC_FOLLOW_CTA = {"follow", "subscribe", "follow-me", "follow_me", "like-and-subscribe"}

GENERIC_FOLLOW_NARRATION_RE = re.compile(
    r"\b(like\s+and\s+subscribe|follow\s+(me\s+)?for\s+more|subscribe\s+for\s+more|"
    r"hit\s+(the|that)\s+(subscribe|follow)|don't\s+forget\s+to\s+(like|subscribe|follow)|"
    r"make\s+sure\s+to\s+(subscribe|follow)|smash\s+(the|that)\s+like)\b",
    re.IGNORECASE,
)

PROOF_SHOT_TYPES = {
    "SCREEN",
    "SPLIT",
    "HIGHLIGHT_SWEEP",
    "PROOF_CARD",
    "SOCIAL_RECEIPT",
    "CAROUSEL",
    "PIP_SCREENCAST",
    "CONCEPT_DIAGRAM",
    "CONTRARIAN_SPLIT",
    "FLOATING_PROOF",
    "RADIAL_ROADMAP",
}

PROMO_BUZZWORDS = [
    "limited time offer",
    "use my code",
    "sponsored by",
    "buy now",
    "discount code",
    "sign up today for our paid",
]

JARGON_TERMS = {
    "rag", "lora", "qlora", "cuda", "mcp", "vram", "gguf", "quantization",
    "fine-tuning", "hyperparameter", "embeddings", "vector db", "docker",
    "kubernetes", "sql", "graphql", "oauth", "webhook", "api key", "json schema",
}


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    config: dict[str, Any] = {
        "title": "",
        "preset": "tool-replace",
        "theme": "light-editorial",
        "captions": "auto",
        "fps": 30,
        "target_wpm": 174,
        "cta_mode": "pinned-comment",
        "bgm_volume": 0.22,
        "voice_volume": 1.0,
        "sfx_volume": 0.36,
    }
    m = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$", text)
    if not m:
        return config, text
    fm_block, body = m.group(1), m.group(2)
    for raw_line in fm_block.splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        k, v = stripped.split(":", 1)
        k = k.strip()
        v = v.strip()
        if not (v.startswith('"') or v.startswith("'")):
            v = v.split("#", 1)[0].strip()
        v = v.strip('"').strip("'")
        if not k:
            continue
        if k in {"fps", "target_wpm", "bgm_volume", "voice_volume", "sfx_volume", "bgm_delay_s"}:
            try:
                config[k] = float(v)
            except ValueError:
                pass
        else:
            config[k] = v
    return config, body


def parse_directive(raw: str) -> tuple[str, dict[str, Any]]:
    parts: list[str] = []
    cur = []
    in_quotes = False
    quote_char = ""
    for ch in raw:
        if ch in ('"', "'") and (not in_quotes or ch == quote_char):
            in_quotes = not in_quotes
            quote_char = ch if in_quotes else ""
            cur.append(ch)
        elif ch == "|" and not in_quotes:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        parts.append("".join(cur).strip())

    shot_type = (parts[0] if parts else "FACE").strip().upper()
    props: dict[str, Any] = {}
    for token in parts[1:]:
        if "=" not in token:
            if token.strip():
                props[token.strip()] = True
            continue
        k, v = token.split("=", 1)
        k = k.strip()
        v = v.strip()
        if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
            props[k] = v[1:-1]
        elif v.lower() == "true":
            props[k] = True
        elif v.lower() == "false":
            props[k] = False
        else:
            try:
                props[k] = float(v) if "." in v else int(v)
            except ValueError:
                props[k] = v
    return shot_type, props


def parse_shots(body: str) -> list[dict[str, Any]]:
    shots: list[dict[str, Any]] = []
    current_beat = "HOOK"
    cur: dict[str, Any] | None = None

    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("<!--"):
            continue
        bm = re.match(r"^##\s*\[([A-Z0-9_ /&-]+)\]$", line, re.IGNORECASE)
        if bm:
            current_beat = bm.group(1).strip().upper()
            continue
        sm = re.match(r"^###\s*\[(.+)\]$", line)
        if sm:
            if cur is not None:
                shots.append(cur)
            st, props = parse_directive(sm.group(1))
            shot_id = str(props.get("id") or f"S{len(shots) + 1:02d}")
            cur = {
                "id": shot_id,
                "beat": current_beat,
                "type": st,
                "props": props,
                "lines": [],
            }
            continue
        if cur is not None and not line.startswith(">"):
            cur["lines"].append(line)

    if cur is not None:
        shots.append(cur)

    for s in shots:
        narration = re.sub(r"\s+", " ", " ".join(s["lines"])).strip()
        words = [w for w in narration.split(" ") if w]
        s["narration"] = narration
        s["word_count"] = len(words)
        del s["lines"]
    return shots


def estimate_timings(
    shots: list[dict[str, Any]],
    target_wpm: float,
    timing_data: dict[str, Any] | None,
) -> tuple[list[dict[str, Any]], float, list[float]]:
    """Attach start_s / end_s / duration_s to each shot and collect pause gaps if timing JSON provided."""
    pauses_ms: list[float] = []
    if timing_data:
        entries = timing_data.get("shots") or timing_data.get("scenes") or []
        by_id = {str(e.get("id") or e.get("shot_id") or ""): e for e in entries}
        if len(entries) == len(shots) or all(s["id"] in by_id for s in shots):
            total_s = 0.0
            prev_word_end: float | None = None
            for idx, s in enumerate(shots):
                e = by_id.get(s["id"]) if s["id"] in by_id else entries[idx]
                start_s = float(e.get("start_s", e.get("startSec", total_s)))
                end_s = float(e.get("end_s", e.get("endSec", start_s + 2.0)))
                s["start_s"] = round(start_s, 3)
                s["end_s"] = round(end_s, 3)
                s["duration_s"] = round(max(0.1, end_s - start_s), 3)
                total_s = max(total_s, end_s)
                for w in e.get("words") or []:
                    ws = float(w.get("start_s", w.get("start", 0.0)))
                    we = float(w.get("end_s", w.get("end", ws)))
                    if prev_word_end is not None and ws > prev_word_end:
                        gap_ms = (ws - prev_word_end) * 1000.0
                        if gap_ms >= 150.0:
                            pauses_ms.append(round(gap_ms, 1))
                    prev_word_end = max(prev_word_end or 0.0, we)
            return shots, round(total_s, 2), pauses_ms

    # Fallback: proportional WPM estimation
    wpm = max(100.0, target_wpm or 174.0)
    cursor = 0.0
    for s in shots:
        dur_prop = s["props"].get("duration_s") or s["props"].get("duration")
        if isinstance(dur_prop, (int, float)) and dur_prop > 0:
            dur = float(dur_prop)
        else:
            dur = max(1.4, (max(2, s["word_count"]) / wpm) * 60.0)
        s["start_s"] = round(cursor, 3)
        s["end_s"] = round(cursor + dur, 3)
        s["duration_s"] = round(dur, 3)
        cursor += dur
    return shots, round(cursor, 2), pauses_ms


def audit_script(script_path: Path, timing_path: Path | None = None) -> dict[str, Any]:
    raw_text = script_path.read_text(encoding="utf-8-sig")
    config, body = parse_frontmatter(raw_text)
    shots = parse_shots(body)
    if not shots:
        raise ValueError(f"No shot directives (### [TYPE]) found in {script_path}")

    timing_data = None
    if timing_path and timing_path.exists():
        timing_data = json.loads(timing_path.read_text(encoding="utf-8-sig"))

    preset = str(config.get("preset", "tool-replace")).lower()
    is_long = preset in {"deep-tutorial-16x9", "long-16x9"}
    target_wpm = float(config.get("target_wpm", 185 if is_long else 174))
    shots, total_s, pauses_ms = estimate_timings(shots, target_wpm, timing_data)

    total_words = sum(s["word_count"] for s in shots)
    effective_wpm = round((total_words / max(1.0, total_s)) * 60.0, 1)
    cut_times = [s["start_s"] for s in shots[1:]]
    cuts_first_5s = sum(1 for t in cut_times if t <= 5.0)
    cuts_per_10s = round((len(cut_times) / max(1.0, total_s)) * 10.0, 2)
    avg_shot_s = round(total_s / max(1, len(shots)), 2)
    intro_window_s = min(60.0, total_s)
    intro_cuts = sum(1 for t in cut_times if t <= 60.0)
    intro_cuts_per_10s = round((intro_cuts / max(1.0, intro_window_s)) * 10.0, 2)
    body_window_s = max(0.0, total_s - 60.0)
    body_cuts_per_10s = (
        round((sum(1 for t in cut_times if t > 60.0) / body_window_s) * 10.0, 2)
        if body_window_s >= 10.0
        else None
    )
    sub_1s_cuts = sum(1 for s in shots if s["duration_s"] < 1.0)
    min_shot_s = round(min(s["duration_s"] for s in shots), 2)

    hook_shots = [s for s in shots if s["beat"] == "HOOK"] or shots[:2]
    hook_text = " ".join(s["narration"] for s in hook_shots).strip()
    hook_words = len([w for w in hook_text.split(" ") if w])
    opening_shot_words = shots[0]["word_count"]
    has_greeting = bool(GREETING_PATTERNS.search(hook_text))

    # Gate V01: Pure Dry Voice (bgm_volume=0 / bgm=none) OR Calm Ducked BGM <= -28.0 dBFS (bgm_volume <= 0.30)
    bgm_setting = str(config.get("bgm", "auto")).lower().strip()
    bgm_vol = float(config.get("bgm_volume", 0.22))
    is_dry_voice = (bgm_setting in {"none", "off", "false", "dry"}) or (bgm_vol <= 0.001)
    if is_dry_voice:
        bgm_vol = 0.0
        bgm_mode = "pure-dry-voice"
        v01_pass = True
        v01_note = (
            "Pure dry voice mode (bgm=none / bgm_volume=0.0) — valid PASS "
            "(clean dry voice + SFX matches 65.1% [82/126] viral GA Shorts & 77.6% [66/85] GA Longs)"
        )
    else:
        bgm_dbfs_est = round(20.0 * math.log10(max(1e-5, bgm_vol)) - 16.0, 1)  # assumes -16 dBFS normalized bed
        v01_pass = bgm_vol <= 0.30
        bgm_mode = "calm-ducked-bgm" if v01_pass else "loud-bgm-fail"
        v01_note = (
            f"bgm_volume={bgm_vol} (~{bgm_dbfs_est} dBFS est, target <= 0.28 / <= -28 dBFS)"
            if v01_pass
            else f"bgm_volume={bgm_vol} (~{bgm_dbfs_est} dBFS est) is too loud (must be <= 0.30 / <= -28 dBFS, or 0 for pure dry voice)"
        )

    # Gate V02: Zero generic follow/subscribe outro
    cta_mode = str(config.get("cta_mode", "none")).lower().strip()
    has_follow_shot = any(s["type"] == "FOLLOW" for s in shots)
    shot_cta_violations = [
        s["id"]
        for s in shots
        if str(s["props"].get("ctaMode") or s["props"].get("cta_mode") or "").lower().strip()
        in GENERIC_FOLLOW_CTA
    ]
    outro_shots = [s for s in shots if s["beat"] in {"CTA", "OUTRO"}] or [shots[-1]]
    if shots[-1] not in outro_shots:
        outro_shots.append(shots[-1])
    outro_follow_hits = [
        s["id"] for s in outro_shots if GENERIC_FOLLOW_NARRATION_RE.search(s["narration"])
    ]
    v02_pass = (
        (cta_mode not in GENERIC_FOLLOW_CTA)
        and (not has_follow_shot)
        and (len(shot_cta_violations) == 0)
        and (len(outro_follow_hits) == 0)
    )
    v02_note = (
        f"cta_mode='{cta_mode}' (non-generic utility/loop; 0 follow-outro leaks)"
        if v02_pass
        else (
            f"Generic follow/subscribe outro detected (cta_mode='{cta_mode}', "
            f"follow_shot={has_follow_shot}, shot_cta={shot_cta_violations}, outro_copy={outro_follow_hits})"
        )
    )

    # Gate V03: Immediate visual proof & >= 2 cuts in 0-5s (or >= 1 for unbroken ultra-short / long intro)
    first_shot_type = shots[0]["type"]
    immediate_visual = first_shot_type in PROOF_SHOT_TYPES or (is_long and cuts_first_5s >= 1)
    min_cuts_5s = 1 if is_long or total_s <= 26.0 else 2
    v03_pass = cuts_first_5s >= min_cuts_5s and immediate_visual
    v03_note = (
        f"opener={first_shot_type}, cuts_0_5s={cuts_first_5s} (min {min_cuts_5s})"
        if v03_pass
        else f"Weak opening rhythm: opener={first_shot_type}, cuts_0_5s={cuts_first_5s} (need >= {min_cuts_5s} cuts & visual opener)"
    )

    # Gate V04: Non-promo editorial pill + primary proof receipt (>= 24% runtime)
    full_lower = " ".join(s["narration"] for s in shots).lower()
    promo_hits = [p for p in PROMO_BUZZWORDS if p in full_lower]
    proof_shots = [s for s in shots if s["type"] in PROOF_SHOT_TYPES]
    proof_share_pct = round((sum(s["duration_s"] for s in proof_shots) / max(1.0, total_s)) * 100.0, 1)
    v04_pass = (len(promo_hits) == 0) and (len(proof_shots) >= 1) and (proof_share_pct >= 24.0)
    v04_note = (
        f"proof_shots={len(proof_shots)} ({proof_share_pct}% runtime >= 24%), 0 promo dumps"
        if v04_pass
        else (
            f"Failed editorial proof gate: proof_shots={len(proof_shots)} "
            f"({proof_share_pct}% runtime, need >= 24%), promo_hits={promo_hits}"
        )
    )

    gates = {
        "V01_calm_bgm": {"pass": v01_pass, "detail": v01_note},
        "V02_no_generic_follow": {"pass": v02_pass, "detail": v02_note},
        "V03_opening_rhythm": {"pass": v03_pass, "detail": v03_note},
        "V04_editorial_proof": {"pass": v04_pass, "detail": v04_note},
    }

    # Prosody & pacing soft checks
    warnings: list[str] = []
    if has_greeting:
        warnings.append("Opening hook starts with a generic greeting ('Hey guys' / 'Welcome back'). Cut it.")
    if not is_long and opening_shot_words > 16:
        warnings.append(f"Opening shot is {opening_shot_words} words (aim for <= 16 words for < 5s payoff).")
    if not is_long and hook_words > 28:
        warnings.append(f"Full HOOK beat is {hook_words} words (keep total hook beat tight <= 28 words).")
    if effective_wpm < 145 or effective_wpm > 225:
        warnings.append(f"Effective WPM is {effective_wpm} (recommended 165-195 WPM).")
    if not is_long and sub_1s_cuts > 0:
        warnings.append(f"Found {sub_1s_cuts} sub-1s flash cut(s); keep min shot >= 1.2s for calm clarity.")
    dead_air_gaps = [g for g in pauses_ms if g > 600.0]
    if dead_air_gaps:
        warnings.append(f"Detected {len(dead_air_gaps)} dead-air gap(s) > 600ms in timing JSON: {dead_air_gaps[:5]}")
    if is_long and len(shots) >= 4 and total_s >= 25.0:
        # Bimodal & sustained cut cadence across Intro AND Body (N=325 Suite 4b, 27 paired GA Long creators)
        if cuts_per_10s < 1.40:
            warnings.append(
                f"Long-form overall cut cadence {cuts_per_10s}/10s is below N=325 Suite 4b target (>= 1.40 cuts/10s vs 0.78 baseline)."
            )
        if avg_shot_s > 7.1:
            warnings.append(
                f"Long-form average shot length {avg_shot_s}s exceeds N=325 Suite 4b target (<= 7.1s vs 12.56s baseline)."
            )
        if total_s >= 75.0 and intro_cuts_per_10s < 1.67:
            warnings.append(
                f"Long-form intro (0-60s) cut cadence {intro_cuts_per_10s}/10s is below Suite 4b target (>= 1.67/10s)."
            )
        if body_cuts_per_10s is not None and body_window_s >= 30.0 and body_cuts_per_10s < 1.13:
            warnings.append(
                f"Long-form body (>60s) cut cadence {body_cuts_per_10s}/10s decayed below Suite 4b floor (>= 1.13/10s)."
            )
    if is_long and str(config.get("captions", "auto")).lower() not in {"none", "off", "false"}:
        warnings.append("Long-form 16:9 preset should set `captions: none` (0 burned-in captions).")
    jargon_hits = sorted(t for t in JARGON_TERMS if re.search(rf"\b{re.escape(t)}\b", full_lower))
    if jargon_hits:
        warnings.append(f"Technical jargon detected for general audience ({', '.join(jargon_hits)}); translate to plain English.")

    # --- Storytelling Craft Gates (S01-S03) ---
    spoken_lines = [
        str(s.get("narration") or "").strip()
        for s in shots
        if str(s.get("narration") or "").strip()
    ]
    spoken_body = " ".join(spoken_lines)
    # Strip any explicit metadata cue lines (Overlay:, Text:, Context:) from spoken readability text
    spoken_clean = re.sub(
        r"(?im)^\s*(?:overlay|text|hook\s*text|context|stakes)\s*:[^\n]*$", "", "\n".join(spoken_lines)
    ).strip()

    def _estimate_syllables(word: str) -> int:
        w = re.sub(r"[^a-z]", "", word.lower())
        if not w:
            return 0
        if len(w) <= 3:
            return 1
        w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
        w = re.sub(r"^y", "", w)
        groups = re.findall(r"[aeiouy]{1,2}", w)
        return max(1, len(groups))

    fk_words = re.findall(r"[A-Za-z0-9']+", spoken_clean)
    fk_sentences = [seg.strip() for seg in re.split(r"[.!?]+", spoken_clean) if re.search(r"[A-Za-z0-9]", seg)]
    num_fk_words = max(1, len(fk_words))
    num_fk_sentences = max(1, len(fk_sentences))
    num_syllables = sum(_estimate_syllables(w) for w in fk_words)
    fkgl = round(0.39 * (num_fk_words / num_fk_sentences) + 11.8 * (num_syllables / num_fk_words) - 15.59, 2)
    fkgl = max(0.0, fkgl)

    fkgl_warn_ceiling = 11.0 if is_long else 9.5
    fkgl_fail_ceiling = 12.5 if is_long else 12.0
    s01_hard_fail = num_fk_words >= 15 and fkgl > fkgl_fail_ceiling
    s01_warn = num_fk_words >= 15 and fkgl_warn_ceiling < fkgl <= fkgl_fail_ceiling
    if s01_hard_fail:
        warnings.append(
            f"S01 Readability FAIL: Flesch-Kincaid Grade Level is {fkgl} (> {fkgl_fail_ceiling}); simplify academic prose for general audience."
        )
    elif s01_warn:
        warnings.append(
            f"S01 Readability warning: Flesch-Kincaid Grade Level is {fkgl} (> {fkgl_warn_ceiling} target; aim <= 8.0 plain English)."
        )

    causal_turn_re = re.compile(
        r"\b(?:but|however|instead|so|because|therefore|until|except|yet|unless|while|when)\b|\bturns\s+out\b",
        re.IGNORECASE,
    )
    flat_chain_re = re.compile(
        r"\b(?:and\s+then|after\s+that|next\s+we|also\s+you\s+can|furthermore)\b",
        re.IGNORECASE,
    )
    causal_turn_count = len(causal_turn_re.findall(spoken_clean))
    flat_chain_count = len(flat_chain_re.findall(spoken_clean))
    s02_pass = not (
        (flat_chain_count >= 2 and flat_chain_count > causal_turn_count)
        or (num_fk_words >= 180 and causal_turn_count == 0)
    )
    if not s02_pass:
        warnings.append(
            f"S02 Causal Tension warning: flat additive monologue ({causal_turn_count} causal turns vs {flat_chain_count} 'and then' chains); use 'But / Therefore' connectors."
        )

    first_shot = shots[0]
    first_props = first_shot.get("props") or {}
    text_reframe_prop_keys = {
        "headline", "title", "kicker", "badge", "callout", "overlay", "text",
        "hook_text", "hookText", "context", "context_overlay", "contextOverlay",
        "stakes_badge", "stakesBadge",
    }
    max_opening_words = 22 if is_long else 16
    has_spoken_layer = 1 <= opening_shot_words <= max_opening_words
    has_visual_layer = first_shot.get("type", "").upper() in PROOF_SHOT_TYPES
    has_text_reframe_layer = (
        any(bool(first_props.get(k)) for k in text_reframe_prop_keys)
        or any(bool(config.get(k)) for k in ("hook_text", "context_overlay", "stakes_badge"))
        or bool(re.search(r"(?im)^\s*(?:overlay|text|hook\s*text|context|stakes)\s*:", raw_text))
    )
    hook_layers_present = [
        name
        for name, ok in (
            ("visual", has_visual_layer),
            ("spoken", has_spoken_layer),
            ("text_reframe", has_text_reframe_layer),
        )
        if ok
    ]
    s03_pass = has_visual_layer and has_spoken_layer and has_text_reframe_layer
    if not s03_pass and num_fk_words >= 30:
        missing_layers = [l for l in ("visual", "spoken", "text_reframe") if l not in hook_layers_present]
        warnings.append(
            f"S03 Hook Alignment warning: missing hook layer(s) {', '.join(missing_layers)} "
            "(pair Frame-0 visual + <=16w spoken hook + on-screen text/context reframe cue)."
        )

    storytelling_gates = {
        "S01_plain_english_readability": {
            "pass": not s01_hard_fail,
            "status": "FAIL" if s01_hard_fail else ("WARN" if s01_warn else "PASS"),
            "fkgl": fkgl,
            "detail": f"FKGL={fkgl} (<={fkgl_warn_ceiling} plain-English pass, >{fkgl_fail_ceiling} academic fail).",
        },
        "S02_causal_tension": {
            "pass": s02_pass,
            "status": "PASS" if s02_pass else "WARN",
            "causal_turns": causal_turn_count,
            "flat_chains": flat_chain_count,
            "detail": f"{causal_turn_count} causal turn(s) vs {flat_chain_count} flat 'and then' chain(s).",
        },
        "S03_three_layer_hook_alignment": {
            "pass": s03_pass,
            "status": "PASS" if s03_pass else "WARN",
            "layers_present": hook_layers_present,
            "detail": f"Hook layers present: {', '.join(hook_layers_present) or 'none'} ({len(hook_layers_present)}/3).",
        },
    }

    hard_pass = all(g["pass"] for g in gates.values()) and (not s01_hard_fail)
    gate_score = sum(20 for g in gates.values() if g["pass"])
    soft_score = max(0, 20 - len(warnings) * 5)
    total_score = gate_score + soft_score

    return {
        "script": str(script_path),
        "title": config.get("title", ""),
        "preset": preset,
        "format": "long-16x9" if is_long else "short-9x16",
        "hard_gates_passed": hard_pass,
        "score": total_score,
        "max_score": 100,
        "gates": gates,
        "storytelling_gates": storytelling_gates,
        "metrics": {
            "shots": len(shots),
            "duration_s": total_s,
            "total_words": total_words,
            "effective_wpm": effective_wpm,
            "cuts_first_5s": cuts_first_5s,
            "cuts_per_10s": cuts_per_10s,
            "avg_shot_s": avg_shot_s,
            "intro_cuts_per_10s": intro_cuts_per_10s,
            "body_cuts_per_10s": body_cuts_per_10s,
            "min_shot_s": min_shot_s,
            "sub_1s_cuts": sub_1s_cuts,
            "opening_shot_words": opening_shot_words,
            "hook_words": hook_words,
            "proof_share_pct": proof_share_pct,
            "bgm_mode": bgm_mode,
            "dead_air_gaps_gt_600ms": len(dead_air_gaps),
            "jargon_hits": jargon_hits,
            "fkgl": fkgl,
            "causal_turn_count": causal_turn_count,
            "flat_chain_count": flat_chain_count,
            "hook_layers_present": hook_layers_present,
        },
        "warnings": warnings,
    }


def print_human_report(report: dict[str, Any]) -> None:
    status = "PASS" if report["hard_gates_passed"] else "FAIL"
    print(f"=== Pre-Flight Audit [{status}] ({report['score']}/{report['max_score']}) ===")
    print(f"Script : {report['script']}")
    print(f"Preset : {report['preset']} ({report['format']}) | Title: {report['title']}")
    m = report["metrics"]
    print(
        f"Pacing : {m['duration_s']}s | {m['total_words']}w ({m['effective_wpm']} WPM) | "
        f"{m['shots']} shots | {m['cuts_per_10s']}/10s | avg={m['avg_shot_s']}s | 0-5s cuts={m['cuts_first_5s']} | min={m['min_shot_s']}s"
    )
    print("\n4-Gate Viral Filter:")
    for name, info in report["gates"].items():
        tag = "PASS" if info["pass"] else "FAIL"
        print(f"  [{tag}] {name}: {info['detail']}")
    if report.get("storytelling_gates"):
        print("\nStorytelling Craft Gates (S01-S03):")
        for name, info in report["storytelling_gates"].items():
            print(f"  [{info['status']}] {name}: {info['detail']}")
    if report["warnings"]:
        print("\nProsody & Pacing Warnings:")
        for w in report["warnings"]:
            print(f"  - {w}")
    else:
        print("\nProsody & Pacing Warnings: None")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a Remotion script.md against the 4-Gate Viral Filter.")
    parser.add_argument("script", type=Path, help="Path to script.md")
    parser.add_argument("--timing", type=Path, default=None, help="Optional path to audio_timing.json")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any prosody/pacing warnings are present")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    if not args.script.exists():
        print(f"Error: script not found: {args.script}", file=sys.stderr)
        return 2

    report = audit_script(args.script, args.timing)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_human_report(report)
    if not report["hard_gates_passed"]:
        return 1
    if args.strict and report["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
