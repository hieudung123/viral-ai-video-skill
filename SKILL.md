---
name: viral-ai-video-skill
description: >-
  Advisor-first topic strategist, 4-Gate viral pre-flight & prosody auditor,
  and modular 6-preset Remotion production library for general-audience AI
  Short-Form (9:16) and Long-Form (16:9) videos. Evaluates raw AI topics,
  scores ideas against empirical topic-cluster multipliers and plain-English
  accessibility rules, enforces the 4-Gate Viral Filter and voice prosody
  standards, and builds ready-to-render Remotion scripts with offline voice
  alignment and visual/audio QA verification.
---

# Viral AI Video Skill

Use this skill whenever the user brings an AI topic, tool, workflow, article, or news item and wants to ideate, score, script, audit, or render a high-retention general-audience video (`9:16` Short or `16:9` Long-Form).

**Core Operating Rule:** Unless the user explicitly says *"skip advice and render directly"*, always follow the **Advisor-First Workflow** below—diagnose the topic, enforce the 4-Gate Viral Pre-Flight Filter, and present 3 sharp hook options before drafting or rendering.

---

## Progressive Disclosure References

Load only the reference file needed for the active step:

| Phase | Reference | What It Covers |
|---|---|---|
| Idea & Hooks | [references/IDEA_GENERATION_PLAYBOOK.md](./references/IDEA_GENERATION_PLAYBOOK.md) | 6 general-AI pillars, 5 topic-cluster multipliers, hybrid hook formulas, plain-English jargon translations |
| Viral Laws | [references/SECRET_SAUCE.md](./references/SECRET_SAUCE.md) | 4-Gate Viral Pre-Flight Filter (`V01–V04`), 12 General Invariants (`G01–G12`), retention drivers, fatal flop traps |
| Presets & Directives | [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) | 6 Remotion presets, YAML frontmatter schema, all `library/` shot directives & SFX, Short/Long structural blueprints |
| Editorial Styles | [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md) | 5 anonymized editorial archetypes (visual grammar, caption zones, pacing, CTA, BGM posture) |
| Voice & Pacing | [references/PROSODY_AND_PACING_GUIDE.md](./references/PROSODY_AND_PACING_GUIDE.md) | WPM bands, pause taxonomy (`> 600 ms` dead-air ban), cut cadence, vocal LUFS & BGM ducking delta |
| Final Verification | [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) | 4-stage Pre-Flight, Prosody, Post-Render Audio (`volumedetect`/`ebur128`), and Contact-Sheet Visual QA |

---

## Advisor-First 4-Step Workflow

### Step 1 — Topic Intake, 5-Axis Diagnosis & Idea Scoring

Evaluate the user's topic across 5 axes:
1. **Plain-English Clarity:** Translate any developer jargon (`RAG`, `LoRA`, `CUDA`, `MCP`, `Docker`, `API key`) into everyday user outcomes (hours saved, subscriptions replaced, concrete output).
2. **Frame-0 Visual Proof Receipt:** Identify what tangible proof appears on screen at `0:00–0:03` (live browser demo, before/after output, side-by-side comparison, primary headline).
3. **Format Fit:** `9:16` Short (`42–60 s`) for single-payoff tools, tips, myths, or analogies; `16:9` Long-Form (`10–18 min`) for multi-step workflows with a copyable template.
4. **Topic Cluster Routing:** Classify into `tool_tip_build` (`4.54x` median), `human_story_scifi` (`3.80x+` ceiling), `tech_drama_warning` (`2.88x` high floor), `model_news_breakthrough` (`0.92x` — requires everyday analogy rescue), or `promo_event` (`0.51x` — reframe into free user utility or reject).
5. **Deterministic Score Check:** Run `scripts/idea_scorer.py` (target `>= 75` `GREENLIGHT`; pass `--min-score 75` to enforce `GREENLIGHT` exit-0 in automation):

```powershell
python scripts/idea_scorer.py --title "<Working Title>" --cluster tool_tip_build --hook "<Opening hook <= 16 words>" --proof "<Frame-0 visual proof>" --min-score 75
```

### Step 2 — Select #1 Archetype, Editorial Style & Remotion Preset

Route the topic to the primary preset (plus a runner-up) using [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) and [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md):

- `tool-replace` (`9:16`) — Free tool / paid-app replacement (`pinned-comment` CTA)
- `workflow-walkthrough` (`9:16`) — Step-by-step browser/app AI workflow (`pinned-comment` / `comment-keyword`)
- `concept-simplifier` (`9:16`) — Pure-white calm analogy explainer (`none` CTA)
- `contrarian-story` (`9:16`) — Immediate `50/50` split opener + proof cards + twist (`none` CTA)
- `rapid-tips` (`9:16`) — 3–5 actionable tips listicle (`comment-keyword` / `pinned-comment`)
- `deep-tutorial-16x9` (`16:9`) — Two-Zone documentary tutorial (`captions: none`, `none` CTA + description artifact)

### Step 3 — Present Advisory Brief, Draft Script & Run Pre-Flight Gates

Present a concise brief before scripting:
1. Recommended `#1` preset + runner-up and why.
2. **3 Sharp Hook Variants** (`<= 16` words, `< 5 s`, zero greeting, hybrid 2+ angles) with exact `0:00–0:03` visual proof.
3. Production Spec Card (runtime, `165–185 WPM` Shorts / `175–195 WPM` Longs, cut cadence, caption mode, BGM `<= -28 dBFS`, CTA mode) + filming checklist (`face.mp4` + light-mode `screen.mp4`).

Once the user selects a direction, author `script.md` with YAML frontmatter and shot directives (`SPLIT`, `SCREEN`, `HIGHLIGHT_SWEEP`, `PROOF_CARD`, `CONCEPT_DIAGRAM`, `RADIAL_ROADMAP`, `PIP_SCREENCAST`, `END_LOOP`, `END_CREDITS`, `FACE`) and run the **Mandatory 4-Gate Viral Pre-Flight Audit** (must exit `0`):

```powershell
python scripts/preflight_audit.py path/to/script.md
```

Hard gates enforced:
- **`V01` Calm BGM (`<= -28 dBFS` / `bgm_volume <= 0.30`)**
- **`V02` Zero Generic Follow/Subscribe Outro** (`none` | `pinned-comment` | `comment-keyword`)
- **`V03` Immediate Visual Proof + Opening Rhythm (`>= 2` cuts in `0–5 s` for Shorts)**
- **`V04` Editorial Clarity & Primary Proof Receipt** (`>= 1` proof shot, `0` promo dumps)

When real voice or talking-head footage is recorded, run the **Prosody & Loudness Pre-Flight**:

```powershell
python scripts/prosody_check.py path/to/voice.wav --bgm path/to/bgm.wav
# Add --whisper for exact word-level segmented WPM curve
```

Verify `0` dead-air gaps `> 600 ms`, true peak `<= -0.1 dBFS`, vocal RMS `-22` to `-18 dBFS`, and BGM ducking delta `>= +10 dB`.

### Step 4 — Align, Render & Post-Render QA in `library/`

Execute the modular Remotion production pipeline inside `library/` (Windows PowerShell 5.1 syntax using `;` chaining):

```powershell
Set-Location library
npm install --no-audit --no-fund

# 1. Run 4-Gate pre-flight audit via library wrapper
npm run audit -- examples/short_tool_replace.md

# 2. (Optional, when real face.mp4 / voice.wav is ready) Offline voice alignment + silence trim
npm run align
# Or 1-command face-to-MP4 pipeline:
# npm run build-from-face

# 3. Compile script -> timeline.json + seek-safe proxies
npm run prepare                  # Shorts (9:16)
# npm run prepare:long           # Long-Form (16:9)

# 4. Fast 5-second hook preview, then full render
npm run render:preview           # -> out/preview_5s.mp4
npm run render                   # -> out/short.mp4 (1080x1920)
# npm run render:long            # -> out/long_16x9.mp4 (1920x1080)

# 5. Generate 4x3 Visual QA Contact Sheet & verify zero audio clipping
npm run qa:sheet                 # -> out/qa_contact_sheet.jpg
ffmpeg -hide_banner -i out/short.mp4 -af volumedetect -f null NUL
```

Complete all checks in [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) (safe zones, typography, `max_volume <= -0.1 dB`, zero creator/brand leaks) before delivering final upload packaging (`<= 60`-char benefit title + pinned comment/description artifact copy).
