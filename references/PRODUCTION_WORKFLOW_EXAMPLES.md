# End-to-End Production Workflow Examples (`9:16` Short & `16:9` Long-Form)

> **Copy-Pasteable Zero-to-Rendered Playbooks:** Every command below uses **Windows PowerShell 5.1** syntax (`;` chaining; on macOS/Linux replace `\` with `/` and `NUL` with `/dev/null`). All examples are calibrated to the **`N=325` (`v10`, `53` distinct creators)** empirical baseline and pass all 4 Pre-Flight Viral Gates (`100/100`).

---

## Walkthrough A — 45-Second General-AI Short (`9:16`, `1080×1920`)

**Goal:** Produce a high-retention `tool-replace` Short showing how one free browser AI workflow replaces three paid productivity subscriptions, using **calm ducked BGM** (`bgm_volume: 0.22`) and **burned-in phrase captions**.

### Step 1 — Score the Idea (`scripts/idea_scorer.py`)
Verify the topic hits a Tier-1 Suite 5 organic cluster (`free_tool_hack`: `4.04x` median, `79.4%` viral hit rate), `<= 16`-word hook, concrete Frame-0 proof, and zero dev jargon:

```powershell
python scripts/idea_scorer.py `
  --title "Replace 3 Paid Meeting Apps With 1 Free Browser Workflow" `
  --cluster free_tool_hack `
  --format short `
  --hook "Stop paying $60 a month for meeting apps when one free browser tab works." `
  --proof "Live side-by-side browser split: raw voice memo on left, sorted action-item table on right" `
  --min-score 75
```
Expected result: `GREENLIGHT` (`score >= 90/100`, `jargon_hits: 0`, `exit 0`).

### Step 2 — Scaffold or Compile `script.md`
Either scaffold a `100/100` 4-Gate-compliant starter from scratch OR compile directly from a `video_ideas.json` bank:

```powershell
# Option 1: Zero-dependency 6-preset scaffolder
python scripts/scaffold_script.py `
  --preset tool-replace `
  --title "Replace 3 Paid Meeting Apps With 1 Free Browser Workflow" `
  --bgm-mode calm `
  --cta pinned-comment `
  --out work/short_meeting_app/script.md `
  --overwrite

# Option 2: Compile directly from an ideas bank JSON
python scripts/idea_to_script.py `
  --bank path/to/video_ideas.json `
  --id FT-01 `
  --hook-index 1 `
  --bgm-mode calm `
  --out work/short_meeting_app/script.md `
  --overwrite
```

### Step 3 — Run the 4-Gate Viral Pre-Flight Audit (`--strict`) & Export Teleprompter Cue Sheet
Confirm all 4 hard gates (`V01` calm BGM `<= 0.30`, `V02` no generic follow/subscribe outro, `V03` immediate visual proof + `>= 2` cuts in `0–5 s`, `V04` `>= 24%` proof share & zero promo dumps) pass with `0` warnings, then compile a breath-paced Studio Teleprompter Sheet (`0:00.0` `<= 200 ms` launch, `[PAUSE 350ms]` / `[BREATHE]`, `<= 22w` breath runs, `[CUT]` / `[ZOOM 115%]`):

```powershell
python scripts/preflight_audit.py work/short_meeting_app/script.md --strict
python scripts/pipeline.py prompter work/short_meeting_app/script.md --wpm 205 --format html --out work/short_meeting_app/prompter.html
```
Expected result: `SCORE: 100/100`, `PASS` (`exit 0`).

### Step 4 — Record / Generate Voice & Audit Prosody (`--format short`)
After recording your daylight `face.mp4` + light-mode `screen.mp4` (or generating a demo voice track inside `library/`), check for **zero dead air (`> 600 ms`)**, **TTFW `<= 350 ms`**, **WPM (`170–195` beginner / `180–225` empirical)**, **true peak `<= -0.1 dBFS`**, and **static mix separation `>= +10.0 dB`**:

```powershell
python scripts/prosody_check.py work/short_meeting_app/voice.wav `
  --format short `
  --bgm work/short_meeting_app/bgm.wav `
  --strict
```
If dead air `> 600 ms` is detected, auto-trim during alignment (`npm run align -- --face=examples/face.mp4 --trim-silence`).

### Step 5 — Generate the Jump-Cut & `1.15×` Punch-In Plan (`--json`)
Analyze your aligned `audio_timing.json` (or `.srt`) to flag any remaining dead air `> 600 ms`, confirm `>= 2` hook cuts in `0–5 s` (`+15.9 pp` Short lift), and emit `1.0× -> 1.15×` punch-in triggers on `300–600 ms` dramatic beats (rendered live via `punchInSpringScale` across talking-head layers — verified `9.6/10` Short & `9.7/10` Long visual QA):

```powershell
python scripts/cut_planner.py `
  --timing work/short_meeting_app/audio_timing.json `
  --format short `
  --strict `
  --json > work/short_meeting_app/cut_plan.json
```

### Step 6 — Prepare Timeline, Inject Cut Plan, Render & Verify QA (`library/`)
Compile the Remotion timeline, apply `cut_plan.json` (`punchInMarkers` + `deadAirTrims`), render a fast 5-second hook preview, render the full `1080×1920` MP4, and run Post-Render Audio + Contact-Sheet Visual QA:

```powershell
Set-Location library
npm run prepare -- --script=../work/short_meeting_app/script.md --media-dir=../work/short_meeting_app --timing=../work/short_meeting_app/audio_timing.json
npm run apply:cuts -- --plan=../work/short_meeting_app/cut_plan.json --timeline=src/generated/timeline.json
npm run render:preview
npm run render -- --script=../work/short_meeting_app/script.md --media-dir=../work/short_meeting_app --timing=../work/short_meeting_app/audio_timing.json --out=out/short_meeting_app.mp4
npm run qa:sheet -- out/short_meeting_app.mp4 --out=out/qa_short_meeting_app.jpg
ffmpeg -hide_banner -i out/short_meeting_app.mp4 -af volumedetect -f null NUL
```
Verify: `max_volume <= -0.1 dB`, `1080×1920` @ `30 fps`, crisp Frame-0 visual proof, and zero caption/UI collisions on `out/qa_short_meeting_app.jpg`.

---

## Walkthrough B — 10-Minute General-AI Long-Form Tutorial (`16:9`, `1920×1080`)

**Goal:** Produce a single-system `deep-tutorial-16x9` walkthrough with **pure dry voice (`bgm: none`, `bgm_volume: 0.0` — used by `77.6%` of GA Longs)**, **zero burned-in spoken captions (`captions: none` — `92.1%` of Longs)**, and **bimodal visual cadence** (`1.7–4.5 cuts/10s` in `0–60 s` intro [`1.48×` intro-to-body ratio, `19/27 = 70.4%` paired!] transitioning to calm `1.1–2.0 cuts/10s` body walkthroughs, `overall >= 1.40/10s`, `avg_shot <= 7.1 s`).

### Step 1 — Score the Long-Form Concept (`--format long`)
Anchor on a Tier-1 organic cluster (`free_tool_hack` `4.04x`, `prompt_trick` `3.59x`, `ai_comparison` `3.46x`, `human_story_contrarian` `3.24x`, or `plain_english_ai_news` `3.11x`) with a concrete `0–10 s` finished-system preview:

```powershell
python scripts/idea_scorer.py `
  --title "Build a Complete Weekly Planning System With One Free AI Workspace" `
  --cluster free_tool_hack `
  --format long `
  --hook "Here is the exact free browser workspace that plans my entire week in ten minutes." `
  --proof "Full-screen 16:9 view of the finished weekly dashboard + copyable prompt template" `
  --min-score 75
```

### Step 2 — Scaffold `deep-tutorial-16x9` With Pure Dry Voice & Zero Captions
Set `--preset deep-tutorial-16x9` and `--bgm-mode dry` (writes `bgm: none`, `bgm_volume: 0.0`, `captions: none`, `cta_mode: none`):

```powershell
python scripts/scaffold_script.py `
  --preset deep-tutorial-16x9 `
  --title "Build a Complete Weekly Planning System With One Free AI Workspace" `
  --bgm-mode dry `
  --cta none `
  --out work/long_weekly_system/script.md `
  --overwrite
```

### Step 3 — Run 4-Gate Pre-Flight Audit (`--strict`) & Studio Teleprompter Sheet
Verify `V01` (`pure-dry-voice`), `V02` (`none` CTA + description artifact), `V03` (`0–10 s` concrete proof), `V04` (`43%–73%` screen-demo share), `captions: none`, and Suite 4b cadence targets, then generate the beat-calibrated teleprompter cue sheet before recording:

```powershell
python scripts/preflight_audit.py work/long_weekly_system/script.md --strict
python scripts/pipeline.py prompter work/long_weekly_system/script.md --wpm 195 --format md --out work/long_weekly_system/prompter.md
```

### Step 4 — Audit Long-Form Voice Prosody & Bimodal Pacing (`--format long`)
Enforce **`ASR >= 0.74`** (`LF04`: `95.5% >= 0.65`), **lead vocals `>= -20.0 LUFS`** (target `-15` to `-19 LUFS`; avoids `-22.4` to `-27.9 LUFS` under-mastered flops), **zero dead air `> 600 ms`**, and overall cut cadence **`>= 1.40/10s` (`avg_shot <= 7.1 s`)**:

```powershell
python scripts/prosody_check.py work/long_weekly_system/voice.wav `
  --format long `
  --timing work/long_weekly_system/audio_timing.json `
  --strict
```

### Step 5 — Generate the Long-Form Bimodal Cut & Punch-In Plan (`--format long --json`)
Verify `0–60 s` intro cuts (`>= 1.67/10s`, target `1.7–4.5/10s`, `~1.48×` intro-to-body velocity), `> 60 s` body walkthrough cuts (`>= 1.13/10s`, never `< 0.7/10s` static screen slogs), and export `cut_plan.json`:

```powershell
python scripts/cut_planner.py `
  --timing work/long_weekly_system/audio_timing.json `
  --format long `
  --strict `
  --json > work/long_weekly_system/cut_plan.json
```

### Step 6 — Prepare `16:9` Timeline, Inject Cut Plan, Render & Verify QA (`library/`)
Compile `timeline_long.json`, inject `punchInMarkers` and `deadAirTrims` with `npm run apply:cuts`, render the `1920×1080` `DeepTutorial16x9` composition, and inspect the `4×3` contact sheet + audio levels:

```powershell
Set-Location library
npm run prepare:long -- --script=../work/long_weekly_system/script.md --media-dir=../work/long_weekly_system --timing=../work/long_weekly_system/audio_timing.json
npm run apply:cuts -- --plan=../work/long_weekly_system/cut_plan.json --timeline=src/generated/timeline_long.json
npm run render:long -- --script=../work/long_weekly_system/script.md --media-dir=../work/long_weekly_system --timing=../work/long_weekly_system/audio_timing.json --timeline-out=src/generated/timeline_long.json --composition=DeepTutorial16x9 --out=out/long_weekly_system.mp4
npm run qa:sheet -- out/long_weekly_system.mp4 --out=out/qa_long_weekly_system.jpg
ffmpeg -hide_banner -i out/long_weekly_system.mp4 -af volumedetect -f null NUL
```
Verify: `max_volume <= -0.1 dB`, `1920×1080` @ `30 fps`, **zero burned-in spoken captions**, clean rounded screencast bezel + corner PiP host, and clear `RADIAL_ROADMAP` chapter transitions on `out/qa_long_weekly_system.jpg`.

---

## Quick Troubleshooting Matrix

| Symptom | Diagnostic Command | Fix |
|---|---|---|
| `V01` loud BGM failure | `python scripts/preflight_audit.py script.md` | Set `bgm: none` / `bgm_volume: 0.0` (dry voice) OR lower `bgm_volume <= 0.24` (`<= -28 dBFS`). |
| Dead air `> 600 ms` detected | `python scripts/prosody_check.py voice.wav` | Re-run alignment with `--trim-silence` or follow `dead_air_trims` from `cut_planner.py`. |
| Long-Form body decay (`< 1.13/10s`) | `python scripts/cut_planner.py --timing audio_timing.json --format long` | Add zoomed `PIP_SCREENCAST` state changes, `RADIAL_ROADMAP` chapter resets, or `1.15×` punch-ins via `npm run apply:cuts`. |
| Quiet Long-Form vocal (`< -20 LUFS`) | `python scripts/prosody_check.py voice.wav --format long` | Normalize lead voice to `-16` to `-18 LUFS` with limiter true peak `<= -1.0 dBTP`. |
