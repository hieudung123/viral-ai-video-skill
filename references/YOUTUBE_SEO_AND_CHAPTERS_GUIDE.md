# YouTube SEO, Descriptions & Timestamped Chapters Guide

> **Purpose:** Turn every finished tutorial or workflow script into a search-discoverable, Google Key Moments-eligible YouTube upload package—covering the **Above-the-Fold 2-Line Rule**, the **4 Strict Chapter Rules**, the **4-Block Description Layout**, **3-Hashtag Discipline**, and **Comment-Seeding Pinned Comments**.
> **Evidence Base:** Grounded in `N=325` Long-Form `16:9` technical tutorials and `N=425` Short-Form `9:16` vertical videos, plus platform chapter-parsing specifications. External platform heuristics are explicitly marked `[guess]`.
> **Automated Generator:** Run `python scripts/pipeline.py yt-meta <script.md> [--timing timeline.json]` to auto-generate a ready-to-paste YouTube Studio package from any script.

---

## 1. Why Packaging Extends Beyond the Title & Thumbnail

A strong Title + Thumbnail wins the **Browse & Suggested** click, but your **Description, Timestamped Chapters, and Pinned Comment** control three compounding surfaces:

1. **YouTube & Google Search Snippets:** Search engines extract the first `~150–200` characters of your description directly below the title.
2. **Google Key Moments & Scrub-Bar Retention:** Properly formatted chapters unlock segmented scrub bars on YouTube and direct jump-links in Google Search results—letting viewers jump to the exact step they need instead of bouncing `[guess]`.
3. **Session-Time Continuation:** A clean Resource Block + Next-Video Binge Link converts single-video viewers into multi-video sessions (see [DISTRIBUTION_AND_ANALYTICS_LOOP.md](DISTRIBUTION_AND_ANALYTICS_LOOP.md) and [SERIES_AND_BINGE_ARCHITECTURE.md](SERIES_AND_BINGE_ARCHITECTURE.md)).

---

## 2. The Above-the-Fold 2-Line Rule

Only the **first 2 lines** (`~150–200` characters) are visible before a viewer clicks **"Show more"**—and those exact two lines populate Google and YouTube search snippets.

| Position | Job | Good Example | Anti-Pattern (Never Do) |
| :--- | :--- | :--- | :--- |
| **Line 1** | State the **primary plain-English keyword** naturally + the exact task solved. | `Build a local AI document triage workflow in 10 minutes with zero monthly fees.` | `Hey everyone, welcome back to the channel! Today we have an exciting video...` |
| **Line 2** | State the **concrete outcome or deliverable** the viewer walks away with. | `Follow step-by-step to automate invoice sorting, verify accuracy, and export clean CSVs.` | `Sponsored by Acme Corp. Use code SAVE20 at the link below. Follow me on socials:` |

### Above-the-Fold Checklist
- Place the primary search phrase in the **first 10 words** of Line 1—written for humans, never keyword-stuffed.
- Keep Lines 1 + 2 under **220 characters total** so the core promise never truncates mid-word.
- Push affiliate disclosures, social links, and boilerplate strictly **below** the Resource and Chapters blocks.

---

## 3. The 4 Strict YouTube Chapter Rules (Google Key Moments)

YouTube's chapter parser is binary: **if any single rule is violated, the entire video loses chapter markers on the scrub bar.**

| Rule | Hard Requirement | Failure Mode If Violated |
| :--- | :--- | :--- |
| **1. Zero Anchor** | The very first timestamp **MUST** be `00:00` (or `00:00:00` for videos longer than 1 hour). | Starting at `00:05` or `0:01` silently disables all chapters. |
| **2. Minimum Count & Order** | Include **at least 3 timestamps** listed in **strictly ascending** chronological order. | Fewer than 3 timestamps or a single out-of-order entry disables chapters. |
| **3. The 10-Second Floor** | **Every individual chapter must be `>= 10 seconds` long.** | Even one 8-second "Intro" or "Outro" chapter invalidates the entire chapter list. |
| **4. Exact Colon Syntax** | Use `MM:SS Chapter Title` (or `H:MM:SS` for `>1 hr`) with plain-English, descriptive titles (`3–7` words). | Using `00.00`, dashes only, or vague labels (`Part 1`, `Stuff`) kills Key Moments SEO. |

### Chapter Title Craft
- **Mirror viewer intent:** Write chapter titles like mini search queries (`00:15 Live Demo: 5-Second Invoice Triage`, `01:40 Step 1: Folder & Prompt Setup`, `04:20 Common Mistakes & Guardrails`).
- **Avoid "Intro" alone:** Pair `00:00` with the hook promise (`00:00 The 3-Hour Spreadsheet Problem & Live Result`).
- **Keep pacing honest:** When editing in a timeline tool (such as Remotion `timeline.json` or an NLE), export actual rendered beat start times rather than guessing from draft word counts.

---

## 4. High-Converting 4-Block Description Layout

Use this exact top-to-bottom architecture for every `16:9` Long-Form tutorial:

```text
[BLOCK 1 — ABOVE THE FOLD (Lines 1–2, <=220 chars)]
Primary plain-English keyword + exact workflow/problem solved.
Concrete outcome, measurable win, and what the viewer builds step-by-step.

[BLOCK 2 — RESOURCE & BINGE BLOCK]
Free Checklist & Templates: [Add your resource link]
Watch Next (Full Series): [Add next episode or playlist link]

[BLOCK 3 — TIMESTAMPED CHAPTERS (00:00 start, >=3, every chapter >=10s)]
00:00 Hook & Live Finished Result
00:15 Step 1: Environment & Input Setup
01:30 Step 2: Core Automation Workflow
03:45 Verification, Edge Cases & Next Steps

[BLOCK 4 — 3 PLAIN-ENGLISH HASHTAGS MAX]
#AIWorkflow #AutomationTutorial #ProductivityTips
```

### Hashtag Discipline (Hard Cap: 3)
- YouTube displays up to **3 hashtags** prominently above the video title (when no location tag is set).
- Using **more than 3** dilutes topical focus; excessive hashtag blocks (`15+`) can cause YouTube to ignore all hashtags on the video `[guess]`.
- Choose **3 plain-English, CamelCase tags**: 1 broad category (`#AIWorkflow`), 1 specific task (`#DocumentAutomation`), 1 audience/outcome (`#TimeSavingTips`). Zero spam tags or unrelated trending tags.

---

## 5. Companion Pinned Comment Formula

Publish a **Pinned Comment** within the first 5 minutes of upload to anchor viewer engagement and seed comments for future topic mining (see [AB_TESTING_AND_COMMENT_MINING.md](AB_TESTING_AND_COMMENT_MINING.md)):

1. **Line 1 (Value Anchor):** Point directly to the promised free template, prompt, or checklist (or summarize the single highest-leverage takeaway).
2. **Line 2 (Specific Binary or Concrete Prompt):** Ask one low-friction question viewers can answer in `<10` words (e.g., *"Which repetitive task eats the most hours in your week—emails, spreadsheets, or meeting notes? Drop it below and I will build the top-voted workflow next."*).
3. **Zero Generic Sign-Offs:** Never waste the pinned comment on filler praise or generic channel sign-offs.

---

## 6. Long-Form `16:9` vs. Short-Form `9:16` Metadata Matrix

| Element | Long-Form `16:9` Tutorial | Short-Form `9:16` Vertical |
| :--- | :--- | :--- |
| **Above-the-Fold 2 Lines** | **Mandatory** (primary keyword + outcome) | **Mandatory** (1–2 punchy lines for search & description drawer) |
| **Timestamped Chapters** | **Mandatory** (`00:00`, `>=3`, `>=10s` each) | Optional (only if `>=30s` and structured into `>=3` distinct `>=10s` beats) |
| **Resource / Binge Link** | Free template + Next Episode link | Link to related Long-Form tutorial (via Related Video picker) |
| **Hashtags** | **3 plain-English hashtags max** | **3 plain-English hashtags max** (avoid `#fyp` / `#viral` clutter) |
| **Pinned Comment** | Resource link + specific binary question | Quick workflow recap + concrete question to fuel comment replies |

---

## 7. Automated Metadata & Chapters Generation

Use the zero-dependency CLI `yt-meta` (registered in `scripts/pipeline.py`) to convert any validated script into a YouTube Studio-ready Markdown or JSON upload pack:

```bash
# Generate Markdown upload pack from a script (estimated WPM timings)
python scripts/pipeline.py yt-meta library/examples/long_deep_tutorial.md

# Sync exact chapter timestamps from a rendered Remotion timeline.json or audio_timing.json
python scripts/pipeline.py yt-meta my_script.md --timing out/timeline.json --out out/youtube_metadata.md

# Export structured JSON for CI or upload automation
python scripts/pipeline.py yt-meta library/examples/long_deep_tutorial.md --format json
```

### What `yt-meta` Enforces Automatically
- Extracts frontmatter `title`, `topic`, `format`, and `target_audience` into a tight **Above-the-Fold 2-Line Description**.
- Merges rapid micro-shots into clean **Timestamped Chapters** guaranteed to start at `00:00`, contain **`>= 3` chapters**, maintain **strictly ascending `MM:SS` syntax**, and honor the **`>= 10s` per-chapter floor**.
- Generates **3 plain-English CamelCase hashtags** derived from the script topic and format.
- Generates a **Pinned Comment** with a value-first prompt and zero generic sign-offs.
