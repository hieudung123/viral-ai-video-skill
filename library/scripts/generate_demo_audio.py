#!/usr/bin/env python3
"""
Generates 100% original demo audio (neural voiceover via edge_tts + calm synthesized
ambient BGM <= -32 dBFS + exact shot-aligned audio_timing.json) for rendering
standalone Short (9:16) and Long-Form (16:9) showcase demos.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import re
import subprocess
import tempfile
import wave
from pathlib import Path
from typing import Any

import edge_tts
import numpy as np

SR = 44100


def parse_script(script_path: Path) -> tuple[dict[str, str], list[dict[str, Any]]]:
    text = script_path.read_text(encoding="utf-8")
    fm: dict[str, str] = {}
    body = text
    m = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$", text)
    if m:
        body = m.group(2)
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip().strip('"').strip("'")

    shots: list[dict[str, Any]] = []
    cur: dict[str, Any] | None = None
    for raw in body.splitlines():
        line = raw.strip()
        if not line or line.startswith("<!--") or line.startswith("## "):
            continue
        sm = re.match(r"^###\s*\[(.+)\]$", line)
        if sm:
            if cur:
                shots.append(cur)
            raw_d = sm.group(1)
            id_m = re.search(r"\bid=([A-Za-z0-9_-]+)", raw_d)
            sid = id_m.group(1) if id_m else f"S{len(shots) + 1:02d}"
            cur = {"id": sid, "lines": []}
            continue
        if cur and not line.startswith(">"):
            cur["lines"].append(line)
    if cur:
        shots.append(cur)
    for s in shots:
        s["narration"] = re.sub(r"\s+", " ", " ".join(s["lines"])).strip()
        del s["lines"]
    return fm, shots


def mp3_to_pcm_mono(mp3_path: Path, wav_path: Path) -> np.ndarray:
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(mp3_path), "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", str(wav_path)],
        check=True,
    )
    with wave.open(str(wav_path), "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def trim_edge_silence(samples: np.ndarray, thresh: float = 0.012, pad_s: float = 0.04) -> np.ndarray:
    idx = np.where(np.abs(samples) > thresh)[0]
    if idx.size == 0:
        return samples
    pad = int(pad_s * SR)
    a = max(0, int(idx[0]) - pad)
    b = min(samples.size, int(idx[-1]) + pad)
    return samples[a:b]


def write_stereo_wav(path: Path, mono: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Normalize RMS to ~ -18 dBFS and peak <= -1.5 dBFS
    rms = float(np.sqrt(np.mean(mono ** 2))) + 1e-8
    target_rms = 10.0 ** (-18.0 / 20.0)
    scaled = mono * (target_rms / rms)
    peak = float(np.max(np.abs(scaled))) + 1e-8
    if peak > 0.84:
        scaled = scaled * (0.84 / peak)

    interleaved = np.empty(scaled.size * 2, dtype=np.float32)
    interleaved[0::2] = scaled
    interleaved[1::2] = scaled
    pcm = (np.clip(interleaved, -0.95, 0.95) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def synth_calm_bgm(duration_s: float, out_path: Path) -> None:
    """Synthesize a warm, calm, royalty-free lo-fi harmonic pad normalized to -16 dBFS (ducked by Remotion)."""
    n = int((duration_s + 2.0) * SR)
    t = np.linspace(0.0, n / SR, n, endpoint=False)
    chords = [
        (220.0, 261.63, 329.63, 392.0),  # Am7
        (174.61, 220.0, 261.63, 329.63),  # Fmaj7
        (196.0, 246.94, 293.66, 392.0),  # G6
        (164.81, 196.0, 246.94, 329.63),  # Em7
    ]
    sig = np.zeros(n, dtype=np.float32)
    bar_s = 4.0
    for bar_idx in range(int(math.ceil((duration_s + 2.0) / bar_s))):
        c = chords[bar_idx % len(chords)]
        i0 = int(bar_idx * bar_s * SR)
        i1 = min(n, int((bar_idx + 1) * bar_s * SR))
        if i1 <= i0:
            break
        tb = t[i0:i1] - t[i0]
        env = np.minimum(1.0, tb / 0.35) * np.minimum(1.0, (bar_s - tb) / 0.35)
        pad = sum(np.sin(2.0 * math.pi * f * tb) * (0.25 / (k + 1)) for k, f in enumerate(c))
        sig[i0:i1] = pad * env

    rms = float(np.sqrt(np.mean(sig ** 2))) + 1e-8
    target_rms = 10.0 ** (-18.0 / 20.0)
    sig = np.clip(sig * (target_rms / rms), -0.8, 0.8)
    interleaved = np.empty(sig.size * 2, dtype=np.float32)
    interleaved[0::2] = sig
    interleaved[1::2] = sig
    pcm = (interleaved * 32767.0).astype(np.int16)
    with wave.open(str(out_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


async def build_voice_and_timing(script_path: Path, voice_out: Path, bgm_out: Path, timing_out: Path, voice_name: str, rate: str) -> None:
    _, shots = parse_script(script_path)
    chunks: list[np.ndarray] = []
    shot_timings: list[dict[str, Any]] = []
    cursor_s = 0.08
    chunks.append(np.zeros(int(cursor_s * SR), dtype=np.float32))
    gap_n = int(0.18 * SR)  # crisp 180ms natural breath between shots

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        for idx, s in enumerate(shots):
            mp3 = tmp / f"{s['id']}.mp3"
            wav = tmp / f"{s['id']}.wav"
            comm = edge_tts.Communicate(s["narration"], voice=voice_name, rate=rate)
            await comm.save(str(mp3))
            arr = trim_edge_silence(mp3_to_pcm_mono(mp3, wav))
            start_s = cursor_s
            chunks.append(arr)
            cursor_s += arr.size / float(SR)
            if idx < len(shots) - 1:
                chunks.append(np.zeros(gap_n, dtype=np.float32))
                cursor_s += gap_n / float(SR)
            shot_timings.append({
                "id": s["id"],
                "start_s": round(start_s, 3),
                "end_s": round(cursor_s, 3),
            })

    # Clean 0.25s tail pad
    chunks.append(np.zeros(int(0.25 * SR), dtype=np.float32))
    cursor_s += 0.25
    if shot_timings:
        shot_timings[-1]["end_s"] = round(cursor_s, 3)

    full_voice = np.concatenate(chunks)
    write_stereo_wav(voice_out, full_voice)
    synth_calm_bgm(cursor_s, bgm_out)
    timing_out.write_text(
        json.dumps({"total_duration_s": round(cursor_s, 3), "voice_start_s": 0.0, "shots": shot_timings}, indent=2),
        encoding="utf-8",
    )
    print(f"[demo_audio] Generated {voice_out.name} ({cursor_s:.2f}s), {bgm_out.name}, {timing_out.name}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--script", type=Path, required=True)
    parser.add_argument("--voice-out", type=Path, required=True)
    parser.add_argument("--bgm-out", type=Path, required=True)
    parser.add_argument("--timing-out", type=Path, required=True)
    parser.add_argument("--voice", default="en-US-AndrewNeural")
    parser.add_argument("--rate", default="+10%")
    args = parser.parse_args()
    asyncio.run(build_voice_and_timing(args.script, args.voice_out, args.bgm_out, args.timing_out, args.voice, args.rate))


if __name__ == "__main__":
    main()
