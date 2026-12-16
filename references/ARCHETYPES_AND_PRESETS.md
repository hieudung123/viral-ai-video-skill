# Archetypes & Remotion Presets

This reference maps the **6 general-audience video archetypes** directly to the **6 Remotion presets**, **6 bundled example scripts**, and **shot directives** implemented in `library/` (`N=182` empirical calibration: `130` Shorts across `25` creators + `52` Long-Form tutorials across `15` creators).

---

## 1. The 6 Generalized Presets

| Preset ID | Remotion Composition | Format & Resolution | Best Topic Cluster | Target Runtime | Target WPM | Captions | Default CTA Mode |
|---|---|---|---|---|---|---|---|
| `tool-replace` | `ToolReplace` | Short `9:16` (`1080×1920`) | `tool_tip_build` (`4.54x` med) | `42–54 s` | `165–185` | Sleek dark pill or pill-free (`auto`) | `pinned-comment` |
| `workflow-walkthrough` | `WorkflowWalkthrough` | Short `9:16` (`1080×1920`) | `tool_tip_build` (`4.54x` med) | `45–58 s` | `165–185` | Sleek dark pill or pill-free (`auto`) | `comment-keyword` / `pinned-comment` |
| `concept-simplifier` | `ConceptSimplifier` | Short `9:16` (`1080×1920`) | `model_news_breakthrough` (analogy rescue) | `48–62 s` | `165–180` | Collision-lifted pill (`auto`) | `none` |
| `contrarian-story` | `ContrarianStory` | Short `9:16` (`1080×1920`) | `tech_drama_warning` (`2.88x` floor) / `human_story_scifi` | `50–65 s` | `170–185` | Sleek dark pill or pill-free (`auto`) | `none` |
| `rapid-tips` | `RapidTips` | Short `9:16` (`1080×1920`) | `tool_tip_build` (3–5 tips listicle) | `40–55 s` | `165–185` | Sleek dark pill or pill-free (`auto`) | `comment-keyword` |
| `deep-tutorial-16x9` | `DeepTutorial16x9` | Long `16:9` (`1920×1080`) | Multi-step workflow + copyable artifact | `12–21 min` *(med `13.8 m` viral)* | `175–195` | **`none` (`0` burned-in)** | `none` + description artifact |

> **Auto-Routing:** Rendering the default `ViralVideo` composition in `library/` automatically routes to the preset declared in your script's YAML frontmatter (`preset: ...`). For `16:9` renders, pass `--composition=DeepTutorial16x9` (or use `npm run render:long`).

### Verified QA Showcase Demos & Example Scripts (`library/examples/`)
- `library/examples/short_tool_replace.md` -> `tool-replace` (`short_demo` QA **`9.2/10`**)
- `library/examples/long_deep_tutorial.md` -> `deep-tutorial-16x9` (`long_demo` QA **`9.4/10`**)
- `library/examples/short_workflow_walkthrough.md` -> `workflow-walkthrough` (`short_workflow_demo` QA **`9.5/10`**)
- `library/examples/short_concept_simplifier.md` -> `concept-simplifier` (`short_concept_demo` QA **`9.6/10`**, verified in `library/out/qa_concept_scorecard.json`)
- Additional verified example scripts in `library/examples/`: `short_contrarian_story.md` (`contrarian-story`) and `short_rapid_tips.md` (`rapid-tips`) — all `6/6` pass `preflight_audit.py --strict` (`100/100`).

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
target_wpm: 174                 # 165-185 Shorts | 175-195 Long-Form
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
1. **`## [HOOK]` (`0:00–0:05`, `>= 2` cuts lifts hit rate `+22.8 pp`):** Open immediately (`<= 350 ms` TTFW) with `SPLIT` (`<= 16` words, zero greeting) -> `HIGHLIGHT_SWEEP` or `PROOF_CARD` confirming the tangible payoff.
2. **`## [PROOF]` (`0:05–0:20`):** Live `SCREEN` or `CONCEPT_DIAGRAM` showing the exact first action + `PROOF_CARD` quantifying the result (time/money/effort saved).
3. **`## [DEMO]` / `## [PAYOFF]` (`0:20–0:44`):** Mid-video re-hook (`~35%–55%` runtime, mandatory hygiene floor) + 2–3 calm `SCREEN` / `HIGHLIGHT_SWEEP` / `CONCEPT_DIAGRAM` beats removing objections.
4. **`## [CTA]` (`0:44–0:52`):** `END_LOOP` with `ctaMode="pinned-comment"`, `"comment-keyword"`, or `"none"`.

### Long-Form (`16:9`) Screen-First Chapter Blueprint (`deep-tutorial-16x9`, `N=52` Verified Longs)
1. **Zone 1 — Outcome Hook & Roadmap (`0:00–0:60`, `1.8–2.5 cuts/10s` in minute `1`, concrete `0–10 s` proof):** `PIP_SCREENCAST` showing the finished result on Frame 0 (never sit on a static intro slide or embed a first-minute sponsor read over a weak hook) -> `RADIAL_ROADMAP` overview (`activeStep=0`) setting expectations (`6–10` chapters).
2. **Zone 2 — Screen-First Teaching Chapters (`43%–73%` screen-demo share; `1.2–2.5 cuts/10s`, avg shot `<= 6.6 s`, `0` burned-in captions):** Repeat per chapter: `RADIAL_ROADMAP` (`activeStep=N`) -> calm `PIP_SCREENCAST` (`pip=true` with copyable prompt/template callout) -> full-width `PIP_SCREENCAST` (`pip=false`) showing live output. Two-speed intro (`1.3×` body) is optional (`58.33%` `LF07`), while keeping shot rhythm brisk (`1.50` vs `1.11` baseline) and inserting a **mid-video macro re-hook around `45%–60%` runtime** (`48/48 = 100%` GA Longs) sustains watch time.
3. **Audio Posture (BGM Optional):** Set `bgm: "none"` / `bgm_volume: 0.0` for pure dry voice (`70.8%` of GA Longs run `0` BGM), OR `bgm_volume: 0.24` with `TwoZoneAudioMixer` (drops `-30` to `-34 dB` into `-56` to `-61 dBFS` body silence after `0:60`).
4. **Outro:** `END_CREDITS` (`ctaMode="none"`) pointing to the free copyable template in the description (`0 s` needy end-slate).
