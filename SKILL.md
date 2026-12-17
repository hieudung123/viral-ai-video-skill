---
name: viral-ai-video-skill
description: >-
  Advisor-first topic strategist, 4-Gate viral pre-flight & prosody auditor,
  and modular 6-preset Remotion production library for general-audience AI
  Short-Form (9:16) and Long-Form (16:9) videos. Evaluates raw AI topics
  against an N=325 verified empirical corpus (53 distinct creators), scores ideas, enforces the
  4-Gate Viral Filter and voice prosody standards, and renders Remotion
  scripts with offline alignment and visual/audio QA verification.
---

# Viral AI Video Skill

Use this skill whenever the user brings an AI topic, tool, workflow, article, or news item and wants to ideate, score, script, audit, or render a high-retention general-audience video (`9:16` Short or `16:9` Long-Form).

**Core Operating Rule:** Unless the user explicitly says *"skip advice and render directly"*, always follow the **Advisor-First Workflow** below—diagnose the topic, enforce the 4-Gate Viral Pre-Flight Filter, and present 3 sharp hook options before drafting or rendering.

---

## Progressive Disclosure References

Load only the reference file needed for the active step (**`N=325` `v10`**: `236` Shorts + `89` Longs across **`53` distinct creators**; `301` GA [`216`S + `85`L] + `24` DS; Suites 1–5):

| Phase | Reference | What It Covers |
|---|---|---|
| Idea & Clusters | [references/IDEA_GENERATION_PLAYBOOK.md](./references/IDEA_GENERATION_PLAYBOOK.md) | 6 general-AI pillars, Suite 5 organic multipliers (`n=299`, `53`-creator corpus; only flop-trap `promo_event` `n=6`), plain-English filter |
| Hook Templates | [references/HOOK_FORMULAS_AND_TEMPLATES.md](./references/HOOK_FORMULAS_AND_TEMPLATES.md) | 54 anonymized fill-in-the-blank general-AI hook templates (`<= 16w`, 4-layer hooks, stakes) |
| Storytelling Craft | [references/VIRAL_STORYTELLING_AND_HOOK_CRAFT.md](./references/VIRAL_STORYTELLING_AND_HOOK_CRAFT.md) | 4-Layer Hook Stack, But/Therefore beats, CCN & Payoff Stacking, `N=325` reality check |
| Cross-Platform | [references/CROSS_PLATFORM_ADAPTATION.md](./references/CROSS_PLATFORM_ADAPTATION.md) | Shorts vs. Reels vs. TikTok safe-zone exclusion matrix (`1080×1920`), muted hooks & loops |
| Thumbnails & Covers | [references/THUMBNAIL_AND_COVER_DESIGN.md](./references/THUMBNAIL_AND_COVER_DESIGN.md) | YouTube `16:9` 3-Element Rule, `#0f0f0f` contrast & IG Reels `3:4` grid / `9:16` universal cover safe box |
| Retention & Shares | [references/RETENTION_AND_SHAREABILITY_ENGINEERING.md](./references/RETENTION_AND_SHAREABILITY_ENGINEERING.md) | 4 DM Share & 2 Save triggers, J/L-cuts, Breathe-and-Hit rhythm, `retention_diagnose.py` |
| Distribution & Loop | [references/DISTRIBUTION_AND_ANALYTICS_LOOP.md](./references/DISTRIBUTION_AND_ANALYTICS_LOOP.md) | Shorts Viewed-vs-Swiped, IG Big Three & Trial Reels A/B loop, `export_production_pack.py` |
| Series & Binge | [references/SERIES_AND_BINGE_ARCHITECTURE.md](./references/SERIES_AND_BINGE_ARCHITECTURE.md) | 10–15s End-Screen Bridge, 1-Long + 4-Short Related-Video funnel, `series_planner.py` |
| Long -> Shorts | [references/LONG_TO_SHORTS_REPURPOSING.md](./references/LONG_TO_SHORTS_REPURPOSING.md) | Zero-Context Rule, 3s Hook Trinity, staggered 2-week release, `repurpose_long_to_shorts.py` |
| Weekly Batch OS | [references/WEEKLY_BATCH_PRODUCTION_OS.md](./references/WEEKLY_BATCH_PRODUCTION_OS.md) | 90-min studio block, 1-Long + 4-Short weekly cadence, 3-week buffer, `weekly_sprint_planner.py` |
| A/B & Comments | [references/AB_TESTING_AND_COMMENT_MINING.md](./references/AB_TESTING_AND_COMMENT_MINING.md) | YouTube Test & Compare (Watch Time Share), 4 Pinned-Comment Loops, `ab_test_logger.py` |
| Screen Readability | [references/SCREEN_DEMO_READABILITY_GUIDE.md](./references/SCREEN_DEMO_READABILITY_GUIDE.md) | Native framing, `150–200%` zoom, clean profile, `1.5–2.0s` holds, `screen_demo_audit.py` |
| Retention Graphs | [references/RETENTION_GRAPH_DIAGNOSTICS.md](./references/RETENTION_GRAPH_DIAGNOSTICS.md) | 5 YouTube Studio retention shapes (Intro Drop, Dip, Spike, Plateau, Cliff), `retention_graph_coach.py` |
| Anti-Slop Trust | [references/AUTHENTICITY_AND_ANTI_SLOP_GUIDE.md](./references/AUTHENTICITY_AND_ANTI_SLOP_GUIDE.md) | Purge AI clichés, Artifacts of Reality, 3-Question Anti-Slop Gate, `authenticity_audit.py` |
| YouTube SEO & Chapters | [references/YOUTUBE_SEO_AND_CHAPTERS_GUIDE.md](./references/YOUTUBE_SEO_AND_CHAPTERS_GUIDE.md) | Above-the-Fold 2-Line Rule, 4 Strict Chapter Rules (`00:00`, `>=3`, `>=10s`), 3 hashtags, `youtube_metadata_gen.py` |
| Lead Magnets & CTAs | [references/LEAD_MAGNET_AND_CTA_PLAYBOOK.md](./references/LEAD_MAGNET_AND_CTA_PLAYBOOK.md) | Retention-safe CTA timing (`<= 3s` Short / bridge-only Long), banned outro guard, 4 CTA architectures, `cta_architect.py` |
| Cross-Post Distribution | [references/CROSS_PLATFORM_DISTRIBUTION_GUIDE.md](./references/CROSS_PLATFORM_DISTRIBUTION_GUIDE.md) | Watermark-free master export, tri-platform safe-zone envelope, Shorts/Reels/TikTok metadata deltas, `crosspost_pack.py` |
| Viral Laws | [references/SECRET_SAUCE.md](./references/SECRET_SAUCE.md) | 4-Gate Filter (`V01–V04`), Suite 1 (`90.93%`), Suite 4 (`90.66%`), Suite 4b (`27` paired Longs) |
| Presets & Directives | [references/ARCHETYPES_AND_PRESETS.md](./references/ARCHETYPES_AND_PRESETS.md) | 6 Remotion presets, 6 example scripts, YAML schema, shot directives & SFX |
| Editorial Styles | [references/CREATOR_STYLE_MATRIX.md](./references/CREATOR_STYLE_MATRIX.md) | 5 anonymized editorial archetypes (pill/pill-free captions, dry vs ducked BGM, CTA) |
| Voice & Pacing | [references/PROSODY_AND_PACING_GUIDE.md](./references/PROSODY_AND_PACING_GUIDE.md) | WPM bands, pause taxonomy (`> 600 ms` ban), bimodal Long cadence (`1.48×`), LUFS, ducking |
| Audio & Camera | [references/VOICE_AUDIO_AND_CAMERA_CRAFT.md](./references/VOICE_AUDIO_AND_CAMERA_CRAFT.md) | `-14 LUFS / -1 dBTP` mobile vocal EQ, SFX restraint, eye-line & lighting, `normalize_audio.py`, `teleprompter_pacer.py` |
| CLI Walkthroughs | [references/PRODUCTION_WORKFLOW_EXAMPLES.md](./references/PRODUCTION_WORKFLOW_EXAMPLES.md) | End-to-end zero-to-rendered CLI walkthroughs (`9:16` Short & `16:9` Long-Form + `apply:cuts`) |
| Desk Cheat Sheet | [references/QUICK_REFERENCE_CARD.md](./references/QUICK_REFERENCE_CARD.md) | 1-page printable `9:16` vs `16:9` numeric budgets (`N=325`, `53` creators) & top 8 CLI one-liners |
| Final Verification | [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) | 4-stage Pre-Flight, Prosody, Cut Plan, Audio (`volumedetect`/`ebur128`) & Contact-Sheet QA |

---

## Advisor-First 4-Step Workflow

### Step 1 — Topic Intake, 5-Axis Diagnosis & Idea Scoring

Evaluate the user's topic across 5 axes:
1. **Plain-English Clarity:** Translate developer jargon (`RAG`, `LoRA`, `CUDA`, `MCP`, `Docker`, `API key`) into everyday user outcomes (hours saved, subscriptions replaced, concrete output).
2. **Frame-0 Visual Proof Receipt:** Specify tangible proof at `0:00–0:03` (Shorts) or `0:00–0:10` (Longs)—live browser demo, before/after output, comparison, or primary headline.
3. **Format Fit:** `9:16` Short (`42–60 s`) for single-payoff tools, tips, myths, or analogies; `16:9` Long-Form (`10–22 min`, `43%–73%` screen-demo share, bimodal `1.7–4.5/10s` intro [`1.48×` ratio, `19/27 = 70.4%` paired!] -> `1.1–2.0/10s` body, `overall >= 1.40/10s`, `avg_shot <= 7.1 s`, `35%–70%` macro re-hook) for single-system workflows.
4. **Topic Cluster Routing (`Suite 5`, `n=299` organic across `53`-creator corpus; `human_story_contrarian` `n=32`, only flop-trap `promo_event` `n=6`):** `free_tool_hack` (`4.04x`, `79.4%` viral), `prompt_trick` (`3.59x`, `68.0%`), `ai_comparison` (`3.46x`, `64.7%`), `human_story_contrarian` (`3.24x`, `56.2%` across `16` creators), `plain_english_ai_news` (`3.11x`, `53.5%` — analogy rescue), `non_coder_workflow` (`1.03x`), `everyday_productivity` (`0.98x`), or `promo_event` (`0.81x`, `0/6 = 0.0%` — reframe/reject).
5. **Deterministic Score Check:** Run `scripts/idea_scorer.py` (`--min-score 75` for `GREENLIGHT` exit `0`):

```powershell
python scripts/pipeline.py --list
python scripts/doctor.py
python scripts/idea_scorer.py --title "<Working Title>" --cluster free_tool_hack --hook "<Opening hook <= 16 words>" --proof "<Frame-0 visual proof>" --min-score 75
python scripts/packaging_scorer.py --title "<Working Title>" --hook "<Opening hook <= 16 words>" --overlay "<3-5w reframe>" --strict
python scripts/hook_ab_matrix.py --topic "<Working Title>" --format md
python scripts/idea_filter.py --bank path/to/video_ideas.json --cluster free_tool_hack --format short --min-score 85 --top 10
python scripts/pipeline.py export-csv --in path/to/video_ideas.json --out out/ideas_notion.csv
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
python scripts/export_production_pack.py --title "<Working Title>" --preset tool-replace --out-dir out/pack_01
python scripts/preflight_audit.py path/to/script.md --strict
python scripts/full_check.py path/to/script.md --strict
python scripts/prosody_check.py path/to/voice.wav --bgm path/to/bgm.wav
python scripts/normalize_audio.py path/to/voice.wav --apply --out path/to/voice_norm.wav
python scripts/script_to_captions_srt.py path/to/script.md --format both --max-words-per-cue 3 --out-dir out/captions
python scripts/series_planner.py --pillar "Free Tool Replacements" --theme "Free Browser AI Stack" --format md
python scripts/repurpose_long_to_shorts.py --in library/examples/long_deep_tutorial.md --clips 4 --out-dir out/repurposed_clips
python scripts/weekly_sprint_planner.py --theme "Free Browser AI Stack" --format md
python scripts/broll_shotlist_gen.py path/to/script.md --format md --out out/shotlist.md
python scripts/ab_test_logger.py --ledger work/ab_ledger.json --report --format md
python scripts/comment_miner.py --in path/to/comments.csv --format md
python scripts/screen_demo_audit.py --in path/to/screen.mp4 --format short
python scripts/pipeline.py graph-coach --format short --sec3 65 --mid 50 --end 28
python scripts/pipeline.py anti-slop path/to/script.md --strict
python scripts/pipeline.py yt-meta path/to/script.md --format md --out out/youtube_metadata.md
python scripts/pipeline.py cta --script path/to/script.md
python scripts/pipeline.py crosspost --script path/to/script.md --out out/crosspost_pack.md
python scripts/pipeline.py prompter path/to/script.md --wpm 205 --format html --out out/prompter.html
python scripts/prosody_check.py path/to/voice.wav --format long --timing path/to/audio_timing.json
python scripts/cut_planner.py --timing path/to/audio_timing.json --format short --strict
python scripts/batch_audit.py --scripts-dir library/examples --strict
```

Hard gates enforced: **`V01`** Pure Dry Voice (`bgm: none` / `bgm_volume: 0.0` — `82/126 = 65.1%` viral GA Shorts & `66/85 = 77.6%` GA Longs) OR Calm BGM (`bgm_volume <= 0.30` / `<= -28 dBFS`), **`V02`** Zero Generic Follow/Subscribe Outro (`none` | `pinned-comment` | `comment-keyword`), **`V03`** Immediate Visual Proof + Opening Rhythm (`124/126 = 98.4%` viral speech `<= 500 ms`; `>= 2` cuts in `0–5 s` is the **#1 probabilistic Short differentiator** [`+15.9 pp`: `38.9%` vs `23.0%`] / `+14.8 pp` Longs, not a universal law), **`V04`** Editorial Clarity & Primary Proof (`>= 24%` proof runtime, `0` promo dumps). Enforce `0` dead air `> 600 ms`, true peak `<= -0.1 dBFS`, static mix **`vocal_over_bgm_delta_db >= +10.0 dB`**, dynamic pause-to-speech ducking **`bgm_ducking_delta_db >= +0.7 dB`** (`+0.69` V vs `+0.44` B), `GA02` burned-in captions (`88.0%` overall Shorts), and Long-Form bimodal cadence (`1.7–4.5/10s` intro [`1.48×` ratio, `19/27 = 70.4%` paired] -> `1.1–2.0/10s` body, `overall >= 1.40/10s`, `avg_shot <= 7.1 s`, `82/89 = 92.1%` caption-free). Live `punchInSpringScale` (`npm run apply:cuts`) QA verified at **`9.6/10` (`9:16` Short)** and **`9.7/10` (`16:9` Long)**.

### Step 4 — Align, Render & Verify QA Demos in `library/`

Execute inside `library/` (PowerShell 5.1 `;` chaining — see [references/PRODUCTION_WORKFLOW_EXAMPLES.md](./references/PRODUCTION_WORKFLOW_EXAMPLES.md)): `npm install --no-audit --no-fund`, `npm run audit:all`, `npm run prepare` (or `prepare:long`), `npm run apply:cuts`, `npm run render:preview`, `npm run render` (or `render:long`), `npm run qa:sheet`, `npm run qa:suite`, `ffmpeg -hide_banner -i out/short.mp4 -af volumedetect -f null NUL`.

**All 6/6 Verified Showcase QA Demos (`9.5–9.6/10`):** `short_concept_demo.mp4` (**`9.6/10`**, `qa_concept_scorecard.json`), `short_contrarian_demo.mp4` (**`9.6/10`**), `long_demo.mp4` (**`9.6/10`**), `short_workflow_demo.mp4` (**`9.5/10`**), `short_rapid_tips_demo.mp4` (**`9.5/10`**), `short_demo.mp4` (**`9.5/10`**). Complete [references/QA_CHECKLIST.md](./references/QA_CHECKLIST.md) before upload packaging.
