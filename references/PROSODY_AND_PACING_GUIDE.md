# Prosody, Pacing & Audio Engineering Guide

> **Audit Tool:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--bgm <bgm.wav>] [--whisper]` on every voice track before rendering.
> **Evidence Baseline:** Calibrated from `118/118` (`100%`) verified `audio_metrics.json` telemetry (`88` `general_ai` Shorts across `19` creators + `12` `16:9` Long-Form tutorials across `8` creators).

---

## 1. Speaking Rate (WPM) & Tempo Modulation (`CV`)

| Format | Empirical Viral Band (`audio_metrics.json`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio | Tempo Variance (`CV`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | `180–225 WPM` overall (viral med `209.9`; active `245–285 WPM`) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (viral med `0.799`; `82/88 >= 0.65`) | **`0.14–0.28`** (viral med `0.165`; deliberate energy shifts, not erratic pauses) |
| **Long-Form (`16:9`)** | **2 Valid Bands:** `165–190 WPM` calm clarity OR `203–222 WPM` brisk (`med 213.0`; active `240–295 WPM`) | **`165–195 WPM`** (`target_wpm: 185`) | **`0.72–0.84`** (med `0.78`) | **`0.16–0.23`** (med `0.19`) |

### Within-Creator Validated Tempo Curve (`12` Paired Creators)
- **Opening Hook (`0–5 s`):** Immediate speech onset at **`40–200 ms`** (`<= 350 ms` hard ceiling; **`54/54 = 100%`** of viral `general_ai` Shorts across `18/18` creators start `<= 340 ms`, med **`100 ms`**). Zero greetings.
- **Setup & Demo (`5–35 s`):** Clear, legible cadence (`170–195 WPM` for calm beginner explainers `[guess]`; `165–190 WPM` works even at `5.9M`-view Long-Form scale when paired with active visual proof).
- **Mid-Video Re-Hook (`35%–55%` Shorts / `35%–70%` Longs):** Crisp curiosity/stakes pivot (`87.0%` viral Shorts, `12/12` viral Longs).
- **Climax / Payoff Surge (`8/12` Paired Creators):** Accelerate energy into the payoff (**`>= Body + 10 WPM`**), then land the final utility handoff or clean loop cleanly.

---

## 2. Pause Taxonomy & Dead-Air Elimination

| Pause Type | Duration | Verified Viral Rate (`N=118`) | Purpose & Audit Rule |
|---|---|---|---|
| **Micro-Rhythm Beat Pause** | `150–300 ms` (`180–350 ms` breath) | **`14–24 / min`** (Shorts & Longs) | Natural clause boundaries & punchy conversational rhythm. |
| **Dramatic / Emphasis Beat** | `300–600 ms` | `2–10 / min` (Shorts) · `5–13 / min` (Longs, med pause `258 ms`) | Intentional emphasis before a twist, metric reveal, or UI click. |
| **Dead Air (Hard Ban)** | **`> 600 ms`** | **`0.00 / min`** Shorts median (`39/54` exact `0.00`) · `<= 1–2 / min` Longs | **HARD FAIL (`exit 1`)** in `prosody_check.py`. Auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence` inside `library/`. |

---

## 3. Cut Cadence & Minimum Shot Hold

- **Shorts (`9:16`):**
  - **Opening `0–5 s`:** **`>= 2` purposeful visual cuts** (`#1` viral flag discriminator: `+17.7 pp`, `7/12` paired creators; `Gate V03`).
  - **Overall Cadence:** **`2.0–4.8 cuts/10s`** (all viral med **`2.83/10s`**; cross-creator non-primary viral med **`1.99/10s`** — holds shots **`1.6×` longer** than developer-specialized Shorts at `3.01 s` vs `1.92 s`!).
  - **Avoid Both Extremes:** Zero static `<= 0.85 cuts/10s` monologues (major flop trap) AND zero hyper-cut `> 8 cuts/10s` / sub-1s flash fatigue (`min_shot_s >= 1.2 s`).
- **Long-Form (`16:9` Two-Speed Law across `8` Creators):**
  - **Intro (`0–10 s` / `0–60 s`):** Front-load `2–4` visual proof cuts in `0–10 s` (`2.7–8.3 cuts/10s` intro).
  - **Teaching Chapters:** Calm **`0.9–2.3 cuts/10s`** overall (`med 1.79`; `1.0–1.9` body) with hard cuts (`10/12`) and unbroken UI walkthroughs.

---

## 4. Loudness, True Peak & BGM Ducking Standards

| Audio Parameter | Shorts `9:16` Target (`N=88`) | Long-Form `16:9` Target (`N=12`) | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-17` to `-20 LUFS`** (viral med `-17.65 LUFS`; avoid weak `-23..-25 LUFS` vocals!) | **`-14` to `-22 LUFS`** (med `-18.0 LUFS`) | `python scripts/prosody_check.py voice.wav` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Strategy (`Gate V01`)** | **Pure Dry Voice + SFX (`42.6%` of viral Shorts)** OR calm **`-28` to `-38 LUFS`** bed (`bgm_volume: 0.20–0.24`) | **Two-Zone BGM (`7/12`: `-9` to `-34 dB` drop after intro)** OR **Pure Dry Voice (`5/12`, `0` BGM)** | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **Active BGM Ducking** | Vocal-over-BGM `>= +10 dB` static separation + active pause-to-speech ducking (`+0.69 dB` viral vs `+0.25 dB` baseline; **`3/3` paired creators**) | Automated via `TwoZoneAudioMixer` in `deep-tutorial-16x9` | `prosody_check.py --bgm` (`ducking_pass: true`) |
| **Tactile SFX Level** | `sfx_volume: 0.32–0.38` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Intro only (`0` SFX in calm Zone 2 teaching) | Audition via `npm run render:preview` |
