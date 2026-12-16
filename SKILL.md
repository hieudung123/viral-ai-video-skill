---
name: viral-ai-video-skill
description: >-
  Advisor-first topic strategist, 4-Gate viral pre-flight & prosody auditor,
  and modular 6-preset Remotion production library for general-audience AI
  Short-Form (9:16) and Long-Form (16:9) videos. Evaluates raw AI topics
  against an N=182 verified empirical corpus, scores ideas, enforces the
  4-Gate Viral Filter and voice prosody standards, and renders Remotion
  scripts with offline alignment and visual/audio QA verification.
---

# Viral AI Video Skill

Use this skill whenever the user brings an AI topic, tool, workflow, article, or news item and wants to ideate, score, script, audit, or render a high-retention general-audience video (`9:16` Short or `16:9` Long-Form).

**Core Operating Rule:** Unless the user explicitly says *"skip advice and render directly"*, always follow the **Advisor-First Workflow** below—diagnose the topic, enforce the 4-Gate Viral Pre-Flight Filter, and present 3 sharp hook options before drafting or rendering.

---

## Progressive Disclosure References

Load only the reference file needed for the active step (`N=246`: `172` Shorts + `74` Longs across `35` distinct creators; `27` paired Short + `19` paired Long creators; Suites 1–5):

| Phase | Reference | What It Covers |
|---|---|---|
| Idea & Clusters | [references/IDEA_GENERATION_PLAYBOOK.md](./references/IDEA_GENERATION_PLAYBOOK.md) | 6 general-AI pillars, Suite 5 organic topic-cluster multipliers (`n=220`), plain-English jargon filter |
| Hook Templates | [references/HOOK_FORMULAS_AND_TEMPLATES.md](./references/HOOK_FORMULAS_AND_TEMPLATES.md) | 36 anonymized fill-in-the-blank general-AI hook templates (`<= 16w`, pause cues, Frame-0 receipts, Short vs Long) |
| Viral Laws | [references/SECRET_SAUCE.md](./references/SECRET_SAUCE.md) | 4-Gate Viral Filter (`V01–V04`), Suite 1 (`92.11%`), Suite 4 (`90.72%`), Full-Sample Suite 4b & Suite 5 (`N=246`) |
| Presets & Directives | [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) | 6 Remotion presets, 6 example scripts, YAML schema, shot directives & SFX |
| Editorial Styles | [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md) | 5 anonymized editorial archetypes (pill/pill-free captions, dry vs ducked BGM, pacing, CTA) |
| Voice & Pacing | [references/PROSODY_AND_PACING_GUIDE.md](./references/PROSODY_AND_PACING_GUIDE.md) | WPM bands, pause taxonomy (`> 600 ms` ban), cut cadence, LUFS, static mix vs dynamic ducking |
| Final Verification | [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) | 4-stage Pre-Flight, Prosody, Post-Render Audio (`volumedetect`/`ebur128`), and Contact-Sheet QA |

---

## Advisor-First 4-Step Workflow

### Step 1 — Topic Intake, 5-Axis Diagnosis & Idea Scoring

Evaluate the user's topic across 5 axes:
1. **Plain-English Clarity:** Translate developer jargon (`RAG`, `LoRA`, `CUDA`, `MCP`, `Docker`, `API key`) into everyday user outcomes (hours saved, subscriptions replaced, concrete output).
2. **Frame-0 Visual Proof Receipt:** Specify what tangible proof appears at `0:00–0:03` (Shorts) or `0:00–0:10` (Longs)—live browser demo, before/after output, side-by-side comparison, or primary headline.
3. **Format Fit:** `9:16` Short (`42–60 s`) for single-payoff tools, tips, myths, or analogies; `16:9` Long-Form (`12–21 min`, `43%–73%` screen-demo share, `1.2–2.5 cuts/10s`, `6–10` chapters, mid-video re-hook) for multi-step workflows with a copyable template.
4. **Topic Cluster Routing:** Classify into `tool_tip_build` (`4.54x` med), `human_story_scifi` (`3.80x+`), `tech_drama_warning` (`2.88x` floor), `model_news_breakthrough` (`0.92x` — requires everyday analogy rescue), or `promo_event` (`0.51x` — reframe or reject).
5. **Deterministic Score Check:** Run `scripts/idea_scorer.py` (`--min-score 75` for `GREENLIGHT` exit `0`):

```powershell
python scripts/idea_scorer.py --title "<Working Title>" --cluster tool_tip_build --hook "<Opening hook <= 16 words>" --proof "<Frame-0 visual proof>" --min-score 75
```

### Step 2 — Select #1 Archetype, Editorial Style & Remotion Preset

Route to the primary preset (plus runner-up) using [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) and [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md):
- `tool-replace` (`9:16`) — Free tool / paid-app replacement (`pinned-comment` CTA)
- `workflow-walkthrough` (`9:16`) — Step-by-step browser/app AI workflow (`comment-keyword` / `pinned-comment`)
- `concept-simplifier` (`9:16`) — Pure-white calm analogy explainer (`none` CTA)
- `contrarian-story` (`9:16`) — Immediate `50/50` split opener + proof cards + twist (`none` CTA)
- `rapid-tips` (`9:16`) — 3–5 actionable tips listicle (`comment-keyword` / `pinned-comment`)
- `deep-tutorial-16x9` (`16:9`) — Screen-first documentary tutorial (`captions: none`, dry voice `bgm: none` or Two-Zone, `none` CTA + description artifact)

### Step 3 — Present Advisory Brief, Draft Script & Run Pre-Flight Gates

Present a concise brief before scripting:
1. Recommended `#1` preset + runner-up and why.
2. **3 Sharp Hook Variants** (`<= 16` words, `< 5 s`, zero greeting, hybrid 2+ angles) with exact `0:00–0:03` visual proof.
3. Production Spec Card (runtime, `165–185 WPM` Shorts / `175–195 WPM` Longs, mid-video re-hook, cut cadence, caption mode, dry voice or BGM `<= -28 dBFS`, CTA mode) + filming checklist (`face.mp4` + light-mode `screen.mp4`).

Author `script.md` with YAML frontmatter and shot directives (`SPLIT`, `CONTRARIAN_SPLIT`, `SCREEN`, `HIGHLIGHT_SWEEP`, `PROOF_CARD`, `CONCEPT_DIAGRAM`, `RADIAL_ROADMAP`, `PIP_SCREENCAST`, `END_LOOP`, `END_CREDITS`, `FACE`), then run the **Mandatory 4-Gate Viral Pre-Flight Audit** (must exit `0`):

```powershell
python scripts/scaffold_script.py --preset tool-replace --title "<Working Title>" --bgm-mode calm --out path/to/script.md
# Or compile directly from a video_ideas.json bank by idea ID:
python scripts/idea_to_script.py --bank path/to/video_ideas.json --id EP-01 --hook-index 1 --out path/to/script.md
python scripts/preflight_audit.py path/to/script.md
```

Hard gates enforced: **`V01`** Pure Dry Voice (`bgm: none` / `bgm_volume: 0.0` — `> 40%` viral GA Shorts & `75.7%` GA Longs) OR Calm BGM (`bgm_volume <= 0.30` / `<= -28 dBFS`), **`V02`** Zero Generic Follow/Subscribe Outro (`none` | `pinned-comment` | `comment-keyword`), **`V03`** Immediate Visual Proof + Opening Rhythm (`88/88 = 100%` viral speech `<= 500 ms`; `>= 2` cuts in `0–5 s` lifts hits `+19.7 pp` Shorts / `+11.4 pp` Longs), **`V04`** Editorial Clarity & Primary Proof Receipt (`>= 24%` proof runtime, `0` promo dumps).

When voice/talking-head media is recorded, verify `0` dead-air gaps `> 600 ms`, true peak `<= -0.1 dBFS`, vocal projection `-16` to `-19 LUFS` (RMS `-22` to `-18 dBFS`), static mix separation **`vocal_over_bgm_delta_db >= +10.0 dB`** (verified by `prosody_check.py --bgm`), and dynamic pause-to-speech ducking **`bgm_ducking_delta_db >= +0.7 dB`** (`bgm_during_pause - bgm_during_speech`):

```powershell
python scripts/prosody_check.py path/to/voice.wav --bgm path/to/bgm.wav
# For 16:9 Long-Form (enforces Suite 4b ASR >= 0.74, vocal >= -20 LUFS, Two-Zone >= 25 dB drop or dry voice):
python scripts/prosody_check.py path/to/voice.wav --format long
```

### Step 4 — Align, Render & Verify QA Demos in `library/`

Execute the Remotion pipeline inside `library/` (Windows PowerShell 5.1 syntax using `;` chaining):

```powershell
Set-Location library
npm install --no-audit --no-fund
npm run audit -- examples/short_tool_replace.md
npm run prepare                  # or npm run prepare:long for 16:9
npm run render:preview           # -> out/preview_5s.mp4
npm run render                   # -> out/short.mp4 (or npm run render:long)
npm run qa:sheet                 # -> out/qa_contact_sheet.jpg
npm run e2e:smoke                # Cold-start E2E smoke test (scaffold -> audit -> prepare -> 3s MP4 -> ffprobe)
ffmpeg -hide_banner -i out/short.mp4 -af volumedetect -f null NUL
```

**All 6/6 Verified Showcase QA Demos (All Passed `>= 9.5/10` — `9.5–9.6/10`):**
- **`short_contrarian_demo` (`9.6/10`, `contrarian-story`):** `examples/short_contrarian_story.md` -> `out/short_contrarian_demo.mp4`
- **`long_demo` (`9.6/10`, `deep-tutorial-16x9`):** `examples/long_deep_tutorial.md` -> `out/long_demo.mp4`
- **`short_concept_demo` (`9.5/10`, `concept-simplifier`):** `examples/short_concept_simplifier.md` -> `out/short_concept_demo.mp4` (`out/qa_concept_scorecard.json`)
- **`short_demo` (`9.5/10`, `tool-replace`):** `examples/short_tool_replace.md` -> `out/short_demo.mp4`
- **`short_workflow_demo` (`9.5/10`, `workflow-walkthrough`):** `examples/short_workflow_walkthrough.md` -> `out/short_workflow_demo.mp4`
- **`short_rapid_tips_demo` (`9.5/10`, `rapid-tips`):** `examples/short_rapid_tips.md` -> `out/short_rapid_tips_demo.mp4`

Reproduce `short_concept_demo` (`9.6/10`) inside `library/`:

```powershell
python scripts/generate_demo_audio.py --script examples/short_concept_simplifier.md --voice-out out/demo_concept/voice.wav --bgm-out out/demo_concept/bgm.wav --timing-out out/demo_concept/audio_timing.json
npm run audit -- examples/short_concept_simplifier.md --timing out/demo_concept/audio_timing.json
npm run render -- --script=examples/short_concept_simplifier.md --media-dir=out/demo_concept --timing=out/demo_concept/audio_timing.json --out=out/short_concept_demo.mp4
npm run qa:sheet -- out/short_concept_demo.mp4 --out=out/qa_concept_sheet.jpg
```

Complete all checks in [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) before delivering upload packaging (`<= 60`-char benefit title + pinned comment/description artifact copy).
