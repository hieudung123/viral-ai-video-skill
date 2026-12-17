# Packaging A/B Testing & Comment-Section Mining

> **Empirical Grounding:** Grounds iterative thumbnail/title A/B testing (**Watch Time Share > Raw CTR**) and comment-section idea mining in proven platform mechanics, cross-validated against our **`N=325`** verified corpus (`53` creators, Suites 1–6). Platform experiment windows and conversion heuristics without direct corpus telemetry are explicitly tagged `[guess]`.

---

## 1. YouTube "Test & Compare" (Watch Time Share Beats Raw CTR) `[guess]`

### 1.1 Why Watch Time Share Defeats Clickbait CTR
YouTube Studio's native **Test & Compare** evaluates up to **3 packaging variants simultaneously** and crowns the winner by **Watch Time Share** (total watch time generated per impression), NOT raw click-through rate:
- A clickbait thumbnail generating `10% CTR × 2 min AVD` loses decisively to an expectation-aligned thumbnail generating `6% CTR × 6 min AVD` (`1.8×` more watch time per impression).
- This mirrors our `N=325` Confirm-the-Click law (`scripts/packaging_scorer.py`): promise-to-opening-5s alignment protects both retention and distribution.

### 1.2 The 3-Variant Macro-Difference Matrix `[guess]`
Never waste a test slot on tiny 2px text nudges or subtle color tints. Test **3 genuinely distinct psychological angles**:

| Variant Slot | Psychological Angle | What to Show |
|---|---|---|
| **Variant A — Safe Bet** | Proven channel format | Your established face + clean UI card baseline. |
| **Variant B — Curiosity Gap** | Bold contrast or open-loop mystery | Unexpected before/after or 2-word tension (`"$0 / MO"`). |
| **Variant C — Clarity Play** | Literal, unmistakable outcome proof | Direct result graphic with zero ambiguity (`"3 LINES"`). |

- **Discipline:** Isolate variables (Thumbnail-only vs Title-only vs Combined Package) and let tests run **up to 2 weeks** so cold Browse/Suggested viewers outweigh day-1 subscriber bias.
- **Short-Form Counterpart:** Native Test & Compare targets Long-Form uploads; for Short-Form hooks, run **Instagram Trial Reels** (see [`DISTRIBUTION_AND_ANALYTICS_LOOP.md`](DISTRIBUTION_AND_ANALYTICS_LOOP.md)).

---

## 2. Comment-Section Mining & The 4 Pinned-Comment Loops

### 2.1 3-Step Comment Mining Engine (Zero-Guesswork Next Ideas) `[guess]`
1. **Repeated Question Filter:** Any viewer question appearing **3+ times** across your last 5–10 uploads represents thousands of silent searches -> immediate next Short or Long-Form script.
2. **Competitor Gap Mining:** Scan high-like unanswered clarification comments on recent breakout AI videos (*"How do you do this for beginners?"* / *"What if X happens?"*) and make that exact gap your Frame-0 hook.
3. **Debate Resolution:** Recurring viewer debates over a tool or workflow signal high emotional investment (*"I tested X vs Y so you don't have to"* — confirmed in `N=325` Suite 5: **`ai_comparison 3.46x`**, `64.7%` viral rate).

### 2.2 The 4 High-Converting Pinned-Comment Loops
Never waste your pinned comment on *"Thanks for watching!"* — align with our `N=325` low-friction `pinned-comment` CTA discipline:
- **Loop A (Polarizing Choice):** *"At 2:15 I picked Option A over B—which one would you choose?"* (low-friction binary replies).
- **Loop B (Missing Piece):** *"What is the #1 everyday task you still want a free AI walkthrough for next week?"* (pre-validates your next upload).
- **Loop C (Insider Update):** *"Quick update since filming: [new free feature]—did you spot this yet?"* (builds live authority).
- **Loop D (Value Bridge):** Pair your free checklist/prompt template with a 1-line prompt (*"Which prompt on this list saves you the most time?"*).

---

## 3. Log & Analyze A/B Experiments Offline

Use [`scripts/ab_test_logger.py`](../scripts/ab_test_logger.py) to log YouTube Test & Compare (Watch Time Share %) or Instagram Trial Reels (3s Hold / Sends-per-Reach) results into a local JSON ledger and extract reusable packaging takeaways:

```powershell
# Log a YouTube Test & Compare experiment
python scripts/ab_test_logger.py --ledger work/ab_ledger.json --log --platform youtube_test_compare --title "Replace 3 Paid Apps Free" --variant "Safe Bet:30.2" --variant "Curiosity Gap:39.4" --variant "Clarity Play:30.4" --takeaway "Curiosity contrast ($0/MO) beat literal UI card by +9.0 pp Watch Time Share."

# Generate a Markdown takeaways report across all logged experiments
python scripts/ab_test_logger.py --ledger work/ab_ledger.json --report --format md
```

See also: [`THUMBNAIL_AND_COVER_DESIGN.md`](THUMBNAIL_AND_COVER_DESIGN.md), [`DISTRIBUTION_AND_ANALYTICS_LOOP.md`](DISTRIBUTION_AND_ANALYTICS_LOOP.md), and [`WEEKLY_BATCH_PRODUCTION_OS.md`](WEEKLY_BATCH_PRODUCTION_OS.md).
