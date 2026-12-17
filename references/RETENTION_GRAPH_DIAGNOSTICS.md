# Audience Retention Graph Diagnostics

> **Empirical Grounding:** Turns YouTube Studio's **5 Audience Retention graph shapes** into an objective post-publish Kaizen loop mapped directly to our **`N=325`** verified corpus (`GA03 <= 500 ms` `98.4%` viral Shorts, `1.48×` Long intro-to-body pacing ratio, `+8.7 pp` Mid-Video Re-Hook lift, `57.9%` Soft-Loop Shorts) and `pipeline.py` CLIs. External studio retention thresholds without direct telemetry in our corpus are explicitly tagged `[guess]`.

---

## 1. The 5 Retention Graph Archetypes & Exact Fixes

| Graph Shape | What It Means `[guess]` | `N=325` Grounding | Concrete CLI & Remotion Fix |
|---|---|---|---|
| **1. Intro Drop / Cliff** (`0:00–0:30`, losing `30%–50%`) | Broken promise, logo bumper, `"Hey guys"`, or slow throat-clearing instead of confirming the click in `< 5 s`. | **CONFIRMED:** `GA03 <= 500 ms` (`98.4%` viral Shorts); `>= 2` hook cuts `0–5 s` (`+15.9 pp` S / `+14.8 pp` L); `1.48×` faster Long `0–60 s` intros. | Start *in media res* with Frame-0 visual proof; run `pipeline.py full-check --strict` + `pipeline.py hooks`. |
| **2. Mid-Video Dip** (sharp drop or jagged steps in body) | Dead air `> 600 ms`, tangent, monotonous delivery, or premature payoff without opening a second loop. | **CONFIRMED:** Mid-Video Re-Hook at `35–50%` delivers **`+8.7 pp`** paired Short lift; `0` dead air `> 600 ms`. | Trim dead air (`pipeline.py prosody` + `cuts`), add Mid-Rehook (`pipeline.py retention`), shift visuals (`BeforeAfterWipe` / `SplitComparisonTable` / `ChapterTitleSlate`). |
| **3. The Spike** (curve bumps UP, sometimes `> 100%`) | High-value rewatch (crisp prompt/stat/step) OR viewers scrubbing past slow setup to reach the payoff. | **ADAPTED `[guess]`:** Rewatch spikes signal standalone Short potential; skip-ahead spikes expose dead setup. | Slice true rewatch moments into Shorts (`pipeline.py repurpose`); cut dead setup before skip-ahead spikes on next upload. |
| **4. Flatline / Plateau** (horizontal or gently sloping body) | **Gold standard** — pacing, script clarity, and visual proof are locked in harmony. | **CONFIRMED:** Calm-brisk Shorts (`2.15/10s`) + sustained Long body cadence (`>= 1.13/10s`). | Save the script + cut blueprint (`pipeline.py cuts`) as your control template for future sprints. |
| **5. Outro Cliff** (steep drop in final `30–60 s`) | Signaling the end too early (*"In conclusion"*, *"Thanks for watching"*, slow recap). | **CONFIRMED:** Follow/Subscribe outros carry **`-9.9 pp`** lift penalty vs **`57.9%`** Soft-Loop Shorts. | Replace formal outros with the `10–15 s` **3-Step Outro Bridge** (`EndScreenBingeCard` for Longs / `seamlessLoopTransition` for Shorts). |

---

## 2. Continuous Kaizen Rule `[guess]`

Never obsess over re-editing an already-published video. Every 2–4 weeks, sort your last `10–20` uploads by **Average Percentage Viewed (APV)** and feed your top-3 plateau blueprints directly into your next weekly batch sprint (`python scripts/pipeline.py sprint`).

---

## 3. Automated Retention Graph Coach CLI

Use [`scripts/retention_graph_coach.py`](../scripts/retention_graph_coach.py) (or `python scripts/pipeline.py graph-coach`) to diagnose your YouTube Studio retention checkpoints and get exact CLI + Remotion fixes:

```powershell
# Diagnose a Short with an Intro Drop and Outro Cliff
python scripts/pipeline.py graph-coach --format short --sec3 62 --mid 48 --end 24

# Diagnose a Long-Form tutorial with a strong plateau and a rewatch spike at 03:40
python scripts/pipeline.py graph-coach --format long --sec30 74 --mid 61 --end 52 --spike-at "03:40" --format-out json
```

See also: [`RETENTION_AND_SHAREABILITY_ENGINEERING.md`](RETENTION_AND_SHAREABILITY_ENGINEERING.md), [`SERIES_AND_BINGE_ARCHITECTURE.md`](SERIES_AND_BINGE_ARCHITECTURE.md), and [`DISTRIBUTION_AND_ANALYTICS_LOOP.md`](DISTRIBUTION_AND_ANALYTICS_LOOP.md).
