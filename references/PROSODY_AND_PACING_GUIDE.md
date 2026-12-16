# Prosody, Pacing & Audio Engineering Guide

> **Audit Tool:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--bgm <bgm.wav>] [--whisper]` on every voice track before rendering.
> **Evidence Baseline:** Calibrated from **`182/182` (`100%`)** verified `audio_metrics.json` telemetry (`130` Shorts across `25` creators [`110` `general_ai`] + `52` `16:9` Long-Form tutorials across `15` creators [`48` `general_ai`]).

---

## 1. Speaking Rate (WPM), Tempo Variance (`CV`) & Vocal Headroom

| Format | Empirical Viral Band (`N=182`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio | Vocal Loudness Target (`LUFS`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | `160–245 WPM` (viral GA med `206.55`; active `259.85 WPM`) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (viral GA med `0.798`) | **`-17` to `-20 LUFS`** (viral GA med `-17.60`; avoid `-24..-32 LUFS` quiet flops) |
| **Long-Form (`16:9`)** | `165–235 WPM` (all `52` med `208.35`; viral GA med `211.9` vs `195.0` base; active `263.85 WPM`) | **`175–195 WPM`** (`target_wpm: 185`) | **`0.75–0.85`** (all `52` med `0.781`) | **`-14` to `-22 LUFS`** (all `52` med `-19.0`; viral GA `-19.1` vs `-19.4` base — hygiene floor) |

### Validated Delivery Curve & Hygiene (`N=182`)
- **Opening Hook (`0–5 s`):** Immediate speech onset at **`40–200 ms`** (`<= 350 ms` ceiling; **`64/64 = 100.0%`** of viral GA Shorts across `22/22` creators start `<= 500 ms`, med **`120.0 ms`**; `50/52 = 96.15%` Longs `<= 1500 ms`, med `160 ms`). Zero greetings (*"Hey guys"* / *"Welcome back"*).
- **Mid-Video Re-Hook (`35%–55%` Shorts / `45%–60%` Longs):** Brief micro-pause (`200–350 ms`) + vocal emphasis reset (`89.1%` viral GA Shorts, `48/48 = 100%` GA Longs — mandatory hygiene floor).
- **Spoken Filler Hygiene:** Shorts `<= 4.0 / min` (`107/110 = 97.27%`, med `0.00/min`); Longs `<= 2.5 / min` (`52/52 = 100% <= 4.0/min`, med `0.65/min`; conversational `0.59` vs `0.60` neutral between viral & baseline).
- **Tempo Modulation (`CV`):** Target `0.15–0.24` (`0.170` viral GA Shorts, `0.184` all `52` Longs).

---

## 2. Pause Taxonomy & Dead-Air Elimination

| Pause Type | Duration | Verified Viral Rate (`N=182`) | Purpose & Audit Rule |
|---|---|---|---|
| **Micro-Rhythm Beat Pause** | `150–300 ms` (`180–350 ms` breath) | **`14–22 / min`** (Shorts med `15.43`; **Longs `16.99` viral vs `13.32` baseline, `r = +0.261`**, `8/13` paired) | Natural clause boundaries & snappy cadence. Distinguishes crisp Long-Form teaching from sluggish rambling. |
| **Dramatic / Emphasis Beat** | `300–600 ms` | `2–10 / min` (Shorts med `3.95`) · `6–12 / min` (Longs) | Intentional emphasis beat before a twist, metric reveal, chapter change, or key UI click. |
| **Dead Air (Hard Ban)** | **`> 600 ms`** | **`0.00 / min`** Short med (`98/110 = 89.09% <= 2/min`) · `< 1.5 / min` Longs | **HARD FAIL (`exit 1`)** in `prosody_check.py`. Avoid `2.6–6.1/min` waiting gaps in Longs; auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence` inside `library/`. |

---

## 3. Cut Cadence & Minimum Shot Hold (`N=182`)

- **Shorts (`9:16`):**
  - **Opening `0–5 s` (`#1` Differentiator):** `>= 2` purposeful visual cuts (`48.4%` viral GA vs `25.6%` baseline = **`+22.8 pp`**, `r = +0.293`; `+18.5 pp` in `16`-creator paired `Suite 2b`).
  - **Overall Cadence:** **`2.0–4.5 cuts/10s`** (viral GA med **`2.565`** vs **`2.13`** baseline, `r = +0.140`; `10/16` non-primary paired `V>B`). Avoid near-static `< 0.85/10s` reels and hyper-cut `11+/10s` slop.
  - **Zero Sub-1s Flash Cuts:** Keep `min_shot_s >= 1.2–1.5 s` (viral GA avg shot `3.65 s` vs `4.34 s` baseline, `r = -0.129`).
- **Long-Form (`16:9` — Top Viral Separator in `Suite 4b`):**
  - **Overall Cadence (`#1` Long Separator):** **`1.2–2.5 cuts/10s`** (viral GA med **`1.50`** vs **`1.11`** baseline, **`r = +0.384`**, **`9/13` paired `V>B`**; avg shot length **`6.61 s`** vs **`8.89 s`**, **`r = -0.386`**).
  - **Intro Rhythm (`0–60 s`):** **`1.8–2.5 cuts/10s`** (`1.83` viral med vs `1.17` baseline, **`r = +0.284`**, `8/12` paired `V>B`; `0–5 s >= 2` cuts `42.9%` vs `25.9%`, `+17.0 pp`).
  - **Two-Speed Intro Optional (`LF07` = `58.33%`):** Front-loading intro cuts `>= 1.3×` body is one valid style (`28/48`), while steady-to-rising demo pacing (`1.4–2.3 cuts/10s` across chapters) also wins cleanly.

---

## 4. Loudness, True Peak, Static Mix Separation & Dynamic Ducking

| Audio Parameter | Shorts `9:16` Target | Long-Form `16:9` Target | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-17` to `-20 LUFS`** (viral GA med `-17.60`; RMS `-22` to `-18 dBFS`) | **`-14` to `-22 LUFS`** (`52`-Long med `-19.0`; viral GA `-19.1`) | `python scripts/prosody_check.py voice.wav` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Posture (`Gate V01`)** | **Pure dry voice (`bgm: none` / `0.0`)** (`43.8%` viral GA), OR **`-28` to `-38 LUFS`** bed (`bgm_volume: 0.19–0.24`) | **BGM Optional:** **`70.8%` (`34/48`)** GA Longs (`66.7%` viral) use **dry voice (`0` BGM)**; OR **Two-Zone** (`-23.2 LUFS` intro -> `-56` to `-61 dBFS` body, `-32.32 dB` drop) | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **Static Mix Separation vs. Dynamic Ducking** | **Static mix:** `vocal_over_bgm_delta_db >= +10.0 dB` (verified by `prosody_check.py --bgm`) · **Dynamic ducking:** `bgm_ducking_delta_db` (`bgm_during_pause - bgm_during_speech`) **`>= +0.7 dB`** (`+0.755` viral med vs `+0.390` baseline, `r = +0.124`) | Automated via `TwoZoneAudioMixer` when intro BGM is enabled (`bgm_volume: 0.0` for dry walkthroughs) | `prosody_check.py --bgm` (`ducking_pass: true`) |
| **Tactile SFX Level** | `sfx_volume: 0.30–0.36` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Optional light UI/transition SFX in intro (`0` distracting SFX during deep code/UI teaching) | Audition via `npm run render:preview` |
