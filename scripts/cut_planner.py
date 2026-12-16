#!/usr/bin/env python3
"""
Jump-Cut & Punch-In Planner for the Viral AI Video Skill (Zero External Dependencies).

Ingests either:
  - `--timing <audio_timing.json>` (from `library/scripts/align.mjs` or `generate_demo_audio.py`)
  - `--srt <captions.srt>` (standard SubRip subtitle file)

Outputs a research-backed Jump-Cut & Punch-In Plan (Markdown by default, or `--json`):
  - Flags every dead-air gap > 600 ms with exact trim ranges (trim down to ~200 ms breath).
  - Identifies 300-600 ms dramatic pauses & emphasis boundaries as 1.0x -> 1.15x punch-in
    or B-roll/screen cut triggers.
  - Audits 0-5s Hook Cuts (>= 2 target per Gate V03).
  - For `--format long`, enforces sustained absolute cut cadence across Intro AND Body
    (overall >= 1.45/10s, intro 0-60s >= 1.67/10s, body >60s >= 1.20/10s, avg shot <= 6.9s
    per N=249 Suite 4b; drops the refuted LF07 intro >= 1.3x body ratio gate).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SRT_TIME_RE = re.compile(
    r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})"
)


def _srt_to_sec(h: str, m: str, s: str, ms: str) -> float:
    return int(h) * 3600.0 + int(m) * 60.0 + int(s) + int(ms) / 1000.0


def load_segments_from_srt(srt_path: Path) -> tuple[list[dict[str, Any]], float]:
    raw = srt_path.read_text(encoding="utf-8-sig")
    blocks = re.split(r"\r?\n\r?\n+", raw.strip())
    segments: list[dict[str, Any]] = []
    max_end = 0.0
    for block in blocks:
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if not lines:
            continue
        ts_line = next((ln for ln in lines if "-->" in ln), None)
        if not ts_line:
            continue
        m = SRT_TIME_RE.search(ts_line)
        if not m:
            continue
        start_s = _srt_to_sec(*m.groups()[:4])
        end_s = _srt_to_sec(*m.groups()[4:])
        ts_idx = lines.index(ts_line)
        text = " ".join(lines[ts_idx + 1 :]).strip()
        segments.append({"start_s": round(start_s, 3), "end_s": round(end_s, 3), "text": text})
        max_end = max(max_end, end_s)
    segments.sort(key=lambda x: x["start_s"])
    return segments, round(max_end, 2)


def load_segments_from_timing(timing_path: Path) -> tuple[list[dict[str, Any]], float]:
    raw = json.loads(timing_path.read_text(encoding="utf-8-sig"))
    entries = raw.get("shots") or raw.get("scenes") or raw.get("segments") or []
    segments: list[dict[str, Any]] = []
    max_end = float(raw.get("duration_s") or 0.0)

    for entry in entries:
        words = entry.get("words") or []
        if words:
            for w in words:
                ws = float(w.get("start_s", w.get("start", 0.0)))
                we = float(w.get("end_s", w.get("end", ws)))
                wt = str(w.get("word") or w.get("text") or "").strip()
                segments.append({"start_s": round(ws, 3), "end_s": round(we, 3), "text": wt})
                max_end = max(max_end, we)
        else:
            ss = float(entry.get("start_s", entry.get("startSec", 0.0)))
            es = float(entry.get("end_s", entry.get("endSec", ss)))
            st = str(entry.get("text") or entry.get("narration") or "").strip()
            segments.append({"start_s": round(ss, 3), "end_s": round(es, 3), "text": st})
            max_end = max(max_end, es)

    segments.sort(key=lambda x: x["start_s"])
    return segments, round(max_end, 2)


def build_cut_plan(
    segments: list[dict[str, Any]],
    total_duration_s: float,
    fmt: str = "short",
    max_dead_air_ms: float = 600.0,
) -> dict[str, Any]:
    dead_air_trims: list[dict[str, Any]] = []
    cut_triggers: list[dict[str, Any]] = []

    if segments and segments[0]["start_s"] * 1000.0 > 350.0:
        lead_ms = round(segments[0]["start_s"] * 1000.0, 1)
        dead_air_trims.append({
            "start_s": 0.0,
            "end_s": segments[0]["start_s"],
            "duration_ms": lead_ms,
            "action": "TRIM_OPENING_SILENCE",
            "target_ms": 100,
            "reason": "Opening speech entry exceeds 350 ms ceiling (viral median 130 ms).",
        })

    punched_in = False
    for idx in range(1, len(segments)):
        prev_seg = segments[idx - 1]
        cur_seg = segments[idx]
        gap_s = cur_seg["start_s"] - prev_seg["end_s"]
        if gap_s <= 0:
            continue
        gap_ms = round(gap_s * 1000.0, 1)

        if gap_ms > max_dead_air_ms:
            dead_air_trims.append({
                "start_s": prev_seg["end_s"],
                "end_s": cur_seg["start_s"],
                "duration_ms": gap_ms,
                "action": "JUMP_CUT_TRIM",
                "target_ms": 200,
                "reason": f"Dead-air gap > {max_dead_air_ms:.0f} ms breaks retention.",
            })
            punched_in = not punched_in
            cut_triggers.append({
                "time_s": cur_seg["start_s"],
                "pause_ms": gap_ms,
                "trigger_type": "JUMP_CUT_PUNCH_IN" if punched_in else "JUMP_CUT_RESET",
                "zoom": "1.15x" if punched_in else "1.00x",
                "cue_text": cur_seg["text"][:48],
            })
        elif 300.0 <= gap_ms <= max_dead_air_ms:
            punched_in = not punched_in
            is_broll = gap_ms >= 420.0
            cut_triggers.append({
                "time_s": cur_seg["start_s"],
                "pause_ms": gap_ms,
                "trigger_type": "BROLL_OR_SCREEN_CUT" if is_broll else ("PUNCH_IN_115X" if punched_in else "WIDE_RESET_100X"),
                "zoom": "1.00x (B-roll)" if is_broll else ("1.15x" if punched_in else "1.00x"),
                "cue_text": cur_seg["text"][:48],
            })
        elif cur_seg["start_s"] <= 5.0 and gap_ms >= 180.0:
            # Capture crisp 0-5s hook visual state changes
            punched_in = not punched_in
            cut_triggers.append({
                "time_s": cur_seg["start_s"],
                "pause_ms": gap_ms,
                "trigger_type": "HOOK_VISUAL_CUT",
                "zoom": "1.15x" if punched_in else "1.00x",
                "cue_text": cur_seg["text"][:48],
            })

    dur = max(1.0, total_duration_s)
    cuts_0_5s = sum(1 for c in cut_triggers if c["time_s"] <= 5.0)
    overall_cuts_per_10s = round((len(cut_triggers) / dur) * 10.0, 2)

    long_bimodal: dict[str, Any] | None = None
    warnings: list[str] = []

    if dead_air_trims:
        warnings.append(f"Found {len(dead_air_trims)} dead-air / opening-silence interval(s) requiring jump-cut trims.")
    if cuts_0_5s < 2:
        warnings.append(
            f"Only {cuts_0_5s} planned visual cut(s) in 0-5s (target >= 2 cuts for Gate V03 hook velocity)."
        )

    if fmt == "long":
        intro_dur = min(60.0, dur)
        body_dur = max(0.0, dur - 60.0)
        intro_cuts = sum(1 for c in cut_triggers if c["time_s"] <= 60.0)
        body_cuts = sum(1 for c in cut_triggers if c["time_s"] > 60.0)
        intro_rate = round((intro_cuts / max(1.0, intro_dur)) * 10.0, 2)
        body_rate = round((body_cuts / max(1.0, body_dur)) * 10.0, 2) if body_dur >= 10.0 else 0.0
        avg_shot_s = round(dur / max(1, len(cut_triggers) + 1), 2)
        ratio = round(intro_rate / max(0.05, body_rate), 2) if body_dur >= 10.0 and body_rate > 0 else 0.0
        sustained_pass = (
            (overall_cuts_per_10s >= 1.45)
            and (avg_shot_s <= 6.9)
            and (intro_rate >= 1.67)
            and (body_dur < 10.0 or body_rate >= 1.20)
        )
        long_bimodal = {
            "intro_cuts_0_60s": intro_cuts,
            "intro_cuts_per_10s": intro_rate,
            "body_cuts_gt_60s": body_cuts,
            "body_cuts_per_10s": body_rate,
            "overall_cuts_per_10s": overall_cuts_per_10s,
            "avg_shot_s": avg_shot_s,
            "intro_to_body_ratio": ratio,
            "sustained_pass": sustained_pass,
        }
        if not sustained_pass:
            warnings.append(
                f"Long-form sustained cut cadence below N=249 Suite 4b target: overall={overall_cuts_per_10s}/10s (>=1.45), "
                f"avg_shot={avg_shot_s}s (<=6.9s), intro={intro_rate}/10s (>=1.67), body={body_rate}/10s (>=1.20)."
            )

    return {
        "format": fmt,
        "duration_s": round(total_duration_s, 2),
        "segments_parsed": len(segments),
        "metrics": {
            "dead_air_trim_count": len(dead_air_trims),
            "planned_cut_count": len(cut_triggers),
            "cuts_0_5s": cuts_0_5s,
            "hook_velocity_pass": cuts_0_5s >= 2,
            "overall_cuts_per_10s": overall_cuts_per_10s,
        },
        "long_bimodal": long_bimodal,
        "dead_air_trims": dead_air_trims,
        "cut_triggers": cut_triggers,
        "warnings": warnings,
        "pass": len(warnings) == 0,
    }


def render_markdown(plan: dict[str, Any], source_label: str) -> str:
    m = plan["metrics"]
    lines = [
        f"# Jump-Cut & Punch-In Plan (`{plan['format']}`)",
        "",
        f"- **Source:** `{source_label}` ({plan['duration_s']}s | {plan['segments_parsed']} timed units)",
        f"- **Hook Velocity (0–5 s):** `{m['cuts_0_5s']}` cuts ({'PASS >= 2' if m['hook_velocity_pass'] else 'NEEDS >= 2'})",
        f"- **Overall Planned Cadence:** `{m['overall_cuts_per_10s']} cuts/10s` (`{m['planned_cut_count']}` triggers)",
        f"- **Dead-Air Trims (> 600 ms / opening > 350 ms):** `{m['dead_air_trim_count']}`",
    ]
    if plan["long_bimodal"]:
        lb = plan["long_bimodal"]
        lines.append(
            f"- **Long-Form Sustained Cadence (N=249 Suite 4b):** Overall `{lb['overall_cuts_per_10s']}/10s` (`avg {lb['avg_shot_s']}s <= 6.9s`) | "
            f"Intro `{lb['intro_cuts_per_10s']}/10s` (`>= 1.67`) | Body `{lb['body_cuts_per_10s']}/10s` (`>= 1.20`) "
            f"-> **{'PASS' if lb['sustained_pass'] else 'BELOW SUSTAINED TARGET'}**"
        )

    lines.append("")
    lines.append("## Dead-Air Jump-Cut Trims")
    if plan["dead_air_trims"]:
        lines.append("| Window | Duration | Action | Reason |")
        lines.append("|---|---:|---|---|")
        for t in plan["dead_air_trims"]:
            lines.append(
                f"| `{t['start_s']:.2f}s – {t['end_s']:.2f}s` | `{t['duration_ms']:.0f} ms` | `{t['action']}` (-> {t['target_ms']} ms) | {t['reason']} |"
            )
    else:
        lines.append("None — zero dead-air gaps > 600 ms detected.")

    lines.append("")
    lines.append("## Planned Punch-In & B-Roll Cut Triggers")
    if plan["cut_triggers"]:
        lines.append("| Time | Pause | Trigger | Zoom | Next Cue |")
        lines.append("|---|---:|---|---|---|")
        for c in plan["cut_triggers"]:
            lines.append(
                f"| `{c['time_s']:.2f}s` | `{c['pause_ms']:.0f} ms` | `{c['trigger_type']}` | `{c['zoom']}` | {c['cue_text']} |"
            )
    else:
        lines.append("No pause-based cut triggers detected; add intentional visual state changes every 2.5–4.0s.")

    if plan["warnings"]:
        lines.append("")
        lines.append("## Warnings")
        for w in plan["warnings"]:
            lines.append(f"- {w}")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a research-backed Jump-Cut & Punch-In Plan from audio_timing.json or captions.srt."
    )
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--timing", type=Path, help="Path to audio_timing.json")
    src.add_argument("--srt", type=Path, help="Path to captions.srt")
    parser.add_argument("--format", default="short", choices=["short", "long"], help="Target video format (default: short)")
    parser.add_argument("--max-dead-air-ms", type=float, default=600.0, help="Dead-air threshold in ms (default: 600.0)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any dead-air, hook-cut, or sustained-cadence warnings exist")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    parser.add_argument("--out", type=Path, default=None, help="Optional output file path")
    args = parser.parse_args()

    src_path = args.timing or args.srt
    assert src_path is not None
    if not src_path.exists():
        print(f"Error: input file not found: {src_path}", file=sys.stderr)
        return 2

    if args.timing:
        segments, total_s = load_segments_from_timing(args.timing)
    else:
        segments, total_s = load_segments_from_srt(args.srt)

    plan = build_cut_plan(segments, total_s, fmt=args.format, max_dead_air_ms=args.max_dead_air_ms)
    output_text = json.dumps(plan, indent=2) if args.json else render_markdown(plan, str(src_path))

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output_text, encoding="utf-8")
    else:
        print(output_text, end="")

    if args.strict and not plan["pass"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
