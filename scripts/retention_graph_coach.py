#!/usr/bin/env python3
"""
Zero-Dependency YouTube Studio Audience Retention Graph Coach (`retention_graph_coach.py`).

Takes retention curve checkpoints from YouTube Studio (`--sec3`, `--sec30`, `--mid`, `--end`,
optional `--spike-at`) and diagnoses the exact retention graph archetype(s):
  1. INTRO_DROP        (0:00-0:30 steep drop / broken promise / slow start)
  2. MID_VIDEO_DIP     (body drop / dead air / missing mid-video re-hook)
  3. SPIKE_DETECTED    (rewatch goldmine or skip-ahead friction)
  4. FLATLINE_PLATEAU  (gold-standard steady retention body)
  5. OUTRO_CLIFF       (steep end drop from signaling the end too early)

Outputs concrete `pipeline.py` CLI commands and Remotion primitive fixes (`--format-out md|json`, `--out`).

Exit codes:
  0 = Diagnosis generated cleanly
  2 = Invalid arguments or out-of-range percentages
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def _validate_pct(name: str, val: float | None) -> None:
    if val is not None and (val < 0.0 or val > 200.0):
        raise ValueError(f"{name} must be between 0 and 200 (got {val}).")


def diagnose_retention_graph(
    *,
    video_format: str,
    sec3: float | None,
    sec30: float | None,
    mid: float,
    end: float,
    spike_at: str | None = None,
) -> dict[str, Any]:
    _validate_pct("--sec3", sec3)
    _validate_pct("--sec30", sec30)
    _validate_pct("--mid", mid)
    _validate_pct("--end", end)

    archetypes: list[dict[str, Any]] = []
    penalty = 0

    # 1. Intro Drop check
    intro_val = sec3 if (video_format == "short" and sec3 is not None) else (sec30 if sec30 is not None else sec3)
    intro_threshold = 72.0 if video_format == "short" else 65.0
    if intro_val is not None and intro_val < intro_threshold:
        penalty += 25
        archetypes.append(
            {
                "shape": "INTRO_DROP",
                "severity": "HIGH",
                "evidence": f"Early retention dropped to {intro_val}% (target >= {intro_threshold}% for {video_format}).",
                "diagnosis": "Broken thumbnail/title promise, greeting intro, or slow throat-clearing in 0-5s.",
                "cli_fixes": [
                    "python scripts/pipeline.py full-check <script.md> --strict",
                    "python scripts/pipeline.py hooks --topic \"<Title>\" --format md",
                ],
                "remotion_fixes": [
                    "Open Frame-0 directly on visual proof (HookContextOverlay + TalkingHeadSplit / BeforeAfterWipe) with >= 2 cuts in 0-5s.",
                ],
            }
        )

    # 2. Mid-Video Dip vs Flatline Plateau
    anchor_start = intro_val if intro_val is not None else 80.0
    body_drop = round(anchor_start - mid, 1)
    dip_threshold = 18.0 if video_format == "short" else 22.0
    if body_drop > dip_threshold:
        penalty += 25
        archetypes.append(
            {
                "shape": "MID_VIDEO_DIP",
                "severity": "HIGH",
                "evidence": f"Body retention dropped -{body_drop} pp from {anchor_start}% -> {mid}%.",
                "diagnosis": "Dead air (>600ms), static visual span, tangent, or missing mid-video re-hook at 35-50%.",
                "cli_fixes": [
                    "python scripts/pipeline.py retention <script.md> --strict",
                    "python scripts/pipeline.py prosody <voice.wav> --json",
                    "python scripts/pipeline.py cuts --timing <audio_timing.json> --strict",
                ],
                "remotion_fixes": [
                    "Insert a visual pattern interrupt (BeforeAfterWipe, SplitComparisonTable, or ChapterTitleSlate) + J/L-cut overlap at the midpoint.",
                ],
            }
        )
    else:
        archetypes.append(
            {
                "shape": "FLATLINE_PLATEAU",
                "severity": "GOOD",
                "evidence": f"Steady body hold ({anchor_start}% -> {mid}%, delta -{max(0.0, body_drop)} pp).",
                "diagnosis": "Gold-standard plateau: pacing, plain-English script clarity, and visual proof are locked in harmony.",
                "cli_fixes": [
                    "python scripts/pipeline.py cuts --timing <audio_timing.json> --json",
                    "python scripts/pipeline.py sprint --theme \"<Winning Topic>\" --format md",
                ],
                "remotion_fixes": [
                    "Save this script and cut cadence as your personal control template for future batch sprints.",
                ],
            }
        )

    # 3. Outro Cliff check
    end_drop = round(mid - end, 1)
    outro_threshold = 18.0 if video_format == "short" else 15.0
    if end_drop > outro_threshold:
        penalty += 20
        archetypes.append(
            {
                "shape": "OUTRO_CLIFF",
                "severity": "MEDIUM",
                "evidence": f"Final segment dropped -{end_drop} pp from {mid}% -> {end}%.",
                "diagnosis": "Signaled the end too early ('In conclusion', 'Thanks for watching', or slow recap).",
                "cli_fixes": [
                    "python scripts/pipeline.py series --theme \"<Topic>\" --format md",
                ],
                "remotion_fixes": [
                    "Long-Form: replace formal outro with 10-15s 3-Step Outro Bridge + EndScreenBingeCard.tsx.",
                    "Short-Form: enable seamless_loop_transition: true (EndLoop.tsx) with zero follow/subscribe begging.",
                ],
            }
        )

    # 4. Optional Spike check
    if spike_at:
        archetypes.append(
            {
                "shape": "SPIKE_DETECTED",
                "severity": "OPPORTUNITY",
                "evidence": f"Upward retention spike noted at {spike_at}.",
                "diagnosis": "High-value rewatch moment (prompt/stat/demo) OR viewers skipping past slow setup to reach payoff.",
                "cli_fixes": [
                    "python scripts/pipeline.py repurpose --in <long_script.md> --clips 4 --out-dir out/clips",
                ],
                "remotion_fixes": [
                    "If true rewatch: slice this exact moment into a standalone Short with PromptCopyCard or ChecklistReceiptCard.",
                    "If skip-ahead: trim the slow setup immediately preceding this timestamp on your next upload.",
                ],
            }
        )

    health_score = max(0, min(100, 100 - penalty))
    return {
        "format": video_format,
        "checkpoints": {
            "sec3": sec3,
            "sec30": sec30,
            "mid": mid,
            "end": end,
            "spike_at": spike_at,
        },
        "retention_health_score": health_score,
        "detected_shapes": [a["shape"] for a in archetypes],
        "diagnostics": archetypes,
    }


def render_markdown(report: dict[str, Any]) -> str:
    cp = report["checkpoints"]
    lines = [
        f"# Audience Retention Graph Diagnostic ({report['format'].upper()})",
        "",
        f"- **Retention Health Score:** **`{report['retention_health_score']}/100`**",
        f"- **Checkpoints:** `sec3={cp['sec3']}%` | `sec30={cp['sec30']}%` | `mid={cp['mid']}%` | `end={cp['end']}%` | `spike={cp['spike_at'] or 'none'}`",
        f"- **Detected Shapes:** `{', '.join(report['detected_shapes'])}`",
        "",
    ]
    for diag in report["diagnostics"]:
        lines.extend(
            [
                f"## [{diag['severity']}] {diag['shape']}",
                f"- **Evidence:** {diag['evidence']}",
                f"- **Diagnosis:** {diag['diagnosis']}",
                "- **CLI Actions:**",
            ]
        )
        for cmd in diag["cli_fixes"]:
            lines.append(f"  - `{cmd}`")
        lines.append("- **Remotion / Edit Fixes:**")
        for fix in diag["remotion_fixes"]:
            lines.append(f"  - {fix}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Diagnose YouTube Studio audience retention graph shapes and output pipeline.py + Remotion fixes."
    )
    parser.add_argument("--format", choices=("short", "long"), default="short", help="Video format (default: short)")
    parser.add_argument("--sec3", type=float, default=None, help="Audience retention %% at 0:03 (key for Shorts)")
    parser.add_argument("--sec30", type=float, default=None, help="Audience retention %% at 0:30 (key for Long-Form)")
    parser.add_argument("--mid", type=float, required=True, help="Audience retention %% at midpoint (~50%%)")
    parser.add_argument("--end", type=float, required=True, help="Audience retention %% near end (~95-100%%)")
    parser.add_argument("--spike-at", default=None, help="Optional timestamp of an upward retention spike (e.g. '02:15')")
    parser.add_argument("--format-out", choices=("md", "json"), default="md", help="Output format (default: md)")
    parser.add_argument("--out", type=Path, default=None, help="Optional file path to write report")
    args = parser.parse_args()

    try:
        report = diagnose_retention_graph(
            video_format=args.format,
            sec3=args.sec3,
            sec30=args.sec30,
            mid=args.mid,
            end=args.end,
            spike_at=args.spike_at,
        )
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    rendered = json.dumps(report, indent=2, ensure_ascii=False) if args.format_out == "json" else render_markdown(report)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote retention graph diagnostic to {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
