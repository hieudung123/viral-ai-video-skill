# Viral AI Video Skill

An open, portable **Agent Skill + Pre-Flight Audit CLI Suite + Modular 6-Preset Remotion Library** for planning, auditing, and rendering high-retention, general-audience AI videos in both **Vertical Short-Form (`9:16`, `1080×1920`)** and **Horizontal Long-Form (`16:9`, `1920×1080`)**.

Calibrated against an **`N=349`** verified empirical corpus across **`59` distinct verified creators** (`260` Shorts + `89` Long-Form tutorials; **`324` General-AI** [`239` Shorts across `51` paired creators (`50` non-primary) + `85` Longs across `27` paired creators, `88/89` bimodal] / **`25` Dev-Specialized** [`21`S + `4`L]; `90.97%` [`1511/1661`] Suite 1 Short invariants [`97.87%` viral TTFW, `94/141 = 66.7%` viral dry voice, `>= 2` hook cuts as #1 probabilistic Short differentiator `+11.6 pp`, `GA02` `87.45%` overall captions], `90.66%` [`563/621`] Suite 4 Long-Form invariants [`82/89 = 92.1%` caption-free, `66/85 = 77.6%` pure dry GA Longs], `19/27 = 70.4%` paired Long intro velocity [`1.67` vs `1.00/10s`, `1.48×` ratio] & `18/27 = 66.7%` overall cadence, `n=322` organic Suite 5 multipliers with **`free_tool_hack 4.29x (78.4%)`** across the `59`-creator corpus [`human_story_contrarian` `n=32`; only flop-trap `promo_event` `n=6`], and `100%` [`349/349`] audio prosody & transcript telemetry), with zero developer jargon, zero third-party brand leaks, and zero hardcoded paths.

---

## Architecture

```mermaid
flowchart LR
    A["Raw AI Topic / URL"] --> B["scripts/idea_scorer.py<br/>Cluster + Hook + Proof + Jargon"]
    B --> C["Advisor Brief<br/>6 Presets & 3 Hooks"]
    C --> D["script.md<br/>YAML + Shot Directives"]
    D --> E["scripts/preflight_audit.py<br/>4-Gate Viral Filter (V01-V04)"]
    F["voice.wav / face.mp4"] --> G["scripts/prosody_check.py & cut_planner.py<br/>Dead Air + WPM + LUFS + Sustained Cadence"]
    E --> H["library/ (Remotion 6 Presets)<br/>align -> prepare -> render"]
    G --> H
    H --> I["out/short.mp4 | out/long_16x9.mp4<br/>+ qa_contact_sheet.jpg + Audio QA"]
```

---

## Repository Layout

```text
viral-ai-video-skill/
├── SKILL.md                          # Open Agent Skills entrypoint (Advisor-First workflow)
├── README.md                         # Overview, installation, QA demos & CLI reference
├── CHANGELOG.md                      # Versioned release history (v1.0.0 -> v2.3.0)
├── CONTRIBUTING.md                   # Contributor workflow, QA gates & zero-leak policy
├── LICENSE                           # MIT License
├── references/                       # 25 progressive-disclosure playbooks (N=349 synced, 59 creators)
│   ├── SECRET_SAUCE.md               # 4-Gate Viral Filter, Suites 1–6 (90.97% Shorts / 90.66% Longs)
│   ├── ARCHETYPES_AND_PRESETS.md     # 6 Remotion presets, YAML schema & shot directives
│   ├── PROSODY_AND_PACING_GUIDE.md   # WPM curves, pause taxonomy, bimodal Long cadence (1.48x), LUFS & ducking
│   ├── VOICE_AUDIO_AND_CAMERA_CRAFT.md # -14 LUFS / -1 dBTP mobile vocal chain, SFX restraint, eye-line & lighting craft
│   ├── CREATOR_STYLE_MATRIX.md       # 5 anonymized editorial style archetypes
│   ├── IDEA_GENERATION_PLAYBOOK.md   # 6 pillars, Suite 5 organic multipliers (n=322, 59 creators) & hook engineering
│   ├── HOOK_FORMULAS_AND_TEMPLATES.md # 54 anonymized fill-in-the-blank general-AI hook templates
│   ├── VIRAL_STORYTELLING_AND_HOOK_CRAFT.md # 4-Layer Hook Stack, But/Therefore, Payoff Stacking & N=349 reality check
│   ├── CROSS_PLATFORM_ADAPTATION.md  # Shorts vs. Reels vs. TikTok safe-zone matrix, muted hooks & loop tweaks
│   ├── THUMBNAIL_AND_COVER_DESIGN.md # YouTube 16:9 3-Element Rule & IG Reels 3:4 grid / 9:16 universal cover safe box
│   ├── RETENTION_AND_SHAREABILITY_ENGINEERING.md # 4 DM Share & 2 Save triggers, J/L-cuts & Breathe-and-Hit rhythm
│   ├── DISTRIBUTION_AND_ANALYTICS_LOOP.md # YouTube Shorts Viewed-vs-Swiped, IG Reels Big Three & Trial Reels A/B loop
│   ├── SERIES_AND_BINGE_ARCHITECTURE.md # 10-15s End-Screen Bridge, 1-Long + 4-Short Related-Video funnel & binge sessions
│   ├── LONG_TO_SHORTS_REPURPOSING.md # Zero-Context Rule, 3-Second Hook Trinity & staggered 1-Long -> 5-Shorts workflow
│   ├── WEEKLY_BATCH_PRODUCTION_OS.md # 90-min studio recording block, 1-Long + 4-Short weekly cadence & 3-week buffer OS
│   ├── AB_TESTING_AND_COMMENT_MINING.md # YouTube Test & Compare (Watch Time Share), comment mining & 4 pinned-comment loops
│   ├── SCREEN_DEMO_READABILITY_GUIDE.md # Native framing, 150-200% zoom, clean browser profile & 1.5-2.0s comprehension holds
│   ├── RETENTION_GRAPH_DIAGNOSTICS.md # 5 YouTube Studio retention graph shapes & post-publish CLI/Remotion fixes
│   ├── AUTHENTICITY_AND_ANTI_SLOP_GUIDE.md # Purge AI clichés, Artifacts of Reality & 3-Question Anti-Slop Gate
│   ├── YOUTUBE_SEO_AND_CHAPTERS_GUIDE.md # Above-the-Fold 2-Line Rule, 4 Strict Chapter Rules (00:00, >=3, >=10s) & 3 hashtags
│   ├── LEAD_MAGNET_AND_CTA_PLAYBOOK.md # Retention-safe CTAs (<=3s Short / bridge Long), banned outro guard & lead-magnet design
│   ├── CROSS_PLATFORM_DISTRIBUTION_GUIDE.md # Watermark-free master export & tri-platform Shorts/Reels/TikTok distribution guide
│   ├── PRODUCTION_WORKFLOW_EXAMPLES.md # 2 copy-pasteable zero-to-rendered CLI walkthroughs (9:16 & 16:9)
│   ├── QUICK_REFERENCE_CARD.md       # 1-page printable desk cheat sheet (N=349 / 59-creator budgets & CLI)
│   └── QA_CHECKLIST.md               # 4-stage pre-render & post-render QA checklist
├── scripts/                          # Portable Python CLI auditors, compiler, planner & tests
│   ├── idea_scorer.py                # Topic-cluster, hook, proof & jargon scorer (Suite 5 n=322)
│   ├── idea_filter.py                # Search, filter, rank & export (CSV/MD/JSON) any video_ideas.json bank
│   ├── export_ideas_csv.py           # Exports video_ideas.json to UTF-8-BOM CSV for Notion, Airtable & Google Sheets
│   ├── idea_to_script.py             # Compiles any video_ideas.json idea into a 100/100 script.md
│   ├── scaffold_script.py            # Zero-dependency 6-preset 4-Gate-compliant script.md scaffolder
│   ├── preflight_audit.py            # 4-Gate Viral Filter + dry-voice & sustained-cadence auditor
│   ├── prosody_check.py              # Standalone voice.wav / face.mp4 prosody & cadence auditor
│   ├── cut_planner.py                # Jump-cut trim & sustained Long-Form cadence planner
│   ├── teleprompter_pacer.py         # Studio Teleprompter & Breath-Cue Sheet generator (md/json/html, <=22w runs)
│   ├── batch_audit.py                # Batch auditor for directories of script.md files or ideas JSON banks
│   ├── safe_zone_check.py            # Audits Remotion timeline.json against Shorts, Reels & TikTok UI safe zones
│   ├── packaging_scorer.py           # CCN + Confirm-the-Click Title/Hook A/B packaging scorer
│   ├── hook_ab_matrix.py             # Generates & scores 5-Angle Hook A/B Test Matrix (<= 16w, You > I, Trial Reels)
│   ├── retention_diagnose.py         # Flags flat retention-drop spans, missing mid-rehooks & Share/Save readiness
│   ├── retention_graph_coach.py      # Diagnoses YouTube Studio retention graph shapes & outputs CLI/Remotion fixes
│   ├── authenticity_audit.py         # Scans script.md for AI-slop clichés & verifies human specificity / proof receipts
│   ├── full_check.py                 # Unified 4-pillar 100-pt Launch Gatekeeper (Pre-Flight + Packaging + Retention + Anti-Slop + Safe-Zone)
│   ├── export_production_pack.py     # Exports ready-to-film folder (script.md, shot_list.md, cover_brief.md, commands.ps1)
│   ├── normalize_audio.py            # Offline ffmpeg EBU R128 loudness measurer & two-pass -14 LUFS / -1 dBTP normalizer
│   ├── script_to_captions_srt.py     # Converts script.md (+ optional timing JSON) into punchy <= 3w/cue .srt & .vtt captions
│   ├── youtube_metadata_gen.py       # Generates YouTube SEO description, >=10s timestamped chapters, 3 hashtags & pinned comment
│   ├── cta_architect.py              # Audits banned early-exit outros/timing & generates 4 retention-safe CTA variants
│   ├── crosspost_pack.py             # Generates 3-platform cross-posting kit (YouTube Shorts, Instagram Reels, TikTok)
│   ├── series_planner.py             # Generates 5-part binge series plan (1 Anchor Long + 4 Feeder Shorts + Watch-Next bridges)
│   ├── repurpose_long_to_shorts.py   # Extracts up to 4-5 standalone preflight-passing Shorts + staggered release schedule
│   ├── weekly_sprint_planner.py      # Generates balanced 1-Long + 4-Short weekly sprint, 90-min studio checklist & friction log
│   ├── broll_shotlist_gen.py         # Groups script.md into A-Roll camera takes, B-Roll screen captures, J/L-cut & SFX runbook
│   ├── ab_test_logger.py             # Logs YouTube Test & Compare / IG Trial Reels A/B results, lift & packaging takeaways
│   ├── comment_miner.py              # Mines exported .txt/.csv/.json comments into next-video seeds & Wave 9 pinned loops
│   ├── screen_demo_audit.py          # Audits raw screen recordings via ffprobe (1080p, FPS, orientation) + 6-point checklist
│   ├── doctor.py                     # 1-command cold-start health checker (Python, ffmpeg, Node/npm, CLIs & smoke check)
│   ├── pipeline.py                   # Master subcommand dispatcher for all 31 CLI tools (`python scripts/pipeline.py --list`)
│   └── test_cli.py                   # Portable unittest regression suite for all CLI tools
└── library/                          # Modular Remotion production library
    ├── src/
    │   ├── core/                     # Timeline engine, prosody cuts, safe zones, motion tokens
    │   ├── components/               # TalkingHeadSplit, ScreenDemoSpotlight, ConceptDiagram, ...
    │   ├── presets/                  # 6 generalized presets (5 Shorts + 1 Long-Form 16:9)
    │   ├── audio/                    # Ducking envelope, Two-Zone mixer, SFX mapper
    │   └── Root.tsx                  # Auto-routing Remotion root
    ├── scripts/                      # Portable align, audit, audit-all, prepare, render, e2e smoke CLIs
    ├── assets/sfx/                   # Original synthesized royalty-free WAV SFX
    ├── public/fonts/                 # Bundled offline open-source fonts
    └── examples/                     # 6 verified example scripts covering all 6 presets
```

---

## Prerequisites

- **Node.js** `18+` & `npm` (for `library/` Remotion rendering)
- **Python** `3.10+` with `numpy` (plus `edge-tts` for demo audio generation, and optional `faster-whisper` for `--whisper` word-level alignment)
- **FFmpeg** & **FFprobe** on `PATH` (for audio extraction, LUFS/peak verification, seek-safe proxies, and QA contact sheets)

---

## Installing as an Agent Skill

This repository follows the **Open Agent Skills** specification (`SKILL.md` + `references/` + `scripts/`). Copy or symlink the `viral-ai-video-skill/` directory into your agent's skills folder:

- **Antigravity:** Copy into `~/.gemini/config/skills/viral-ai-video-skill` (global) or `<workspace>/.agents/skills/viral-ai-video-skill` (project).
- **Claude Code:** Copy into `~/.claude/skills/viral-ai-video-skill` (user) or `<repo>/.claude/skills/viral-ai-video-skill` (project).
- **Codex:** Copy into `~/.codex/skills/viral-ai-video-skill` (user) or `<repo>/.agents/skills/viral-ai-video-skill` (project).

Once installed, prompt your agent with any AI topic, tool, or article (e.g., *"Use viral-ai-video-skill to plan and script a 50-second Short on turning voice memos into meeting action items"*).

---

## Verified Showcase QA Demos (6/6 Passed — `9.5–9.6/10`)

All `6` preset showcase demos cleared the 4-Gate Pre-Flight Audit (`100/100`), FFmpeg `volumedetect` (`<= -0.1 dB`, zero clipping), `prosody_check.py`, and `4×3` Contact-Sheet Visual QA:

| Demo Output | QA Score | Preset & Format | Source Example & Verification Artifact |
|---|---:|---|---|
| `library/out/short_concept_demo.mp4` | **`9.6/10`** | `concept-simplifier` (`9:16`, `1080×1920`) | [library/examples/short_concept_simplifier.md](./library/examples/short_concept_simplifier.md) · `library/out/qa_concept_scorecard.json` (`4,192,593` B) |
| `library/out/short_contrarian_demo.mp4` | **`9.6/10`** | `contrarian-story` (`9:16`, `1080×1920`) | [library/examples/short_contrarian_story.md](./library/examples/short_contrarian_story.md) (`3,701,944` B) |
| `library/out/long_demo.mp4` | **`9.6/10`** | `deep-tutorial-16x9` (`16:9`, `1920×1080`) | [library/examples/long_deep_tutorial.md](./library/examples/long_deep_tutorial.md) (`4,149,849` B) |
| `library/out/short_workflow_demo.mp4` | **`9.5/10`** | `workflow-walkthrough` (`9:16`, `1080×1920`) | [library/examples/short_workflow_walkthrough.md](./library/examples/short_workflow_walkthrough.md) (`3,673,539` B) |
| `library/out/short_rapid_tips_demo.mp4` | **`9.5/10`** | `rapid-tips` (`9:16`, `1080×1920`) | [library/examples/short_rapid_tips.md](./library/examples/short_rapid_tips.md) (`3,544,553` B) |
| `library/out/short_demo.mp4` | **`9.5/10`** | `tool-replace` (`9:16`, `1080×1920`) | [library/examples/short_tool_replace.md](./library/examples/short_tool_replace.md) (`3,645,638` B) |

All `6/6` preset examples in `library/examples/` pass `preflight_audit.py --strict` (`100/100`) and `npm run audit:all`.

---

## Cold-Start Quickstart

Commands below use Windows PowerShell 5.1 syntax (`;` chaining; replace `\` with `/` on macOS/Linux).

### 0. Run the 1-Command Cold-Start Health Check & Unified CLI Directory

```powershell
python scripts/pipeline.py --list
python scripts/doctor.py
```

### 1. Score an Idea & Compile or Scaffold a Script

```powershell
python scripts/idea_scorer.py `
  --title "Replace 3 paid apps with 1 free AI browser workflow" `
  --cluster free_tool_hack `
  --hook "Stop paying $60 a month for three separate apps when one free browser tool works." `
  --proof "Live side-by-side browser demo" `
  --min-score 75
python scripts/scaffold_script.py --preset tool-replace --title "Replace 3 Paid Apps" --bgm-mode calm --out path/to/script.md
python scripts/idea_to_script.py --bank path/to/video_ideas.json --id EP-01 --hook-index 1 --out path/to/script.md
```

### 2. Run the 4-Gate Viral Pre-Flight Audit & Regression Suite

```powershell
python scripts/preflight_audit.py library/examples/short_tool_replace.md --strict
python scripts/preflight_audit.py library/examples/short_concept_simplifier.md --strict
python scripts/preflight_audit.py library/examples/long_deep_tutorial.md --strict
python scripts/test_cli.py -v
```

### 3. Audit Voice Prosody, Mix Separation & Sustained Cut Cadence

```powershell
python scripts/prosody_check.py path/to/voice.wav
# Static mix separation (vocal_over_bgm_delta_db >= +10.0 dB) & Whisper WPM curve:
python scripts/prosody_check.py path/to/voice.wav --bgm path/to/bgm.wav --whisper --json
# Long-Form bimodal cadence & loudness audit (1.7-4.5/10s intro -> 1.1-2.0/10s body):
python scripts/prosody_check.py path/to/voice.wav --format long --timing path/to/audio_timing.json
python scripts/cut_planner.py --timing path/to/audio_timing.json --format long --strict
```

### 4. Reproduce the Verified QA Demos & Smoke Tests in `library/`

```powershell
Set-Location library
npm install --no-audit --no-fund
npm run audit:all
npm run e2e:smoke
npm run e2e:smoke:long

# A. short_concept_demo (9.6/10 — concept-simplifier, scorecard: out/qa_concept_scorecard.json)
python scripts/generate_demo_audio.py --script examples/short_concept_simplifier.md --voice-out out/demo_concept/voice.wav --bgm-out out/demo_concept/bgm.wav --timing-out out/demo_concept/audio_timing.json
npm run audit -- examples/short_concept_simplifier.md --timing out/demo_concept/audio_timing.json
npm run render -- --script=examples/short_concept_simplifier.md --media-dir=out/demo_concept --timing=out/demo_concept/audio_timing.json --out=out/short_concept_demo.mp4
npm run qa:sheet -- out/short_concept_demo.mp4 --out=out/qa_concept_sheet.jpg

# B. short_contrarian_demo (9.6/10 — contrarian-story)
python scripts/generate_demo_audio.py --script examples/short_contrarian_story.md --voice-out out/demo_contrarian/voice.wav --bgm-out out/demo_contrarian/bgm.wav --timing-out out/demo_contrarian/audio_timing.json
npm run render -- --script=examples/short_contrarian_story.md --media-dir=out/demo_contrarian --timing=out/demo_contrarian/audio_timing.json --out=out/short_contrarian_demo.mp4
npm run qa:sheet -- out/short_contrarian_demo.mp4

# C. long_demo (9.6/10 — deep-tutorial-16x9, zero burned-in captions)
python scripts/generate_demo_audio.py --script examples/long_deep_tutorial.md --voice-out out/demo_long/voice.wav --bgm-out out/demo_long/bgm.wav --timing-out out/demo_long/audio_timing.json
npm run render -- --script=examples/long_deep_tutorial.md --media-dir=out/demo_long --timing=out/demo_long/audio_timing.json --timeline-out=src/generated/timeline_long.json --composition=DeepTutorial16x9 --out=out/long_demo.mp4
npm run qa:sheet -- out/long_demo.mp4

# D. short_workflow_demo (9.5/10 — workflow-walkthrough)
python scripts/generate_demo_audio.py --script examples/short_workflow_walkthrough.md --voice-out out/demo_workflow/voice.wav --bgm-out out/demo_workflow/bgm.wav --timing-out out/demo_workflow/audio_timing.json
npm run render -- --script=examples/short_workflow_walkthrough.md --media-dir=out/demo_workflow --timing=out/demo_workflow/audio_timing.json --out=out/short_workflow_demo.mp4
npm run qa:sheet -- out/short_workflow_demo.mp4

# E. short_rapid_tips_demo (9.5/10 — rapid-tips)
python scripts/generate_demo_audio.py --script examples/short_rapid_tips.md --voice-out out/demo_rapid_tips/voice.wav --bgm-out out/demo_rapid_tips/bgm.wav --timing-out out/demo_rapid_tips/audio_timing.json
npm run render -- --script=examples/short_rapid_tips.md --media-dir=out/demo_rapid_tips --timing=out/demo_rapid_tips/audio_timing.json --out=out/short_rapid_tips_demo.mp4
npm run qa:sheet -- out/short_rapid_tips_demo.mp4

# F. short_demo (9.5/10 — tool-replace)
python scripts/generate_demo_audio.py --script examples/short_tool_replace.md --voice-out out/demo_short/voice.wav --bgm-out out/demo_short/bgm.wav --timing-out out/demo_short/audio_timing.json
npm run render -- --script=examples/short_tool_replace.md --media-dir=out/demo_short --timing=out/demo_short/audio_timing.json --out=out/short_demo.mp4
npm run qa:sheet -- out/short_demo.mp4
```

---

## CLI Command Reference

### Python Pre-Flight Suite (`scripts/`)

| Command | Purpose | Key Flags | Exit Codes |
|---|---|---|---|
| `python scripts/idea_scorer.py` | Scores single idea or batch JSON against Suite 5 multipliers (`n=322`, `59` creators), hook length (`<= 16w`), proof & jargon | `--title`, `--cluster`, `--format`, `--hook`, `--proof`, `--input`, `--min-score`, `--json` | `0` pass / `1` reject / `2` error |
| `python scripts/idea_filter.py` | Searches, filters, ranks, and exports ideas from any `video_ideas.json` bank (BOM-safe) | `--bank`, `--query`, `--pillar`, `--format`, `--preset`, `--cluster`, `--min-score`, `--top`, `--export-csv`, `--export-md`, `--json` | `0` matches / `1` none / `2` error |
| `python scripts/export_ideas_csv.py` | Exports any `video_ideas.json` bank to a clean UTF-8-BOM CSV for 1-click import into Notion, Airtable, or Google Sheets | `--in`, `--pillar`, `--format {short,long}`, `--preset`, `--limit`, `--out`, `--json` | `0` ok / `1` empty / `2` error |
| `python scripts/idea_to_script.py` | Compiles any idea from `video_ideas.json` by `--id` into a `100/100` 4-Gate-compliant `script.md` | `--bank`, `--id`, `--out`, `--hook-index {1,2,3}`, `--bgm-mode {calm,dry}`, `--overwrite` | `0` ok / `2` error |
| `python scripts/scaffold_script.py` | Scaffolds a `100/100` 4-Gate-compliant `script.md` skeleton for any of the 6 presets | `--preset`, `--title`, `--out`, `--bgm-mode {calm,dry}`, `--cta`, `--overwrite` | `0` ok / `2` error |
| `python scripts/preflight_audit.py <script.md>` | Enforces 4-Gate Viral Filter (`V01–V04`) + Storytelling Craft Gates (`S01` FKGL, `S02` But/Therefore, `S03` 3-Layer Hook) + Long bimodal cadence | `--timing <audio_timing.json>`, `--strict`, `--json` | `0` pass / `1` gate fail / `2` error |
| `python scripts/prosody_check.py <media>` | Measures dead air (`> 600ms`), ASR, breath/beat pauses, WPM, LUFS/peak, BGM mix/ducking & optional `--timing` Long cadence | `--bgm <file>`, `--timing <json>`, `--format {short,long}`, `--whisper`, `--strict`, `--json` | `0` pass / `1` issue fail / `2` error |
| `python scripts/cut_planner.py` | Generates dead-air trim & punch-in plan; enforces `>= 2` hook cuts & Long bimodal cadence (`>= 1.40/10s`, `>= 1.67` intro, `>= 1.13` body) | `--timing <json>` / `--srt <file>`, `--format {short,long}`, `--strict`, `--json`, `--out` | `0` pass / `1` warning / `2` error |
| `python scripts/teleprompter_pacer.py <script.md>` | Generates a Studio Teleprompter & Breath-Cue Sheet (`0:00.0` launch guard, `[PAUSE 350ms]`/`[BREATHE]`, `<=22w` runs, beat WPM shifts, `[CUT]`/`[ZOOM 115%]`, `You vs I` opener check) | `--format {md,json,html}`, `--wpm`, `--max-breath-words`, `--out`, `--strict`, `--json` | `0` ok / `1` strict flag / `2` error |
| `python scripts/batch_audit.py` | Batch-audits a directory of `*.md` scripts OR an ideas JSON bank, ranking by score & Suite 5 multiplier | `--scripts-dir <dir>` / `--ideas-json <file>`, `--min-score`, `--strict`, `--json`, `--out` | `0` all pass / `1` fail / `2` error |
| `python scripts/safe_zone_check.py <timeline.json>` | Audits Remotion `timeline.json` captions, overlays & card bounds against Shorts, Reels, and TikTok UI exclusion zones | `--platform {all,shorts,reels,tiktok}`, `--strict`, `--json` | `0` pass / `1` violation / `2` error |
| `python scripts/packaging_scorer.py` | Scores & A/B ranks Title + Hook (+ Overlay) variants on CCN fit, Confirm-the-Click alignment & Suite 6 craft | `--title`, `--hook`, `--overlay`, `--variant`, `--compare <json>`, `--min-score`, `--strict`, `--json` | `0` pass / `1` fail / `2` error |
| `python scripts/hook_ab_matrix.py` | Generates & scores a 5-Angle Hook A/B Test Matrix (Curiosity, Contrarian, Before/After, Proof Receipt, Cold Trial-Reel) enforcing `<= 16w` & `You > I` | `--topic`, `--idea-json`, `--idea-id`, `--format {md,json}`, `--out` | `0` ok / `2` error |
| `python scripts/retention_diagnose.py <script.md>` | Flags flat retention spans (`>12s` S / `>45s` L), missing mid-video re-hooks & scores DM Share/Save utility readiness | `--timing <json>`, `--strict`, `--json` | `0` pass / `1` risks / `2` error |
| `python scripts/retention_graph_coach.py` | Diagnoses YouTube Studio retention checkpoints (`Intro Drop`, `Dip`, `Spike`, `Plateau`, `Outro Cliff`) & outputs CLI/Remotion fixes | `--format {short,long}`, `--sec3`, `--sec30`, `--mid`, `--end`, `--spike-at`, `--format-out {md,json}`, `--out` | `0` ok / `2` error |
| `python scripts/authenticity_audit.py <script.md>` | Scans `script.md` for AI-slop clichés, verifies concrete human specificity/proof receipts & outputs plain-English rewrites | `--min-score`, `--strict`, `--json` | `0` clean / `1` slop risk / `2` error |
| `python scripts/full_check.py <script.md>` | Unified 4-pillar 100-pt Launch Readiness Gatekeeper combining Pre-Flight (`V01–V04` + `S01–S03`), Packaging, Retention, Anti-Slop Authenticity & optional Safe-Zone | `--timing <json>`, `--safe-zone <timeline.json>`, `--platform`, `--title`, `--hook`, `--overlay`, `--min-score`, `--strict`, `--json` | `0` ready / `1` not ready / `2` error |
| `python scripts/export_production_pack.py` | Exports ready-to-film folder (`script.md` passing `full_check --strict`, `shot_list.md`, `cover_brief.md`, `commands.ps1`) | `--title`, `--preset`, `--format`, `--idea-json`, `--idea-id`, `--out-dir`, `--overwrite`, `--json` | `0` ok / `2` error |
| `python scripts/normalize_audio.py <media>` | Measures EBU R128 LUFS/LRA/True Peak & optionally applies two-pass `loudnorm` to `-14.0 LUFS / -1.0 dBTP` via `ffmpeg` | `--measure-only`, `--apply`, `--out <path>`, `--target-lufs`, `--target-tp`, `--json` | `0` pass / `1` out-of-spec / `2` error |
| `python scripts/script_to_captions_srt.py <script.md>` | Converts any `script.md` (+ optional timing JSON or `--wpm`) into punchy `.srt` / `.vtt` closed captions for native silent-scroll accessibility | `--timing <json>`, `--wpm`, `--format {srt,vtt,both}`, `--max-words-per-cue`, `--out-dir`, `--json` | `0` ok / `2` error |
| `python scripts/youtube_metadata_gen.py <script.md>` | Generates YouTube Studio-ready Above-the-Fold 2-Line Description, Resource Block, `00:00` `>=10s` Chapters, 3 hashtags & Wave 9 Pinned Comment | `--timing <json>`, `--wpm`, `--format {md,json}`, `--out` | `0` ok / `2` error |
| `python scripts/cta_architect.py` | Audits `script.md` for banned early-exit outro phrases & CTA timing (`<= 3s` Short / bridge-only Long) and outputs 4 retention-safe CTA variants | `--script`, `--format {short,long}`, `--goal {subscribers,saves,shares,email}`, `--topic`, `--resource`, `--json`, `--out` | `0` pass / `1` fail / `2` error |
| `python scripts/crosspost_pack.py` | Generates a ready-to-publish 3-platform cross-posting kit (YouTube Shorts, Instagram Reels, TikTok) with watermark-free checklist, safe zones & cover crops | `--script`, `--topic`, `--format {short,long}`, `--json`, `--out` | `0` ok / `2` error |
| `python scripts/series_planner.py` | Generates a 5-part binge series plan (1 Anchor `16:9` Long + 4 Feeder `9:16` Shorts + Related-Video & Watch-Next bridges) | `--pillar`, `--theme`, `--idea-json`, `--format {md,json}`, `--out` | `0` ok / `2` error |
| `python scripts/repurpose_long_to_shorts.py` | Extracts up to 4–5 standalone preflight-passing `9:16` Short scripts + staggered 2-week schedule from a Long-Form `script.md` | `--in <long.md>`, `--clips 1-5`, `--out-dir`, `--bgm-mode {calm,dry}`, `--json` | `0` pass / `1` fail / `2` error |
| `python scripts/weekly_sprint_planner.py` | Generates a balanced 1-Long + 4-High-Lift-Shorts weekly sprint, 90-min studio checklist, Mon–Sun calendar & 3-column friction log | `--idea-json`, `--theme`, `--week-start`, `--format {md,json}`, `--out` | `0` ok / `2` error |
| `python scripts/broll_shotlist_gen.py <script.md>` | Groups any `script.md` into batch-filming A-Roll camera takes, B-Roll screen states, J/L-cut cues & SFX edit runbook | `--format {md,json}`, `--out` | `0` ok / `2` error |
| `python scripts/ab_test_logger.py` | Logs YouTube Test & Compare (Watch Time Share %) or IG Trial Reels A/B results into JSON ledger & exports lift/takeaways | `--ledger`, `--log`, `--report`, `--platform`, `--title`, `--variant`, `--takeaway`, `--format {md,json}`, `--out` | `0` ok / `2` error |
| `python scripts/comment_miner.py` | Mines exported `.txt`/`.csv`/`.json` comments for Repeated Questions, Beginner Gaps & Tool Debates + Wave 9 Pinned Loops A–D | `--in <file>`, `--format {md,json}`, `--out` | `0` ok / `2` error |
| `python scripts/screen_demo_audit.py` | Audits raw screen recordings via `ffprobe` (`>= 1080p`, orientation, `>= 30 fps`, bitrate) + 6-Point Mobile Readability Checklist | `--in <video>`, `--format {short,long}`, `--json` | `0` pass / `1` fail / `2` error |
| `python scripts/doctor.py` | Cold-start environment & repo health checker (Python, `ffmpeg`, Node/npm, `library/node_modules`, all CLI `--help` & `full_check` smoke test) | `--strict`, `--json` | `0` healthy / `1` issues |
| `python scripts/pipeline.py <cmd>` | Single unified Master Subcommand Dispatcher for all 31 CLI tools (`doctor`, `full-check`, `prompter`, `anti-slop`, `yt-meta`, `cta`, `crosspost`, `graph-coach`, `export-csv`, `pack`, etc.) | `--list`, `--json`, `<subcmd> [args...]` | subcmd exit / `2` unknown |
| `python scripts/test_cli.py -v` | Runs portable `unittest` regression suite across all CLI auditors, Suite 5 ranking, scaffolder, compiler, cut planner, batch auditor & all 6 `library/examples/*.md` | `-v` | `0` pass / `1` fail |

### Remotion Library Scripts (`library/`)

| Command | Purpose |
|---|---|
| `npm run audit` | Runs `scripts/preflight_audit.py` on the target script (supports `VIRAL_VIDEO_PYTHON` env override) |
| `npm run audit:all` | Runs `scripts/preflight_audit.py --strict` across all `6/6` `library/examples/*.md` scripts in one command |
| `npm run align` | Offline voice/face alignment (`faster_whisper` + word-level DP match) |
| `npm run build-from-face` | 1-command face-to-MP4 pipeline (`--face=examples/face.mp4 --trim-silence --render`) |
| `npm run prepare` / `npm run prepare:long` | Compiles `script.md` into `src/generated/timeline*.json` + seek-safe media proxies |
| `npm run apply:cuts` | Injects `cut_planner.py --json` `punchInMarkers` (live `punchInSpringScale`, verified `9.6/10` Short & `9.7/10` Long QA) & `deadAirTrims` into `src/generated/timeline*.json` |
| `npm run qa:suite` | Runs full 5-check library QA suite (`tsc --noEmit`, `audit:all`, `apply:cuts smoke`, `e2e:smoke`, `e2e:smoke:long`) with clean restore |
| `npm run studio` | Launches interactive Remotion Studio |
| `npm run render:preview` | Renders fast 5-second hook preview (`frames 0–150`) to `out/preview_5s.mp4` |
| `npm run render` / `npm run render:long` | Renders full `1080×1920` Short (`out/short.mp4`) or `1920×1080` Long-Form (`out/long_16x9.mp4`) |
| `npm run qa:sheet` | Generates `4×3` visual QA contact sheet (`out/qa_contact_sheet.jpg`, or custom `--out=...`) via FFmpeg |
| `npm run e2e:smoke` | Cold-start Short (`9:16`) E2E smoke test: `scaffold_script.py` -> `preflight_audit.py --strict` -> `prepare` -> 3s `1080x1920` MP4 -> `ffprobe` verify & cleanup |
| `npm run e2e:smoke:long` | Cold-start Long-Form (`16:9`) E2E smoke test: `scaffold_script.py --preset deep-tutorial-16x9` -> `preflight_audit.py --strict` -> `prepare` -> 3s `1920x1080` MP4 -> `ffprobe` verify & cleanup |

---

## Presets & Documentation

- [SKILL.md](./SKILL.md) — Agent entrypoint and 4-step Advisor-First workflow
- [references/SECRET_SAUCE.md](./references/SECRET_SAUCE.md) — 4-Gate Viral Filter, Suites 1–6 (`N=349` across `59` distinct creators: `90.97%` Shorts / `90.66%` Longs, `27` paired Long creators, Suite 5 `n=322`)
- [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) — 6 presets (`tool-replace`, `workflow-walkthrough`, `concept-simplifier`, `contrarian-story`, `rapid-tips`, `deep-tutorial-16x9`) & shot directive reference
- [references/PROSODY_AND_PACING_GUIDE.md](./references/PROSODY_AND_PACING_GUIDE.md) — WPM, pause taxonomy, sustained Long-Form cut cadence, LUFS, static separation & dynamic ducking guide
- [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md) — Anonymized editorial style archetypes
- [references/IDEA_GENERATION_PLAYBOOK.md](./references/IDEA_GENERATION_PLAYBOOK.md) — 6 pillars, Suite 5 organic cluster multipliers & hook engineering
- [references/HOOK_FORMULAS_AND_TEMPLATES.md](./references/HOOK_FORMULAS_AND_TEMPLATES.md) — 54 fill-in-the-blank general-AI hook templates (incl. 4-layer synchronized hooks, time-bound stakes, & interactive proof overlays)
- [references/VIRAL_STORYTELLING_AND_HOOK_CRAFT.md](./references/VIRAL_STORYTELLING_AND_HOOK_CRAFT.md) — 4-Layer Synchronized Hook Stack, But/Therefore causal storytelling, CCN & Payoff Stacking, and `N=349` Confirmed vs. Adapted vs. Myth-Busted reality check
- [references/CROSS_PLATFORM_ADAPTATION.md](./references/CROSS_PLATFORM_ADAPTATION.md) — Exact pixel & percentage UI exclusion matrix for YouTube Shorts, Instagram Reels, and TikTok (`1080×1920`), muted-autoplay hooks, and loop/CTA tweaks
- [references/RETENTION_AND_SHAREABILITY_ENGINEERING.md](./references/RETENTION_AND_SHAREABILITY_ENGINEERING.md) — 4 DM Share triggers, 2 Save triggers, J-Cut/L-Cut overlap rules, Breathe-and-Hit rhythm, and pre-filming retention diagnostics
- [references/YOUTUBE_SEO_AND_CHAPTERS_GUIDE.md](./references/YOUTUBE_SEO_AND_CHAPTERS_GUIDE.md) — Above-the-Fold 2-Line Description Rule, 4 Strict Chapter Rules (`00:00` start, `>=3` chapters, `>=10s` floor), 3-hashtag cap, and Wave 9 Pinned Comment blueprint
- [references/LEAD_MAGNET_AND_CTA_PLAYBOOK.md](./references/LEAD_MAGNET_AND_CTA_PLAYBOOK.md) — Retention-safe CTA architectures (Seamless Loop, Pinned-Comment Resource, Comment-Keyword Trigger, End-Screen Binge Bridge) & lead-magnet conversion guardrails
- [references/CROSS_PLATFORM_DISTRIBUTION_GUIDE.md](./references/CROSS_PLATFORM_DISTRIBUTION_GUIDE.md) — Watermark-free master export, tri-platform `1080×1920` safe-zone envelope, and YouTube Shorts / Instagram Reels / TikTok cross-posting workflow
- [references/PRODUCTION_WORKFLOW_EXAMPLES.md](./references/PRODUCTION_WORKFLOW_EXAMPLES.md) — Complete zero-to-rendered CLI walkthroughs for a 45s `9:16` Short & 10-min `16:9` Long-Form tutorial
- [references/QUICK_REFERENCE_CARD.md](./references/QUICK_REFERENCE_CARD.md) — 1-page printable desk cheat sheet contrasting Shorts (`9:16`) vs. Long-Form (`16:9`) `N=349` (`59`-creator) numeric budgets & top 8 CLI one-liners
- [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) — Pre-render & post-render QA verification

---

## License & Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) for local QA gates and zero-leak standards, [CHANGELOG.md](./CHANGELOG.md) for release history, and [LICENSE](./LICENSE) for MIT License terms.

MIT — see [LICENSE](./LICENSE).
