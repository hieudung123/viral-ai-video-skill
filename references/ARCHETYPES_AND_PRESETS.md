# Archetypes & Remotion Presets

This reference maps the **6 general-audience video archetypes** directly to the **6 Remotion presets**, **6 bundled example scripts**, and **shot directives** implemented in `library/` (**`N=325` `v10`** empirical calibration across **`53` distinct creators**: `236` Shorts + `89` Long-Form tutorials).

---

## 1. The 6 Generalized Presets

| Preset ID | Remotion Composition | Format & Resolution | Best Topic Cluster (`Suite 5`) | Target Runtime | Target WPM | Captions | Default CTA Mode |
|---|---|---|---|---|---|---|---|
| `tool-replace` | `ToolReplace` | Short `9:16` (`1080×1920`) | `free_tool_hack` (`4.04x`) / `ai_comparison` (`3.46x`) | `42–60 s` | `170–195` | Sleek dark pill or pill-free (`auto`) | `pinned-comment` |
| `workflow-walkthrough` | `WorkflowWalkthrough` | Short `9:16` (`1080×1920`) | `non_coder_workflow` / `everyday_productivity` | `45–58 s` | `170–195` | Sleek dark pill or pill-free (`auto`) | `comment-keyword` / `pinned-comment` |
| `concept-simplifier` | `ConceptSimplifier` | Short `9:16` (`1080×1920`) | `plain_english_ai_news` (`3.11x` med, analogy rescue) | `48–62 s` | `170–190` | Collision-lifted pill (`auto`) | `none` |
| `contrarian-story` | `ContrarianStory` | Short `9:16` (`1080×1920`) | `human_story_contrarian` (`3.24x` med, `16` creators) | `48–62 s` | `170–195` | Sleek dark pill or pill-free (`auto`) | `none` |
| `rapid-tips` | `RapidTips` | Short `9:16` (`1080×1920`) | `prompt_trick` (`3.59x` med, 3–5 tips) | `40–55 s` | `170–205` | Sleek dark pill or pill-free (`auto`) | `comment-keyword` |
| `deep-tutorial-16x9` | `DeepTutorial16x9` | Long `16:9` (`1920×1080`) | Single-system workflow + copyable artifact | `10–22 min` | `175–205` | **`none` (`0` burned-in)** | `none` + description artifact |

> **Auto-Routing:** Rendering the default `ViralVideo` composition in `library/` automatically routes to the preset declared in your script's YAML frontmatter (`preset: ...`). For `16:9` renders, pass `--composition=DeepTutorial16x9` (or use `npm run render:long`).

### All `6/6` Verified QA Showcase Demos (`9.5–9.6/10`) & Example Scripts (`library/examples/`)
- `library/examples/short_concept_simplifier.md` -> `concept-simplifier` (`short_concept_demo.mp4` QA **`9.6/10`**, scorecard `library/out/qa_concept_scorecard.json`)
- `library/examples/short_contrarian_story.md` -> `contrarian-story` (`short_contrarian_demo.mp4` QA **`9.6/10`**)
- `library/examples/long_deep_tutorial.md` -> `deep-tutorial-16x9` (`long_demo.mp4` QA **`9.6/10`**)
- `library/examples/short_workflow_walkthrough.md` -> `workflow-walkthrough` (`short_workflow_demo.mp4` QA **`9.5/10`**)
- `library/examples/short_rapid_tips.md` -> `rapid-tips` (`short_rapid_tips_demo.mp4` QA **`9.5/10`**)
- `library/examples/short_tool_replace.md` -> `tool-replace` (`short_demo.mp4` QA **`9.5/10`**)

All `6/6` pass `preflight_audit.py --strict` (`100/100`) and `npm run audit:all`.

---

## 2. Script Frontmatter Schema (`script.md`)

Every markdown script parsed by `scripts/preflight_audit.py` and `library/scripts/prepare.mjs` starts with YAML frontmatter:

```yaml
---
title: "Replace 3 Paid Apps With 1 Free Browser AI Workflow"
preset: "tool-replace"          # tool-replace | workflow-walkthrough | concept-simplifier | contrarian-story | rapid-tips | deep-tutorial-16x9
theme: "light-editorial"        # light-editorial | pure-white
captions: "auto"                # auto (Shorts) | none (required for deep-tutorial-16x9)
fps: 30
target_wpm: 174                 # 170-195 Shorts | 175-205 Long-Form
cta_mode: "pinned-comment"      # pinned-comment | comment-keyword | none (NEVER follow/subscribe)
bgm: "auto"                     # auto | none (set "none" or bgm_volume: 0.0 for pure dry voice)
bgm_volume: 0.22                # <= 0.30 hard gate (0.19-0.24 for <= -28 dBFS, or 0.0 for dry voice)
voice_volume: 1.0
sfx_volume: 0.35
---
```

---

## 3. Supported Shot Directives (`library/src/presets/BasePresetRenderer.tsx`)

Structure scripts using beat headers (`## [HOOK]`, `## [PROOF]`, `## [DEMO]`, `## [CTA]` or `## [INTRO]`, `## [CHAPTER_1]`, `## [OUTRO]`) and shot directives (`### [TYPE | key=value | ...]`), followed by the spoken narration lines for that shot.

| Directive Type | Component Rendered | Key Props | Best Used For |
|---|---|---|---|
| `SPLIT` / `CONTRARIAN_SPLIT` | `TalkingHeadSplit` | `id`, `kicker`/`badge`, `headline`/`title`, `rows`, `rowsTitle`, `rowTag`, `splitRatio` (default `0.5`), `media`, `facePosition`, `duration_s`, `sfx` | Frame-0 opener (`0:00–0:03`) combining human trust + visual proof (`Gate V03`). |
| `SCREEN` / `CAROUSEL` | `ScreenDemoSpotlight` | `id`, `mockup`, `title`, `url`, `callout`/`badge`, `media`, `mediaStart`, `duration_s`, `sfx` | Live browser walkthroughs, app demos, and side-by-side tool steps. |
| `HIGHLIGHT_SWEEP` | `HighlightSweep` | `id`, `source`, `headline`, `highlight` (exact substring to sweep), `accent`, `duration_s`, `sfx` | Primary editorial receipts, savings claims, and quotable proof lines. |
| `PROOF_CARD` / `CONCEPT_DIAGRAM` | `ProofCard` / `ConceptDiagram` | `id`, `kicker`, `diagram`, `metric`/`stat`, `title`, `subtitle`, `duration_s`, `sfx` | Tangible metrics (`18 sec`, `58 sec`) or plain-English SVG diagrams (`desk-full`, `before-after`, `three-rules`). |
| `RADIAL_ROADMAP` | `RadialRoadmap` | `id`, `title`, `steps` (semicolon-separated, e.g. `"Step 1;Step 2;Step 3"`), `activeStep` (`0`-indexed), `sfx` | `16:9` Long-Form chapter transitions & overview wheels. |
| `PIP_SCREENCAST` | `PiPScreencast` | `id`, `pip` (`true`/`false`), `mockup`, `title`/`chapter`, `artifact`, `media`, `duration_s`, `sfx` | `16:9` calm teaching walkthroughs with rounded bezel + PiP host + copyable artifact callout. |
| `END_LOOP` / `END_CREDITS` | `EndLoop` | `id`, `ctaMode` (`pinned-comment` / `comment-keyword` / `none`), `headline`/`title`, `subtext`, `items`, `sfx` | Clean utility handoff or seamless narrative loop (`Gate V02`). |
| `FACE` | `FullFaceShot` | `id`, `faceMedia`, `facePosition`, `headline` (fallback if no face video), `duration_s`, `sfx` | Brief human emphasis beats or mid-video pivots (keep `<= 25%`–`40%` of runtime). |

### Bundled Original Tactile SFX (`library/assets/sfx/*.wav`)

Attach via `sfx=<name>` on any shot directive:
- `click` — UI button press / screen interaction
- `ding` — Payoff reveal / utility CTA / roadmap lock
- `highlight` — Animated highlight sweep over text
- `pop` — Split opener / proof card entrance
- `slide` — Step transition / carousel advance
- `tick` — Counter / metric reveal
- `whoosh` — Intro transition / dramatic pivot

---

## 4. Archetype-Specific Structural Blueprints

### Short-Form (`9:16`) Standard 4-Beat Flow (`42–60 s`)
1. **`## [HOOK]` (`0:00–0:05`, `>= 2` cuts lifts hit rate `+15.9 pp`):** Open immediately (`<= 350 ms` TTFW) with `SPLIT` (`<= 16` words, zero greeting) -> `HIGHLIGHT_SWEEP` or `PROOF_CARD` confirming the tangible payoff.
2. **`## [PROOF]` (`0:05–0:20`):** Live `SCREEN` or `CONCEPT_DIAGRAM` showing the exact first action + `PROOF_CARD` quantifying the result (time/money/effort saved).
3. **`## [DEMO]` / `## [PAYOFF]` (`0:20–0:44`):** Mid-video re-hook (`~35%–55%` runtime, `+8.7 pp` lift) + 2–3 calm `SCREEN` / `HIGHLIGHT_SWEEP` / `CONCEPT_DIAGRAM` beats (`2.1–4.8 cuts/10s`, `4.41 s` viral med shot).
4. **`## [CTA]` (`0:44–0:52`):** `END_LOOP` with `ctaMode="pinned-comment"`, `"comment-keyword"`, or `"none"`.

### Long-Form (`16:9`) Screen-First Chapter Blueprint (`deep-tutorial-16x9`, `N=89` Verified Longs / `27` Paired GA Creators)
1. **Zone 1 — Outcome Hook & Roadmap (`0:00–0:60`, `1.7–4.5 cuts/10s`, `1.48×` intro-to-body ratio, `19/27 = 70.4%` paired!):** `PIP_SCREENCAST` showing the finished result on Frame 0 (never sit on a static intro slide or embed a first-minute sponsor read over a weak hook) -> `RADIAL_ROADMAP` overview (`activeStep=0`) setting expectations (`6–10` chapters).
2. **Zone 2 — Screen-First Chapters (`43%–73%` demo share; `overall >= 1.40/10s`, `avg_shot <= 7.1 s`, `body >60s 1.1–2.0/10s`, `0` burned-in captions in `82/89 = 92.1%`):** Repeat per chapter: `RADIAL_ROADMAP` (`activeStep=N`) -> calm `PIP_SCREENCAST` (`pip=true` with copyable prompt/template callout) -> full-width `PIP_SCREENCAST` (`pip=false`) showing live output. Keep **both** intro (`1.7–4.5/10s`) and body (`1.1–2.0/10s`) visually dynamic (NEVER `< 0.7/10s` static slogs), plus a **mid-video macro re-hook at `35%–70%`**.
3. **Audio Posture (Dry Voice Default):** Set `bgm: "none"` / `bgm_volume: 0.0` for pure dry voice (`66/85 = 77.6%` of GA Longs run `0` BGM), OR **Two-Zone** `TwoZoneAudioMixer` (`19/85 = 22.4%`, dropping `-9` to `-34 dB` after `0:60`; `0/89` loud body BGM).
4. **Outro:** `END_CREDITS` (`ctaMode="none"`) pointing to the free copyable template in the description (`< 15 s` clean handoff).
