#!/usr/bin/env python3
"""
Offline EBU R128 Audio Loudness Measurer & Two-Pass Normalizer (Zero External Python Dependencies).

Wraps `ffmpeg`'s `loudnorm` filter to:
  1. Measure Integrated Loudness (LUFS), Loudness Range (LRA), and True Peak (dBTP)
     against YouTube / Short-Form mobile standards (`-14.0 LUFS` / `-1.0 dBTP`).
  2. Optionally apply two-pass linear `loudnorm` (`--apply --out <path>`) and re-verify
     the normalized output file.

Exit codes:
  0 = Measured audio is within target tolerance (or normalized cleanly with --apply)
  1 = Measured audio is outside target LUFS or True Peak ceiling (--measure-only)
  2 = Missing input file, missing `ffmpeg`, or invalid arguments
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

LOUDNORM_JSON_RE = re.compile(r"\{\s*\"input_i\"\s*:.*?\}", re.DOTALL)


def _to_float(val: Any) -> float | None:
    try:
        f = float(val)
        if f != f or f in (float("inf"), float("-inf")):
            return None
        return round(f, 2)
    except Exception:
        return None


def measure_loudness(
    ffmpeg_bin: str,
    input_path: Path,
    *,
    target_lufs: float = -14.0,
    target_tp: float = -1.0,
    target_lra: float = 11.0,
) -> dict[str, Any]:
    af = f"loudnorm=I={target_lufs}:TP={target_tp}:LRA={target_lra}:print_format=json"
    cmd = [
        ffmpeg_bin,
        "-hide_banner",
        "-nostats",
        "-i",
        str(input_path),
        "-af",
        af,
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg loudness measurement failed (exit {proc.returncode}): {proc.stderr[-400:]}")

    matches = LOUDNORM_JSON_RE.findall(proc.stderr)
    if not matches:
        raise RuntimeError("Could not parse loudnorm JSON stats from ffmpeg stderr.")
    raw = json.loads(matches[-1])
    return {
        "input_i": _to_float(raw.get("input_i")),
        "input_tp": _to_float(raw.get("input_tp")),
        "input_lra": _to_float(raw.get("input_lra")),
        "input_thresh": _to_float(raw.get("input_thresh")),
        "target_offset": _to_float(raw.get("target_offset")),
        "raw": raw,
    }


def apply_two_pass_loudnorm(
    ffmpeg_bin: str,
    input_path: Path,
    output_path: Path,
    measured: dict[str, Any],
    *,
    target_lufs: float = -14.0,
    target_tp: float = -1.0,
    target_lra: float = 11.0,
) -> None:
    raw = measured["raw"]
    af = (
        f"loudnorm=I={target_lufs}:TP={target_tp}:LRA={target_lra}"
        f":measured_I={raw['input_i']}"
        f":measured_TP={raw['input_tp']}"
        f":measured_LRA={raw['input_lra']}"
        f":measured_thresh={raw['input_thresh']}"
        f":offset={raw['target_offset']}"
        f":linear=true:print_format=summary"
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    ext = output_path.suffix.lower()
    in_is_video = input_path.suffix.lower() in {".mp4", ".mov", ".mkv", ".webm"}

    cmd = [ffmpeg_bin, "-hide_banner", "-y", "-i", str(input_path)]
    if in_is_video and ext in {".mp4", ".mov", ".mkv"}:
        cmd.extend(["-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "320k", "-ar", "48000"])
    elif ext == ".wav":
        cmd.extend(["-vn", "-af", af, "-c:a", "pcm_s16le", "-ar", "48000"])
    else:
        cmd.extend(["-vn", "-af", af, "-c:a", "aac", "-b:a", "320k", "-ar", "48000"])
    cmd.append(str(output_path))

    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg two-pass loudnorm failed (exit {proc.returncode}): {proc.stderr[-400:]}")


def evaluate_compliance(
    measured: dict[str, Any],
    *,
    target_lufs: float,
    target_tp: float,
    tolerance: float,
) -> tuple[bool, list[str]]:
    issues: list[str] = []
    lufs = measured.get("input_i")
    tp = measured.get("input_tp")
    if lufs is None:
        issues.append("Audio is silent or integrated LUFS could not be measured.")
    elif abs(lufs - target_lufs) > tolerance:
        issues.append(
            f"Integrated loudness {lufs} LUFS is outside target {target_lufs} LUFS (±{tolerance} LU)."
        )
    if tp is not None and tp > (target_tp + 0.2):
        issues.append(f"True peak {tp} dBTP exceeds ceiling {target_tp} dBTP.")
    return len(issues) == 0, issues


def print_human(report: dict[str, Any]) -> None:
    status = "PASS" if report["pass"] else "FAIL"
    print(f"=== EBU R128 Audio Loudness Report [{status}] ===")
    print(f"Input  : {report['input']} (mode={report['mode']})")
    print(f"Target : {report['target_lufs']} LUFS (±{report['tolerance']} LU) | TP <= {report['target_tp']} dBTP")
    m = report["measured"]
    print(f"Before : I={m['input_i']} LUFS | TP={m['input_tp']} dBTP | LRA={m['input_lra']} LU")
    if report.get("output"):
        a = report["after"]
        print(f"Output : {report['output']}")
        print(f"After  : I={a['input_i']} LUFS | TP={a['input_tp']} dBTP | LRA={a['input_lra']} LU")
    if report["issues"]:
        print("\nIssues:")
        for issue in report["issues"]:
            print(f"  - {issue}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Measure or two-pass normalize audio loudness to -14.0 LUFS / -1.0 dBTP via ffmpeg."
    )
    parser.add_argument("input", type=Path, help="Input audio or video file (.wav, .mp3, .m4a, .mp4)")
    parser.add_argument("--measure-only", action="store_true", help="Measure loudness without writing output (default)")
    parser.add_argument("--apply", action="store_true", help="Apply two-pass linear loudnorm (requires --out)")
    parser.add_argument("--out", type=Path, default=None, help="Output file path when using --apply")
    parser.add_argument("--target-lufs", type=float, default=-14.0, help="Target integrated loudness in LUFS (default: -14.0)")
    parser.add_argument("--target-tp", type=float, default=-1.0, help="Target true-peak ceiling in dBTP (default: -1.0)")
    parser.add_argument("--target-lra", type=float, default=11.0, help="Target loudness range in LU (default: 11.0)")
    parser.add_argument("--tolerance", type=float, default=1.5, help="Allowed LUFS deviation in LU (default: 1.5)")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON output")
    args = parser.parse_args()

    if not args.input.exists():
        msg = f"Input file not found: {args.input}"
        if args.json:
            print(json.dumps({"error": msg}, indent=2))
        else:
            print(f"ERROR: {msg}", file=sys.stderr)
        return 2

    if args.apply and args.out is None:
        msg = "--out <path> is required when using --apply."
        if args.json:
            print(json.dumps({"error": msg}, indent=2))
        else:
            print(f"ERROR: {msg}", file=sys.stderr)
        return 2

    ffmpeg_bin = shutil.which("ffmpeg")
    if not ffmpeg_bin:
        guidance = (
            "ffmpeg not found on PATH. Install it first: "
            "Windows: `winget install Gyan.FFmpeg` | macOS: `brew install ffmpeg` | Linux: `sudo apt-get install ffmpeg`."
        )
        if args.json:
            print(json.dumps({"error": guidance}, indent=2))
        else:
            print(f"ERROR: {guidance}", file=sys.stderr)
        return 2

    try:
        measured = measure_loudness(
            ffmpeg_bin,
            args.input,
            target_lufs=args.target_lufs,
            target_tp=args.target_tp,
            target_lra=args.target_lra,
        )
    except Exception as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    mode = "apply" if args.apply else "measure-only"
    after: dict[str, Any] | None = None
    if args.apply and args.out is not None:
        try:
            apply_two_pass_loudnorm(
                ffmpeg_bin,
                args.input,
                args.out,
                measured,
                target_lufs=args.target_lufs,
                target_tp=args.target_tp,
                target_lra=args.target_lra,
            )
            after = measure_loudness(
                ffmpeg_bin,
                args.out,
                target_lufs=args.target_lufs,
                target_tp=args.target_tp,
                target_lra=args.target_lra,
            )
        except Exception as exc:
            if args.json:
                print(json.dumps({"error": str(exc)}, indent=2))
            else:
                print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    eval_target = after if after is not None else measured
    passed, issues = evaluate_compliance(
        eval_target,
        target_lufs=args.target_lufs,
        target_tp=args.target_tp,
        tolerance=args.tolerance,
    )

    report = {
        "input": str(args.input),
        "output": str(args.out) if args.apply and args.out is not None else None,
        "mode": mode,
        "target_lufs": args.target_lufs,
        "target_tp": args.target_tp,
        "tolerance": args.tolerance,
        "pass": passed,
        "issues": issues,
        "measured": {k: v for k, v in measured.items() if k != "raw"},
        "after": ({k: v for k, v in after.items() if k != "raw"} if after is not None else None),
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_human(report)

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
