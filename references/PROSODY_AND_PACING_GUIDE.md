# Prosody, Pacing & Audio Engineering Guide

> **Audit Tool:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--bgm <bgm.wav>] [--whisper]` on every voice track before rendering.
> **Evidence Baseline:** Calibrated from `160/160` (`100%`) verified `audio_metrics.json` telemetry across `33` creators (`107` `general_ai` Shorts [`17` paired creators] + `29` `general_ai` Longs [`6` paired creators]).

---

## 1. Speaking Rate (WPM) & Active Speech Ratio (`ASR`)

| Format | Empirical Viral Band (`N=160`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio (`ASR`) | Dead Air (`> 600 ms`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | `180–225 WPM` overall (`95.3%` viral in `160–265`; active `245–285 WPM`) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (`92.5% >= 0.65`) | **`0.00 / min`** target (`<= 2/min` ceiling) |
| **Long-Form (`16:9`)** | **`185–222 WPM`** overall (viral med **`206.1`** vs baseline `191.1`, **`+15.0 WPM`**, `r = +0.347`) | **`175–205 WPM`** (`target_wpm: 185`; avoid sluggish `< 155 WPM`!) | **`>= 0.75`** (viral med **`0.778`** vs baseline `0.715`, **`r = +0.421`** — `#1` Long prosody driver!) | **`<= 0.8 / min`** (viral med `0.71` vs `0.84` baseline) |

### Opening Entry & Beat Rhythm
- **Time to First Word (`TTFW`):**
  - **Shorts (`9:16`):** **`70–200 ms`** (`<= 350 ms` ceiling; **`64/64 = 100%`** of viral GA Shorts start `<= 500 ms`, med **`120 ms`**). Zero greetings.
  - **Long-Form (`16:9`):** **`<= 250 ms`** (viral med **`160 ms`** vs `185 ms` baseline; avoid `> 1,500 ms` silent cold opens and early ad bloat).
- **Pause Taxonomy:**
  - **Micro-Rhythm Beat Pause (`150–300 ms`):** `14–22 / min` (natural clause boundaries).
  - **Dramatic / Emphasis Beat (`300–600 ms`):** `2–10 / min` (Shorts) · `5–13 / min` (Longs).
  - **Dead Air (`> 600 ms`):** **HARD FAIL (`exit 1`)** in `prosody_check.py`. Never ship `loose` silence trim on Long-Form tutorials (`0.59x–0.79x` flop trap); auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence`.

---

## 2. Cut Cadence & Bimodal Two-Speed Pacing

- **Shorts (`9:16` — `17` Paired Creators):**
  - **Opening `0–5 s`:** **`>= 2` visual cuts** (`+20.9 pp` lift: `48.4%` viral vs `27.5%` baseline; `Gate V03`).
  - **Overall Cadence:** **`2.2–4.8 cuts/10s`** (viral med **`2.57/10s`** [`3.65 s` avg shot] vs baseline `2.04/10s` [`4.37 s` avg shot]). Avoid both static `<= 0.85/10s` droning AND hyper-cut `> 8/10s` flash slop (`min_shot_s >= 1.2 s`).
- **Long-Form (`16:9` — `6` Paired Creators):**
  - **Opening `0–5 s`:** **`>= 2` visual cuts** (`+22.1 pp` lift: `42.1%` viral vs `20.0%` baseline — `#1` binary Long-Form driver!).
  - **Bimodal Two-Speed:** Fast `0–60 s` visual proof intro (**`3.0–5.0 cuts/10s`**, med `3.38`) -> calm walkthrough body (**`1.2–2.2 cuts/10s`**, med `1.51` vs `1.87` erratic baselines; never `< 0.4/10s` static slides).

---

## 3. Loudness, True Peak & Dry-Voice vs. BGM Ducking Standards

| Audio Parameter | Shorts `9:16` Target (`N=107`) | Long-Form `16:9` Target (`N=29` GA / `33` Total) | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-16` to `-19 LUFS`** (`med -17.6 LUFS`, RMS `-22` to `-18 dBFS`) | **`-15` to `-19 LUFS`** (avoid under-mastered `-24..-28 LUFS` flop vocals!) | `python scripts/prosody_check.py voice.wav` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Strategy (`Gate V01`)** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`, `> 40%` viral)** OR calm **`-28` to `-38 LUFS`** bed (`bgm_volume: 0.20–0.24`) | **Pure Dry Voice (`73.7%` of viral GA Longs!)** OR **Two-Zone `-9` to `-34 dB` drop after intro** (`0/33` loud body BGM!) | `python scripts/preflight_audit.py script.md` |
| **Active BGM Ducking** | Static `>= +10 dB` vocal clearance + active pause-to-speech ducking (`+0.76 dB` viral vs `+0.35 dB` baseline) | Automated via `TwoZoneAudioMixer` in `deep-tutorial-16x9` | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **Tactile SFX Level** | `sfx_volume: 0.32–0.38` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Intro only (`0` SFX in calm Zone 2 teaching) | Audition via `npm run render:preview` |
