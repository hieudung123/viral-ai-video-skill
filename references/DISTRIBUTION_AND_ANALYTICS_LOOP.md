# Distribution Mechanics & Post-Publish Analytics Loop

> **Empirical Grounding:** Connects our verified **`N=325`** editing, prosody, and packaging laws (`53` creators, Suites 1–6) directly to the post-publish distribution signals used by YouTube Shorts and Instagram Reels. External platform benchmarks without direct telemetry in our corpus are explicitly tagged `[guess]`.

---

## 1. YouTube Shorts Distribution ("Explore & Exploit")

Unlike Long-Form YouTube (where viewers see a thumbnail and decide whether to click), Shorts auto-play in the feed. Every Short enters an initial seed test pool (`~500–2,000` impressions) and expands only if it clears two sequential gates:

### 1.1 Gate 1 — "Viewed vs. Swiped Away" (Stayed to Watch %) `[guess]`
| Viewed % | Swiped Away % | Distribution Outcome |
|---:|---:|---|
| **`>= 70%`** | `<= 30%` | **Breakout / Expansion Tier** — algorithm pushes into broader interest pools. |
| **`~50%`** | `~50%` | **Niche Sustain** — modest impressions; rarely exits the initial seed pool. |
| **`< 40%`** | `>= 60%` | **Stall / Kill Zone** — feed stops testing almost immediately. |

- **Engaged Views vs. Raw Play-Starts:** Public view counters increment on immediate play-starts and replays. Always diagnose channel health via **Engaged Views** and **Viewed vs. Swiped Away %**, never vanity play-starts.

### 1.2 Gate 2 — Duration-Tiered APV & Rewatch Loops `[guess]`
| Short Duration | Target Average Percentage Viewed (APV) | Structural Requirement |
|---|---:|---|
| **`<= 20 s`** | **`>= 60%–68%`** | Single-payoff efficiency; zero filler sentences. |
| **`20–30 s`** | **`>= 50%`** | Tight Frame-0 proof + 1 payoff pivot. |
| **`30–60 s`** | **`>= 40%`** | Mandatory mid-video re-hook at `35–50%` (**confirmed `+8.7 pp`** paired lift in `N=325` Suite 2b). |

- **Rewatch / Loop Multiplier (`>= 20%` loop rate) `[guess]`:** Pair a seamless visual loop (`seamlessLoopTransition: true` in `EndLoop.tsx`) with trailing spoken syntax that flows directly back into Word #1 to push APV past `100%`.

### 1.3 Creator-Controlled Levers Mapped to `N=325`
- **Frame-0 = Thumbnail + Hook Combined:** `98.4%` (`124/126`) of viral Shorts hit Time-to-First-Word `<= 500ms` (zero greetings); `>= 2` visual cuts in `0–5s` delivers **`+15.9 pp`** paired viral lift.
- **Honor the Promise Gap Immediately:** Deliver tangible visual proof (`SCREEN`, `SPLIT`, `PROOF_CARD`) within `0–5s` (**`+5.3 pp`** paired lift) and eliminate dead air (`> 600ms` silence).
- **Efficiency Beats Raw Length:** A crisp 24-second Short watched to `105%` outperforms a padded 55-second Short with a `40%` mid-video drop-off.

---

## 2. Instagram Reels Distribution ("The Big Three" & Trial Reels)

### 2.1 The Big Three Non-Follower Ranking Signals `[guess]`
Platform leadership has consistently emphasized three core ratio-based signals for reaching non-followers:
1. **Watch Time:** Total seconds watched, completion rate, and replays.
2. **Sends per Reach (DM Shares):** The **heaviest non-follower expansion lever** — signals high social currency or altruistic utility (far stronger than raw comment count alone).
3. **Likes per Reach:** Secondary affinity rate measured per unique account reached.

### 2.2 Trial Reels A/B Testing Workflow `[guess]`
Trial Reels allow you to audition creative hooks against a cold **non-follower** interest pool without cluttering your main profile grid or hurting follower baseline metrics:
1. **Cut 2–3 Distinct Opening Hooks (`0–3s`):** Keep the exact same core AI screen demo (`3s–45s`), changing only the opening visual + spoken angle (e.g., *cost-replacement* vs *time-saved* vs *contrarian myth-bust*).
2. **Publish to Trial Reels:** Compare `3-second hold rate`, `average watch time`, and `sends per reach` on cold non-followers.
3. **Promote the Winner:** Publish the winning cut to your main `3:4` profile grid and cross-post the winning hook to YouTube Shorts and TikTok.

---

## 3. Post-Publish Diagnostic & Kaizen Loop

Use your first 24–48 hours of analytics to pinpoint the **exact** bottleneck instead of guessing:

| Observed Analytics Symptom | Root Cause | Concrete Fix & Skill CLI |
|---|---|---|
| **Viewed vs. Swiped `< 60%`** or steep `0–3s` Reels drop | Weak Frame-0 visual receipt, greeting intro, or Title/Hook disconnect | Re-cut opening 3s with immediate proof & `>= 2` cuts; re-score via `scripts/packaging_scorer.py --strict` |
| **Viewed vs. Swiped `>= 70%`** + steep drop at `15–35s` | Flat talking-head span, dead air `> 600ms`, or missing mid-video re-hook | Run `scripts/retention_diagnose.py --strict` + `scripts/cut_planner.py --strict` |
| **High completion (`>= 70%`)** + stalled reach expansion | Low DM Sends-per-Reach / weak save utility | Add a concrete Share/Save trigger (see [`RETENTION_AND_SHAREABILITY_ENGINEERING.md`](RETENTION_AND_SHAREABILITY_ENGINEERING.md)) & re-check via `scripts/full_check.py --strict` |
| **Strong non-follower Reels clicks** + weak profile-grid binges | Cover headline cropped off on `3:4` grid or unreadable at mobile size | Lock cover text inside `x = 90..940, y = 320..1180` (see [`THUMBNAIL_AND_COVER_DESIGN.md`](THUMBNAIL_AND_COVER_DESIGN.md)) |

---

## 4. One-Command Production Pack Export

Generate a complete ready-to-film folder (`script.md` passing `full_check.py --strict`, `shot_list.md`, `cover_brief.md`, and `commands.ps1`) in one command:

```powershell
# From scratch (Short or Long-Form)
python scripts/export_production_pack.py --title "Replace 3 Paid Apps With 1 Free AI" --preset tool-replace --out-dir out/pack_01

# Directly from a video_ideas.json bank
python scripts/export_production_pack.py --idea-json path/to/video_ideas.json --idea-id EP-01 --out-dir out/pack_ep01

# Verify launch readiness in one command
python scripts/full_check.py out/pack_01/script.md --strict
```

See also: [`RETENTION_AND_SHAREABILITY_ENGINEERING.md`](RETENTION_AND_SHAREABILITY_ENGINEERING.md), [`THUMBNAIL_AND_COVER_DESIGN.md`](THUMBNAIL_AND_COVER_DESIGN.md), and [`QA_CHECKLIST.md`](QA_CHECKLIST.md).
