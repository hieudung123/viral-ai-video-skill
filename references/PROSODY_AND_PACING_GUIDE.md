# Prosody, Pacing & Audio Engineering Guide

> **Audit Tools:** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--format short|long] [--bgm <bgm.wav>] [--timing <audio_timing.json>] [--whisper]` AND `python scripts/cut_planner.py --timing <audio_timing.json> --format {short|long}` before rendering.
> **Evidence Baseline (`N=249` `v2.3`):** `249/249` (`100%`) verified `audio_metrics.json` telemetry across `35` Short creators & `22` Long creators (`152` `general_ai` Shorts + `73` `general_ai` Longs across `21/21` paired creators; `24` `dev_specialized` separated).

---

## 1. Speaking Rate (WPM), Active Speech Ratio (`ASR`) & Pause Rhythm

| Format | Empirical Viral Band (`N=249`) | General-Audience Clarity Target `[guess]` | Active Speech Ratio (`ASR`) | Pause Rhythm & Dead Air (`> 600 ms`) |
|---|---|---|---|---|
| **Vertical Shorts (`9:16`)** | `180–225 WPM` overall (viral med **`199.75`**, active **`255.95`**; `160–265` floor; `8` slow UI exceptions `51–158 WPM`) | **`170–195 WPM`** (`target_wpm: 174`) | **`0.75–0.85`** (viral med **`0.796`**, `>= 0.65` floor) | Beat (`150–300 ms`): `14–24 / min` \| Dead air: **`0.00 / min`** target (`<= 2/min` ceiling) |
| **Long-Form (`16:9`)** | **`165–235 WPM`** overall (viral med **`203.6`** vs `192.3` B; `145–255` floor, `94.81%`) | **`175–205 WPM`** (`target_wpm: 185`) | **`>= 0.74`** audit floor (`>= 0.65` empirical floor, viral med **`0.793`**) | Beat (`150–300 ms`): `12–20 / min` \| Dead air: **`< 1.5 / min`** |

### Opening Entry & Pause Taxonomy
- **Time to First Word (`TTFW`):**
  - **Shorts (`9:16`):** **`40–200 ms`** (`<= 350 ms` ceiling; **`88/88 = 100.0%`** of viral GA Shorts start `<= 500 ms`, viral med **`130.0 ms`**). Zero greetings.
  - **Long-Form (`16:9`):** **`<= 260 ms`** (viral med **`170.0 ms`**; `<= 1,500 ms` floor in `93.51%`); zero silent cold opens or early sponsor bloat.
- **Pause Taxonomy:**
  - **Micro-Rhythm Beat Pause (`150–300 ms`):** `14–24 / min` (Shorts) · `12–20 / min` (Longs) at natural clause boundaries.
  - **Dramatic / Emphasis Beat (`300–600 ms`):** `4–12 / min` (Shorts) · `6–12 / min` (Longs; `8.66/min` viral med).
  - **Dead Air (`> 600 ms`):** **HARD FAIL (`exit 1`)** in `prosody_check.py`. Auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence`.

---

## 2. Cut Cadence & Refutation of Long-Form `LF07` (`1.3x` Ratio)

- **Shorts (`9:16` — `88` V vs `61` B; `26` Paired Non-Primary Creators):**
  - **Opening `0–5 s` (`Gate V03`):** **`>= 2` visual cuts** (**`+19.7 pp` lift**: `44.3%` viral vs `24.6%` baseline, `r = +0.280`; `+15.8 pp` in `Suite 2b`).
  - **Overall Cadence:** **`2.2–4.5 cuts/10s`** (viral med **`2.615/10s`** [`3.49 s` avg shot] vs baseline `1.880/10s` [`4.80 s` avg shot], `r = +0.206`, **`17/26` (`65.4%`) paired `V>B`**). Keep `min_shot_s >= 1.2 s` (`0` sub-1s flash cuts).
- **Long-Form (`16:9` — `73` GA Longs across `21/21` Paired Creators):**
  - **Drop `LF07` (`Intro >= 1.3x Body`):** `LF07` failed at **`61.33%` (`46/75`)**, and viral (`62.9%`, med `1.62x`) vs baseline (`58.3%`, med `1.57x`) are nearly identical. Never optimize an artificial ratio by starving the body.
  - **Enforce Sustained Absolute Cut Cadence Across BOTH Intro AND Body (`preflight_audit.py` + `cut_planner.py --format long` + `prosody_check.py --format long --timing`):**
    1. **Overall Cuts/10s:** **`>= 1.45 cuts/10s`** (viral med **`1.45/10s`** vs `0.82/10s` baseline, **`r = +0.288`**, `14/21` paired `V>B`).
    2. **Average Shot Length:** **`<= 6.9 s`** (viral med **`6.865 s`** vs `11.97 s` baseline, **`r = -0.285`**).
    3. **Intro (`0–60 s`):** **`>= 1.67 cuts/10s`** (viral med **`1.67/10s`** vs `1.00/10s` baseline, `r = +0.282`, `14/21` paired `V>B`) + `>= 2` hook cuts in `0–5 s` (`+11.7 pp`).
    4. **Body (`> 60 s`):** **`>= 1.20 cuts/10s`** sustained past minute `1` (viral med **`1.20/10s`** vs `0.745/10s` baseline, `r = +0.263`, `11/21` paired `V>B`).

---

## 3. Loudness, True Peak & Dry-Voice vs. BGM Mixing Standards

| Audio Parameter | Shorts `9:16` Target (`n=152` GA) | Long-Form `16:9` Target (`n=73` GA) | Verification Command |
|---|---|---|---|
| **Lead Vocals (Integrated)** | **`-17` to `-21 LUFS`** (viral med **`-18.55`**, target `-16..-19 LUFS` studio clarity; RMS `-22..-18 dBFS`) | **`-14` to `-22 LUFS`** (viral med **`-19.4`**, `>= -20.0 LUFS` floor in `--format long`; pooled LUFS is non-discriminating `-19.4` vs `-19.2`, avoid quiet-mic drops) | `python scripts/prosody_check.py voice.wav --format long` |
| **Master Output True Peak** | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling, zero clipping) | **`<= -1.0 dBTP`** (`<= -0.1 dBFS` hard ceiling) | `ffmpeg -hide_banner -i out.mp4 -af volumedetect -f null NUL` |
| **BGM Strategy (`Gate V01`)** | **Pure Dry Voice (`54.5%` = `48/88` viral GA Shorts!)** OR calm **`-28` to `-38 LUFS`** bed (`bgm_volume: 0.19–0.24`) | **Pure Dry Voice (`74.0%` = `54/73` GA Longs; `72.2%` viral!)** OR quiet **`-22` to `-33 dB` / Two-Zone drop (`27.8%` viral)** (`0` loud body BGM) | `python scripts/preflight_audit.py script.md` |
| **Mix Separation vs Dynamic Ducking** | **Static mix separation** `vocal_over_bgm_delta_db >= +10.0 dB` (checked by `prosody_check.py --bgm`) AND **dynamic pause-to-speech ducking** `bgm_ducking_delta_db >= +0.7 dB` (`+0.690` viral vs `+0.390` baseline, `+0.300 dB` lift) | **Two-Zone `>= 25 dB` drop** (`-30` to `-34 dB` body drop) OR pure dry voice (automated via `TwoZoneAudioMixer`) | `python scripts/prosody_check.py voice.wav --bgm bgm.wav` |
| **Tactile SFX Level** | `sfx_volume: 0.32–0.38` (`click`, `pop`, `highlight`, `slide`, `ding`, `tick`, `whoosh`) | Intro / chapter accents only (`0` clutter during Zone 2 walkthroughs) | Audition via `npm run render:preview` |
