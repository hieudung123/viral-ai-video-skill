# Prosody, Pacing & Audio Engineering Guide

> **Audit Tool:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--format short|long] [--bgm <bgm.wav>] [--whisper]` on every voice track before rendering.
> **Evidence Baseline:** Calibrated from `176/176` (`100%`) verified `audio_metrics.json` telemetry across `33` creators (`110` `general_ai` Shorts [`17` paired creators] + `42` `general_ai` Longs [`12` paired creators]).

---

## 1. Speaking Rate (WPM), Active Speech Ratio (`ASR`) & Pause Rhythm

| Format | Empirical Viral Band (`N=176`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio (`ASR`) | Beat Pauses (`150–300 ms`) & Dead Air (`> 600 ms`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | `180–225 WPM` overall (`95.3%` viral in `160–265`; active `245–285 WPM`) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (`91.8% >= 0.65`) | Beat: `14–22 / min` \| Dead air: **`0.00 / min`** target (`<= 2/min` ceiling) |
| **Long-Form (`16:9`)** | **`180–225 WPM`** overall (`95.7%` in `145–255`; avoid sluggish `< 155 WPM` `loose` trim) | **`175–205 WPM`** (`target_wpm: 185`) | **`>= 0.74`** hygiene floor (`95.7% >= 0.65`, enforced by `--format long`) | Beat: **`16–24 / min`** (viral **`18.18`** vs baseline `13.74/m`, **`r = +0.213`**) \| Dead air: `<= 0.8 / min` |

### Opening Entry & Pause Taxonomy
- **Time to First Word (`TTFW`):**
  - **Shorts (`9:16`):** **`70–200 ms`** (`<= 350 ms` ceiling; **`64/64 = 100%`** of viral GA Shorts start `<= 500 ms`, med **`120 ms`**). Zero greetings.
  - **Long-Form (`16:9`):** **`<= 250 ms`** (`95.7% <= 1,500 ms`; avoid silent cold opens and early ad/sponsor bloat).
- **Pause Taxonomy:**
  - **Micro-Rhythm Beat Pause (`150–300 ms`):** `14–22/m` Shorts, **`16–24/m` Longs** (`#1` Long-Form prosody driver at `12` paired creators — crisp conversational pauses beat rushed walls of text `[guess]`).
  - **Dramatic / Emphasis Beat (`300–600 ms`):** `2–10 / min` (Shorts) · `5–13 / min` (Longs).
  - **Dead Air (`> 600 ms`):** **HARD FAIL (`exit 1`)** in `prosody_check.py`. Auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence`.

---

## 2. Cut Cadence & Bimodal Two-Speed Pacing

- **Shorts (`9:16` — `17` Paired Creators):**
  - **Opening `0–5 s`:** **`>= 2` visual cuts** (**`+22.8 pp` lift**: `48.4%` viral vs `25.6%` baseline, `r = +0.293`; `Gate V03`).
  - **Overall Cadence:** **`2.2–4.8 cuts/10s`** (viral med **`2.57/10s`** [`3.65 s` avg shot] vs baseline `2.13/10s` [`4.34 s` avg shot]). Avoid both static `<= 0.85/10s` droning AND hyper-cut `> 8/10s` flash slop (`min_shot_s >= 1.2 s`).
- **Long-Form (`16:9` — `12` Paired Creators):**
  - **Opening `0–5 s`:** **`>= 2` visual cuts** (`+11.7 pp` lift: `42.1%` viral vs `30.4%` baseline).
  - **Dynamic Visual Cadence (`#1` Long Visual Driver):** Viral med **`1.50 cuts/10s`** (`6.61 s` avg shot) vs baseline `1.24/10s` (`7.94 s` avg shot, `r = +0.265`). **NEVER collapse into static `< 0.7/10s` screen slogs** (`0.15–0.68/10s` fails even with `240+ WPM` speech!).
  - **Bimodal Two-Speed:** Fast `0–60 s` visual proof intro (`3.0–5.0 cuts/10s`) -> calm walkthrough body (`1.2–2.2 cuts/10s`, `8/10 = 80%` intro faster than body).

---

## 3. Loudness, True Peak & Dry-Voice vs. BGM Ducking Standards

| Audio Parameter | Shorts `9:16` Target (`N=110`) | Long-Form `16:9` Target (`N=42` GA / `46` Total) | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-16` to `-19 LUFS`** (`med -17.6 LUFS`, RMS `-22` to `-18 dBFS`) | **`-15` to `-19 LUFS`** (`>= -20 LUFS` enforced by `--format long`; avoid `-22.8..-27.9 LUFS` weak flops!) | `python scripts/prosody_check.py voice.wav --format long` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Strategy (`Gate V01`)** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`, `> 40%` viral)** OR calm **`-28` to `-38 LUFS`** bed (`bgm_volume: 0.20–0.24`) | **Pure Dry Voice (`73.8%` of GA Longs!)** OR **Two-Zone `-9` to `-34 dB` drop after intro** (`0/46` loud body BGM!) | `python scripts/preflight_audit.py script.md` |
| **Active BGM Ducking** | Static `>= +10 dB` vocal clearance + active pause-to-speech ducking (`+0.76 dB` viral vs `+0.39 dB` baseline) | Two-Zone `>= 25 dB` drop OR pure dry voice (automated via `TwoZoneAudioMixer` & checked by `--format long --bgm`) | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **Tactile SFX Level** | `sfx_volume: 0.32–0.38` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Intro only (`0` SFX in calm Zone 2 teaching) | Audition via `npm run render:preview` |
