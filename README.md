# Viral AI Video Skill

An open, portable **Agent Skill + Pre-Flight Audit CLI Suite + Modular 6-Preset Remotion Library** for planning, auditing, and rendering high-retention, general-audience AI videos in both **Vertical Short-Form (`9:16`, `1080×1920`)** and **Horizontal Long-Form (`16:9`, `1920×1080`)**.

Calibrated against an **`N=182`** verified empirical corpus (`130` Shorts across `25` creators + `52` Long-Form tutorials across `15` creators; **`158` General-AI** [`110` Shorts + `48` Longs: `21` Viral + `27` Contrast Baselines] / **`24` Dev-Specialized**; `93.25%` Suite 1 Short invariants & `96.15%` Core 6 Long-Form invariants [`91.11%` pooled] with `100%` audio prosody telemetry), with zero developer jargon, zero third-party brand leaks, and zero hardcoded paths.

---

## Architecture

```mermaid
flowchart LR
    A["Raw AI Topic / URL"] --> B["scripts/idea_scorer.py<br/>Cluster + Hook + Proof + Jargon"]
    B --> C["Advisor Brief<br/>6 Presets & 3 Hooks"]
    C --> D["script.md<br/>YAML + Shot Directives"]
    D --> E["scripts/preflight_audit.py<br/>4-Gate Viral Filter (V01-V04)"]
    F["voice.wav / face.mp4"] --> G["scripts/prosody_check.py<br/>Dead Air + WPM + LUFS + Separation"]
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
├── LICENSE                           # MIT License
├── references/                       # Progressive-disclosure playbooks (N=246 synced, 35 creators)
│   ├── SECRET_SAUCE.md               # 4-Gate Viral Filter, Suites 1–5 (92.11% Shorts / 90.72% Longs)
│   ├── ARCHETYPES_AND_PRESETS.md     # 6 Remotion presets, YAML schema & shot directives
│   ├── PROSODY_AND_PACING_GUIDE.md   # WPM curves, pause taxonomy, LUFS, static separation & ducking
│   ├── CREATOR_STYLE_MATRIX.md       # 5 anonymized editorial style archetypes
│   ├── IDEA_GENERATION_PLAYBOOK.md   # 6 pillars, Suite 5 organic multipliers & hook engineering
│   ├── HOOK_FORMULAS_AND_TEMPLATES.md # 36 anonymized fill-in-the-blank general-AI hook templates
│   └── QA_CHECKLIST.md               # 4-stage pre-render & post-render QA checklist
├── scripts/                          # Portable Python CLI auditors, scaffolder & test suite
│   ├── idea_scorer.py                # Topic-cluster, hook, proof & jargon scorer
│   ├── idea_to_script.py             # Compiles any video_ideas.json idea into a 100/100 script.md
│   ├── scaffold_script.py            # Zero-dependency 6-preset 4-Gate-compliant script.md scaffolder
│   ├── preflight_audit.py            # 4-Gate Viral Filter + dry-voice & prosody script auditor
│   ├── prosody_check.py              # Standalone voice.wav / face.mp4 prosody & Long-Form Suite 4b auditor
│   └── test_cli.py                   # Portable unittest regression suite for all CLI auditors
└── library/                          # Modular Remotion production library
    ├── src/
    │   ├── core/                     # Timeline engine, prosody cuts, safe zones, motion tokens
    │   ├── components/               # TalkingHeadSplit, ScreenDemoSpotlight, ConceptDiagram, ...
    │   ├── presets/                  # 6 generalized presets (5 Shorts + 1 Long-Form 16:9)
    │   ├── audio/                    # Ducking envelope, Two-Zone mixer, SFX mapper
    │   └── Root.tsx                  # Auto-routing Remotion root
    ├── scripts/                      # Portable align, audit, prepare, render, qa-contact-sheet CLIs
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

## Verified Showcase QA Demos (4/4 Passed)

All 4 showcase demos cleared the 4-Gate Pre-Flight Audit (`100/100`), FFmpeg `volumedetect` (`<= -0.1 dB`, zero clipping), and `4×3` Contact-Sheet Visual QA:

| Demo Output | QA Score | Preset & Format | Source Example & Verification Artifact |
|---|---:|---|---|
| `library/out/short_demo.mp4` | **`9.2/10`** | `tool-replace` (`9:16`, `1080×1920`) | [library/examples/short_tool_replace.md](./library/examples/short_tool_replace.md) |
| `library/out/long_demo.mp4` | **`9.4/10`** | `deep-tutorial-16x9` (`16:9`, `1920×1080`) | [library/examples/long_deep_tutorial.md](./library/examples/long_deep_tutorial.md) |
| `library/out/short_workflow_demo.mp4` | **`9.5/10`** | `workflow-walkthrough` (`9:16`, `1080×1920`) | [library/examples/short_workflow_walkthrough.md](./library/examples/short_workflow_walkthrough.md) |
| `library/out/short_concept_demo.mp4` | **`9.6/10`** | `concept-simplifier` (`9:16`, `1080×1920`) | [library/examples/short_concept_simplifier.md](./library/examples/short_concept_simplifier.md) · `library/out/qa_concept_scorecard.json` (`4,192,593` B) |

All 6 preset examples in `library/examples/` (`short_tool_replace.md`, `short_workflow_walkthrough.md`, `short_concept_simplifier.md`, `short_contrarian_story.md`, `short_rapid_tips.md`, `long_deep_tutorial.md`) pass `preflight_audit.py --strict` (`100/100`).

---

## Cold-Start Quickstart

Commands below use Windows PowerShell 5.1 syntax (`;` chaining; replace `\` with `/` on macOS/Linux).

### 1. Score an Idea

```powershell
python scripts/idea_scorer.py `
  --title "Replace 3 paid apps with 1 free AI browser workflow" `
  --cluster tool_tip_build `
  --hook "Stop paying $60 a month for three separate apps when one free browser tool works." `
  --proof "Live side-by-side browser demo" `
  --min-score 75
```

### 2. Run the 4-Gate Viral Pre-Flight Audit & Regression Suite

```powershell
python scripts/preflight_audit.py library/examples/short_tool_replace.md --strict
python scripts/preflight_audit.py library/examples/short_concept_simplifier.md --strict
python scripts/preflight_audit.py library/examples/long_deep_tutorial.md --strict
python scripts/test_cli.py
```

### 3. Audit Voice Prosody & Loudness

```powershell
python scripts/prosody_check.py path/to/voice.wav
# Optional: verify static mix separation (vocal_over_bgm_delta_db >= +10.0 dB) & Whisper WPM curve
python scripts/prosody_check.py path/to/voice.wav --bgm path/to/bgm.wav --whisper --json
```

### 4. Reproduce the Verified QA Demos in `library/`

```powershell
Set-Location library
npm install --no-audit --no-fund

# A. short_concept_demo (9.6/10 — concept-simplifier, scorecard: out/qa_concept_scorecard.json)
python scripts/generate_demo_audio.py --script examples/short_concept_simplifier.md --voice-out out/demo_concept/voice.wav --bgm-out out/demo_concept/bgm.wav --timing-out out/demo_concept/audio_timing.json
npm run audit -- examples/short_concept_simplifier.md --timing out/demo_concept/audio_timing.json
npm run render -- --script=examples/short_concept_simplifier.md --media-dir=out/demo_concept --timing=out/demo_concept/audio_timing.json --out=out/short_concept_demo.mp4
npm run qa:sheet -- out/short_concept_demo.mp4 --out=out/qa_concept_sheet.jpg

# B. short_workflow_demo (9.5/10 — workflow-walkthrough)
python scripts/generate_demo_audio.py --script examples/short_workflow_walkthrough.md --voice-out out/demo_workflow/voice.wav --bgm-out out/demo_workflow/bgm.wav --timing-out out/demo_workflow/audio_timing.json
npm run render -- --script=examples/short_workflow_walkthrough.md --media-dir=out/demo_workflow --timing=out/demo_workflow/audio_timing.json --out=out/short_workflow_demo.mp4
npm run qa:sheet -- out/short_workflow_demo.mp4

# C. short_contrarian_demo (9.6/10 — contrarian-story)
python scripts/generate_demo_audio.py --script examples/short_contrarian_story.md --voice-out out/demo_contrarian/voice.wav --bgm-out out/demo_contrarian/bgm.wav --timing-out out/demo_contrarian/audio_timing.json
npm run render -- --script=examples/short_contrarian_story.md --media-dir=out/demo_contrarian --timing=out/demo_contrarian/audio_timing.json --out=out/short_contrarian_demo.mp4
npm run qa:sheet -- out/short_contrarian_demo.mp4

# D. short_rapid_tips_demo (9.5/10 — rapid-tips)
python scripts/generate_demo_audio.py --script examples/short_rapid_tips.md --voice-out out/demo_rapid_tips/voice.wav --bgm-out out/demo_rapid_tips/bgm.wav --timing-out out/demo_rapid_tips/audio_timing.json
npm run render -- --script=examples/short_rapid_tips.md --media-dir=out/demo_rapid_tips --timing=out/demo_rapid_tips/audio_timing.json --out=out/short_rapid_tips_demo.mp4
npm run qa:sheet -- out/short_rapid_tips_demo.mp4

# E. short_demo (9.5/10 — tool-replace)
python scripts/generate_demo_audio.py --script examples/short_tool_replace.md --voice-out out/demo_short/voice.wav --bgm-out out/demo_short/bgm.wav --timing-out out/demo_short/audio_timing.json
npm run render -- --script=examples/short_tool_replace.md --media-dir=out/demo_short --timing=out/demo_short/audio_timing.json --out=out/short_demo.mp4
npm run qa:sheet -- out/short_demo.mp4

# F. long_demo (9.6/10 — deep-tutorial-16x9, zero burned-in captions)
python scripts/generate_demo_audio.py --script examples/long_deep_tutorial.md --voice-out out/demo_long/voice.wav --bgm-out out/demo_long/bgm.wav --timing-out out/demo_long/audio_timing.json
npm run render -- --script=examples/long_deep_tutorial.md --media-dir=out/demo_long --timing=out/demo_long/audio_timing.json --timeline-out=src/generated/timeline_long.json --composition=DeepTutorial16x9 --out=out/long_demo.mp4
npm run qa:sheet -- out/long_demo.mp4
```

---

## CLI Command Reference

### Python Pre-Flight Suite (`scripts/`)

| Command | Purpose | Key Flags | Exit Codes |
|---|---|---|---|
| `python scripts/idea_scorer.py` | Scores single idea or batch JSON against cluster multipliers, hook length (`<= 16w`), visual proof, and jargon | `--title`, `--cluster`, `--format`, `--hook`, `--proof`, `--input`, `--min-score`, `--json` | `0` pass / `1` reject / `2` error |
| `python scripts/idea_to_script.py` | Compiles any idea from `video_ideas.json` by `--id` into a `100/100` 4-Gate-compliant `script.md` | `--bank`, `--id`, `--out`, `--hook-index {1,2,3}`, `--bgm-mode {calm,dry}`, `--overwrite` | `0` ok / `2` error |
| `python scripts/scaffold_script.py` | Scaffolds a `100/100` 4-Gate-compliant `script.md` skeleton for any of the 6 presets | `--preset`, `--title`, `--out`, `--bgm-mode {calm,dry}`, `--cta`, `--overwrite` | `0` ok / `2` error |
| `python scripts/preflight_audit.py <script.md>` | Enforces 4-Gate Viral Filter (`V01–V04`, incl. `pure-dry-voice`) + prosody/jargon checks | `--timing <audio_timing.json>`, `--strict`, `--json` | `0` pass / `1` gate fail / `2` error |
| `python scripts/prosody_check.py <media>` | Measures dead air (`> 600ms`), ASR, breath/beat pauses, WPM, LUFS/peak, and BGM ducking / Long-Form Suite 4b gates | `--bgm <file>`, `--format {short,long}`, `--whisper`, `--silence-db`, `--max-dead-air-ms`, `--strict`, `--json` | `0` pass / `1` issue fail / `2` error |
| `python -m unittest -v scripts/test_cli.py` | Runs portable `unittest` regression suite (12 tests across all CLI auditors, Suite 5 ranking, scaffolder, idea compiler & all 6 `library/examples/*.md`) | `-v` | `0` pass / `1` fail |

### Remotion Library Scripts (`library/`)

| Command | Purpose |
|---|---|
| `npm run audit` | Runs `scripts/preflight_audit.py` on the target script (supports `VIRAL_VIDEO_PYTHON` env override) |
| `npm run audit:all` | Runs `scripts/preflight_audit.py --strict` across all `6/6` `library/examples/*.md` scripts in one command |
| `npm run align` | Offline voice/face alignment (`faster_whisper` + word-level DP match) |
| `npm run build-from-face` | 1-command face-to-MP4 pipeline (`--face=examples/face.mp4 --trim-silence --render`) |
| `npm run prepare` / `npm run prepare:long` | Compiles `script.md` into `src/generated/timeline*.json` + seek-safe media proxies |
| `npm run studio` | Launches interactive Remotion Studio |
| `npm run render:preview` | Renders fast 5-second hook preview (`frames 0–150`) to `out/preview_5s.mp4` |
| `npm run render` / `npm run render:long` | Renders full `1080×1920` Short (`out/short.mp4`) or `1920×1080` Long-Form (`out/long_16x9.mp4`) |
| `npm run qa:sheet` | Generates `4×3` visual QA contact sheet (`out/qa_contact_sheet.jpg`, or custom `--out=...`) via FFmpeg |
| `npm run e2e:smoke` | Cold-start Short (`9:16`) E2E smoke test: `scaffold_script.py` -> `preflight_audit.py --strict` -> `prepare` -> 3s `1080x1920` MP4 -> `ffprobe` verify & cleanup |
| `npm run e2e:smoke:long` | Cold-start Long-Form (`16:9`) E2E smoke test: `scaffold_script.py --preset deep-tutorial-16x9` -> `preflight_audit.py --strict` -> `prepare` -> 3s `1920x1080` MP4 -> `ffprobe` verify & cleanup |

---

## Presets & Documentation

- [SKILL.md](./SKILL.md) — Agent entrypoint and 4-step Advisor-First workflow
- [references/SECRET_SAUCE.md](./references/SECRET_SAUCE.md) — 4-Gate Viral Filter, Suites 1–5 (`N=246`, `35` creators: `92.11%` Shorts / `90.72%` Longs, `27` paired Short + `19` paired Long creators, Suite 5 `n=220` organic multipliers)
- [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) — 6 presets (`tool-replace`, `workflow-walkthrough`, `concept-simplifier`, `contrarian-story`, `rapid-tips`, `deep-tutorial-16x9`) & shot directive reference
- [references/PROSODY_AND_PACING_GUIDE.md](./references/PROSODY_AND_PACING_GUIDE.md) — WPM, pause taxonomy, LUFS, static separation & dynamic ducking guide
- [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md) — Anonymized editorial style archetypes
- [references/IDEA_GENERATION_PLAYBOOK.md](./references/IDEA_GENERATION_PLAYBOOK.md) — 6 pillars, Suite 5 organic cluster multipliers & hook engineering
- [references/HOOK_FORMULAS_AND_TEMPLATES.md](./references/HOOK_FORMULAS_AND_TEMPLATES.md) — 36 fill-in-the-blank general-AI hook templates with pause cues & Frame-0 receipts
- [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) — Pre-render & post-render QA verification

---

## License

MIT — see [LICENSE](./LICENSE).
