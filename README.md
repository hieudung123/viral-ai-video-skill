# Viral AI Video Skill

An open, portable **Agent Skill + Pre-Flight Audit CLI Suite + Modular 6-Preset Remotion Library** for planning, auditing, and rendering high-retention, general-audience AI videos in both **Vertical Short-Form (`9:16`, `1080×1920`)** and **Horizontal Long-Form (`16:9`, `1920×1080`)**.

Built for everyday, non-technical AI education—zero developer jargon, zero third-party brand leaks, and zero hardcoded paths.

---

## Architecture

```mermaid
flowchart LR
    A["Raw AI Topic / URL"] --> B["scripts/idea_scorer.py<br/>Cluster + Hook + Proof + Jargon"]
    B --> C["Advisor Brief<br/>6 Presets & 3 Hooks"]
    C --> D["script.md<br/>YAML + Shot Directives"]
    D --> E["scripts/preflight_audit.py<br/>4-Gate Viral Filter (V01-V04)"]
    F["voice.wav / face.mp4"] --> G["scripts/prosody_check.py<br/>Dead Air + WPM + LUFS + Ducking"]
    E --> H["library/ (Remotion 6 Presets)<br/>align -> prepare -> render"]
    G --> H
    H --> I["out/short.mp4 | out/long_16x9.mp4<br/>+ qa_contact_sheet.jpg + Audio QA"]
```

---

## Repository Layout

```text
viral-ai-video-skill/
├── SKILL.md                          # Open Agent Skills entrypoint (Advisor-First workflow)
├── README.md                         # Overview, installation, quickstart & CLI reference
├── LICENSE                           # MIT License
├── references/                       # Progressive-disclosure playbooks
│   ├── SECRET_SAUCE.md               # 4-Gate Viral Filter, 12 Invariants & flop traps
│   ├── ARCHETYPES_AND_PRESETS.md     # 6 Remotion presets, YAML schema & shot directives
│   ├── PROSODY_AND_PACING_GUIDE.md   # WPM curves, pause taxonomy, LUFS & BGM ducking
│   ├── CREATOR_STYLE_MATRIX.md       # 5 anonymized editorial style archetypes
│   ├── IDEA_GENERATION_PLAYBOOK.md   # 6 pillars, cluster multipliers & hook formulas
│   └── QA_CHECKLIST.md               # 4-stage pre-render & post-render QA checklist
├── scripts/                          # Portable Python CLI auditors (zero hardcoded paths)
│   ├── idea_scorer.py                # Topic-cluster, hook, proof & jargon scorer
│   ├── preflight_audit.py            # 4-Gate Viral Filter + pacing/prosody script auditor
│   └── prosody_check.py              # Standalone voice.wav / face.mp4 prosody & LUFS auditor
└── library/                          # Modular Remotion production library
    ├── src/
    │   ├── core/                     # Timeline engine, prosody cuts, safe zones, motion tokens
    │   ├── components/               # TalkingHeadSplit, ScreenDemoSpotlight, KineticCaptionPill, ...
    │   ├── presets/                  # 6 generalized presets (5 Shorts + 1 Long-Form 16:9)
    │   ├── audio/                    # Ducking envelope, Two-Zone mixer, SFX mapper
    │   └── Root.tsx                  # Auto-routing Remotion root
    ├── scripts/                      # Portable align, audit, prepare, render, qa-contact-sheet CLIs
    ├── assets/sfx/                   # Original synthesized royalty-free WAV SFX
    ├── public/fonts/                 # Bundled offline open-source fonts
    └── examples/                     # Original sample scripts (9:16 Short & 16:9 Long-Form)
```

---

## Prerequisites

- **Node.js** `18+` & `npm` (for `library/` Remotion rendering)
- **Python** `3.10+` with `numpy` (and optional `faster-whisper` for `--whisper` word-level alignment)
- **FFmpeg** & **FFprobe** on `PATH` (for audio extraction, LUFS/peak verification, seek-safe proxies, and QA contact sheets)

---

## Installing as an Agent Skill

This repository follows the **Open Agent Skills** specification (`SKILL.md` + `references/` + `scripts/`). Copy or symlink the `viral-ai-video-skill/` directory into your agent's skills folder:

- **Antigravity:** Copy into `~/.gemini/config/skills/viral-ai-video-skill` (global) or `<workspace>/.agents/skills/viral-ai-video-skill` (project).
- **Claude Code:** Copy into `~/.claude/skills/viral-ai-video-skill` (user) or `<repo>/.claude/skills/viral-ai-video-skill` (project).
- **Codex:** Copy into `~/.codex/skills/viral-ai-video-skill` (user) or `<repo>/.agents/skills/viral-ai-video-skill` (project).

Once installed, prompt your agent with any AI topic, tool, or article (e.g., *"Use viral-ai-video-skill to plan and script a 50-second Short on turning voice memos into meeting action items"*).

---

## Cold-Start Quickstart

Commands below use Windows PowerShell 5.1 syntax (replace `\` with `/` on macOS/Linux).

### 1. Score an Idea

```powershell
python scripts/idea_scorer.py `
  --title "Replace 3 paid apps with 1 free AI browser workflow" `
  --cluster tool_tip_build `
  --hook "Stop paying $60 a month for three separate apps when one free browser tool works." `
  --proof "Live side-by-side browser demo"
```

### 2. Run the 4-Gate Viral Pre-Flight Audit

```powershell
python scripts/preflight_audit.py library/examples/short_tool_replace.md
python scripts/preflight_audit.py library/examples/long_deep_tutorial.md
```

### 3. Audit Voice Prosody & Loudness

```powershell
python scripts/prosody_check.py path/to/voice.wav
# Optional: verify BGM ducking delta and exact Whisper WPM curve
python scripts/prosody_check.py path/to/voice.wav --bgm path/to/bgm.wav --whisper --json
```

### 4. Prepare, Render & QA in `library/`

```powershell
Set-Location library
npm install --no-audit --no-fund
npm run prepare          # Compile script.md -> src/generated/timeline.json
npm run render:preview   # Fast 5-second hook preview -> out/preview_5s.mp4
npm run render           # Full 1080x1920 Short -> out/short.mp4
npm run qa:sheet         # Generate 4x3 visual QA sheet -> out/qa_contact_sheet.jpg
```

For `16:9` Long-Form (`1920×1080`, zero burned-in captions, Two-Zone audio):

```powershell
Set-Location library
npm run prepare:long
npm run render:long      # -> out/long_16x9.mp4
npm run qa:sheet -- out/long_16x9.mp4
```

---

## CLI Command Reference

### Python Pre-Flight Suite (`scripts/`)

| Command | Purpose | Key Flags | Exit Codes |
|---|---|---|---|
| `python scripts/idea_scorer.py` | Scores single idea or batch JSON against cluster multipliers, hook length (`<= 16w`), visual proof, and jargon | `--title`, `--cluster`, `--format`, `--hook`, `--proof`, `--input`, `--min-score`, `--json` | `0` pass / `1` reject / `2` error |
| `python scripts/preflight_audit.py <script.md>` | Enforces 4-Gate Viral Filter (`V01–V04`) + prosody/jargon checks | `--timing <audio_timing.json>`, `--strict`, `--json` | `0` pass / `1` gate fail / `2` error |
| `python scripts/prosody_check.py <media>` | Measures dead air (`> 600ms`), breath/beat pauses, segmented WPM, LUFS/RMS/true peak, and BGM ducking | `--bgm <file>`, `--whisper`, `--silence-db`, `--max-dead-air-ms`, `--strict`, `--json` | `0` pass / `1` issue fail / `2` error |

### Remotion Library Scripts (`library/`)

| Command | Purpose |
|---|---|
| `npm run audit` | Runs `scripts/preflight_audit.py` on the target script (supports `VIRAL_VIDEO_PYTHON` env override) |
| `npm run align` | Offline voice/face alignment (`faster_whisper` + word-level DP match) |
| `npm run build-from-face` | 1-command face-to-MP4 pipeline (`--face=examples/face.mp4 --trim-silence --render`) |
| `npm run prepare` / `npm run prepare:long` | Compiles `script.md` into `src/generated/timeline*.json` + seek-safe media proxies |
| `npm run studio` | Launches interactive Remotion Studio |
| `npm run render:preview` | Renders fast 5-second hook preview (`frames 0–150`) to `out/preview_5s.mp4` |
| `npm run render` / `npm run render:long` | Renders full `1080×1920` Short (`out/short.mp4`) or `1920×1080` Long-Form (`out/long_16x9.mp4`) |
| `npm run qa:sheet` | Generates `4×3` visual QA contact sheet (`out/qa_contact_sheet.jpg`) via FFmpeg |

---

## Presets & Documentation

- [SKILL.md](./SKILL.md) — Agent entrypoint and 4-step Advisor-First workflow
- [references/SECRET_SAUCE.md](./references/SECRET_SAUCE.md) — 4-Gate Viral Filter & 12 General Invariants
- [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) — 6 presets (`tool-replace`, `workflow-walkthrough`, `concept-simplifier`, `contrarian-story`, `rapid-tips`, `deep-tutorial-16x9`) & shot directive reference
- [references/PROSODY_AND_PACING_GUIDE.md](./references/PROSODY_AND_PACING_GUIDE.md) — WPM, pause taxonomy, LUFS & BGM ducking guide
- [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md) — Anonymized editorial style archetypes
- [references/IDEA_GENERATION_PLAYBOOK.md](./references/IDEA_GENERATION_PLAYBOOK.md) — 6 pillars, cluster multipliers & hook engineering
- [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) — Pre-render & post-render QA verification

---

## License

MIT — see [LICENSE](./LICENSE).
