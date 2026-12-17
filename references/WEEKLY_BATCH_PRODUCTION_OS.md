# Solo-Creator Weekly Batch-Production Operating System

> **Empirical Grounding:** Connects our verified **`N=325`** Suite 5 high-lift topic multipliers (`free_tool_hack 4.04x`, `prompt_trick 3.59x`, `ai_comparison 3.46x`, `human_story_contrarian 3.24x`; `53` creators) and `-14.0 LUFS` audio standards to a burnout-proof **"Two-Speed Weekly Operating System"** (**1 Anchor Long-Form + 4 High-Lift Shorts / Week**). External studio scheduling heuristics without direct corpus telemetry are explicitly tagged `[guess]`.

---

## 1. Zero-Friction Permanent Studio Setup ("Live Set") `[guess]`

1. **Lock Camera, Lights & Mic Permanently:** Eliminate the 45-minute tripod/lighting setup tax that triggers procrastination; wire key + rim lights to a single switch.
2. **Visual Variety Without Moving Rooms:** Swap an outer layer (shirt/jacket) or subtle background accent color between batch takes so 4 Shorts filmed on the same day look visually distinct in the feed.
3. **Audio Lock-In:** Keep microphone gain and acoustic position fixed across the entire batch block so `-14.0 LUFS / -1.0 dBTP` normalization (`scripts/normalize_audio.py`) stays consistent with zero room-echo re-takes.

---

## 2. The 90-Minute Single Weekly Recording Block `[guess]`

**Never film and edit on the same day.** Dedicate one fixed day strictly to filming (performance energy) and a separate day strictly to templated editing (mechanical execution).

| Recording Window | Output | Production Rules |
|---|---|---|
| **Minutes `0–60`** | **1 Anchor Long-Form** (`16:9`, `8–15 min`, `deep-tutorial-16x9`) | Record in one continuous rolling take. On stumbles, pause 2 seconds, breathe, and re-read — never hit Stop; jump cuts swallow mistakes cleanly. |
| **Minutes `60–90`** | **4 High-Lift Shorts** (`9:16`, `25–45 s`) | Stay on set, tighten framing slightly, and film 4 standalone demos targeting our verified **`N=325` Suite 5 high-lift clusters**: `free_tool_hack` (`4.04x`), `prompt_trick` (`3.59x`), `ai_comparison` (`3.46x`), and `human_story_contrarian` (`3.24x`). |

---

## 3. Template-First Post-Production & 3-Week Rolling Buffer `[guess]`

1. **Template Everything:** Never build timelines from scratch. Run `scripts/export_production_pack.py` + `scripts/full_check.py --strict` + `scripts/repurpose_long_to_shorts.py` + reusable Remotion presets (`library/`) to cut mechanical editing time dramatically.
2. **3-Week Rolling Content Buffer:** Stay 3 weeks ahead of your publishing calendar so a busy workweek or illness costs zero channel momentum.
3. **3-Column Weekly Friction Log:** At the end of every sprint, spend 5 minutes filling three columns — **Keep Doing / Stop Doing / Test Next** — and ruthlessly cut any fancy transition taking hours with zero retention lift.

---

## 4. One-Command Weekly Sprint Generator CLI

Use [`scripts/weekly_sprint_planner.py`](../scripts/weekly_sprint_planner.py) to generate a complete **1 Anchor Long + 4 High-Lift Shorts** weekly sprint plan, 90-minute studio checklist, Mon–Sun staggered calendar, and 3-column friction log:

```powershell
# From a custom theme
python scripts/weekly_sprint_planner.py --theme "Free Browser AI Office Stack" --week-start 2026-05-04 --format md --out out/weekly_sprint.md

# Directly from any video_ideas.json bank (prioritizing Suite 5 high-lift clusters)
python scripts/weekly_sprint_planner.py --idea-json path/to/video_ideas.json --week-start 2026-05-04 --format json
```

See also: [`SERIES_AND_BINGE_ARCHITECTURE.md`](SERIES_AND_BINGE_ARCHITECTURE.md), [`LONG_TO_SHORTS_REPURPOSING.md`](LONG_TO_SHORTS_REPURPOSING.md), and [`VOICE_AUDIO_AND_CAMERA_CRAFT.md`](VOICE_AUDIO_AND_CAMERA_CRAFT.md).
