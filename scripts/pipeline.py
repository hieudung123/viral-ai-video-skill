#!/usr/bin/env python3
"""
Unified Master Subcommand Dispatcher (`pipeline.py`) for Viral AI Video Skill.

Single zero-dependency entry point for all 31 CLI tools in `scripts/`:
  python scripts/pipeline.py --list
  python scripts/pipeline.py <command> [args...]

Examples:
  python scripts/pipeline.py doctor --strict
  python scripts/pipeline.py full-check library/examples/long_deep_tutorial.md --strict
  python scripts/pipeline.py pack --title "Replace 3 Paid Apps Free" --preset tool-replace --out-dir out/pack
  python scripts/pipeline.py hooks --topic "Free PDF Scanner Workflow" --format md

Exit codes:
  Propagates the exact exit code of the dispatched subcommand (0 on --list / --help, 2 on unknown command).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

COMMANDS: dict[str, tuple[str, str, str]] = {
    # Setup & Health
    "doctor": ("Setup & Health", "doctor.py", "Cold-start environment, ffmpeg/Node & CLI health check"),
    # Ideation & Strategy
    "score": ("Ideation & Strategy", "idea_scorer.py", "Score single idea or JSON bank against Suite 5 multipliers"),
    "ideas": ("Ideation & Strategy", "idea_filter.py", "Search, filter, rank & export ideas from video_ideas.json"),
    "export-csv": ("Ideation & Strategy", "export_ideas_csv.py", "Export video_ideas.json to UTF-8-BOM CSV for Notion, Airtable & Sheets"),
    "hooks": ("Ideation & Strategy", "hook_ab_matrix.py", "Generate & score 5-Angle Hook A/B Test Matrix (<=16w, You > I)"),
    "packaging": ("Ideation & Strategy", "packaging_scorer.py", "CCN + Confirm-the-Click Title/Hook A/B packaging scorer"),
    "series": ("Ideation & Strategy", "series_planner.py", "Generate 5-part binge series plan (1 Anchor Long + 4 Feeder Shorts)"),
    "sprint": ("Ideation & Strategy", "weekly_sprint_planner.py", "Generate 1-Long + 4-Short weekly batch sprint & 90-min studio plan"),
    "comments": ("Ideation & Strategy", "comment_miner.py", "Mine exported .txt/.csv/.json comments into next-video seeds & loops"),
    "ab-log": ("Ideation & Strategy", "ab_test_logger.py", "Log YouTube Test & Compare / IG Trial Reels A/B lift & takeaways"),
    # Scripting & Repurposing
    "scaffold": ("Scripting & Repurposing", "scaffold_script.py", "Scaffold a 100/100 4-Gate-compliant script.md for any of 6 presets"),
    "idea-to-script": ("Scripting & Repurposing", "idea_to_script.py", "Compile any video_ideas.json idea into a 100/100 script.md"),
    "pack": ("Scripting & Repurposing", "export_production_pack.py", "Export ready-to-film folder (script.md, shot_list.md, cover_brief.md, commands.ps1)"),
    "repurpose": ("Scripting & Repurposing", "repurpose_long_to_shorts.py", "Extract up to 4-5 standalone preflight-passing Shorts from a Long script.md"),
    "shotlist": ("Scripting & Repurposing", "broll_shotlist_gen.py", "Group script.md into A-Roll camera, B-Roll screen, J/L-cut & SFX runbook"),
    "captions": ("Scripting & Repurposing", "script_to_captions_srt.py", "Convert script.md (+ optional timing JSON) into <=3w/cue .srt & .vtt"),
    "yt-meta": ("Scripting & Repurposing", "youtube_metadata_gen.py", "Generate YouTube SEO description, >=10s chapters, 3 hashtags & pinned comment"),
    "cta": ("Scripting & Repurposing", "cta_architect.py", "Audit scripts for banned outros/timing & generate 4 retention-safe CTA variants"),
    "crosspost": ("Scripting & Repurposing", "crosspost_pack.py", "Generate 3-platform cross-posting kit (YouTube Shorts, IG Reels, TikTok)"),
    # Pre-Flight & QA Gates
    "full-check": ("Pre-Flight & QA Gates", "full_check.py", "Unified 4-pillar 100-pt Launch Gatekeeper (Pre-Flight + Packaging + Retention + Anti-Slop + Safe-Zone)"),
    "audit": ("Pre-Flight & QA Gates", "preflight_audit.py", "Enforce 4-Gate Viral Filter (V01-V04) + Storytelling Gates (S01-S03)"),
    "retention": ("Pre-Flight & QA Gates", "retention_diagnose.py", "Flag flat retention spans, missing mid-rehooks & Share/Save readiness"),
    "graph-coach": ("Pre-Flight & QA Gates", "retention_graph_coach.py", "Diagnose YouTube Studio retention graph shapes & output CLI/Remotion fixes"),
    "anti-slop": ("Pre-Flight & QA Gates", "authenticity_audit.py", "Audit script.md for AI-slop clichés & verify human specificity/proof receipts"),
    "safe-zone": ("Pre-Flight & QA Gates", "safe_zone_check.py", "Audit Remotion timeline.json against Shorts, Reels & TikTok UI exclusions"),
    "batch": ("Pre-Flight & QA Gates", "batch_audit.py", "Batch-audit a directory of scripts or ideas JSON bank"),
    # Audio, Pacing & Capture
    "prosody": ("Audio, Pacing & Capture", "prosody_check.py", "Audit dead air (>600ms), WPM, LUFS/peak, BGM ducking & Long cadence"),
    "cuts": ("Audio, Pacing & Capture", "cut_planner.py", "Plan dead-air trims, >=2 hook cuts & sustained Long bimodal cadence"),
    "prompter": ("Audio, Pacing & Capture", "teleprompter_pacer.py", "Generate Studio Teleprompter & Breath-Cue Sheet (md/json/html)"),
    "normalize": ("Audio, Pacing & Capture", "normalize_audio.py", "Measure & two-pass EBU R128 normalize audio to -14.0 LUFS / -1.0 dBTP"),
    "screen-audit": ("Audio, Pacing & Capture", "screen_demo_audit.py", "Audit raw screen recordings via ffprobe (1080p, FPS, orientation) + checklist"),
}

CATEGORY_ORDER = (
    "Setup & Health",
    "Ideation & Strategy",
    "Scripting & Repurposing",
    "Pre-Flight & QA Gates",
    "Audio, Pacing & Capture",
)


def print_command_list(*, as_json: bool = False) -> None:
    if as_json:
        payload = {
            "command_count": len(COMMANDS),
            "commands": {
                k: {"category": cat, "script": script, "description": desc}
                for k, (cat, script, desc) in COMMANDS.items()
            },
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return

    print(f"=== Viral AI Video Skill — Master Pipeline CLI ({len(COMMANDS)} commands) ===")
    print("Usage: python scripts/pipeline.py <command> [args...]\n")
    for cat in CATEGORY_ORDER:
        print(f"[{cat}]")
        for cmd, (c, script, desc) in COMMANDS.items():
            if c == cat:
                print(f"  {cmd:<16} -> {desc} ({script})")
        print()


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)

    if not args or args[0] in ("-h", "--help"):
        print_command_list(as_json=False)
        return 0

    if args[0] == "--list":
        as_json = "--json" in args[1:]
        print_command_list(as_json=as_json)
        return 0

    subcmd = args[0].strip().lower()
    rest = args[1:]

    if subcmd not in COMMANDS:
        print(
            f"ERROR: Unknown pipeline command '{subcmd}'. Run `python scripts/pipeline.py --list` to see all {len(COMMANDS)} commands.",
            file=sys.stderr,
        )
        return 2

    _, script_name, _ = COMMANDS[subcmd]
    script_path = SCRIPTS_DIR / script_name
    if not script_path.exists():
        print(f"ERROR: Target script not found: {script_path}", file=sys.stderr)
        return 2

    proc = subprocess.run([sys.executable, str(script_path), *rest], check=False)
    return int(proc.returncode)


if __name__ == "__main__":
    sys.exit(main())
