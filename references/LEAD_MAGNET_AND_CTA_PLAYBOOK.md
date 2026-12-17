# Retention-Safe Lead Magnets & CTA Architecture Playbook

> **Purpose:** Convert views into saves, shares, subscribers, and email opt-ins **without** triggering the classic end-of-video retention cliff or platform spam filters.
> **Evidence Base:** Grounded in `N=325` verified videos (`236` Shorts + `89` Long-Form across `53` creators; Gate `V02` — **`57.9%`** of General-AI Shorts run `none` / soft-loop, avoiding generic follow/subscribe filler) plus public-web creator conversion mechanics (external heuristics explicitly marked `[guess]`).
> **Automated Auditor & Generator:** Run `python scripts/pipeline.py cta --script <script.md>` or `python scripts/pipeline.py cta --format short --goal email --topic "<topic>" --resource "<freebie>"`.

---

## 1. Why Generic Outros Kill Retention

The moment a viewer hears *"Thanks for watching"*, *"In conclusion"*, *"That's all for today"*, or *"Don't forget to like and subscribe"*, their brain registers **task complete** and they swipe or click away before the final frame finishes `[guess]`.

- **The Retention Cliff Penalty:** Early exits in the last `5–15%` of a Short or the final `20–30 s` of a Long-Form tutorial drag down Average Percentage Viewed (APV) and signal weaker session satisfaction `[guess]`.
- **The `N=325` Empirical CTA Baseline (`V02` + Wave 14):**
  - **General-AI Shorts (`126` Viral vs `87` Baseline):** **Zero-CTA / Soft-Loop** dominates (`73/126 = 57.9%` viral); **Comment-Keyword CTA** is the #1 conversion lift (**`+5.4 pp`**: `14/126 = 11.1%` vs `5/87 = 5.7%`); Link-in-Bio/Pinned is neutral (`13.5%` vs `13.8%`, `-0.3 pp`); generic Follow/Subscribe is flat/rare (`12.7%` vs `11.5%`).
  - **General-AI Long-Form (`42` Viral vs `43` Baseline):** Heavy Link-in-Bio / Pinned pitches correlate negatively (**`-15.5 pp`**: `14/42 = 33.3%` vs `21/43 = 48.8%`), whereas **Zero-CTA / Soft-Loop** (**`+4.8 pp`**: `9.5%` vs `4.7%`) and **Comment-Keyword** (**`+2.7 pp`**: `14.3%` vs `11.6%`) stay positive. Disguised pitches (`promo_event`) remain **`0/6 = 0.0%` viral (`0.81x`)**.

### Banned Early-Exit Phrases (Hard Audit Reject)
Never include these phrases in spoken narration or closing beats (enforced automatically by `scripts/cta_architect.py` and `scripts/preflight_audit.py` Gate `V02`):
- *"Thanks for watching"* / *"Thank you for watching"*
- *"Don't forget to like and subscribe"* / *"Smash that like button"* / *"Hit that subscribe"*
- *"See you in the next one"* / *"See you in the next video"*
- *"That's all for today"* / *"In conclusion"* / *"To wrap up"*
- *"Follow for more"* / *"Subscribe to the channel"*

---

## 2. The 4 Retention-Safe CTA Architectures

Match your CTA to your **format (`9:16` vs `16:9`)** and **primary conversion goal** (`subscribers`, `saves`, `shares`, `email`):

| CTA Architecture | Best Format & Goal | Timing Window | How It Protects Retention |
| :--- | :--- | :--- | :--- |
| **1. Seamless Loop** | `9:16` Short (`shares` / `subscribers` / replay velocity) | **Final `1.5–2.5 s`** | Ends mid-thought or on a bridge clause that grammatically connects straight back into Word 1 of the hook, earning `>100%` watch-through `[guess]`. |
| **2. Pinned-Comment Resource Bridge** | `9:16` Short & `16:9` Long (`saves` / `email`) | **`<= 3.0 s` (Short)** / mid-video soft mention or final `5 s` (Long) | Drops a concrete, free companion asset (checklist, prompt pack, template) in the pinned comment while keeping spoken narration strictly under 1 sentence. |
| **3. Comment-Keyword Trigger** | `9:16` Short & Reels (`email` / `saves`) | **`<= 3.0 s` at payoff** | Invites viewers to comment **one plain-English word** (e.g., `CHECKLIST`) to receive the exact free resource—zero repetitive begging, zero off-platform friction `[guess]`. |
| **4. End-Screen Binge Bridge** | `16:9` Long-Form (`subscribers` / session time) | **Final `10–15 s` bridge-only** | Opens a fresh curiosity gap (*"Now that your inbox is automated, the next bottleneck is..."*) and points directly to the on-screen Next Video card (see [SERIES_AND_BINGE_ARCHITECTURE.md](SERIES_AND_BINGE_ARCHITECTURE.md)). |

---

## 3. Timing & Placement Rules (Short vs. Long)

### Short-Form (`9:16`, `42–60 s`)
1. **The 3-Second Ceiling:** Any spoken CTA (Pinned-Comment Resource or Comment-Keyword) MUST fit inside the **final `<= 3.0 s`** (`<= 10` words) immediately after the core visual proof lands.
2. **Visual Companion Without Stopping Speech:** Display a subtle, safe-zone-compliant `ResourceDropCard` (clearing right-rail `x <= 948 px` and bottom caption zone) during the final proof beat so viewers read the resource cue while your narration stays fast.
3. **One CTA Only:** Never stack *"save this, share this, comment X, and check the link in bio"*—multiple asks divide action and trigger swipe-away `[guess]`.

### Long-Form (`16:9`, `10–22 min`)
1. **Mid-Video Soft Mention (Optional, `~35–55%`):** Right after your first major working demo succeeds, mention the free companion checklist in **one casual sentence** (*"The exact prompt template is linked in the pinned comment if you want to paste it now"*) without pausing the tutorial `[guess]`.
2. **Bridge-Only Close (Final `10–15 s`):** Zero summary recaps, zero sign-offs. Diagnose the viewer's *next* immediate problem and point straight to the companion End-Screen video card.
3. **Caption-Free Discipline (`LF01`):** Keep `16:9` tutorials free of burned-in spoken captions (`92.1%` verified); rely on clean lower-third resource cards and YouTube's native description + pinned comment.

---

## 4. High-Converting Lead Magnet Criteria (General-AI Audience)

A lead magnet only converts when it saves the viewer **immediate typing or setup time**:

| Lead Magnet Format | Why General Audiences Opt In | Anti-Pattern (Low Conversion) |
| :--- | :--- | :--- |
| **Copy-Paste Prompt Sheet (1 page)** | Eliminates manual transcription from the screen | 40-page generic ebook nobody opens |
| **Pre-Filled Spreadsheet / Checklist** | Gives instant structure for the exact demo shown | "Join my newsletter for weekly AI updates" |
| **Side-by-Side Tool Comparison Matrix** | High bookmark/save value for later decisions | Vague "free community access" with no concrete asset |

### Platform Hygiene Guardrails `[guess]`
- **Frictionless 1–4 Letter Comment-Keyword Funnel:** Prefer short, mobile-friendly keywords (`PDF`, `PLAN`, `TOOL`, `LINK`) configured with `"Contains"` match mode (not strict exact match) and official API-compliant `< 5 s` public reply + instant DM delivering the freebie in **Message 1** (optional email capture in Message 2).
- **Avoid spammy engagement bait:** Never promise fake giveaways or ask viewers to comment gibberish; tie every comment keyword directly to the real resource demonstrated in the video.
- **Deliver immediately:** Ensure the pinned comment (or automated reply) delivers the exact promised template on click #1 with zero multi-hop maze.

---

## 5. Automated Auditing & CTA Generation (`pipeline.py cta`)

Run `cta_architect.py` via the unified pipeline to audit any `script.md` for banned outro phrases and timing violations, or to generate 4 tailored retention-safe CTA scripts:

```bash
# Audit an existing script.md for banned outro phrases + CTA timing window
python scripts/pipeline.py cta --script library/examples/long_deep_tutorial.md

# Generate 4 tailored retention-safe CTA variants for a Short aiming for email opt-ins
python scripts/pipeline.py cta --format short --goal email --topic "Free Invoice Sorter" --resource "1-page sorting prompt & sheet"

# Export structured JSON for production packs or CI
python scripts/pipeline.py cta --format long --goal subscribers --topic "Local Reading Assistant" --resource "starter template pack" --json
```
