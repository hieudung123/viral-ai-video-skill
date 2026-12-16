# Pre-Render & Post-Render QA Checklist

Every video must clear **all 4 QA stages** before publishing (`N=149` empirical standard). Do not skip post-render audio or visual contact-sheet inspection.

---

## Stage 1 — Pre-Flight Script & Idea Gates

- [ ] **Idea Greenlight:** `python scripts/idea_scorer.py --title "..." --cluster ... --hook "..." --proof "..." --min-score 75` scores `>= 75` (`GREENLIGHT`) with `0` unexplained jargon hits.
- [ ] **4-Gate Viral Filter (`EXIT 0`):** `python scripts/preflight_audit.py <script.md>` passes all 4 hard gates:
  - `V01`: `bgm: none` / `bgm_volume: 0.0` (`pure-dry-voice`), OR `bgm_volume <= 0.30` (target `0.19–0.24` for `<= -28 dBFS`)
  - `V02`: `cta_mode` is `none`, `pinned-comment`, or `comment-keyword` (zero generic follow/subscribe outro)
  - `V03`: Immediate visual proof opener + `>= 2` cuts in `0–5 s` Shorts (`+22.5 pp` differentiator) or `>= 1` cut + concrete `0–10 s` proof in `16:9`
  - `V04`: Primary proof shots present (`>= 24%` demo share; `43%–73%` target for `16:9` walkthroughs) + zero promo buzzword dumps
- [ ] **Hook Tightness:** Opening shot is `<= 16` words, spoken in `< 5 s`, with zero greetings (*"Hey guys"* / *"Welcome back"*).
- [ ] **Mid-Video Re-Hook:** Explicit curiosity/payoff pivot placed around `35%–55%` (Shorts, `88.7%` viral floor) or `45%–60%` (Long-Form, `21/21` GA).
- [ ] **Format-Caption Match:** `captions: auto` for `9:16` Shorts; `captions: none` for `16:9` `deep-tutorial-16x9` (`23/24` verified Longs use `0` burned-in spoken captions).

---

## Stage 2 — Voice & Prosody Pre-Flight

- [ ] **Dead Air (`0` intervals `> 600 ms`):** Run `python scripts/prosody_check.py <voice.wav|face.mp4>`. If dead air is found, auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence` inside `library/`.
- [ ] **Immediate Speech Onset:** First spoken word lands at `40–200 ms` (`<= 350 ms` hard ceiling; `62/62 = 100.0%` of viral GA Shorts start `<= 500 ms`, med `115 ms`).
- [ ] **Speaking Rate:** Average WPM sits cleanly in `165–185 WPM` (Shorts clarity target; empirical med `207.4`) or `175–195 WPM` (Long-Form clarity target; empirical `165–235 WPM`, med `208.95`).
- [ ] **Vocal Projection & Headroom:** Vocal RMS `-22` to `-18 dBFS` (`-17` to `-20 LUFS` Shorts / `-14` to `-20 LUFS` Longs — avoid `-23..-28 LUFS` under-projected flops), true peak `<= -1.0 dBTP`.
- [ ] **Static Mix Separation & Dynamic Ducking (if `--bgm` supplied):** Static separation **`vocal_over_bgm_delta_db >= +10.0 dB`** + `bgm_lufs <= -28.0 LUFS` verified by `prosody_check.py --bgm`, AND dynamic ducking **`bgm_ducking_delta_db`** (`bgm_during_pause - bgm_during_speech`) **`>= +0.7 dB`** when BGM is used (note: pure dry `0`-BGM voice + crisp SFX is verified in `45.2%` of viral GA Shorts and `66.7%` of viral GA Longs).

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
