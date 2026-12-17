#!/usr/bin/env python3
"""
Zero-Dependency Studio Teleprompter & Breath-Cue Sheet Generator (`prompter`).

Reads any `script.md` (YAML frontmatter + `## [BEAT]` / `### [SHOT]` directives OR
raw prose drafts) and emits a Studio Teleprompter & Breath-Cue Sheet in `md`, `json`,
or self-contained dark-mode `html`:
  - `0:00.0` Opening Launch Guard (`<= 200 ms`, zero greeting check)
  - `[PAUSE 350ms]` & `[BREATHE]` cues at clause/beat boundaries + `> 22 words` breath-run flags
  - Beat-calibrated target WPM shifts (`Hook`, `Setup`, `Body`, `Payoff`, `CTA`)
  - `[CUT]` & `[ZOOM 115%]` camera/edit cues + cumulative runtime estimates
  - `You vs I` opener ratio check (`Suite 6` Viewer-as-Hero alignment)

Exit codes:
  0 = Teleprompter sheet generated cleanly (or `--strict` passed with 0 flags)
  1 = `--strict` enabled and one or more pacing/launch/breath/opener flags raised
  2 = Missing file or invalid arguments
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from idea_scorer import GREETING_RE  # noqa: E402
from packaging_scorer import FIRST_PERSON_RE, SECOND_PERSON_RE  # noqa: E402
from preflight_audit import GREETING_PATTERNS, parse_frontmatter, parse_shots  # noqa: E402

# Beat-calibrated WPM multipliers keeping delivery crisp within N=325 empirical bands
BEAT_SPECS: dict[str, dict[str, Any]] = {
    "HOOK": {"label": "Hook", "mult": 1.08, "shift_pct": "+8%", "cue": "Crisp launch, zero greeting"},
    "SETUP": {"label": "Setup", "mult": 1.00, "shift_pct": "0%", "cue": "Clear stakes & context"},
    "BODY": {"label": "Body", "mult": 0.93, "shift_pct": "-7%", "cue": "Calm instructional clarity"},
    "PAYOFF": {"label": "Payoff", "mult": 1.04, "shift_pct": "+4%", "cue": "Result lift & proof emphasis"},
    "CTA": {"label": "CTA", "mult": 1.00, "shift_pct": "0%", "cue": "Tight <=3s bridge or loop"},
}

EXTRA_OPEN_GREETING_RE = re.compile(
    r"^(?:hey\s+there|good\s+(?:morning|afternoon|evening)|so\s+today|"
    r"let'?s\s+talk\s+about|in\s+this\s+video|today\s+(?:i|we)'?(?:m|re|ll|\s+will)\s+(?:going\s+to\s+)?show)\b",
    re.IGNORECASE,
)

VISUAL_PROOF_OR_ZOOM_SFX = {"pop", "ding", "highlight", "whoosh"}
A_ROLL_TYPES = {"FACE", "SPLIT", "CONTRARIAN_SPLIT", "PIP_SCREENCAST"}


def format_ts(seconds: float) -> str:
    """Format seconds as M:SS.d (e.g. 0:00.0)."""
    sec = max(0.0, seconds)
    mins = int(sec // 60)
    rem = sec - mins * 60
    return f"{mins}:{rem:04.1f}"


def normalize_beat(raw_beat: str) -> str:
    """Map arbitrary script beat names into canonical Hook/Setup/Body/Payoff/CTA buckets."""
    b = (raw_beat or "").strip().upper()
    if any(tok in b for tok in ("HOOK", "INTRO", "OPEN")):
        return "HOOK"
    if any(tok in b for tok in ("SETUP", "CONTEXT", "PROBLEM", "STAKES", "PREMISE")):
        return "SETUP"
    if any(tok in b for tok in ("PAYOFF", "TWIST", "RESULT", "CLIMAX", "TAKEAWAY", "OUTCOME")):
        return "PAYOFF"
    if any(tok in b for tok in ("CTA", "OUTRO", "END", "LOOP", "BRIDGE")):
        return "CTA"
    return "BODY"


def parse_raw_prose(body: str) -> list[dict[str, Any]]:
    """Fallback parser for raw prose scripts without ### [SHOT] directives."""
    blocks: list[tuple[str, str]] = []
    current_beat = ""
    buf: list[str] = []

    def _flush() -> None:
        if buf:
            text = re.sub(r"\s+", " ", " ".join(buf)).strip()
            if text:
                blocks.append((current_beat, text))
            buf.clear()

    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("<!--"):
            _flush()
            continue
        hm = re.match(r"^#{1,3}\s*(?:\[([^\]]+)\]|(.+))$", line)
        if hm:
            _flush()
            heading = (hm.group(1) or hm.group(2) or "").strip()
            current_beat = heading
            continue
        if not line.startswith(">"):
            buf.append(line)
    _flush()

    # If a single unheaded paragraph contains multiple sentences, keep it intact if <= 1 sentence,
    # or split into logical beats when there are >= 3 sentences and only 1 block.
    if len(blocks) == 1 and not blocks[0][0]:
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", blocks[0][1]) if s.strip()]
        if len(sents) >= 3:
            blocks = [("", s) for s in sents]

    shots: list[dict[str, Any]] = []
    total = len(blocks)
    for idx, (heading, text) in enumerate(blocks):
        if heading:
            beat_name = heading.upper()
        elif idx == 0:
            beat_name = "HOOK"
        elif total >= 4 and idx == 1:
            beat_name = "SETUP"
        elif total >= 3 and idx == total - 1:
            beat_name = "CTA"
        elif total >= 4 and idx == total - 2:
            beat_name = "PAYOFF"
        else:
            beat_name = "BODY"
        words = [w for w in text.split(" ") if w]
        shots.append(
            {
                "id": f"P{idx + 1:02d}",
                "beat": beat_name,
                "type": "PROSE",
                "props": {},
                "narration": text,
                "word_count": len(words),
            }
        )
    return shots


def _split_clauses(text: str) -> list[tuple[str, str]]:
    """
    Split narration into (clause_text, boundary_marker) tuples.
    Inserts `[PAUSE 350ms]` on sentence/major breaks (.!?;:—) and `[BREATHE]` on
    natural comma clause breaks without slicing short list items.
    """
    clean = re.sub(r"\s+", " ", (text or "").strip())
    if not clean:
        return []

    clause_starters = {
        "and", "but", "so", "or", "while", "which", "because",
        "when", "if", "then", "it", "you", "we", "they", "that", "without",
    }
    tokens = clean.split(" ")
    clauses: list[tuple[str, str]] = []
    cur: list[str] = []

    for idx, tok in enumerate(tokens):
        cur.append(tok)
        stripped = tok.rstrip("\"'”’)")
        next_tok = tokens[idx + 1].lower().strip(",.!?;:\"'") if idx + 1 < len(tokens) else ""
        if stripped.endswith((".", "!", "?", ";", ":", "—", "--")):
            clauses.append((" ".join(cur), "[PAUSE 350ms] [BREATHE]"))
            cur = []
        elif stripped.endswith(",") and (
            (len(cur) >= 5 and next_tok in clause_starters) or len(cur) >= 12
        ):
            clauses.append((" ".join(cur), "[BREATHE]"))
            cur = []

    if cur:
        clauses.append((" ".join(cur), ""))
    return clauses


def _annotate_narration(
    text: str,
    *,
    max_breath_words: int,
    add_beat_pause: bool,
) -> tuple[str, list[dict[str, Any]], int, float]:
    """
    Return (annotated_text, breath_runs, pause_count, pause_overhead_s).
    Any continuous breath segment > max_breath_words gets an inline flag.
    """
    clauses = _split_clauses(text)
    if not clauses:
        return "", [], 0, 0.0

    parts: list[str] = []
    breath_runs: list[dict[str, Any]] = []
    pause_overhead_s = 0.0
    pause_count = 0

    for idx, (clause, marker) in enumerate(clauses):
        wc = len([w for w in clause.split(" ") if w])
        over_limit = wc > max_breath_words
        breath_runs.append({"words": wc, "over_limit": over_limit, "text": clause})
        seg_txt = clause
        if over_limit:
            seg_txt += f" [! BREATH RUN {wc}w>{max_breath_words}w — SPLIT !]"
        if marker:
            seg_txt += f" {marker}"
            pause_count += 1
            pause_overhead_s += 0.35 if "[PAUSE 350ms]" in marker else 0.20
        elif idx == len(clauses) - 1 and add_beat_pause:
            seg_txt += " [PAUSE 350ms] [BREATHE]"
            pause_count += 1
            pause_overhead_s += 0.35
        parts.append(seg_txt)

    return " ".join(parts).strip(), breath_runs, pause_count, round(pause_overhead_s, 2)


def _check_opening_launch(shots: list[dict[str, Any]]) -> dict[str, Any]:
    first_narration = str(shots[0].get("narration") or "").strip() if shots else ""
    first_props = shots[0].get("props") or {} if shots else {}
    delay_ms = float(first_props.get("delay_ms", 0) or 0)

    greeting_hits: list[str] = []
    for pat in (GREETING_RE, GREETING_PATTERNS, EXTRA_OPEN_GREETING_RE):
        m = pat.search(first_narration)
        if m:
            hit = m.group(0).strip()
            if hit.lower() not in {h.lower() for h in greeting_hits}:
                greeting_hits.append(hit)

    # Check leading ellipsis / explicit pause tag delaying 0:00.0 speech
    leading_pause = bool(re.match(r"^(?:\.\.\.|\[(?:pause|silence|wait)[^\]]*\])", first_narration, re.IGNORECASE))
    ttfw_ok = (not leading_pause) and delay_ms <= 200.0
    zero_greeting_pass = len(greeting_hits) == 0

    return {
        "start_ts": "0:00.0",
        "max_ttfw_ms": 200,
        "estimated_ttfw_ok": ttfw_ok,
        "zero_greeting_pass": zero_greeting_pass,
        "greeting_matches": greeting_hits,
        "first_line": first_narration,
        "pass": ttfw_ok and zero_greeting_pass,
    }


def _check_opener_you_vs_i(shots: list[dict[str, Any]]) -> dict[str, Any]:
    hook_lines = [str(s.get("narration") or "") for s in shots if normalize_beat(str(s.get("beat") or "")) == "HOOK"]
    if not hook_lines:
        hook_lines = [str(s.get("narration") or "") for s in shots[:2]]
    opener_text = " ".join(hook_lines).strip()

    you_matches = SECOND_PERSON_RE.findall(opener_text)
    i_matches = FIRST_PERSON_RE.findall(opener_text)
    you_count = len(you_matches)
    i_count = len(i_matches)

    if i_count > you_count:
        status = "FLAG"
        passed = False
        advice = f"Opener is creator-centered (I={i_count} > You={you_count}); rewrite opening lines with 'you/your' first."
    elif you_count > i_count:
        status = "PASS"
        passed = True
        advice = f"Viewer-as-Hero opener verified (You={you_count} vs I={i_count})."
    elif you_count > 0:
        status = "WARN"
        passed = True
        advice = f"Balanced You/I ({you_count}:{i_count}); shift one 'I/my' to 'you/your' for stronger hook pull."
    else:
        status = "NEUTRAL"
        passed = True
        advice = "Imperative/neutral opener (You=0, I=0); optionally weave in 'you/your' to personalize."

    return {
        "you_count": you_count,
        "i_count": i_count,
        "ratio_label": f"{you_count}:{i_count}",
        "status": status,
        "pass": passed,
        "advice": advice,
    }


def build_teleprompter_sheet(
    script_path: Path,
    *,
    base_wpm: float = 205.0,
    max_breath_words: int = 22,
) -> dict[str, Any]:
    """Parse script.md (or raw prose) and construct the Studio Teleprompter & Breath-Cue Sheet."""
    raw_md = script_path.read_text(encoding="utf-8-sig")
    config, body = parse_frontmatter(raw_md)
    shots = parse_shots(body)
    mode = "directives"
    if not shots:
        shots = parse_raw_prose(body)
        mode = "raw_prose"
    if not shots:
        raise ValueError(f"No spoken lines found in {script_path}")

    title = str(config.get("title") or script_path.stem).strip()
    preset = str(config.get("preset") or ("raw-prose" if mode == "raw_prose" else "tool-replace")).strip()

    beat_wpm_targets = {
        k: {
            "label": spec["label"],
            "target_wpm": int(round(base_wpm * spec["mult"])),
            "shift_pct": spec["shift_pct"],
            "cue": spec["cue"],
        }
        for k, spec in BEAT_SPECS.items()
    }

    opening_launch = _check_opening_launch(shots)
    opener_you_vs_i = _check_opener_you_vs_i(shots)

    cues: list[dict[str, Any]] = []
    breath_flags: list[dict[str, Any]] = []
    cursor_s = 0.0
    total_words = 0
    longest_run_words = 0
    prev_type: str | None = None
    prev_beat_cat: str | None = None

    for idx, s in enumerate(shots):
        raw_beat = str(s.get("beat") or "BODY")
        beat_cat = normalize_beat(raw_beat)
        beat_info = beat_wpm_targets[beat_cat]
        target_wpm = beat_info["target_wpm"]

        stype = str(s.get("type") or "FACE").upper()
        props = s.get("props") or {}
        sfx = str(props.get("sfx") or "").lower()
        narration = str(s.get("narration") or "").strip()
        wc = int(s.get("word_count") or len(narration.split()))
        total_words += wc

        next_beat_cat = normalize_beat(str(shots[idx + 1].get("beat") or "BODY")) if idx + 1 < len(shots) else None
        is_beat_end = next_beat_cat is not None and next_beat_cat != beat_cat

        annotated_text, runs, pause_count, pause_overhead_s = _annotate_narration(
            narration,
            max_breath_words=max_breath_words,
            add_beat_pause=is_beat_end,
        )

        for r in runs:
            longest_run_words = max(longest_run_words, r["words"])
            if r["over_limit"]:
                breath_flags.append(
                    {
                        "shot_id": s["id"],
                        "beat": beat_info["label"],
                        "start_ts": format_ts(cursor_s),
                        "words": r["words"],
                        "max_allowed": max_breath_words,
                        "excerpt": r["text"][:90] + ("..." if len(r["text"]) > 90 else ""),
                    }
                )

        # Visual cut / zoom cues
        visual_tags: list[str] = []
        if idx == 0:
            visual_tags.append("[LAUNCH <=200ms]")
            if stype != "PROSE":
                visual_tags.append(f"[{stype}]")
        else:
            if prev_type != stype or prev_beat_cat != beat_cat or mode == "directives":
                visual_tags.append(f"[CUT -> {stype}]" if stype != "PROSE" else "[CUT]")
            if (
                beat_cat in {"PAYOFF", "HOOK"}
                or sfx in VISUAL_PROOF_OR_ZOOM_SFX
                or (stype in A_ROLL_TYPES and idx % 2 == 1)
                or bool(props.get("punchIn") or props.get("zoom"))
            ):
                visual_tags.append("[ZOOM 115%]")

        speech_s = (wc / max(80.0, float(target_wpm))) * 60.0 if wc > 0 else 0.8
        seg_dur_s = round(max(0.8, speech_s + pause_overhead_s), 2)
        start_s = round(cursor_s, 2)
        end_s = round(cursor_s + seg_dur_s, 2)

        cues.append(
            {
                "index": idx + 1,
                "id": s["id"],
                "raw_beat": raw_beat,
                "beat_category": beat_cat,
                "beat_label": beat_info["label"],
                "target_wpm": target_wpm,
                "wpm_shift": beat_info["shift_pct"],
                "shot_type": stype,
                "start_s": start_s,
                "end_s": end_s,
                "duration_s": seg_dur_s,
                "start_ts": format_ts(start_s),
                "end_ts": format_ts(end_s),
                "visual_cue": " ".join(visual_tags),
                "word_count": wc,
                "pause_count": pause_count,
                "raw_text": narration,
                "annotated_text": annotated_text,
                "breath_runs": runs,
            }
        )
        cursor_s = end_s
        prev_type = stype
        prev_beat_cat = beat_cat

    flags: list[dict[str, str]] = []
    if not opening_launch["zero_greeting_pass"]:
        flags.append(
            {
                "code": "OPENING_GREETING_DETECTED",
                "severity": "FAIL",
                "detail": f"0:00.0 opener uses greeting ({', '.join(opening_launch['greeting_matches'])}); cut it for <=200ms launch.",
            }
        )
    if not opening_launch["estimated_ttfw_ok"]:
        flags.append(
            {
                "code": "OPENING_LAUNCH_DELAY_RISK",
                "severity": "FAIL",
                "detail": "Leading silence/pause cue detected at 0:00.0; speak within <=200ms.",
            }
        )
    if not opener_you_vs_i["pass"]:
        flags.append(
            {
                "code": "OPENER_I_HEAVY",
                "severity": "WARN",
                "detail": opener_you_vs_i["advice"],
            }
        )
    for bf in breath_flags:
        flags.append(
            {
                "code": "LONG_BREATH_RUN",
                "severity": "WARN",
                "detail": (
                    f"{bf['shot_id']} ({bf['start_ts']}, {bf['beat']}): {bf['words']} words without a beat pause "
                    f"(limit <= {max_breath_words}w) -> \"{bf['excerpt']}\""
                ),
            }
        )

    all_pass = opening_launch["pass"] and opener_you_vs_i["pass"] and len(breath_flags) == 0

    return {
        "script": str(script_path),
        "input_mode": mode,
        "title": title,
        "preset": preset,
        "base_wpm": round(base_wpm, 1),
        "estimated_runtime_s": round(cursor_s, 2),
        "estimated_runtime_ts": format_ts(cursor_s),
        "total_words": total_words,
        "cue_count": len(cues),
        "opening_launch": opening_launch,
        "opener_you_vs_i": opener_you_vs_i,
        "breath_check": {
            "max_breath_words": max_breath_words,
            "longest_run_words": longest_run_words,
            "flag_count": len(breath_flags),
            "flags": breath_flags,
        },
        "beat_wpm_targets": beat_wpm_targets,
        "cues": cues,
        "flags": flags,
        "pass": all_pass,
    }


def render_markdown(sheet: dict[str, Any]) -> str:
    ol = sheet["opening_launch"]
    yi = sheet["opener_you_vs_i"]
    bc = sheet["breath_check"]
    launch_badge = "PASS (<=200ms, 0 greeting)" if ol["pass"] else "FLAG (fix 0:00.0 launch)"

    lines = [
        f"# Studio Teleprompter & Breath-Cue Sheet — {sheet['title']}",
        "",
        f"- **Source:** `{sheet['script']}` (`{sheet['preset']}`, `{sheet['input_mode']}`)",
        f"- **Base Pace:** `{sheet['base_wpm']:.0f} WPM` | **Est. Runtime:** `{sheet['estimated_runtime_ts']}` (`{sheet['estimated_runtime_s']}s`, `{sheet['total_words']}` words)",
        f"- **0:00.0 Launch Check:** `{launch_badge}`",
        f"- **You vs I Opener Ratio:** `{yi['ratio_label']}` (`{yi['status']}`) — {yi['advice']}",
        f"- **Breath Run Check (`<={bc['max_breath_words']}w`):** `longest={bc['longest_run_words']}w` | `violations={bc['flag_count']}`",
        "",
        "## Beat WPM Calibration",
        "",
        "| Beat | Target WPM | Shift | Delivery Cue |",
        "|---|---:|---:|---|",
    ]
    for key in ("HOOK", "SETUP", "BODY", "PAYOFF", "CTA"):
        b = sheet["beat_wpm_targets"][key]
        lines.append(f"| {b['label']} | {b['target_wpm']} WPM | {b['shift_pct']} | {b['cue']} |")

    lines.extend(["", "## Teleprompter Script & Breath Cues", ""])
    for c in sheet["cues"]:
        lines.append(
            f"### `{c['start_ts']}` -> `{c['end_ts']}` | **{c['beat_label']}** (`{c['target_wpm']} WPM`, {c['wpm_shift']}) | {c['visual_cue']} `[{c['id']}]`"
        )
        lines.append("")
        lines.append(f"> {c['annotated_text']}")
        lines.append("")

    if sheet["flags"]:
        lines.append("## Coaching Flags & Breath Fixes")
        lines.append("")
        for fl in sheet["flags"]:
            lines.append(f"- **[{fl['severity']}] `{fl['code']}`:** {fl['detail']}")
        lines.append("")
    else:
        lines.append("## Coaching Flags & Breath Fixes")
        lines.append("")
        lines.append("- **PASS:** Zero opening greeting, zero >22-word breath runs, and clean Viewer-as-Hero opener.")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def _highlight_tags_html(annotated_text: str) -> str:
    escaped = html.escape(annotated_text)
    escaped = re.sub(
        r"(\[PAUSE 350ms\])",
        r'<span class="badge badge-pause">\1</span>',
        escaped,
    )
    escaped = re.sub(
        r"(\[BREATHE\])",
        r'<span class="badge badge-breathe">\1</span>',
        escaped,
    )
    escaped = re.sub(
        r"(\[! BREATH RUN [^!\]]+!\])",
        r'<span class="badge badge-flag">\1</span>',
        escaped,
    )
    return escaped


def render_html(sheet: dict[str, Any]) -> str:
    ol = sheet["opening_launch"]
    yi = sheet["opener_you_vs_i"]
    bc = sheet["breath_check"]
    title_esc = html.escape(sheet["title"])

    cue_blocks: list[str] = []
    for c in sheet["cues"]:
        vc_esc = html.escape(c["visual_cue"])
        vc_html = re.sub(r"(\[ZOOM 115%\])", r'<span class="badge badge-zoom">\1</span>', vc_esc)
        vc_html = re.sub(r"(\[CUT[^\]]*\])", r'<span class="badge badge-cut">\1</span>', vc_html)
        vc_html = re.sub(r"(\[LAUNCH[^\]]*\])", r'<span class="badge badge-launch">\1</span>', vc_html)
        body_html = _highlight_tags_html(c["annotated_text"])
        cue_blocks.append(
            f"""<section class="cue-card" data-dur="{c['duration_s']}">
  <div class="cue-meta">
    <span class="ts">{html.escape(c['start_ts'])} &ndash; {html.escape(c['end_ts'])}</span>
    <span class="beat">{html.escape(c['beat_label'])} &middot; {c['target_wpm']} WPM ({html.escape(c['wpm_shift'])})</span>
    <span class="visual">{vc_html}</span>
  </div>
  <p class="spoken">{body_html}</p>
</section>"""
        )

    flags_html = ""
    if sheet["flags"]:
        items = "".join(
            f"<li><strong>[{html.escape(f['severity'])}] {html.escape(f['code'])}:</strong> {html.escape(f['detail'])}</li>"
            for f in sheet["flags"]
        )
        flags_html = f'<div class="flags-box"><h2>Coaching Flags</h2><ul>{items}</ul></div>'

    launch_cls = "ok" if ol["pass"] else "warn"
    yi_cls = "ok" if yi["pass"] else "warn"
    breath_cls = "ok" if bc["flag_count"] == 0 else "warn"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Teleprompter — {title_esc}</title>
<style>
  :root {{ --bg:#0f0f0f; --card:#18181b; --ink:#f4f4f5; --muted:#a1a1aa; --accent:#38bdf8; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; }}
  header {{ position:sticky; top:0; z-index:10; background:#111114; border-bottom:1px solid #27272a; padding:14px 20px; display:flex; flex-wrap:wrap; gap:12px; align-items:center; justify-content:space-between; }}
  .stats {{ display:flex; flex-wrap:wrap; gap:10px; font-size:13px; color:var(--muted); }}
  .pill {{ padding:4px 10px; border-radius:999px; background:#27272a; color:var(--ink); font-weight:600; }}
  .pill.ok {{ background:#064e3b; color:#6ee7b7; }}
  .pill.warn {{ background:#7f1d1d; color:#fca5a5; }}
  .controls {{ display:flex; gap:8px; }}
  button {{ background:#27272a; color:var(--ink); border:1px solid #3f3f46; padding:6px 12px; border-radius:6px; cursor:pointer; font-weight:600; }}
  button:hover {{ background:#3f3f46; }}
  main {{ max-width:920px; margin:24px auto 140px; padding:0 20px; transition:transform 0.2s; }}
  main.mirrored {{ transform:scaleX(-1); }}
  .cue-card {{ background:var(--card); border:1px solid #27272a; border-radius:12px; padding:18px 22px; margin-bottom:18px; }}
  .cue-meta {{ display:flex; flex-wrap:wrap; gap:10px; align-items:center; font-size:13px; color:var(--muted); margin-bottom:10px; }}
  .ts {{ font-family:ui-monospace,monospace; color:var(--accent); font-weight:700; font-size:14px; }}
  .beat {{ background:#27272a; padding:2px 8px; border-radius:6px; color:#e4e4e7; font-weight:600; }}
  .spoken {{ font-size:32px; line-height:1.45; margin:0; font-weight:500; letter-spacing:0.01em; }}
  .badge {{ display:inline-block; font-size:14px; font-weight:700; padding:2px 8px; border-radius:6px; vertical-align:middle; margin:0 3px; }}
  .badge-pause {{ background:#1e3a8a; color:#93c5fd; }}
  .badge-breathe {{ background:#064e3b; color:#6ee7b7; }}
  .badge-cut {{ background:#3f3f46; color:#fde047; }}
  .badge-zoom {{ background:#581c87; color:#e9d5ff; }}
  .badge-launch {{ background:#14532d; color:#86efac; }}
  .badge-flag {{ background:#7f1d1d; color:#fecaca; border:1px solid #ef4444; }}
  .flags-box {{ background:#1f1215; border:1px solid #7f1d1d; border-radius:10px; padding:14px 18px; margin-bottom:18px; }}
  .flags-box h2 {{ margin:0 0 8px; font-size:16px; color:#fca5a5; }}
</style>
</head>
<body>
<header>
  <div>
    <strong>{title_esc}</strong>
    <div class="stats">
      <span class="pill">{sheet['base_wpm']:.0f} WPM base</span>
      <span class="pill">{html.escape(sheet['estimated_runtime_ts'])} ({sheet['total_words']}w)</span>
      <span class="pill {launch_cls}">0:00.0 Launch: {'PASS' if ol['pass'] else 'FLAG'}</span>
      <span class="pill {yi_cls}">You:I {html.escape(yi['ratio_label'])}</span>
      <span class="pill {breath_cls}">Breath &gt;{bc['max_breath_words']}w: {bc['flag_count']}</span>
    </div>
  </div>
  <div class="controls">
    <button type="button" id="playBtn">Play Scroll</button>
    <button type="button" id="mirrorBtn">Mirror</button>
  </div>
</header>
<main id="prompterStage">
  {flags_html}
  {''.join(cue_blocks)}
</main>
<script>
  const playBtn = document.getElementById('playBtn');
  const mirrorBtn = document.getElementById('mirrorBtn');
  const stage = document.getElementById('prompterStage');
  let scrolling = false, timer = null;
  playBtn.addEventListener('click', () => {{
    scrolling = !scrolling;
    playBtn.textContent = scrolling ? 'Pause Scroll' : 'Play Scroll';
    if (scrolling) {{
      timer = setInterval(() => window.scrollBy(0, 1.5), 30);
    }} else {{
      clearInterval(timer);
    }}
  }});
  mirrorBtn.addEventListener('click', () => stage.classList.toggle('mirrored'));
</script>
</body>
</html>
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a Studio Teleprompter & Breath-Cue Sheet from any script.md or raw prose."
    )
    parser.add_argument("script", type=Path, help="Path to script.md (frontmatter + beats or raw prose)")
    parser.add_argument(
        "--format",
        choices=("md", "json", "html"),
        default="md",
        help="Output format: md, json, or self-contained html (default: md)",
    )
    parser.add_argument("--wpm", type=float, default=205.0, help="Base speaking rate in WPM (default: 205)")
    parser.add_argument(
        "--max-breath-words",
        type=int,
        default=22,
        help="Maximum words in a single breath run before flagging (default: 22)",
    )
    parser.add_argument("--out", type=Path, default=None, help="Optional output file path")
    parser.add_argument("--json", action="store_true", help="Alias for --format json")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if any opening launch, You:I opener, or >22w breath-run flag is raised",
    )
    args = parser.parse_args(argv)

    if not args.script.exists() or not args.script.is_file():
        print(f"ERROR: Script not found: {args.script}", file=sys.stderr)
        return 2
    if args.wpm <= 0:
        print("ERROR: --wpm must be > 0", file=sys.stderr)
        return 2
    if args.max_breath_words < 5:
        print("ERROR: --max-breath-words must be >= 5", file=sys.stderr)
        return 2

    out_fmt = "json" if args.json else args.format
    try:
        sheet = build_teleprompter_sheet(
            args.script,
            base_wpm=args.wpm,
            max_breath_words=args.max_breath_words,
        )
    except Exception as exc:
        print(f"ERROR: Could not parse script: {exc}", file=sys.stderr)
        return 2

    if out_fmt == "json":
        rendered = json.dumps(sheet, indent=2, ensure_ascii=False)
    elif out_fmt == "html":
        rendered = render_html(sheet)
    else:
        rendered = render_markdown(sheet)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote {out_fmt.upper()} teleprompter sheet -> {args.out}")
    else:
        print(rendered, end="" if rendered.endswith("\n") else "\n")

    if args.strict and not sheet["pass"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
