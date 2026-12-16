# Prosody, Pacing & Audio Engineering Guide

> **Audit Tool:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--format short|long] [--bgm <bgm.wav>] [--whisper]` on every voice track before rendering.
> **Evidence Baseline:** Calibrated from `246/246` (`100%`) verified `audio_metrics.json` telemetry across `35` distinct creators (`152` `general_ai` Shorts [`27` paired creators] + `70` `general_ai` Longs [`19` paired creators, `73/74` full-sample bimodal backfilled]).

---

## 1. Speaking Rate (WPM), Active Speech Ratio (`ASR`) & Pause Rhythm

| Format | Empirical Viral Band (`N=246`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio (`ASR`) | Pause Rhythm & Dead Air (`> 600 ms`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | `180–225 WPM` overall (`160–265` floor; active `245–285 WPM`) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (`>= 0.65` floor) | Beat (`150–300 ms`): `14–22 / min` \| Dead air: **`0.00 / min`** target (`<= 2/min` ceiling) |
| **Long-Form (`16:9`)** | **`185–225 WPM`** overall (`145–255` floor; avoid `< 155 WPM` `loose` trim) | **`175–205 WPM`** (`target_wpm: 185`) | **`>= 0.74`** hygiene floor (enforced by `--format long`) | Med pause: `250–265 ms` \| Dead air: `<= 0.8 / min` |

### Opening Entry & Pause Taxonomy
- **Time to First Word (`TTFW`):**
  - **Shorts (`9:16`):** **`70–200 ms`** (`<= 350 ms` ceiling; **`88/88 = 100%`** of viral GA Shorts start `<= 500 ms`, med **`120 ms`**). Zero greetings.
  - **Long-Form (`16:9`):** **`<= 250 ms`** (`<= 1,500 ms` floor; zero silent cold opens or early ad/sponsor bloat).
- **Pause Taxonomy:**
  - **Micro-Rhythm Beat Pause (`150–300 ms`):** `14–22 / min` natural clause boundaries.
  - **Dramatic / Emphasis Beat (`300–600 ms`):** `2–10 / min` (Shorts) · `5–13 / min` (Longs).
  - **Dead Air (`> 600 ms`):** **HARD FAIL (`exit 1`)** in `prosody_check.py`. Auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence`.

---

## 2. Cut Cadence & Full-Sample Bimodal Two-Speed Pacing

- **Shorts (`9:16` — `27` Paired Creators):**
  - **Opening `0–5 s`:** **`>= 2` visual cuts** (**`+19.7 pp` lift**: `44.3%` viral vs `24.6%` baseline, `r = +0.280`; `Gate V03`).
  - **Overall Cadence:** **`2.2–4.8 cuts/10s`** (viral med **`2.62/10s`** [`3.49 s` avg shot] vs baseline `1.88/10s` [`4.80 s` avg shot], `r = +0.206`). Avoid both static `<= 0.85/10s` droning AND hyper-cut `> 8/10s` flash slop (`min_shot_s >= 1.2 s`).
- **Long-Form (`16:9` — `19` Paired Creators, `73/74` Full-Sample Bimodal):**
  - **Intro Velocity (`0–60 s` — `14/19 = 73.7%` Paired Creators Faster!):** Viral med **`1.67 cuts/10s`** vs baseline `1.00/10s` (**`+0.67/10s`**, `r = +0.334`), targeting **`1.7–4.5 cuts/10s`** in `0–60 s` (**`1.37×` intro-to-body ratio**) plus `>= 2` cuts in `0–5 s` (`+11.4 pp`).
  - **Walkthrough Body (`> 60 s`) & Overall Cadence:** Viral overall **`1.47 cuts/10s`** (`6.75 s` shot) vs baseline `0.80/10s` (`12.20 s` shot, `12/19` paired, **`r = +0.349`**); hold calm **`1.1–2.0 cuts/10s`** body walkthroughs (med `1.22`) and **NEVER collapse into `< 0.7/10s` static screen slogs**.

---

## 3. Loudness, True Peak & Dry-Voice vs. BGM Ducking Standards

| Audio Parameter | Shorts `9:16` Target (`N=152`) | Long-Form `16:9` Target (`N=70` GA / `74` Total) | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-16` to `-19 LUFS`** (RMS `-22` to `-18 dBFS`) | **`-15` to `-19 LUFS`** (`11/19` paired clearer; `>= -20 LUFS` enforced by `--format long`; avoid `-23..-28 LUFS` flops!) | `python scripts/prosody_check.py voice.wav --format long` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Strategy (`Gate V01`)** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`, `> 40%` viral)** OR calm **`-28` to `-38 LUFS`** bed (`bgm_volume: 0.20–0.24`) | **Pure Dry Voice (`53/70 = 75.7%` of GA Longs!)** OR **Two-Zone `-9` to `-34 dB` drop after intro** (`0/74` loud body BGM!) | `python scripts/preflight_audit.py script.md` |
| **Active BGM Ducking** | Static `>= +10 dB` vocal clearance + active pause-to-speech ducking (`+0.69 dB` viral vs `+0.39 dB` baseline) | Two-Zone `>= 25 dB` drop OR pure dry voice (automated via `TwoZoneAudioMixer` & checked by `--format long --bgm`) | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **Tactile SFX Level** | `sfx_volume: 0.32–0.38` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Intro only (`0` SFX in calm Zone 2 teaching) | Audition via `npm run render:preview` |
