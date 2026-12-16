---
name: viral-ai-video-skill
description: >-
  Advisor-first topic strategist, 4-Gate viral pre-flight & prosody auditor,
  and modular 6-preset Remotion production library for general-audience AI
  Short-Form (9:16) and Long-Form (16:9) videos. Evaluates raw AI topics
  against an N=249 verified empirical corpus, scores ideas, enforces the
  4-Gate Viral Filter and voice prosody standards, and renders Remotion
  scripts with offline alignment and visual/audio QA verification.
---

# Viral AI Video Skill

Use this skill whenever the user brings an AI topic, tool, workflow, article, or news item and wants to ideate, score, script, audit, or render a high-retention general-audience video (`9:16` Short or `16:9` Long-Form).

**Core Operating Rule:** Unless the user explicitly says *"skip advice and render directly"*, always follow the **Advisor-First Workflow** below—diagnose the topic, enforce the 4-Gate Viral Pre-Flight Filter, and present 3 sharp hook options before drafting or rendering.

---

## Progressive Disclosure References

Load only the reference file needed for the active step (**`N=249` `v2.3`**: `172` Shorts across `35` creators + `77` Longs across `22` creators; `225` GA + `24` DS; Suites 1–5):

| Phase | Reference | What It Covers |
|---|---|---|
| Idea & Clusters | [references/IDEA_GENERATION_PLAYBOOK.md](./references/IDEA_GENERATION_PLAYBOOK.md) | 6 general-AI pillars, Suite 5 organic multipliers (`n=223`), plain-English filter |
| Hook Templates | [references/HOOK_FORMULAS_AND_TEMPLATES.md](./references/HOOK_FORMULAS_AND_TEMPLATES.md) | 36 anonymized fill-in-the-blank general-AI hook templates (`<= 16w`, Frame-0 receipts) |
| Viral Laws | [references/SECRET_SAUCE.md](./references/SECRET_SAUCE.md) | 4-Gate Filter (`V01–V04`), Suite 1 (`92.11%`), Suite 4 Core 6 (`95.45%`), Suite 4b (`21/21` paired) |
| Presets & Directives | [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) | 6 Remotion presets, 6 example scripts, YAML schema, shot directives & SFX |
| Editorial Styles | [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md) | 5 anonymized editorial archetypes (pill/pill-free captions, dry vs ducked BGM, CTA) |
| Voice & Pacing | [references/PROSODY_AND_PACING_GUIDE.md](./references/PROSODY_AND_PACING_GUIDE.md) | WPM bands, pause taxonomy (`> 600 ms` ban), sustained cut cadence, LUFS, mix/ducking |
| Final Verification | [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) | 4-stage Pre-Flight, Prosody, Cut Plan, Audio (`volumedetect`/`ebur128`) & Contact-Sheet QA |

---

## Advisor-First 4-Step Workflow

### Step 1 — Topic Intake, 5-Axis Diagnosis & Idea Scoring

Evaluate the user's topic across 5 axes:
1. **Plain-English Clarity:** Translate developer jargon (`RAG`, `LoRA`, `CUDA`, `MCP`, `Docker`, `API key`) into everyday user outcomes (hours saved, subscriptions replaced, concrete output).
2. **Frame-0 Visual Proof Receipt:** Specify tangible proof at `0:00–0:03` (Shorts) or `0:00–0:10` (Longs)—live browser demo, before/after output, comparison, or primary headline.
3. **Format Fit:** `9:16` Short (`42–60 s`) for single-payoff tools, tips, myths, or analogies; `16:9` Long-Form (`12–21 min`, `43%–73%` screen-demo share, sustained `>= 1.45 cuts/10s` [`>= 1.67` intro / `>= 1.20` body, `avg_shot <= 6.9 s`], `6–10` chapters, `45%–60%` re-hook) for multi-step workflows.
4. **Topic Cluster Routing (`Suite 5`):** `ai_comparison` (`76.9%` viral, `3.73x`), `free_tool_hack` (`73.1%`, `3.63x`), `prompt_trick` (`62.5%`, `3.61x`), `plain_english_ai_news` (`50.8%`, `3.03x` — analogy rescue), `human_story_contrarian` (`42.9%`, `2.88x`), `everyday_productivity` (`1.00x`), `non_coder_workflow` (`1.10x`), or `promo_event` (`0.0%` — reframe/reject).
5. **Deterministic Score Check:** Run `scripts/idea_scorer.py` (`--min-score 75` for `GREENLIGHT` exit `0`):

```powershell
python scripts/idea_scorer.py --title "<Working Title>" --cluster free_tool_hack --hook "<Opening hook <= 16 words>" --proof "<Frame-0 visual proof>" --min-score 75
```

### Step 2 — Select #1 Archetype, Editorial Style & Remotion Preset

Route to the primary preset (plus runner-up) using [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) and [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md):
- `tool-replace` (`9:16`) — Free tool / comparison / paid-app replacement (`pinned-comment` CTA)
- `workflow-walkthrough` (`9:16`) — Step-by-step browser/app AI workflow (`comment-keyword` / `pinned-comment`)
- `concept-simplifier` (`9:16`) — Pure-white calm analogy explainer (`none` CTA)
- `contrarian-story` (`9:16`) — Immediate `50/50` split opener + proof cards + twist (`none` CTA)
- `rapid-tips` (`9:16`) — 3–5 actionable prompt/productivity tips (`comment-keyword` / `pinned-comment`)
- `deep-tutorial-16x9` (`16:9`) — Screen-first documentary tutorial (`captions: none`, dry voice `bgm: none` or Two-Zone, `none` CTA + description artifact)

### Step 3 — Advisory Brief, Script Compilation & Pre-Flight Gates

Present a concise brief: `#1` preset + runner-up, **3 sharp hook variants** (`<= 16` words, `< 5 s`, zero greeting, `0:00–0:03` visual proof), Production Spec Card, and filming checklist (`face.mp4` + light-mode `screen.mp4`). Then compile or draft `script.md` and run **4-Gate Pre-Flight + Prosody + Cut Plan** (all must exit `0`):

```powershell
python scripts/scaffold_script.py --preset tool-replace --title "<Working Title>" --bgm-mode calm --out path/to/script.md
python scripts/idea_to_script.py --bank path/to/video_ideas.json --id EP-01 --hook-index 1 --out path/to/script.md
python scripts/preflight_audit.py path/to/script.md --strict
python scripts/prosody_check.py path/to/voice.wav --bgm path/to/bgm.wav
python scripts/prosody_check.py path/to/voice.wav --format long --timing path/to/audio_timing.json
python scripts/cut_planner.py --timing path/to/audio_timing.json --format short --strict
```

Hard gates enforced: **`V01`** Pure Dry Voice (`bgm: none` / `bgm_volume: 0.0` — `54.5%` viral GA Shorts & `74.0%` GA Longs) OR Calm BGM (`bgm_volume <= 0.30` / `<= -28 dBFS`), **`V02`** Zero Generic Follow/Subscribe Outro (`none` | `pinned-comment` | `comment-keyword`), **`V03`** Immediate Visual Proof + Opening Rhythm (`88/88 = 100.0%` viral speech `<= 500 ms`; `>= 2` cuts in `0–5 s` lifts hits `+19.7 pp` Shorts / `+11.7 pp` Longs), **`V04`** Editorial Clarity & Primary Proof (`>= 24%` proof runtime, `0` promo dumps). Enforce `0` dead air `> 600 ms`, true peak `<= -0.1 dBFS`, static mix **`vocal_over_bgm_delta_db >= +10.0 dB`**, dynamic pause-to-speech ducking **`bgm_ducking_delta_db >= +0.7 dB`** (`+0.690` V vs `+0.390` B), and Long-Form sustained cadence (`>= 1.45/10s`, `avg_shot <= 6.9 s`, `>= 1.67` intro / `>= 1.20` body — `LF07` `1.3x` ratio dropped).

### Step 4 — Align, Render & Verify QA Demos in `library/`

Execute inside `library/` (PowerShell 5.1 `;` chaining): `npm install --no-audit --no-fund`, `npm run audit:all`, `npm run prepare` (or `prepare:long`), `npm run render:preview`, `npm run render` (or `render:long`), `npm run qa:sheet`, `npm run e2e:smoke`, `npm run e2e:smoke:long`, `ffmpeg -hide_banner -i out/short.mp4 -af volumedetect -f null NUL`.

**All 6/6 Verified Showcase QA Demos (`9.5–9.6/10`):** `short_concept_demo.mp4` (**`9.6/10`**, `qa_concept_scorecard.json`), `short_contrarian_demo.mp4` (**`9.6/10`**), `long_demo.mp4` (**`9.6/10`**), `short_workflow_demo.mp4` (**`9.5/10`**), `short_rapid_tips_demo.mp4` (**`9.5/10`**), `short_demo.mp4` (**`9.5/10`**). Complete [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) before upload packaging.
