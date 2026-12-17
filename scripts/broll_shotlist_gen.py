#!/usr/bin/env python3
"""
Zero-Dependency Batch-Filming A-Roll / B-Roll Shotlist & Runbook Generator.

Parses any `script.md` and groups shots into a solo-creator batch-filming runbook:
  1. A-Roll Camera Takes (Talking-Head / Split / PiP lines to record in one continuous rolling take)
  2. B-Roll Screen Captures (Browser / UI states to screen-record at 1080p 125% zoom)
  3. Auto-Rendered Motion Cards (Remotion proof/editorial cards requiring zero filming)
  4. Chronological Edit Assembly Table with J-Cut / L-Cut and SFX cues

Exit codes:
  0 = Shotlist generated cleanly
  2 = Missing file or invalid arguments
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from preflight_audit import estimate_timings, parse_frontmatter, parse_shots  # noqa: E402

A_ROLL_TYPES = {"FACE", "SPLIT", "CONTRARIAN_SPLIT", "PIP_SCREENCAST"}
B_ROLL_TYPES = {"SCREEN", "PIP_SCREENCAST"}


def build_shotlist(script_path: Path) -> dict[str, Any]:
    raw_md = script_path.read_text(encoding="utf-8")
    config, body = parse_frontmatter(raw_md)
    shots = parse_shots(body)
    target_wpm = float(config.get("target_wpm") or 175.0)
    shots, total_s, _ = estimate_timings(shots, target_wpm, None)

    preset = str(config.get("preset") or "tool-replace")
    title = str(config.get("title") or script_path.stem)

    a_roll: list[dict[str, Any]] = []
    b_roll: list[dict[str, Any]] = []
    auto_cards: list[dict[str, Any]] = []
    assembly: list[dict[str, Any]] = []

    for idx, s in enumerate(shots):
        sid = s["id"]
        stype = s["type"].upper()
        props = s.get("props") or {}
        narration = str(s.get("narration") or "").strip()
        sfx = str(props.get("sfx") or "none")
        dur_s = float(s.get("duration_s") or 3.0)

        if idx == 0:
            jl_cue = "Frame-0 hard start (TTFW <= 500ms)"
        elif stype in B_ROLL_TYPES:
            jl_cue = "J-Cut (jCutFrames=9 / 0.3s audio lead)"
        elif stype in A_ROLL_TYPES:
            jl_cue = "L-Cut (lCutFrames=9 / 0.3s visual linger)"
        else:
            jl_cue = "J-Cut (jCutFrames=6 / crisp card pop)"

        entry = {
            "id": sid,
            "beat": s.get("beat") or "BODY",
            "type": stype,
            "start_s": s["start_s"],
            "end_s": s["end_s"],
            "duration_s": dur_s,
            "sfx": sfx,
            "jl_cut_cue": jl_cue,
            "narration": narration,
            "visual_label": str(props.get("title") or props.get("headline") or stype),
            "url": str(props.get("url") or ""),
        }
        assembly.append(entry)

        if stype in A_ROLL_TYPES:
            a_roll.append(entry)
        if stype in B_ROLL_TYPES:
            b_roll.append(entry)
        if stype not in A_ROLL_TYPES and stype not in B_ROLL_TYPES:
            auto_cards.append(entry)

    return {
        "script": str(script_path),
        "title": title,
        "preset": preset,
        "duration_s": total_s,
        "counts": {
            "total_shots": len(shots),
            "a_roll_camera": len(a_roll),
            "b_roll_screen": len(b_roll),
            "auto_motion_cards": len(auto_cards),
        },
        "a_roll_camera": a_roll,
        "b_roll_screen": b_roll,
        "auto_motion_cards": auto_cards,
        "assembly": assembly,
    }


def render_markdown(data: dict[str, Any]) -> str:
    c = data["counts"]
    lines = [
        f"# Batch-Filming Shotlist & Runbook — {data['title']}",
        "",
        f"- **Source Script:** `{data['script']}` (`{data['preset']}`, `{data['duration_s']}s`)",
        f"- **Batch Breakdown:** `{c['a_roll_camera']}` A-Roll Camera | `{c['b_roll_screen']}` B-Roll Screen Captures | `{c['auto_motion_cards']}` Auto-Rendered Motion Cards",
        "",
        "## 1. Batch Block A — Talking-Head Camera Takes (Continuous Rolling Take)",
        "",
    ]
    if data["a_roll_camera"]:
        lines.append("| Shot | Beat | Dur (s) | Spoken Line (Direct-to-Lens) |")
        lines.append("|---|---|---:|---|")
        for s in data["a_roll_camera"]:
            lines.append(f"| `{s['id']}` | `{s['beat']}` | {s['duration_s']} | {s['narration'].replace('|', '-')} |")
    else:
        lines.append("_No on-camera talking-head shots required (voiceover-only script)._")

    lines.extend(["", "## 2. Batch Block B — Screen-Capture UI States (1080p Light-Mode, 125% Zoom)", ""])
    if data["b_roll_screen"]:
        lines.append("| Shot | Beat | UI State / Label | URL / App | Dur (s) |")
        lines.append("|---|---|---|---|---:|")
        for s in data["b_roll_screen"]:
            url = f"`{s['url']}`" if s["url"] else "Local browser tab"
            lines.append(f"| `{s['id']}` | `{s['beat']}` | {s['visual_label'].replace('|', '-')} | {url} | {s['duration_s']} |")
    else:
        lines.append("_No live screen captures required._")

    lines.extend(
        [
            "",
            "## 3. Chronological Edit Assembly (J/L-Cuts & SFX Cues)",
            "",
            "| Shot | Type | Time Window | J/L-Cut Cue | SFX |",
            "|---|---|---|---|---|",
        ]
    )
    for s in data["assembly"]:
        lines.append(
            f"| `{s['id']}` | `{s['type']}` | `{s['start_s']}s-{s['end_s']}s` | {s['jl_cut_cue']} | `{s['sfx']}` |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a batch-filming A-Roll vs B-Roll shotlist and J/L-cut + SFX edit runbook from script.md."
    )
    parser.add_argument("script", type=Path, help="Path to script.md")
    parser.add_argument("--format", choices=("md", "json"), default="md", help="Output format (default: md)")
    parser.add_argument("--out", type=Path, default=None, help="Optional output file path")
    args = parser.parse_args()

    if not args.script.exists():
        print(f"ERROR: Script not found: {args.script}", file=sys.stderr)
        return 2

    data = build_shotlist(args.script)
    rendered = json.dumps(data, indent=2, ensure_ascii=False) if args.format == "json" else render_markdown(data)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote batch-filming shotlist to {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
