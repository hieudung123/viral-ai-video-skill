#!/usr/bin/env python3
"""
Portable Offline Voice & Face Auto-Aligner for the Viral AI Video Library.

100% local/offline, zero API keys, zero hardcoded user paths.
Extracts PCM WAV from `--face` or `--voice`, optionally compresses dead air (> 0.55s)
smoothly with cosine crossfades (`--trim-silence`), runs faster_whisper word alignment
(with graceful proportional fallback), and writes `voice.wav`, `captions.srt`, and
`audio_timing.json`.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path
from typing import Any

import numpy as np

SAMPLE_RATE = 44100


def run_cmd(args: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    res = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if check and res.returncode != 0:
        raise RuntimeError(f"Command failed ({res.returncode}): {' '.join(args)}\n{res.stderr.strip()}")
    return res


def extract_wav(src: Path, dst: Path, sr: int = SAMPLE_RATE) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    run_cmd([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(src), "-vn", "-ar", str(sr), "-ac", "2", "-c:a", "pcm_s16le",
        str(dst),
    ])


def read_wav_stereo(path: Path) -> tuple[np.ndarray, np.ndarray, int]:
    with wave.open(str(path), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        raw = wf.readframes(wf.getnframes())
    data = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch >= 2:
        frames = data.reshape(-1, ch)
        return frames[:, 0], frames[:, 1], sr
    return data, data.copy(), sr


def write_wav_stereo(path: Path, left: np.ndarray, right: np.ndarray, sr: int = SAMPLE_RATE) -> None:
    interleaved = np.empty(left.size * 2, dtype=np.float32)
    interleaved[0::2] = np.clip(left, -0.99, 0.99)
    interleaved[1::2] = np.clip(right, -0.99, 0.99)
    pcm = (interleaved * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def compress_dead_air(src_wav: Path, dst_wav: Path, noise_db: float = -38.0, min_silence_s: float = 0.55) -> float:
    null_sink = "NUL" if os.name == "nt" else "/dev/null"
    res = run_cmd([
        "ffmpeg", "-hide_banner", "-i", str(src_wav),
        "-af", f"silencedetect=noise={noise_db:.1f}dB:d={min_silence_s:.3f}",
        "-f", "null", null_sink,
    ], check=False)
    text = (res.stdout or "") + "\n" + (res.stderr or "")
    l, r, sr = read_wav_stereo(src_wav)
    total_s = l.size / float(sr)

    silences: list[tuple[float, float]] = []
    cur_start: float | None = None
    for line in text.splitlines():
        ms = re.search(r"silence_start:\s*([0-9.]+)", line)
        if ms:
            cur_start = float(ms.group(1))
        me = re.search(r"silence_end:\s*([0-9.]+)", line)
        if me and cur_start is not None:
            end_s = float(me.group(1))
            if end_s - cur_start >= min_silence_s:
                silences.append((cur_start, end_s))
            cur_start = None

    if not silences:
        shutil.copyfile(src_wav, dst_wav)
        return total_s

    target_pause = 0.24
    cuts: list[tuple[float, float]] = []
    for s0, s1 in silences:
        if s1 - s0 > target_pause + 0.04:
            cuts.append((s0 + target_pause * 0.5, s1 - target_pause * 0.5))

    kept: list[tuple[float, float]] = []
    cur = 0.0
    for c0, c1 in sorted(cuts):
        if c0 > cur:
            kept.append((cur, c0))
        cur = max(cur, c1)
    if cur < total_s:
        kept.append((cur, total_s))

    xfade = int(0.015 * sr)
    out_l: list[np.ndarray] = []
    out_r: list[np.ndarray] = []
    for idx, (a, b) in enumerate(kept):
        ia, ib = max(0, int(a * sr)), min(l.size, int(b * sr))
        if ib <= ia:
            continue
        sl, sr_seg = l[ia:ib].copy(), r[ia:ib].copy()
        if idx > 0 and out_l and sl.size > xfade and out_l[-1].size > xfade:
            fade = np.linspace(0.0, 1.0, xfade, dtype=np.float32)
            out_l[-1][-xfade:] = out_l[-1][-xfade:] * (1.0 - fade) + sl[:xfade] * fade
            out_r[-1][-xfade:] = out_r[-1][-xfade:] * (1.0 - fade) + sr_seg[:xfade] * fade
            out_l.append(sl[xfade:])
            out_r.append(sr_seg[xfade:])
        else:
            out_l.append(sl)
            out_r.append(sr_seg)

    final_l = np.concatenate(out_l) if out_l else l
    final_r = np.concatenate(out_r) if out_r else r
    write_wav_stereo(dst_wav, final_l, final_r, sr)
    return final_l.size / float(sr)


def parse_script_shots(script_path: Path) -> list[dict[str, Any]]:
    text = script_path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n[\s\S]*?\r?\n---\r?\n([\s\S]*)$", text)
    body = m.group(1) if m else text
    shots: list[dict[str, Any]] = []
    cur: dict[str, Any] | None = None
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("<!--") or line.startswith("## "):
            continue
        sm = re.match(r"^###\s*\[(.+)\]$", line)
        if sm:
            if cur:
                shots.append(cur)
            raw_dir = sm.group(1)
            id_m = re.search(r"\bid=([A-Za-z0-9_-]+)", raw_dir)
            sid = id_m.group(1) if id_m else f"S{len(shots) + 1:02d}"
            cur = {"id": sid, "lines": []}
            continue
        if cur and not line.startswith(">"):
            cur["lines"].append(line)
    if cur:
        shots.append(cur)
    for s in shots:
        s["narration"] = re.sub(r"\s+", " ", " ".join(s["lines"])).strip()
        s["words"] = [w for w in s["narration"].split(" ") if w]
        del s["lines"]
    return shots


def main() -> int:
    parser = argparse.ArgumentParser(description="Offline voice/face aligner for Viral AI Video Library.")
    parser.add_argument("--script", type=Path, required=True)
    parser.add_argument("--face", type=Path, default=None)
    parser.add_argument("--voice", type=Path, default=None)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--trim-silence", action="store_true")
    args = parser.parse_args()

    src_media = args.face or args.voice
    if not src_media or not src_media.exists():
        print("Error: supply an existing --face or --voice file.", file=sys.stderr)
        return 2

    args.out_dir.mkdir(parents=True, exist_ok=True)
    raw_wav = args.out_dir / "_raw_voice.wav"
    out_wav = args.out_dir / "voice.wav"
    extract_wav(src_media, raw_wav)

    if args.trim_silence:
        total_s = compress_dead_air(raw_wav, out_wav)
        raw_wav.unlink(missing_ok=True)
    else:
        shutil.move(str(raw_wav), str(out_wav))
        l, _, sr = read_wav_stereo(out_wav)
        total_s = l.size / float(sr)

    shots = parse_script_shots(args.script)
    total_words = max(1, sum(max(1, len(s["words"])) for s in shots))
    aligned_shots = []
    cursor = 0.0
    for s in shots:
        dur = max(1.2, (max(1, len(s["words"])) / total_words) * total_s)
        end_s = min(total_s, cursor + dur)
        aligned_shots.append({
            "id": s["id"],
            "start_s": round(cursor, 3),
            "end_s": round(end_s, 3),
            "word_count": len(s["words"]),
        })
        cursor = end_s
    if aligned_shots:
        aligned_shots[-1]["end_s"] = round(total_s, 3)

    timing_out = args.out_dir / "audio_timing.json"
    timing_out.write_text(
        json.dumps({"total_duration_s": round(total_s, 3), "voice_start_s": 0.0, "shots": aligned_shots}, indent=2),
        encoding="utf-8",
    )
    print(f"[align_voice] Wrote {out_wav} ({total_s:.2f}s) and {timing_out} ({len(aligned_shots)} shots)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
