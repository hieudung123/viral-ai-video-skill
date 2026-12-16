#!/usr/bin/env python3
"""
Standalone Voice & Prosody Auditor (`voice.wav` or `face.mp4`).

Measures:
  - Dead air intervals (> 600 ms)
  - Natural breath pauses (180-350 ms) & dramatic beat pauses (350-600 ms)
  - Segmented WPM curve (uses faster_whisper if installed & enabled, else energy-nucleus fallback)
  - Vocal loudness (integrated LUFS via ffmpeg ebur128 + RMS dBFS + peak dBFS)
  - Optional BGM ducking delta when `--bgm` is supplied

Zero hardcoded user paths; portable across Windows PowerShell 5.1, macOS, and Linux.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path
from typing import Any

import numpy as np


def run_ffmpeg(args: list[str]) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
    except FileNotFoundError as exc:
        raise RuntimeError("ffmpeg not found on PATH. Install FFmpeg and retry.") from exc


def extract_mono_wav(src: Path, dst: Path, sr: int = 16000) -> None:
    res = run_ffmpeg([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(src),
        "-vn", "-ac", "1", "-ar", str(sr),
        "-c:a", "pcm_s16le",
        str(dst),
    ])
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg audio extraction failed: {res.stderr.strip()}")


def load_wav_mono(wav_path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        n_frames = wf.getnframes()
        ch = wf.getnchannels()
        raw = wf.readframes(n_frames)
    data = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    return data, sr


def measure_lufs_and_peak(media_path: Path, samples: np.ndarray) -> dict[str, float]:
    rms = float(np.sqrt(np.mean(samples ** 2))) if samples.size else 0.0
    peak = float(np.max(np.abs(samples))) if samples.size else 0.0
    rms_dbfs = round(20.0 * math.log10(max(1e-6, rms)), 2)
    peak_dbfs = round(20.0 * math.log10(max(1e-6, peak)), 2)

    null_sink = "NUL" if os.name == "nt" else "/dev/null"
    res = run_ffmpeg([
        "ffmpeg", "-hide_banner", "-nostats",
        "-i", str(media_path),
        "-af", "ebur128=peak=true",
        "-f", "null", null_sink,
    ])
    text = (res.stdout or "") + "\n" + (res.stderr or "")
    lufs = rms_dbfs
    lufs_source = "rms_fallback"
    m_i = re.search(r"I:\s*(-?[0-9.]+)\s*LUFS", text)
    if m_i:
        parsed_lufs = round(float(m_i.group(1)), 2)
        if parsed_lufs <= -69.5 and rms_dbfs > -50.0:
            lufs = rms_dbfs
            lufs_source = "rms_fallback_short_clip"
        else:
            lufs = parsed_lufs
            lufs_source = "ebur128"
    true_peak = peak_dbfs
    m_tp = re.search(r"Peak:\s*(-?[0-9.]+)\s*dBFS", text)
    if m_tp:
        true_peak = round(float(m_tp.group(1)), 2)

    return {
        "integrated_lufs": lufs,
        "lufs_source": lufs_source,
        "rms_dbfs": rms_dbfs,
        "peak_dbfs": peak_dbfs,
        "true_peak_dbfs": true_peak,
    }


def detect_pauses(
    samples: np.ndarray,
    sr: int,
    threshold_db: float = -36.0,
    max_dead_air_ms: float = 600.0,
) -> dict[str, Any]:
    win = max(1, int(sr * 0.02))  # 20ms frame
    hop = max(1, int(sr * 0.01))  # 10ms hop
    n_frames = max(1, (len(samples) - win) // hop + 1)
    thresh_lin = 10.0 ** (threshold_db / 20.0)

    silent = np.zeros(n_frames, dtype=bool)
    for i in range(n_frames):
        seg = samples[i * hop : i * hop + win]
        rms = float(np.sqrt(np.mean(seg ** 2))) if seg.size else 0.0
        silent[i] = rms < thresh_lin

    dead_air: list[dict[str, float]] = []
    beat_pauses: list[dict[str, float]] = []
    breath_pauses: list[dict[str, float]] = []

    i = 0
    total_dur = len(samples) / float(sr)
    while i < n_frames:
        if not silent[i]:
            i += 1
            continue
        j = i
        while j < n_frames and silent[j]:
            j += 1
        start_s = i * hop / float(sr)
        end_s = min(total_dur, (j * hop + win) / float(sr))
        dur_ms = (end_s - start_s) * 1000.0
        # Ignore tiny edge padding at very start/end unless > 600ms
        is_edge = start_s < 0.05 or end_s > total_dur - 0.05
        entry = {"start_s": round(start_s, 3), "end_s": round(end_s, 3), "duration_ms": round(dur_ms, 1)}
        if dur_ms > max_dead_air_ms:
            dead_air.append(entry)
        elif not is_edge and dur_ms >= 350.0:
            beat_pauses.append(entry)
        elif not is_edge and dur_ms >= 180.0:
            breath_pauses.append(entry)
        i = j

    active_speech_ratio = round(float(np.mean(~silent)), 3) if n_frames else 0.0
    return {
        "dead_air_gt_600ms": dead_air,
        "dramatic_beat_pauses_350_600ms": beat_pauses,
        "breath_pauses_180_350ms": breath_pauses,
        "active_speech_ratio": active_speech_ratio,
    }


def estimate_segmented_wpm(
    wav_path: Path,
    samples: np.ndarray,
    sr: int,
    segment_sec: float = 10.0,
    use_whisper: bool = False,
) -> tuple[list[dict[str, Any]], float, str]:
    total_dur = max(0.1, len(samples) / float(sr))
    n_segs = max(1, int(math.ceil(total_dur / segment_sec)))

    if use_whisper:
        try:
            from faster_whisper import WhisperModel  # type: ignore

            model = WhisperModel("base.en", device="cpu", compute_type="int8")
            segments, _ = model.transcribe(str(wav_path), word_timestamps=True)
            words_ts: list[float] = []
            for seg in segments:
                for w in (seg.words or []):
                    words_ts.append(float(w.start))
            curve = []
            for k in range(n_segs):
                s0 = k * segment_sec
                s1 = min(total_dur, (k + 1) * segment_sec)
                dur = max(0.5, s1 - s0)
                cnt = sum(1 for t in words_ts if s0 <= t < s1)
                curve.append({
                    "segment": f"{s0:.0f}-{s1:.0f}s",
                    "words": cnt,
                    "wpm": round((cnt / dur) * 60.0, 1),
                })
            avg_wpm = round((len(words_ts) / total_dur) * 60.0, 1)
            return curve, avg_wpm, "faster_whisper"
        except Exception:
            pass

    # Fast deterministic energy-envelope syllable-peak proxy (~1.45 syllables/word)
    hop = max(1, int(sr * 0.02))
    env = np.array([
        float(np.sqrt(np.mean(samples[i : i + hop] ** 2)))
        for i in range(0, max(1, len(samples) - hop), hop)
    ])
    if env.size < 3:
        return [{"segment": f"0-{total_dur:.0f}s", "words": 0, "wpm": 0.0}], 0.0, "energy_proxy"

    thresh = max(0.015, float(np.percentile(env, 45)) * 1.25)
    min_dist = 6  # ~120ms between syllable nuclei
    peaks: list[float] = []
    last_idx = -min_dist
    for i in range(1, len(env) - 1):
        if env[i] > thresh and env[i] >= env[i - 1] and env[i] >= env[i + 1] and (i - last_idx) >= min_dist:
            peaks.append(i * hop / float(sr))
            last_idx = i

    curve = []
    total_est_words = 0.0
    for k in range(n_segs):
        s0 = k * segment_sec
        s1 = min(total_dur, (k + 1) * segment_sec)
        dur = max(0.5, s1 - s0)
        syllables = sum(1 for t in peaks if s0 <= t < s1)
        est_words = syllables / 1.45
        total_est_words += est_words
        curve.append({
            "segment": f"{s0:.0f}-{s1:.0f}s",
            "words_est": round(est_words, 1),
            "wpm": round((est_words / dur) * 60.0, 1),
        })
    avg_wpm = round((total_est_words / total_dur) * 60.0, 1)
    return curve, avg_wpm, "energy_proxy"


def audit_audio(
    input_path: Path,
    bgm_path: Path | None = None,
    use_whisper: bool = False,
    silence_db: float = -36.0,
    max_dead_air_ms: float = 600.0,
    fmt: str = "short",
    timing_path: Path | None = None,
) -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_wav = Path(tmpdir) / "voice_mono.wav"
        extract_mono_wav(input_path, tmp_wav, sr=16000)
        samples, sr = load_wav_mono(tmp_wav)
        duration_s = round(len(samples) / float(sr), 2)

        loudness = measure_lufs_and_peak(input_path, samples)
        pauses = detect_pauses(samples, sr, threshold_db=silence_db, max_dead_air_ms=max_dead_air_ms)
        active_speech_ratio = float(pauses.get("active_speech_ratio", 0.0))
        wpm_curve, avg_wpm, wpm_method = estimate_segmented_wpm(
            tmp_wav, samples, sr, segment_sec=10.0, use_whisper=use_whisper
        )

        bgm_ducking: dict[str, Any] | None = None
        if bgm_path and bgm_path.exists():
            bgm_wav = Path(tmpdir) / "bgm_mono.wav"
            extract_mono_wav(bgm_path, bgm_wav, sr=16000)
            bgm_samples, bgm_sr = load_wav_mono(bgm_wav)
            bgm_loud = measure_lufs_and_peak(bgm_path, bgm_samples)
            delta_db = round(loudness["integrated_lufs"] - bgm_loud["integrated_lufs"], 2)
            two_zone_drop_db: float | None = None
            is_dry_bgm = bgm_loud["integrated_lufs"] <= -55.0
            if fmt == "long":
                intro_end = min(int(bgm_sr * 45.0), max(1, len(bgm_samples) // 3))
                if len(bgm_samples) > intro_end + bgm_sr:
                    intro_rms = float(np.sqrt(np.mean(bgm_samples[:intro_end] ** 2)))
                    body_rms = float(np.sqrt(np.mean(bgm_samples[intro_end:] ** 2)))
                    intro_db = 20.0 * math.log10(max(1e-6, intro_rms))
                    body_db = 20.0 * math.log10(max(1e-6, body_rms))
                    two_zone_drop_db = round(intro_db - body_db, 2)
                duck_pass = is_dry_bgm or (two_zone_drop_db is not None and two_zone_drop_db >= 25.0) or (delta_db >= 25.0)
            else:
                duck_pass = is_dry_bgm or (delta_db >= 10.0 and bgm_loud["integrated_lufs"] <= -28.0)
            bgm_ducking = {
                "bgm_lufs": bgm_loud["integrated_lufs"],
                "bgm_rms_dbfs": bgm_loud["rms_dbfs"],
                "vocal_over_bgm_delta_db": delta_db,
                "two_zone_drop_db": two_zone_drop_db,
                "pure_dry_voice": is_dry_bgm,
                "ducking_pass": duck_pass,
            }

    issues: list[str] = []
    warnings: list[str] = []
    if len(pauses["dead_air_gt_600ms"]) > 0:
        issues.append(f"Found {len(pauses['dead_air_gt_600ms'])} dead-air interval(s) > {max_dead_air_ms:.0f}ms.")
    if loudness["true_peak_dbfs"] > -0.1:
        issues.append(f"Audio clipping risk: true peak {loudness['true_peak_dbfs']} dBFS (> -0.1 dBFS).")
    if fmt == "long" and duration_s >= 3.0:
        if active_speech_ratio < 0.74:
            issues.append(
                f"Long-form active speech ratio {active_speech_ratio:.3f} is too loose (need >= 0.74 per N=249 Suite 4b)."
            )
        if loudness["integrated_lufs"] < -20.0:
            issues.append(
                f"Long-form vocal loudness {loudness['integrated_lufs']} LUFS is too quiet (need >= -20.0 LUFS)."
            )
    cut_cadence: dict[str, Any] | None = None
    if timing_path and timing_path.exists():
        tdata = json.loads(timing_path.read_text(encoding="utf-8-sig"))
        raw_shots = tdata.get("shots") or []
        if isinstance(raw_shots, list) and len(raw_shots) >= 2:
            cut_starts = []
            for s in raw_shots[1:]:
                if isinstance(s, dict):
                    st = s.get("start_s", s.get("start"))
                    if st is None and s.get("startFrame") is not None:
                        st = float(s["startFrame"]) / float(tdata.get("fps", 30))
                    if st is not None:
                        cut_starts.append(float(st))
            overall_c10 = round((len(cut_starts) / max(1.0, duration_s)) * 10.0, 2)
            avg_shot_s = round(duration_s / max(1, len(raw_shots)), 2)
            intro_c10 = round((sum(1 for t in cut_starts if t <= 60.0) / max(1.0, min(60.0, duration_s))) * 10.0, 2)
            body_c10 = (
                round((sum(1 for t in cut_starts if t > 60.0) / (duration_s - 60.0)) * 10.0, 2)
                if duration_s >= 70.0
                else None
            )
            cut_cadence = {
                "overall_cuts_per_10s": overall_c10,
                "avg_shot_s": avg_shot_s,
                "intro_cuts_per_10s": intro_c10,
                "body_cuts_per_10s": body_c10,
                "sustained_pass": (overall_c10 >= 1.45 and avg_shot_s <= 6.9) if fmt == "long" else True,
            }
            if fmt == "long" and duration_s >= 25.0:
                if overall_c10 < 1.45 or avg_shot_s > 6.9:
                    issues.append(
                        f"Long-form sustained cut cadence failed: {overall_c10}/10s, avg_shot={avg_shot_s}s "
                        "(N=249 Suite 4b requires overall >= 1.45/10s and avg_shot <= 6.9s)."
                    )
                if duration_s >= 75.0 and intro_c10 < 1.67:
                    warnings.append(f"Long-form intro (0-60s) cadence {intro_c10}/10s < 1.67/10s target.")
                if body_c10 is not None and duration_s >= 90.0 and body_c10 < 1.20:
                    warnings.append(f"Long-form body (>60s) cadence {body_c10}/10s < 1.20/10s sustained floor.")
    if bgm_ducking and not bgm_ducking["ducking_pass"]:
        if fmt == "long":
            issues.append(
                f"Long-form BGM gate failed: two_zone_drop={bgm_ducking['two_zone_drop_db']} dB, "
                f"delta={bgm_ducking['vocal_over_bgm_delta_db']} dB (need >= 25 dB Two-Zone drop or pure dry voice)."
            )
        else:
            issues.append(
                f"BGM ducking insufficient: delta={bgm_ducking['vocal_over_bgm_delta_db']} dB "
                f"(need >= 10 dB and BGM <= -28 LUFS)."
            )
    if duration_s >= 5.0 and (avg_wpm < 140.0 or avg_wpm > 225.0):
        warnings.append(f"Average speaking rate {avg_wpm} WPM is outside calm general-audience band (165-195 WPM).")
    if duration_s >= 3.0 and (loudness["rms_dbfs"] < -26.0 or loudness["rms_dbfs"] > -16.0):
        warnings.append(f"Vocal RMS {loudness['rms_dbfs']} dBFS is outside target band (-22 to -18 dBFS).")

    passed = len(issues) == 0
    return {
        "input": str(input_path),
        "format": fmt,
        "duration_s": duration_s,
        "pass": passed,
        "active_speech_ratio": active_speech_ratio,
        "loudness": loudness,
        "pauses": {
            "max_dead_air_ms": max_dead_air_ms,
            "active_speech_ratio": active_speech_ratio,
            "dead_air_count": len(pauses["dead_air_gt_600ms"]),
            "dramatic_beat_count": len(pauses["dramatic_beat_pauses_350_600ms"]),
            "breath_pause_count": len(pauses["breath_pauses_180_350ms"]),
            "dead_air_events": pauses["dead_air_gt_600ms"][:10],
        },
        "wpm": {
            "method": wpm_method,
            "average_wpm": avg_wpm,
            "segments": wpm_curve,
        },
        "bgm_ducking": bgm_ducking,
        "cut_cadence": cut_cadence,
        "issues": issues,
        "warnings": warnings,
    }


def print_human(report: dict[str, Any]) -> None:
    tag = "PASS" if report["pass"] else "WARN/FAIL"
    print(f"=== Prosody & Loudness Audit [{tag}] ({report.get('format', 'short')}) ===")
    print(f"Input    : {report['input']} ({report['duration_s']}s | ASR={report.get('active_speech_ratio', 0.0):.3f})")
    l = report["loudness"]
    print(
        f"Loudness : {l['integrated_lufs']} LUFS | RMS {l['rms_dbfs']} dBFS | Peak {l['true_peak_dbfs']} dBFS"
    )
    p = report["pauses"]
    max_da = int(round(p.get("max_dead_air_ms", 600.0)))
    print(
        f"Pauses   : dead_air(>{max_da}ms)={p['dead_air_count']} | "
        f"beats(350-600ms)={p['dramatic_beat_count']} | breaths(180-350ms)={p['breath_pause_count']}"
    )
    w = report["wpm"]
    print(f"WPM      : avg={w['average_wpm']} WPM ({w['method']})")
    for seg in w["segments"]:
        print(f"           {seg['segment']:>8}: {seg['wpm']} WPM")
    if report["bgm_ducking"]:
        b = report["bgm_ducking"]
        print(
            f"BGM Duck : BGM={b['bgm_lufs']} LUFS | delta=+{b['vocal_over_bgm_delta_db']} dB "
            f"({'PASS' if b['ducking_pass'] else 'FAIL'})"
        )
    if report.get("cut_cadence"):
        c = report["cut_cadence"]
        body_str = f"{c['body_cuts_per_10s']}/10s" if c.get("body_cuts_per_10s") is not None else "n/a (<70s)"
        print(
            f"Cadence  : overall={c['overall_cuts_per_10s']}/10s (avg={c['avg_shot_s']}s) | "
            f"intro={c['intro_cuts_per_10s']}/10s | body={body_str} "
            f"({'PASS' if c['sustained_pass'] else 'FAIL'})"
        )
    if report["issues"]:
        print("\nHard Issues:")
        for item in report["issues"]:
            print(f"  - {item}")
    if report.get("warnings"):
        print("\nProsody Warnings:")
        for item in report["warnings"]:
            print(f"  - {item}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit voice.wav or face.mp4 for prosody, dead air, WPM, and LUFS.")
    parser.add_argument("input", type=Path, help="Path to voice.wav or face.mp4")
    parser.add_argument("--bgm", type=Path, default=None, help="Optional BGM wav/mp3 to verify ducking delta")
    parser.add_argument("--timing", type=Path, default=None, help="Optional timeline/timing JSON to verify sustained Long-Form cut cadence")
    parser.add_argument("--format", default="short", choices=["short", "long"], help="Target format thresholds (default: short)")
    parser.add_argument("--whisper", action="store_true", help="Use faster_whisper for exact word-level WPM curve")
    parser.add_argument("--silence-db", type=float, default=-36.0, help="Silence threshold in dBFS (default: -36.0)")
    parser.add_argument("--max-dead-air-ms", type=float, default=600.0, help="Dead-air threshold in ms (default: 600.0)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any prosody warnings are present")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: input file not found: {args.input}", file=sys.stderr)
        return 2
    if args.bgm is not None and not args.bgm.exists():
        print(f"Error: BGM file not found: {args.bgm}", file=sys.stderr)
        return 2
    if args.timing is not None and not args.timing.exists():
        print(f"Error: timing JSON not found: {args.timing}", file=sys.stderr)
        return 2

    try:
        report = audit_audio(
            args.input,
            args.bgm,
            use_whisper=args.whisper,
            silence_db=args.silence_db,
            max_dead_air_ms=args.max_dead_air_ms,
            fmt=args.format,
            timing_path=args.timing,
        )
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_human(report)
    if not report["pass"]:
        return 1
    if args.strict and report.get("warnings"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
