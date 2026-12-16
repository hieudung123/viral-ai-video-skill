#!/usr/bin/env python3
"""
Synthesizes 100% original, royalty-free editorial micro-SFX WAV files
into `library/assets/sfx/` and `library/public/sfx/`.
"""

from __future__ import annotations

import math
import wave
from pathlib import Path

import numpy as np

SR = 44100


def write_wav(path: Path, samples: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(samples, -0.95, 0.95) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def synth_pop() -> np.ndarray:
    t = np.linspace(0, 0.14, int(SR * 0.14), endpoint=False)
    freq = 280.0 + 520.0 * np.exp(-t * 36.0)
    phase = 2.0 * math.pi * np.cumsum(freq) / SR
    env = np.exp(-t * 28.0) * np.minimum(1.0, t / 0.004)
    return 0.65 * np.sin(phase) * env


def synth_click() -> np.ndarray:
    t = np.linspace(0, 0.06, int(SR * 0.06), endpoint=False)
    env = np.exp(-t * 85.0)
    sig = np.sin(2 * math.pi * 1650 * t) * 0.5 + np.sin(2 * math.pi * 3100 * t) * 0.3
    return 0.6 * sig * env


def synth_ding() -> np.ndarray:
    t = np.linspace(0, 0.55, int(SR * 0.55), endpoint=False)
    env = np.exp(-t * 6.5) * np.minimum(1.0, t / 0.006)
    sig = 0.65 * np.sin(2 * math.pi * 880 * t) + 0.35 * np.sin(2 * math.pi * 1320 * t)
    return 0.55 * sig * env


def synth_whoosh() -> np.ndarray:
    rng = np.random.default_rng(42)
    n = int(SR * 0.32)
    t = np.linspace(0, 0.32, n, endpoint=False)
    noise = rng.standard_normal(n)
    # Simple moving-average lowpass for soft air sweep
    kernel = np.ones(18) / 18.0
    smooth = np.convolve(noise, kernel, mode="same")
    env = np.sin(math.pi * t / 0.32) ** 1.6
    return 0.55 * smooth * env


def synth_highlight() -> np.ndarray:
    t = np.linspace(0, 0.24, int(SR * 0.24), endpoint=False)
    freq = np.linspace(520.0, 960.0, t.size)
    phase = 2.0 * math.pi * np.cumsum(freq) / SR
    env = np.sin(math.pi * t / 0.24) ** 0.9
    return 0.45 * np.sin(phase) * env


def synth_slide() -> np.ndarray:
    t = np.linspace(0, 0.22, int(SR * 0.22), endpoint=False)
    freq = np.linspace(340.0, 620.0, t.size)
    phase = 2.0 * math.pi * np.cumsum(freq) / SR
    env = np.exp(-t * 11.0) * np.minimum(1.0, t / 0.01)
    return 0.5 * np.sin(phase) * env


def synth_tick() -> np.ndarray:
    t = np.linspace(0, 0.04, int(SR * 0.04), endpoint=False)
    env = np.exp(-t * 120.0)
    return 0.55 * np.sin(2 * math.pi * 2200 * t) * env


def main() -> None:
    lib_root = Path(__file__).resolve().parent.parent
    sfx_map = {
        "pop.wav": synth_pop(),
        "click.wav": synth_click(),
        "ding.wav": synth_ding(),
        "whoosh.wav": synth_whoosh(),
        "highlight.wav": synth_highlight(),
        "slide.wav": synth_slide(),
        "tick.wav": synth_tick(),
    }
    for name, wav_data in sfx_map.items():
        write_wav(lib_root / "assets" / "sfx" / name, wav_data)
        write_wav(lib_root / "public" / "sfx" / name, wav_data)
    print(f"[generate_sfx] Synthesized {len(sfx_map)} original WAV SFX files.")


if __name__ == "__main__":
    main()
