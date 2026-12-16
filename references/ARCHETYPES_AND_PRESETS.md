# Archetypes & Remotion Presets

This reference maps the **6 general-audience video archetypes** directly to the **6 Remotion presets** and **shot directives** implemented in `library/`.

---

## 1. The 6 Generalized Presets

| Preset ID | Remotion Composition | Format & Resolution | Best Topic Cluster | Target Runtime | Target WPM | Captions | Default CTA Mode |
|---|---|---|---|---|---|---|---|
| `tool-replace` | `ToolReplace` | Short `9:16` (`1080×1920`) | `tool_tip_build` (`4.54x` med) | `42–54 s` | `165–185` | Sleek dark pill (`auto`) | `pinned-comment` |
| `workflow-walkthrough` | `WorkflowWalkthrough` | Short `9:16` (`1080×1920`) | `tool_tip_build` (`4.54x` med) | `45–58 s` | `165–185` | Sleek dark pill (`auto`) | `pinned-comment` / `comment-keyword` |
| `concept-simplifier` | `ConceptSimplifier` | Short `9:16` (`1080×1920`) | `model_news_breakthrough` (analogy rescue) | `48–62 s` | `165–180` | Collision-lifted pill (`auto`) | `none` |
| `contrarian-story` | `ContrarianStory` | Short `9:16` (`1080×1920`) | `tech_drama_warning` (`1.68x` floor) / `human_story_scifi` | `50–65 s` | `170–185` | Sleek dark pill (`auto`) | `none` |
| `rapid-tips` | `RapidTips` | Short `9:16` (`1080×1920`) | `tool_tip_build` (3–5 tips listicle) | `40–55 s` | `165–185` | Sleek dark pill (`auto`) | `comment-keyword` |
| `deep-tutorial-16x9` | `DeepTutorial16x9` | Long `16:9` (`1920×1080`) | Multi-step workflow + copyable artifact | `10–18 min` *(or `40–100 s` 1-ch demo)* | `175–195` | **`none` (`0` burned-in)** | `none` + description artifact |

> **Auto-Routing:** Rendering the default `ViralVideo` composition in `library/` automatically routes to the preset declared in your script's YAML frontmatter (`preset: ...`). For `16:9` renders, use `npm run render:long` (which targets `DeepTutorial16x9`).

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
bgm_volume: 0.22                # <= 0.30 hard gate (target 0.20-0.24 for <= -28 dBFS)
voice_volume: 1.0
sfx_volume: 0.35
---
```

---

## 3. Supported Shot Directives (`library/src/presets/BasePresetRenderer.tsx`)

Structure scripts using beat headers (`## [HOOK]`, `## [PROOF]`, `## [DEMO]`, `## [CTA]` or `## [INTRO]`, `## [CHAPTER_1]`, `## [OUTRO]`) and shot directives (`### [TYPE | key=value | ...]`), followed by the spoken narration lines for that shot.

| Directive Type | Component Rendered | Key Props | Best Used For |
|---|---|---|---|
| `SPLIT` / `CONTRARIAN_SPLIT` | `TalkingHeadSplit` | `id`, `kicker`/`badge`, `headline`/`title`, `splitRatio` (default `0.5`), `media`, `facePosition`, `duration_s`, `sfx` | Frame-0 opener (`0:00–0:03`) combining human trust + visual proof (`Gate V03`). |
| `SCREEN` / `CAROUSEL` | `ScreenDemoSpotlight` | `id`, `title`, `url`, `callout`/`badge`, `media`, `mediaStart`, `duration_s`, `sfx` | Live browser walkthroughs, app demos, and side-by-side tool steps. |
| `HIGHLIGHT_SWEEP` | `HighlightSweep` | `id`, `source`, `headline`, `highlight` (exact substring to sweep), `duration_s`, `sfx` | Primary editorial receipts, savings claims, and quotable proof lines. |
| `PROOF_CARD` / `CONCEPT_DIAGRAM` | `ProofCard` | `id`, `kicker`, `metric`/`stat`, `title`, `subtitle`, `duration_s`, `sfx` | Tangible metrics (`18 sec`, `4 hrs/wk`) or plain-English conceptual diagrams. |
| `RADIAL_ROADMAP` | `RadialRoadmap` | `id`, `title`, `steps` (semicolon-separated, e.g. `"Step 1;Step 2;Step 3"`), `activeStep` (`0`-indexed), `sfx` | `16:9` Long-Form chapter transitions & overview wheels. |
| `PIP_SCREENCAST` | `PiPScreencast` | `id`, `pip` (`true`/`false`), `title`/`chapter`, `artifact`, `media`, `duration_s`, `sfx` | `16:9` calm teaching walkthroughs with rounded bezel + PiP host + copyable artifact callout. |
| `END_LOOP` / `END_CREDITS` | `EndLoop` | `id`, `ctaMode` (`pinned-comment` / `comment-keyword` / `none`), `headline`/`title`, `subtext`, `sfx` | Clean utility handoff or seamless narrative loop (`Gate V02`). |
| `FACE` | `FullFaceShot` | `id`, `faceMedia`, `facePosition`, `headline` (fallback if no face video), `duration_s`, `sfx` | Brief human emphasis beats or mid-video pivots (keep `<= 25%` of Short runtime). |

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
1. **`## [HOOK]` (`0:00–0:05`, `>= 2` cuts):** Open immediately with `SPLIT` (`<= 16` words, zero greeting) -> `HIGHLIGHT_SWEEP` or `PROOF_CARD` confirming the tangible payoff.
2. **`## [PROOF]` (`0:05–0:20`):** Live `SCREEN` demo showing the exact first action + `PROOF_CARD` quantifying the result (time/money/effort saved).
3. **`## [DEMO]` / `## [PAYOFF]` (`0:20–0:44`):** 2–3 calm `SCREEN` / `HIGHLIGHT_SWEEP` beats showing the finished output and removing common objections (*"no code, no signup wall"*).
4. **`## [CTA]` (`0:44–0:52`):** `END_LOOP` with `ctaMode="pinned-comment"`, `"comment-keyword"`, or `"none"`.

### Long-Form (`16:9`) Two-Speed Chapter Blueprint (`deep-tutorial-16x9`)
1. **Zone 1 — High-Energy Intro (`0:00–0:45`, `5.5–8.3 cuts/10s`, `-23 dBFS` BGM + SFX):** `PIP_SCREENCAST` showing the finished result on Frame 0 -> `RADIAL_ROADMAP` overview (`activeStep=0`) setting expectations.
2. **Zone 2 — Calm Teaching Chapters (`1.0–2.1 cuts/10s`, `-33 dB` BGM drop to `-55 dBFS`, `0` SFX, `0` burned-in captions):** Repeat per chapter: `RADIAL_ROADMAP` (`activeStep=N`) -> calm `PIP_SCREENCAST` (`pip=true` with copyable prompt/template callout) -> full-width `PIP_SCREENCAST` (`pip=false`) showing live output.
3. **Outro:** `END_CREDITS` (`ctaMode="none"`) pointing to the free copyable template in the description (`0 s` needy end-slate).
