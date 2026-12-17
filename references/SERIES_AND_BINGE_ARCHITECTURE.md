# Multi-Video Series & Binge-Session Architecture

> **Empirical Grounding:** Connects our verified **`N=325`** anti-follow / zero-promo CTA findings (**`-9.9 pp`** Follow/Subscribe CTA lift, **`0/6 = 0%`** `promo_event` win rate, **`57.9%`** soft-loop Shorts) directly to high-converting YouTube End-Screen Bridge Scripting and Shorts-to-Long binge funnels. External platform conversion benchmarks without direct telemetry in our corpus are explicitly tagged `[guess]`.

---

## 1. End-Screen Bridge Scripting (`10–15 s` Rule — Never Say "Thanks for Watching")

### 1.1 Why Traditional Outros Kill Session Time `[guess]`
Closing phrases like *"In conclusion," "That's it for today," "To recap,"* or *"Thanks for watching"* immediately signal to the viewer's brain that value has ended. Retention cliff-dives and viewers leave your channel instead of starting a second video.
- **Cross-Validated in `N=325`:** Generic Follow/Subscribe outros carry a **`-9.9 pp`** paired viral penalty in Shorts (`V02` hard gate) and **`0/6 = 0%`** win rate for `promo_event` pitches.

### 1.2 The 3-Step Outro Bridge Formula (`10–15 s` Tight Window) `[guess]`
1. **Micro-Payoff (`2–3 s`):** Land the final proof result crisply without recapping earlier points.
2. **Curiosity-Gap Pivot (`5–7 s`):** Connect what the viewer just solved directly to the **exact next obstacle** they will hit immediately.
3. **Point & Cut (`3–5 s`):** Display the `EndScreenBingeCard` (`1` Next Video card + `1` Binge Playlist / Subscribe circle) on the exact pivot word, verbally direct attention (*"I show the exact 3-step fix right here—watch this next"*), and cut abruptly with zero dead air.

### 1.3 `16:9` End-Screen Layout Discipline
- Place **1 specific, high-relevance Next Video card** (matched to immediate viewer intent) + **1 curated Binge Playlist** (or Subscribe circle) over a clean slate with **zero overlap** against the bottom YouTube player scrubber.

---

## 2. Shorts-to-Long "Related Video" Funnel & 5-Part Binge Series `[guess]`

### 2.1 Reverse-Engineer From the Anchor Long-Form First
Build every topic cluster as a **5-Part Binge Series**:
- **1 Anchor Long-Form (`16:9`, `10–18 min`, `deep-tutorial-16x9`):** The complete end-to-end free AI system.
- **4 Feeder Shorts (`9:16`, `35–55 s`):** Each Short delivers a **100% self-contained micro-win** (never a vague clickbait teaser), then bridges naturally into the Anchor Long-Form via YouTube's native **Related Video** link directly above the channel handle.

### 2.2 Contextual Continuity & Verbal Downward Cue
- Bind each Feeder Short's **Related Video** link directly to the matching Anchor Long-Form tutorial (never an unrelated upload).
- Close with a crisp, zero-begging pointer: *"If you want the full 10-minute walkthrough with every free template, tap the related video right below."*

### 2.3 Shorts Series + Session Watch-Time Multiplier
- Group the 4 Feeder Shorts into a sequential **Shorts Series** for vertical-mode viewers while linking the Related Video to the Anchor Long-Form for deep-dive viewers.
- Converting a cold viewer from `Short -> Related Long-Form -> 10+ min session` generates one of YouTube's strongest **Session Watch Time** signals, expanding future Shorts distribution.

---

## 3. Generate a 5-Part Binge Series Plan in One Command

Use [`scripts/series_planner.py`](../scripts/series_planner.py) to generate a complete 1-Anchor + 4-Feeder binge plan from a custom theme or directly from any `video_ideas.json` bank:

```powershell
# From a custom pillar/theme
python scripts/series_planner.py --pillar "Free Tool Replacements" --theme "Free Browser AI Office Stack" --format md --out out/series_plan.md

# Directly from a video_ideas.json bank
python scripts/series_planner.py --idea-json path/to/video_ideas.json --pillar "Everyday Productivity" --format json
```

See also: [`DISTRIBUTION_AND_ANALYTICS_LOOP.md`](DISTRIBUTION_AND_ANALYTICS_LOOP.md), [`RETENTION_AND_SHAREABILITY_ENGINEERING.md`](RETENTION_AND_SHAREABILITY_ENGINEERING.md), and [`THUMBNAIL_AND_COVER_DESIGN.md`](THUMBNAIL_AND_COVER_DESIGN.md).
