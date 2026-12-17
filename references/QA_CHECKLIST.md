# Pre-Render & Post-Render QA Checklist

Every video must clear **all 4 QA stages** before publishing (**`N=319` `v9`** empirical standard across `50` distinct creators). Do not skip post-render audio or visual contact-sheet inspection.

---

## Stage 1 — Pre-Flight Script & Idea Gates

- [ ] **Idea Greenlight:** `python scripts/idea_scorer.py --title "..." --cluster ... --hook "..." --proof "..." --min-score 75` scores `>= 75` (`GREENLIGHT`) with `0` unexplained jargon hits.
- [ ] **4-Gate Viral Filter (`EXIT 0`):** `python scripts/preflight_audit.py <script.md> --strict` passes all 4 hard gates (`100/100`):
  - `V01`: `bgm: none` / `bgm_volume: 0.0` (`pure-dry-voice`: `81/123 = 65.9%` `meta.has_bgm=false` / `94/123 = 76.4%` acoustic viral GA Shorts, `66/85 = 77.6%` GA Longs), OR `bgm_volume <= 0.30` (target `0.19–0.24` for `<= -28 dBFS`)
  - `V02`: `cta_mode` is `none`, `pinned-comment`, or `comment-keyword` (zero generic follow/subscribe outro)
  - `V03`: Immediate visual proof opener + `>= 2` cuts in `0–5 s` Shorts (**#1 probabilistic Short differentiator**: `+17.2 pp`, `39.8%` vs `22.6%`) or `>= 1` cut + concrete `0–10 s` proof in `16:9` (`+14.8 pp` at `>= 2` cuts)
  - `V04`: Primary proof shots present (`>= 24%` demo share; `43%–73%` target for `16:9` walkthroughs) + zero promo buzzword dumps
- [ ] **Hook Tightness:** Opening shot is `<= 16` words, spoken in `< 5 s`, with zero greetings (*"Hey guys"* / *"Welcome back"*).
- [ ] **Visual Cut Pace:**
  - **Shorts (`9:16`):** `2.2–4.8 cuts/10s` (`avg_shot_s` ~`4.30 s`, `0` sub-1s flash cuts).
  - **Long-Form (`16:9`):** Bimodal cadence across BOTH Intro AND Body — **`intro (0–60 s) 1.7–4.5 cuts/10s`** (`1.48×` intro-to-body ratio, **`19/27 = 70.4%` paired**), **`body (> 60 s) 1.1–2.0 cuts/10s`**, **`overall >= 1.40 cuts/10s`**, and **`avg_shot_s <= 7.1 s`** (NEVER `< 0.7/10s` static slogs).
- [ ] **Mid-Video Re-Hook:** Explicit curiosity/payoff pivot placed around `35%–55%` (Shorts, `+9.6 pp` lift) or `35%–70%` (Long-Form).
- [ ] **Format-Caption Match:** `captions: auto` for `9:16` Shorts (`GA02: 88.1%` overall / `84.6%` viral); `captions: none` for `16:9` `deep-tutorial-16x9` (`82/89 = 92.1%` Longs use `0` burned-in spoken captions).

---

## Stage 2 — Voice, Prosody & Cut-Plan Pre-Flight

- [ ] **Dead Air (`0` intervals `> 600 ms`):** Run `python scripts/prosody_check.py <voice.wav|face.mp4> [--format short|long] [--timing <audio_timing.json>]`. If dead air is found, auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence` inside `library/`.
- [ ] **Jump-Cut & Bimodal Cadence Plan:** Run `python scripts/cut_planner.py --timing <audio_timing.json> --format {short|long} --strict` to verify `>= 2` cuts in `0–5 s` and (for Long-Form) `>= 1.40/10s` overall, `avg_shot <= 7.1 s`, `>= 1.67/10s` intro, and `>= 1.13/10s` body.
- [ ] **Immediate Speech Onset:** First spoken word lands at `70–200 ms` (`<= 350 ms` hard ceiling; `121/123 = 98.4%` of viral GA Shorts start `<= 500 ms`, med `130 ms`).
- [ ] **Speaking Rate & Beat Cadence:** Average WPM sits cleanly in `180–225 WPM` (`170–195 WPM` beginner clarity target; `87.8%` viral Shorts in `160–265`, `95.5%` Longs in `145–255`), with crisp beat pauses (`14–22 / min`, `150–300 ms`).
- [ ] **Vocal Headroom:** Vocal RMS `-22` to `-18 dBFS` (`-16` to `-19 LUFS` Shorts / `-15` to `-19 LUFS` Longs; `>= -20.0 LUFS` floor in `--format long`), true peak `<= -1.0 dBTP`.
- [ ] **Static Mix Separation & Dynamic Ducking (if `--bgm` supplied):** Static separation **`vocal_over_bgm_delta_db >= +10.0 dB`** + `bgm_lufs <= -28.0 LUFS` verified by `prosody_check.py --bgm`, AND dynamic ducking **`bgm_ducking_delta_db`** (`bgm_during_pause - bgm_during_speech`) **`>= +0.7 dB`** (`+0.69` V vs `+0.44` B) when BGM is used (note: pure dry `0`-BGM voice + crisp SFX is verified in `81/123 = 65.9%` `meta.has_bgm=false` / `94/123 = 76.4%` acoustic viral GA Shorts and `66/85 = 77.6%` of GA Longs).

---

## Stage 3 — Post-Render Audio & File Verification

Run inside `library/` after `npm run render` (or `npm run render:long`):

```powershell
# 1. Verify zero audio clipping (max_volume MUST be <= -0.1 dB)
ffmpeg -hide_banner -i out\short.mp4 -af volumedetect -f null NUL

# 2. Verify integrated loudness & true peak
ffmpeg -hide_banner -nostats -i out\short.mp4 -af ebur128=peak=true -f null NUL

# 3. Run prosody audit on rendered output
python ..\scripts\prosody_check.py out\short.mp4
```

- [ ] `max_volume <= -0.1 dB` (zero digital clipping).
- [ ] Resolution & codec verified: `1080x1920` (Shorts) or `1920x1080` (Long-Form), `h264` (`yuv420p`) + `aac` `192k`, `30 fps`.

---

## Stage 4 — Post-Render Visual QA Contact Sheet

```powershell
Set-Location library
npm run qa:sheet                              # generates out\qa_contact_sheet.jpg (4x3 grid)
# Inspect any custom output file (e.g. Long-Form or showcase demos):
npm run qa:sheet -- out\short_concept_demo.mp4 --out=out\qa_concept_sheet.jpg
```

Inspect `library/out/qa_contact_sheet.jpg` (or `out/qa_concept_sheet.jpg`) frame-by-frame:
- [ ] **Frame-0 Hook Punch:** Clear visual proof + readable headline visible immediately at `0:00` (no blank frames, static `> 5 s` slides, or slow fade-ins).
- [ ] **`9:16` Safe Zones:** Captions sit cleanly inside `60%–80%` Y (or `44%–51%` split seam) with `>= 132 px` right-side clearance from platform action buttons, and zero overlap with bottom UI chrome (`> 82%` Y).
- [ ] **`16:9` Clarity:** `0` burned-in spoken captions, crisp PiP bezel alignment (`~20%` corner PiP, `43%–73%` screen-demo clarity), legible radial roadmap labels, and clear description artifact callouts.
- [ ] **Typography & Contrast:** High-contrast dark ink on cream/white surfaces (dark pill or crisp pill-free editorial type); zero clipped words, overlapping pills, or broken fonts.
- [ ] **Originality & Zero Leaks:** `0` third-party creator names, handles (`@...`), watermarks, local file paths, or placeholder `Lorem ipsum` copy anywhere on screen or in metadata.
