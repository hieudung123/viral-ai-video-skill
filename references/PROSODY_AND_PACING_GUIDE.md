# Prosody, Pacing & Audio Engineering Guide

> **Audit Tool:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--bgm <bgm.wav>] [--whisper]` on every voice track before rendering.
> **Evidence Baseline:** Calibrated from `62/62` (`100%`) verified `audio_metrics.json` telemetry (`40` `general_ai` Shorts across `9` creators + `5` `16:9` Long-Form tutorials).

---

## 1. Speaking Rate (WPM) & Tempo Modulation (`CV`)

| Format | Empirical Viral Band (`audio_metrics.json`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio | Tempo Variance (`CV`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | `185–230 WPM` overall (viral med `213.0`; active `245–285 WPM`) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (viral med `0.80`) | **`0.15–0.30`** (viral med `0.160` vs flat `0.122` baseline, `r = +0.455`) |
| **Long-Form (`16:9`)** | `210–222 WPM` overall (med `214.0`; active `260–275 WPM`) | **`175–195 WPM`** (`target_wpm: 185`) | **`0.78–0.83`** (med `0.80`) | **`0.17–0.22`** (med `0.19`) |

### Within-Creator Validated Tempo Curve (Beats Monotone Delivery)
Monotone delivery (`tempo_variance_cv <= 0.12`) is a top flop trap. Modulate tempo intentionally across beats:
- **Opening Hook (`0–5 s`):** Immediate speech onset at **`80–200 ms`** (`<= 350 ms` hard ceiling; `26/26 = 100%` of viral `general_ai` Shorts start `<= 500 ms`, med `130 ms`). Brisk, zero-hesitation delivery (`~185–215 WPM`).
- **Setup & Demo (`5–35 s`):** Clear, legible cadence (`170–195 WPM` for calm beginner explainers `[guess]`; high-energy presenters may push `210–240 WPM` if screen visuals are simple).
- **Mid-Video Re-Hook (`35%–55%` runtime):** Brief micro-pause (`200–350 ms`) + vocal emphasis reset (`+45.8 pp` viral discriminator).
- **Climax / Payoff Surge:** Viral Shorts accelerate into the payoff (**`+15–20 WPM` energy lift**, surviving within-creator control: `232.6` vs `216.8 WPM` within-creator, `245.1 WPM` cross-creator), then land the final CTA/loop cleanly.

---

## 2. Pause Taxonomy & Dead-Air Elimination

| Pause Type | Duration | Verified Viral Rate | Purpose & Audit Rule |
|---|---|---|---|
| **Micro-Rhythm Beat Pause** | `150–300 ms` (`180–350 ms` breath) | **`15–22 / min`** (viral med `16.7` vs `14.6` baseline; survives within-creator control) | Natural clause boundaries & punchy rhythm. Keeps speech energetic without feeling breathless. |
| **Dramatic / Emphasis Beat** | `300–600 ms` | `2–5 / min` (Shorts style choice `[guess]`) · `5–8 / min` (Long-Form med `7.0`) | Optional intentional beat before a twist, metric reveal, or key UI click. |
| **Dead Air (Hard Ban)** | **`> 600 ms`** | **`0.00 / min`** median (`38/40 = 95% <= 2/min`) | **HARD FAIL (`exit 1`)** in `prosody_check.py`. Auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence` inside `library/`. |

---

## 3. Cut Cadence & Minimum Shot Hold

- **Shorts (`9:16`):**
  - **Opening `0–5 s`:** `2–3` purposeful visual cuts (`2.5` viral med vs `2.0` baseline; `Gate V03`).
  - **Overall Cadence:** **`2.8–4.8 cuts/10s`** (all viral med `4.49`; cross-creator general-AI viral med **`3.06 cuts/10s`**!).
  - **Zero Sub-1s Flash Cuts:** Keep `min_shot_s >= 1.2–1.5 s` so non-technical viewers can read every UI step (avoid hyper-cut `11+ cuts/10s` slop).
- **Long-Form (`16:9` Two-Speed Law):**
  - **Zone 1 Intro (`0–60 s`):** Fast momentum (`4.5–6.2 cuts/10s`, med `4.56`).
  - **Zone 2 Teaching Chapters:** Calm walkthrough clarity (`1.5–1.9 cuts/10s`, med `1.72`, with `45–70 s` unbroken `PIP_SCREENCAST` holds; avoid `> 80 s` static text stalls).

---

## 4. Loudness, True Peak & BGM Ducking Standards

| Audio Parameter | Shorts `9:16` Target | Long-Form `16:9` Target | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-18` to `-16 LUFS`** (viral med `-17.3 LUFS`; RMS `-22` to `-18 dBFS`) | **`-16` to `-14 LUFS`** (med `-13.8 LUFS`) | `python scripts/prosody_check.py voice.wav` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Bed (`Gate V01`)** | **`-28` to `-38 LUFS`** (`bgm_volume: 0.20–0.24`), OR **clean dry voice + crisp SFX** (`7/12` cross-creator viral hits use minimal/zero BGM) | **Two-Zone:** Intro `-22` to `-27 LUFS` -> Body **`-56` to `-61 dBFS`** (`-30` to `-34 dB` drop after `0:60`, `0` SFX) | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **BGM Ducking Separation** | Vocal-over-BGM `>= +10 dB` static separation + active pause-to-speech ducking (`+0.7` to `+3.0 dB` dynamic delta) | Automated via `TwoZoneAudioMixer` in `deep-tutorial-16x9` | `prosody_check.py --bgm` (`ducking_pass: true`) |
| **Tactile SFX Level** | `sfx_volume: 0.32–0.38` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Intro only (`0` SFX in calm Zone 2 teaching) | Audition via `npm run render:preview` |
