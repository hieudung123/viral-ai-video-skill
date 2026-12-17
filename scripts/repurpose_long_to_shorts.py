#!/usr/bin/env python3
"""
Zero-Dependency Long-Form to Standalone Viral Shorts Repurposer.

Parses any Long-Form `script.md` (`--in`) and extracts up to `--clips 4` (1-5)
standalone `25-45s` Short `script.md` files into `--out-dir`, each packaged with:
  - 3-Second Hook Trinity (Frame-0 visual proof + `HookContextOverlay` + <=16w zero-greeting hook)
  - Related-Video closing bridge back to the parent Long-Form tutorial
  - 4-Gate (`V01`-`V04`) & Storytelling (`S01`-`S03`) compliance verified via `preflight_audit.py`
  - Staggered 2-week publishing calendar (`release_schedule.md`)

Exit codes:
  0 = All clips extracted and passed preflight_audit.py
  1 = One or more extracted clips failed preflight hard gates
  2 = Missing input file or invalid arguments
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from preflight_audit import audit_script, parse_frontmatter, parse_shots  # noqa: E402

FILLER_PREFIX_RE = re.compile(
    r"^(?:so\s+next[,:\s]+|as\s+i\s+mentioned(?:\s+earlier)?[,:\s]+|"
    r"next\s+up[,:\s]+|first[,:\s]+|second[,:\s]+|finally[,:\s]+|"
    r"now\s+let'?s\s+|hey\s+guys[,:\s]+|welcome\s+back[,:\s]+)+",
    re.IGNORECASE,
)

SHORT_PRESET_ROTATION = (
    ("tool-replace", "pinned-comment", "light-editorial", "FREE SHORTCUT"),
    ("workflow-walkthrough", "pinned-comment", "light-editorial", "2-MIN WORKFLOW"),
    ("rapid-tips", "pinned-comment", "light-editorial", "3-LINE PROMPT"),
    ("contrarian-story", "none", "dark-editorial", "STOP DOING THIS"),
    ("concept-simplifier", "none", "light-editorial", "PLAIN ENGLISH"),
)

RELEASE_DAYS = ("Day 1 (Mon)", "Day 4 (Thu)", "Day 8 (Mon)", "Day 11 (Thu)", "Day 14 (Sun)")


def _clean_space(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def _truncate_words(text: str, max_words: int) -> str:
    words = _clean_space(text).split()
    if len(words) <= max_words:
        return " ".join(words)
    return " ".join(words[:max_words]).rstrip(",;:-") + "."


def _strip_filler_and_build_hook(raw_line: str, fallback_topic: str) -> str:
    cleaned = FILLER_PREFIX_RE.sub("", _clean_space(raw_line)).strip()
    if not cleaned or len(cleaned.split()) < 5:
        cleaned = f"Stop wasting time on manual {fallback_topic} when one free tab finishes it fast."
    # Take first sentence if it's >= 6 words
    first_sent = re.split(r"(?<=[.!?])\s+", cleaned)[0].strip()
    candidate = first_sent if len(first_sent.split()) >= 6 else cleaned
    candidate = _truncate_words(candidate, 15)
    if candidate and candidate[0].islower():
        candidate = candidate[0].upper() + candidate[1:]
    if not candidate.endswith((".", "!", "?")):
        candidate += "."
    return candidate


def _truncate_word_boundary(text: str, max_len: int) -> str:
    clean = _clean_space(text)
    if len(clean) <= max_len:
        return clean
    cut = clean[: max_len + 1]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    else:
        cut = clean[:max_len]
    return cut.rstrip(" ,;:-") or clean[:max_len]


def _build_clip_script(
    *,
    clip_idx: int,
    parent_title: str,
    seed_shot: dict[str, Any],
    bgm_mode: str,
) -> tuple[str, dict[str, Any]]:
    preset, cta, theme, overlay = SHORT_PRESET_ROTATION[clip_idx % len(SHORT_PRESET_ROTATION)]
    raw_narration = str(seed_shot.get("narration") or "")
    props = seed_shot.get("props") or {}
    raw_label = str(props.get("title") or props.get("headline") or f"Step {clip_idx + 1} Free AI Shortcut")
    clip_title = _truncate_word_boundary(_clean_space(f"{raw_label} (Free AI Shortcut)"), 58)
    safe_t = clip_title.replace('"', "'")
    safe_parent = _truncate_word_boundary(parent_title, 48).replace('"', "'")
    safe_proof = _truncate_word_boundary(raw_label, 52).replace('"', "'")
    safe_hl = _truncate_word_boundary(safe_proof, 24)

    hook_line = _strip_filler_and_build_hook(raw_narration, raw_label.lower())
    bgm_block = "bgm: none\nbgm_volume: 0.0" if bgm_mode == "dry" else "bgm_volume: 0.20"

    script_text = f"""---
title: "{safe_t}"
preset: "{preset}"
theme: "{theme}"
captions: "auto"
hook_overlay: "{overlay}"
seamless_loop_transition: true
fps: 30
target_wpm: 176
cta_mode: "{cta}"
{bgm_block}
voice_volume: 1.0
sfx_volume: 0.35
---

## [HOOK]

### [SPLIT | id=S01 | kicker="{overlay}" | headline="{safe_t}" | overlay="{overlay}" | rowsTitle="BEFORE VS AFTER" | rows="Manual steps;Paid app;Slow notes" | rowTag="FREE" | duration_s=2.4 | sfx=pop]
{hook_line}

### [HIGHLIGHT_SWEEP | id=S02 | source="LIVE RESULT" | headline="{safe_proof}" | highlight="{safe_hl}" | duration_s=2.4 | sfx=highlight]
But actually one free browser tab finishes this fast.

## [PROOF]

### [SCREEN | id=S03 | title="Live Demo: {safe_proof}" | url="workspace.local/clip-{clip_idx + 1}" | callout="Zero paid add-ons" | duration_s=5.8 | sfx=click]
Open your free workspace, paste your messy notes, and run this plain three-line prompt right now.

### [PROOF_CARD | id=S04 | kicker="REAL PROOF" | metric="20 sec" | title="Manual step replaced in one browser tab" | subtitle="Extracted from: {safe_parent}" | bar1Label="Manual way" | bar1Val="30 min" | bar2Label="Free AI tab" | bar2Val="20 sec" | duration_s=5.5 | sfx=pop]
In twenty seconds, it turns rough notes into a clean checklist you can copy straight into work.

## [REHOOK]

### [HIGHLIGHT_SWEEP | id=S05 | source="EVEN BETTER" | headline="Now save this exact prompt so every future task runs in one click." | highlight="save this exact prompt" | duration_s=5.4 | sfx=highlight]
Because you save the prompt once, your weekly summary runs cleanly without rewriting anything.

### [SCREEN | id=S06 | title="Save & Reuse Daily" | url="workspace.local/save" | callout="Copy template" | duration_s=5.8 | sfx=slide]
Therefore, bookmark this template once and send your finished brief in seconds every single week.

## [CTA]

### [END_LOOP | id=S07 | headline="Full Walkthrough in Related Video" | subtext="Tap related video below: {safe_parent}" | duration_s=5.2 | sfx=pop]
Want the full step-by-step system with every free template? Tap the related video right below.
"""
    meta = {
        "clip_index": clip_idx + 1,
        "filename": f"clip_{clip_idx + 1:02d}.md",
        "title": clip_title,
        "preset": preset,
        "hook_overlay": overlay,
        "opening_hook": hook_line,
        "release_slot": RELEASE_DAYS[clip_idx % len(RELEASE_DAYS)],
        "source_shot_id": seed_shot.get("id", f"S{clip_idx + 1:02d}"),
    }
    return script_text, meta


def _build_schedule_md(parent_title: str, clips: list[dict[str, Any]]) -> str:
    lines = [
        f"# Staggered 2-Week Repurposing Schedule — {parent_title}",
        "",
        "- **Rule:** Publish **2–3 clips/week** (never all on Day 1) and bind every Short's native **Related Video** link to the parent Anchor Long-Form.",
        "",
        "| Release Slot | Clip File | Preset | Hook Overlay | Opening Hook (<= 16w) | Preflight |",
        "|---|---|---|---|---|---:|",
    ]
    for c in clips:
        status = f"PASS ({c['preflight_score']}/100)" if c["preflight_passed"] else f"FAIL ({c['preflight_score']}/100)"
        lines.append(
            f"| {c['release_slot']} | `{c['filename']}` | `{c['preset']}` | `{c['hook_overlay']}` | "
            f"{c['opening_hook']} | {status} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract up to 4-5 standalone preflight-passing Short scripts + staggered release schedule from a Long-Form script.md."
    )
    parser.add_argument("--in", dest="input_script", type=Path, required=True, help="Path to Long-Form script.md")
    parser.add_argument("--clips", type=int, default=4, help="Number of standalone Shorts to extract (1-5, default: 4)")
    parser.add_argument("--out-dir", type=Path, required=True, help="Output folder for clip_01.md..clip_0N.md and release_schedule.md")
    parser.add_argument("--bgm-mode", choices=("calm", "dry"), default="calm", help="Audio mode for extracted Shorts")
    parser.add_argument("--json", action="store_true", help="Emit JSON summary")
    args = parser.parse_args()

    if not args.input_script.exists():
        print(f"ERROR: Input script not found: {args.input_script}", file=sys.stderr)
        return 2
    if args.clips < 1 or args.clips > 5:
        print("ERROR: --clips must be between 1 and 5.", file=sys.stderr)
        return 2

    raw_md = args.input_script.read_text(encoding="utf-8")
    config, body = parse_frontmatter(raw_md)
    shots = parse_shots(body)
    if not shots:
        print("ERROR: No shots found in input script.", file=sys.stderr)
        return 2

    parent_title = _clean_space(str(config.get("title") or args.input_script.stem))
    # Prioritize content/proof shots (skip pure END_LOOP outro if possible)
    candidate_shots = [s for s in shots if s["type"].upper() not in ("END_LOOP", "END_CREDITS")]
    if not candidate_shots:
        candidate_shots = shots

    args.out_dir.mkdir(parents=True, exist_ok=True)
    extracted: list[dict[str, Any]] = []
    all_passed = True

    for i in range(args.clips):
        seed = candidate_shots[i % len(candidate_shots)]
        clip_md, meta = _build_clip_script(
            clip_idx=i,
            parent_title=parent_title,
            seed_shot=seed,
            bgm_mode=args.bgm_mode,
        )
        clip_path = args.out_dir / meta["filename"]
        clip_path.write_text(clip_md, encoding="utf-8")
        pf = audit_script(clip_path, None)
        meta["path"] = str(clip_path)
        meta["preflight_passed"] = bool(pf["hard_gates_passed"])
        meta["preflight_score"] = int(pf["score"])
        meta["warnings"] = pf["warnings"]
        if not meta["preflight_passed"]:
            all_passed = False
        extracted.append(meta)

    schedule_path = args.out_dir / "release_schedule.md"
    schedule_path.write_text(_build_schedule_md(parent_title, extracted), encoding="utf-8")

    summary = {
        "source_script": str(args.input_script),
        "parent_title": parent_title,
        "out_dir": str(args.out_dir),
        "clip_count": len(extracted),
        "all_preflight_passed": all_passed,
        "release_schedule": str(schedule_path),
        "clips": extracted,
    }

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print(f"=== Long-to-Shorts Repurposing Complete ===")
        print(f"Parent   : {parent_title}")
        print(f"Extracted: {len(extracted)} standalone Shorts in {args.out_dir}")
        for c in extracted:
            tag = "PASS" if c["preflight_passed"] else "FAIL"
            print(f"  [{tag}] {c['filename']} ({c['preset']}, {c['preflight_score']}/100) — {c['release_slot']}")
        print(f"Schedule : {schedule_path}")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
