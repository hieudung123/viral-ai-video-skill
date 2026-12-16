# Pre-Render & Post-Render QA Checklist

Every video must clear **all 4 QA stages** before publishing. Do not skip post-render audio or visual contact-sheet inspection.

---

## Stage 1 — Pre-Flight Script & Idea Gates

- [ ] **Idea Greenlight:** `python scripts/idea_scorer.py --title "..." --cluster ... --hook "..." --proof "..."` scores `>= 75` (`GREENLIGHT`) with `0` unexplained jargon hits.
- [ ] **4-Gate Viral Filter (`EXIT 0`):** `python scripts/preflight_audit.py <script.md>` passes all 4 hard gates:
  - `V01`: `bgm_volume <= 0.30` (target `0.20–0.24`, `<= -28 dBFS`)
  - `V02`: `cta_mode` is `none`, `pinned-comment`, or `comment-keyword` (zero generic follow/subscribe outro)
  - `V03`: Immediate visual proof opener + `>= 2` cuts in `0–5 s` (`>= 1` for `16:9` intro)
  - `V04`: Primary proof shots present (`>= 24%` demo share) + zero promo buzzword dumps
- [ ] **Hook Tightness:** Opening shot is `<= 16` words, spoken in `< 5 s`, with zero greetings (*"Hey guys"* / *"Welcome back"*).
- [ ] **Format-Caption Match:** `captions: auto` for `9:16` Shorts; `captions: none` for `16:9` `deep-tutorial-16x9`.

---

## Stage 2 — Voice & Prosody Pre-Flight

- [ ] **Dead Air (`0` intervals `> 600 ms`):** Run `python scripts/prosody_check.py <voice.wav|face.mp4>`. If dead air is found, auto-trim via `npm run align -- --face=examples/face.mp4 --trim-silence` inside `library/`.
- [ ] **Speaking Rate:** Average WPM sits cleanly in `165–185 WPM` (Shorts) or `175–195 WPM` (Long-Form).
- [ ] **Vocal Loudness & Headroom:** Vocal RMS `-22` to `-18 dBFS` (`-16` to `-14 LUFS`), true peak `<= -1.0 dBTP`.
- [ ] **BGM Ducking Clearance (if `--bgm` supplied):** `vocal_over_bgm_delta_db >= 10.0 dB` and `bgm_lufs <= -28.0 LUFS`.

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
# For 16:9 Long-Form:
npm run qa:sheet -- out\long_16x9.mp4
```

Inspect `library/out/qa_contact_sheet.jpg` frame-by-frame:
- [ ] **Frame-0 Hook Punch:** Clear visual proof + readable headline visible immediately at `0:00` (no blank frames or slow fade-ins).
- [ ] **`9:16` Safe Zones:** Captions sit cleanly inside `66%–80%` Y (or `49.7%` split seam) with `>= 200 px` right-side clearance from platform like/comment/share buttons, and zero overlap with bottom UI chrome.
- [ ] **`16:9` Clarity:** Zero burned-in captions, crisp PiP bezel alignment, legible radial roadmap labels, and clear artifact callouts.
- [ ] **Typography & Contrast:** High-contrast dark ink on cream/white surfaces; zero clipped words, overlapping pills, or broken fonts.
- [ ] **Originality & Zero Leaks:** `0` third-party creator names, handles (`@...`), watermarks, or placeholder `Lorem ipsum` copy anywhere on screen or in metadata.
