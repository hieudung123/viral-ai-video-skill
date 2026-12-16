# Prosody, Pacing & Audio Engineering Guide

> **Audit Tool:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--bgm <bgm.wav>] [--whisper]` on every voice track before rendering.
> **Evidence Baseline:** Calibrated from **`149/149` (`100%`)** verified `audio_metrics.json` telemetry (`125` Shorts across `25` creators [`105` `general_ai`] + `24` `16:9` Long-Form tutorials across `12` creators [`21` `general_ai`]).

---

## 1. Speaking Rate (WPM), Tempo Variance (`CV`) & Vocal Presence

| Format | Empirical Viral Band (`N=149`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio | Vocal Loudness Target (`LUFS`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | `160–245 WPM` (viral GA med `207.4`; active `260.5 WPM`) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (viral GA med `0.798`) | **`-17` to `-20 LUFS`** (viral GA med `-17.60`; avoid `-23..-28 LUFS` under-projected flops) |
| **Long-Form (`16:9`)** | `165–235 WPM` (all `24` med `208.95`; clarity `165–188` / brisk `198–235`; active `263.9 WPM`) | **`175–195 WPM`** (`target_wpm: 185`) | **`0.75–0.85`** (all `24` med `0.782`) | **`-14` to `-20 LUFS`** (viral GA med **`-19.35 LUFS`** vs `-23.80 LUFS` baseline, `r = +0.426`) |

### Validated Delivery Curve & Hygiene (`N=149`)
- **Opening Hook (`0–5 s`):** Immediate speech onset at **`40–200 ms`** (`<= 350 ms` ceiling; **`62/62 = 100.0%`** of viral GA Shorts start `<= 500 ms`, med **`115.0 ms`**; `20/21` GA Longs `50–260 ms`, overall med `160 ms`). Zero greetings (*"Hey guys"* / *"Welcome back"*).
- **Mid-Video Re-Hook (`35%–55%` Shorts / `45%–60%` Longs):** Brief micro-pause (`200–350 ms`) + vocal emphasis reset (`88.7%` viral GA Shorts, `21/21 = 100%` GA Longs — mandatory floor).
- **Spoken Filler Hygiene:** Shorts median `0.00 / min` (`102/105 = 97.14% <= 4.0/min`); Longs `<= 1.0 / min` target (`0.55 / min` viral GA med vs `1.74 / min` baseline, `r = -0.407`).
- **Tempo Modulation (`CV`):** Target `0.15–0.24` (`0.170` viral GA Shorts, `0.186` viral GA Longs vs `0.168` baseline, `r = +0.370`). Note: high CV only helps when anchored by clear projection (`-17` to `-20 LUFS`), not slow erratic pauses.

---

## 2. Pause Taxonomy & Dead-Air Elimination

| Pause Type | Duration | Verified Viral Rate (`N=149`) | Purpose & Audit Rule |
|---|---|---|---|
| **Micro-Rhythm Beat Pause** | `150–300 ms` (`180–350 ms` breath) | **`14–24 / min`** (viral GA Short med `15.97`; `24` Long med `16.75`) | Natural clause boundaries & punchy rhythm. Keeps speech energetic without feeling breathless. |
| **Dramatic / Emphasis Beat** | `300–600 ms` | `2–10 / min` (Shorts med `3.83`) · `6–12 / min` (Longs med `7.69`; viral GA Long pause med `252.5 ms`) | Intentional emphasis beat before a twist, metric reveal, chapter change, or key UI click. |
| **Dead Air (Hard Ban)** | **`> 600 ms`** | **`0.00 / min`** Short med (`94/105 = 89.52% <= 2/min`) · `0.77 / min` Long med | **HARD FAIL (`exit 1`)** in `prosody_check.py`. Auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence` inside `library/`. |

---

## 3. Cut Cadence & Minimum Shot Hold

- **Shorts (`9:16`):**
  - **Opening `0–5 s` (`#1` Differentiator):** `>= 2` purposeful visual cuts (`50.0%` viral GA vs `27.5%` baseline = **`+22.5 pp`**, `r = +0.283`; med `1.5` vs `1.0`).
  - **Overall Cadence:** **`2.0–4.8 cuts/10s`** (viral GA med **`2.64`** vs **`2.04`** baseline, `r = +0.144`; non-primary viral med `1.83`). Avoid near-static `< 0.85/10s` reels and hyper-cut `11+/10s` slop.
  - **Zero Sub-1s Flash Cuts:** Keep `min_shot_s >= 1.2–1.5 s` (viral GA avg shot `3.48 s` vs `4.365 s` baseline).
- **Long-Form (`16:9`):**
  - **Overall Band:** **`0.6–2.3 cuts/10s`** (all `24` med **`1.52`**, GA viral med **`1.50`**).
  - **Two Valid Pacing Modes:** (1) **Two-Speed Bimodal (`7/7 = 100%` segmented):** `4.17/10s` intro med (`0–60 s`) -> `1.72/10s` body med (`45–70 s` demo holds); OR (2) **Calm Screen Walkthrough:** steady `0.6–2.3/10s` driven by continuous live screen transitions (`43%–73%` screen-demo share) after concrete `0–10 s` outcome proof.

---

## 4. Loudness, True Peak, Static Mix Separation & Dynamic Ducking

| Audio Parameter | Shorts `9:16` Target | Long-Form `16:9` Target | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-17` to `-20 LUFS`** (viral GA med `-17.60`; RMS `-22` to `-18 dBFS`) | **`-14` to `-20 LUFS`** (viral GA med **`-19.35`** vs `-23.80` baseline) | `python scripts/prosody_check.py voice.wav` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Posture (`Gate V01`)** | **Pure dry voice (`bgm: none` / `0.0`)** (`45.2%` viral GA), OR **`-28` to `-38 LUFS`** bed (`bgm_volume: 0.19–0.24`) | **BGM Optional:** **`66.7%` (`12/18`)** viral GA Longs use **dry voice (`0` BGM)**; OR **Two-Zone** (`-23.2 LUFS` intro -> `-56` to `-61 dBFS` body, `-32.32 dB` drop) | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **Static Mix Separation vs. Dynamic Ducking** | **Static mix:** `vocal_over_bgm_delta_db >= +10.0 dB` (checked by `prosody_check.py --bgm`) · **Dynamic ducking:** `bgm_ducking_delta_db` (`bgm_during_pause - bgm_during_speech`) **`>= +0.7 dB`** (`+0.755` viral med vs `+0.345` baseline, `r = +0.154`) | Automated via `TwoZoneAudioMixer` when intro BGM is enabled (`bgm_volume: 0.0` for dry walkthroughs) | `prosody_check.py --bgm` (`ducking_pass: true`) |
| **Tactile SFX Level** | `sfx_volume: 0.30–0.36` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Optional light UI/transition SFX in intro (`0` distracting SFX during deep code/UI teaching) | Audition via `npm run render:preview` |
