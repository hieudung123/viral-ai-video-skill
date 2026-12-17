# Prosody, Pacing & Audio Engineering Guide

> **Audit Tools:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--format short|long] [--bgm <bgm.wav>] [--timing <audio_timing.json>] [--whisper]` AND `python scripts/cut_planner.py --timing <audio_timing.json> --format {short|long}` before rendering.
> **Evidence Baseline (`N=319` `v9`, `50` Creators):** `319/319` (`100%`) verified `audio_metrics.json` telemetry across **`50` distinct creators** (`210` `general_ai` Shorts across `42` paired creators + `85` `general_ai` Longs across `27` paired creators [`89` total Longs, `88/89` bimodal]; `24` `dev_specialized` separated).

---

## 1. Speaking Rate (WPM), Active Speech Ratio (`ASR`) & Pause Rhythm

| Format | Empirical Viral Band (`N=319`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio (`ASR`) | Pause Rhythm & Dead Air (`> 600 ms`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | **`180–225 WPM`** overall (`GA04`: `87.8%` viral in `160–265`; `245–285` active) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (`GA05`: `88.1% >= 0.65`) | Beat (`150–300 ms`): `14–22 / min` \| Dead air: **`0 / min`** target (`GA06`: `85.9% <= 2/min`) |
| **Long-Form (`16:9`)** | **`180–225 WPM`** overall (`LF05`: `95.5%` in `145–255`; avoid `< 155 WPM` `loose` sluggishness) | **`175–205 WPM`** (`target_wpm: 185`) | **`>= 0.74`** (`LF04`: `95.5% >= 0.65`) | Dramatic (`300–600 ms`): `6–11 / min` \| Dead air: **`<= 0.8 / min`** (med `0.53/m`) |

### Opening Entry & Pause Taxonomy
- **Time to First Word (`TTFW`):**
  - **Shorts (`9:16`):** **`70–200 ms`** (`<= 350 ms` ceiling; **`121/123 = 98.4%`** of viral GA Shorts start `<= 500 ms`, viral med **`130 ms`**). Zero greetings.
  - **Long-Form (`16:9`):** **`<= 250 ms`** (`LF03`: `94.4% <= 1,500 ms`); zero silent cold opens or early sponsor bloat.
- **Pause Taxonomy:**
  - **Micro-Rhythm Beat Pause (`150–300 ms`):** `14–22 / min` (Shorts) · `12–20 / min` (Longs) at natural clause boundaries.
  - **Dramatic / Emphasis Beat (`300–600 ms`):** `4–12 / min` (Shorts) · `6–11 / min` (Longs; `8.7/min` med).
  - **Dead Air (`> 600 ms`):** **HARD FAIL (`exit 1`)** in `prosody_check.py`. Auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence` or plan jump cuts via `scripts/cut_planner.py`.

---

## 2. Cut Cadence & `27`-Creator Paired Long-Form Bimodal Pacing

- **Shorts (`9:16` — `123` V vs `84` B across `42` Paired Creators [`41` Non-Primary]):**
  - **Opening `0–5 s` (`Gate V03`):** **`>= 2` visual cuts** — **#1 Probabilistic Short Differentiator (`+17.2 pp`, `39.8%` vs `22.6%`, `r = +0.218`)**, not a universal law (`60.2%` of viral Shorts open with `0–1` cuts when Frame-0 utility is immediate).
  - **Overall Cadence:** **`2.2–4.8 cuts/10s`** (viral med **`2.20/10s`** [`4.30 s` avg shot] vs baseline `1.72/10s` [`5.22 s` avg shot], `r = +0.203`). Keep `min_shot_s >= 1.2 s` (`0% < 1s` flash cuts) and avoid static `<= 0.85/10s` droning.
- **Long-Form (`16:9` — `85` GA Longs across `27` Paired Creators; `88/89` Full-Sample Bimodal):**
  - **Front-Loaded Intro + Brisk Body (`preflight_audit.py` + `cut_planner.py --format long` + `prosody_check.py --format long --timing`):**
    1. **Intro (`0–60 s`, #1 Long-Form Driver!):** **`1.7–4.5 cuts/10s`** (viral med **`1.67/10s`** vs `1.00/10s` baseline, **`r = +0.305`**, **`19/27 = 70.4%` paired `V>B`**, **`1.48×` intro-to-body ratio**) + `>= 2` hook cuts in `0–5 s` (**`+14.8 pp`**: `35.7%` vs `20.9%`).
    2. **Overall Cuts/10s & Avg Shot Length:** **`>= 1.40 cuts/10s`** (`avg_shot_s <= 7.1 s`; viral med **`1.40/10s` / `7.04 s`** vs `0.78/10s` / `12.56 s` baseline, **`r = +0.267` / `-0.281`**, **`18/27 = 66.7%` paired `V>B`** — `1.79×` brisker than baselines).
    3. **Body (`> 60 s`):** Calm **`1.1–2.0 cuts/10s`** walkthroughs (viral med **`1.13/10s`** vs `0.70/10s` baseline, `r = +0.209`); **NEVER `< 0.7/10s` static screen slogs**.

---

## 3. Loudness, True Peak & Dry-Voice vs. BGM Mixing Standards

| Audio Parameter | Shorts `9:16` Target (`n=210` GA) | Long-Form `16:9` Target (`n=85` GA) | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-16` to `-19 LUFS`** (peak `<= -0.1 dB`; RMS `-22..-18 dBFS`) | **`-15` to `-19 LUFS`** (`>= -20.0 LUFS` floor in `--format long`; avoid `-22.4` to `-27.9 LUFS` under-mastered flops) | `python scripts/prosody_check.py voice.wav --format long` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Strategy (`Gate V01`)** | **Pure Dry Voice (`81/123 = 65.9%` `meta.has_bgm=false`; `94/123 = 76.4%` acoustic `bgm_lufs=None`!)** OR calm **`-28` to `-38 LUFS`** bed (`bgm_volume: 0.19–0.24`) | **Pure Dry Voice (`66/85 = 77.6%` GA Longs!)** OR **Two-Zone `-9` to `-34 dB` drop (`19/85 = 22.4%`)** (**`0/89` loud body BGM!**) | `python scripts/preflight_audit.py script.md` |
| **Mix Separation vs Dynamic Ducking** | **Static mix separation** `vocal_over_bgm_delta_db >= +10.0 dB` (checked by `prosody_check.py --bgm`) AND **dynamic pause-to-speech ducking** `bgm_ducking_delta_db >= +0.7 dB` (`+0.69` viral vs `+0.44 dB` baseline, `r=+0.129`) | **Two-Zone `>= 25 dB` drop** (`-30` to `-34 dB` body drop) OR pure dry voice (automated via `TwoZoneAudioMixer`) | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **Tactile SFX Level** | `sfx_volume: 0.32–0.38` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Intro / chapter accents only (`0` clutter during Zone 2 walkthroughs) | Audition via `npm run render:preview` |
