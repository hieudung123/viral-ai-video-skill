#!/usr/bin/env python3
"""
Zero-Dependency Screen-Demo Recording Readability Auditor (`ffprobe` wrapper).

Audits raw screen recordings (`--in <video>`, `--format short|long`) before editing:
  - Resolution floor (`>= 1080p` target; hard fail below 720p)
  - Aspect-ratio / native framing readiness (`9:16` vertical or split-ready for short; `16:9` horizontal for long)
  - Frame rate (`>= 30 fps` recommended; hard fail below 24 fps)
  - Bitrate legibility floor & duration sanity
  - Prints the 6-Point Mobile Readability Checklist (`150-200%` zoom, clean profile,
    Do Not Disturb, high contrast, cursor halo, `1.5-2.0s` comprehension zoom holds)

Exit codes:
  0 = Recording meets technical screen-demo readiness checks
  1 = One or more hard technical checks failed (e.g., <720p, <24 fps, or wrong orientation)
  2 = Missing file, missing `ffprobe`, or invalid arguments
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

MOBILE_READABILITY_CHECKLIST = [
    "Browser/app zoom set to 150%-200% before pressing Record (no collapsed nav menus).",
    "Dedicated clean browser profile (bookmarks bar hidden, unrelated tabs & extensions off).",
    "OS Do Not Disturb / Focus Mode enabled (zero popup notifications).",
    "High-contrast UI theme only (pure white + dark ink OR deep charcoal + bright accents).",
    "Enlarged cursor with subtle click halo; direct point-pause-click movement (no circling).",
    "Hold UI zooms for 1.5-2.0s minimum so mobile viewers can read prompts/buttons cleanly.",
]


def _parse_fps(rate_str: str) -> float:
    if not rate_str or rate_str == "0/0":
        return 0.0
    if "/" in rate_str:
        num, den = rate_str.split("/", 1)
        try:
            d = float(den)
            return round(float(num) / d, 2) if d > 0 else 0.0
        except ValueError:
            return 0.0
    try:
        return round(float(rate_str), 2)
    except ValueError:
        return 0.0


def probe_video(ffprobe_bin: str, video_path: Path) -> dict[str, Any]:
    cmd = [
        ffprobe_bin,
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=width,height,r_frame_rate,avg_frame_rate,bit_rate,codec_name",
        "-show_entries",
        "format=duration,bit_rate",
        "-of",
        "json",
        str(video_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe failed (exit {proc.returncode}): {proc.stderr[-300:]}")
    data = json.loads(proc.stdout or "{}")
    streams = data.get("streams") or []
    if not streams:
        raise RuntimeError("No video stream found in input file.")
    st = streams[0]
    fmt = data.get("format") or {}
    width = int(st.get("width") or 0)
    height = int(st.get("height") or 0)
    fps = _parse_fps(str(st.get("avg_frame_rate") or st.get("r_frame_rate") or "0/0"))
    if fps <= 0:
        fps = _parse_fps(str(st.get("r_frame_rate") or "0/0"))
    raw_br = st.get("bit_rate") or fmt.get("bit_rate") or 0
    try:
        bitrate_kbps = round(float(raw_br) / 1000.0, 1)
    except ValueError:
        bitrate_kbps = 0.0
    try:
        duration_s = round(float(fmt.get("duration") or 0.0), 2)
    except ValueError:
        duration_s = 0.0

    return {
        "width": width,
        "height": height,
        "fps": fps,
        "bitrate_kbps": bitrate_kbps,
        "duration_s": duration_s,
        "codec": str(st.get("codec_name") or "unknown"),
    }


def evaluate_recording(meta: dict[str, Any], target_format: str) -> dict[str, Any]:
    w = meta["width"]
    h = meta["height"]
    fps = meta["fps"]
    br = meta["bitrate_kbps"]
    dur = meta["duration_s"]

    failures: list[str] = []
    warnings: list[str] = []

    short_edge = min(w, h)
    long_edge = max(w, h)

    if short_edge < 720:
        failures.append(f"Resolution {w}x{h} is below 720p minimum; text will blur on mobile phones.")
    elif short_edge < 1080:
        warnings.append(f"Resolution {w}x{h} is below crisp 1080p target ({'1080x1920' if target_format == 'short' else '1920x1080'}).")

    if target_format == "short":
        if w > h:
            warnings.append(
                f"Horizontal capture ({w}x{h}) for Short format — use TalkingHeadSplit or re-record natively at 1080x1920 instead of lazy center-cropping."
            )
    else:
        if h > w:
            failures.append(f"Vertical capture ({w}x{h}) is invalid for 16:9 Long-Form; record natively at 1920x1080.")
        elif long_edge < 1920:
            warnings.append(f"Width {w}px is below 1920px 16:9 Full-HD target.")

    if fps < 24.0:
        failures.append(f"Frame rate {fps} fps is below 24 fps minimum (record at >= 30 fps).")
    elif fps < 29.5:
        warnings.append(f"Frame rate {fps} fps is below smooth 30 fps standard.")

    if br > 0 and br < 1500.0:
        warnings.append(f"Bitrate {br} kbps is below 1500 kbps crisp UI-text floor (check for compression artifacts on small text).")

    if dur <= 0.4:
        failures.append(f"Duration {dur}s is too short to be a valid screen demo.")

    return {
        "pass": len(failures) == 0,
        "target_format": target_format,
        "metrics": meta,
        "failures": failures,
        "warnings": warnings,
        "mobile_readability_checklist": MOBILE_READABILITY_CHECKLIST,
    }


def print_human(report: dict[str, Any]) -> None:
    status = "PASS" if report["pass"] else "FAIL"
    m = report["metrics"]
    print(f"=== Screen-Demo Readability Audit [{status}] ===")
    print(f"Input   : {report['input']} (target={report['target_format']})")
    print(
        f"Stream  : {m['width']}x{m['height']} @ {m['fps']} fps | "
        f"{m['bitrate_kbps']} kbps | {m['duration_s']}s ({m['codec']})"
    )
    if report["failures"]:
        print("\nHard Failures:")
        for f in report["failures"]:
            print(f"  [FAIL] {f}")
    if report["warnings"]:
        print("\nAdvisories:")
        for w in report["warnings"]:
            print(f"  [WARN] {w}")
    print("\n6-Point Mobile Readability Checklist:")
    for idx, item in enumerate(report["mobile_readability_checklist"], start=1):
        print(f"  [ ] {idx}. {item}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit raw screen recordings via ffprobe for mobile readability and print the 6-point checklist."
    )
    parser.add_argument("--in", dest="input_path", type=Path, required=True, help="Path to screen recording (.mp4, .mov, .mkv, .webm)")
    parser.add_argument("--format", choices=("short", "long"), default="short", help="Target output format (default: short)")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    args = parser.parse_args()

    if not args.input_path.exists():
        msg = f"Input video not found: {args.input_path}"
        if args.json:
            print(json.dumps({"error": msg}, indent=2))
        else:
            print(f"ERROR: {msg}", file=sys.stderr)
        return 2

    ffprobe_bin = shutil.which("ffprobe")
    if not ffprobe_bin:
        guidance = (
            "ffprobe not found on PATH. Install FFmpeg first: "
            "Windows: `winget install Gyan.FFmpeg` | macOS: `brew install ffmpeg` | Linux: `sudo apt-get install ffmpeg`."
        )
        if args.json:
            print(json.dumps({"error": guidance}, indent=2))
        else:
            print(f"ERROR: {guidance}", file=sys.stderr)
        return 2

    try:
        meta = probe_video(ffprobe_bin, args.input_path)
    except Exception as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    report = evaluate_recording(meta, args.format)
    report["input"] = str(args.input_path)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_human(report)

    return 0 if report["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
