# Thumbnail & Profile Grid Cover Design

> **Empirical Grounding:** Synthesized from eye-tracking, mobile feed legibility, and dual-canvas geometry principles, cross-validated against the **`N=325`** verified General-AI corpus (`53` creators, Suites 1–6). Principles without direct thumbnail/cover telemetry in our corpus are explicitly tagged `[guess]`.

Packaging is the **front door** to your video: if the viewer never clicks in the feed or pauses on your profile grid, even a 100/100 script earns zero watch time.

---

## 1. YouTube `16:9` Thumbnail Psychology (`1280 × 720`)

### 1.1 The 3-Element Rule (Cognitive Load Ceiling) `[guess]`
Limit every `16:9` thumbnail to **at most 3 distinct visual elements**:
1. **Clean, uncluttered background** (shallow depth-of-field, subtle gradient, or flat dark/light backdrop with crisp separation).
2. **One dominant focal subject** occupying **40–60%** of the canvas (usually a human face or a single hero before/after visual).
3. **At most 1 secondary anchor** — either a crisp UI proof object (e.g., crossed-out bill, clean app card) OR a **0–3 word** text punch.

Collages with 5+ logos, tiny screenshots, or dense bullet lists require `> 300ms` of cognitive parsing on mobile feeds and tank CTR.

### 1.2 Eye-Tracking Hierarchy & `#0f0f0f` Dark-Mode Contrast `[guess]`
- **13ms Face Lock:** Human vision locks onto faces in **~13ms**. Use **directional gaze** — have the subject look *toward* the UI proof or result anchor rather than staring blankly off-canvas.
- **High-Arousal Authentic Emotion:** Genuine surprise, focused disbelief, or clear curiosity outperforms flat neutral expressions because it signals an unresolved curiosity gap. Keep expressions authentic to a trustworthy AI educator (never fake panic that breaks trust in the first 5 seconds).
- **Dark-Mode Separation (`#0f0f0f`):** Most mobile viewers browse in dark mode (`#0f0f0f`). Use a crisp rim light, warm-vs-cool contrast, or bright foreground separation so the thumbnail never bleeds into the dark feed background.

### 1.3 3-Word Mobile Legibility & The `120–160px` Stamp Test `[guess]`
- Keep thumbnail text to **0–3 bold words max** (**4 words** absolute hard ceiling) in heavy sans-serif typography with high luminance contrast.
- **The `120–160px` Stamp Test:** Shrink your `1280 × 720` canvas down to **120–160px wide** (actual mobile suggested-feed width). If you cannot read the emotion, focal object, and text in **under 1 second**, simplify immediately.

### 1.4 YouTube Duration Badge Safe Zone
Never place text, badges, or critical UI proof inside the **bottom-right corner** (`right ~18% × bottom ~16%`, roughly `x >= 1050, y >= 605` on a `1280 × 720` canvas). YouTube overlays a dark timestamp pill (e.g., `12:45` or `0:58`) directly over that zone.

### 1.5 Title-Thumbnail Complementarity (Zero-Redundancy Law) `[guess]`
**Never repeat the exact words of your title on the thumbnail.** Split the curiosity gap across two complementary channels:

| Title (Outcome / Stakes / Hook) | Thumbnail Text (0–3w Proof / Contrast) | Visual Focal Anchor |
|---|---|---|
| `I Replaced 5 Paid Apps With 1 Free AI` | `$0 / MO` | Surprised face looking at 1 glowing tool vs crossed-out stack |
| `Stop Writing Long AI Prompts (Do This)` | `3 LINES` | Side-by-side red X essay vs green check 3-line card |
| `Turn Messy PDFs Into Study Guides Free` | `IN 10 SEC` | Cluttered PDF arrow -> clean structured study sheet |

### 1.6 Promise-to-Opening-5s Continuity (Empirically Confirmed)
The visual proof shown on the thumbnail MUST appear or be explicitly paid off within the **first 0–5 seconds** of the video. This aligns directly with our `N=325` corpus findings:
- **`98.4%`** (`124/126`) of viral Shorts hit Time-to-First-Word `<= 500ms` (zero preamble).
- **`70.4%`** (`19/27` paired creators) of viral Long-Form videos open with **`1.48×` faster intro cuts** (`0–60s`) to immediately confirm the click.

---

## 2. Instagram Reels `3:4` Profile Grid Cover & `9:16` Playback Safe Zones

Vertical short-form videos are viewed in **two different aspect ratios**: the **`9:16` (`1080 × 1920`)** full-screen playback feed and the **`3:4` (`1080 × 1440`)** Instagram Profile Grid crop.

### 2.1 Dual-Canvas Geometry (`1080 × 1920` Canvas)

| Zone | Pixel Bounds (`1080 × 1920`) | Purpose / Risk |
|---|---|---|
| **IG `3:4` Grid Crop Trim** | Top `0..240px` & Bottom `1680..1920px` | Cropped off on the Instagram Profile Grid — **never** place cover titles or faces here. |
| **IG `3:4` Grid Core Box** | `x = 0..1080`, `y = 240..1680` (`1080 × 1440`) | Visible on the profile grid. |
| **Playback HUD Top Bar** | Top `~14%` (`y = 0..269px`) | Occluded by camera/header icons in-feed. |
| **Playback HUD Bottom UI** | Bottom `~35%` (`y = 1248..1920px`) | Occluded by username, caption, and audio ticker. |
| **Playback Right Action Rail** | Right `~120px` (`x = 960..1080`) | Occluded by like/comment/share/more buttons. |
| **Left Margin Buffer** | Left `~65px` (`x = 0..65`) | Edge-bleed safety buffer. |
| **Universal Dual-Safe Box** | **`x = 90..940`, `y = 320..1180`** | Clears **BOTH** the `3:4` profile grid AND `9:16` playback HUD simultaneously. |

### 2.2 Frame-0 Universal Cover Workflow (Shorts + Reels + TikTok) `[guess]`
Instead of designing separate cover graphics per platform:
1. Place a crisp **3–5 word bold cover headline** (`HookContextOverlay`) + optional `StakesBadge` inside the **Universal Dual-Safe Box (`x = 90..940`, `y = 320..1180`)** during **`0.0s–0.5s`** (Frame 0).
2. Ensure the cover headline directly echoes your **opening 2-second visual + spoken hook** so profile-grid browsers never feel bait-and-switched.
3. Select Frame 0 as your custom Shorts/Reels/TikTok cover — one render ships cleanly to all three vertical platforms.

---

## 3. Cross-Validation Summary (`N=325` Corpus)

| Principle | Status | Empirical Grounding |
|---|---|---|
| **Promise-to-Opening-5s Continuity** | **CONFIRMED** | `98.4%` viral Shorts TTFW `<= 500ms`; `70.4%` paired Longs run `1.48×` faster intro cuts `0–60s`; `0` greeting intros. |
| **Plain-English Everyday Framing (CCN)** | **CONFIRMED** | Suite 5 organic multipliers (`free_tool_hack 4.04x`, `prompt_trick 3.59x`, `ai_comparison 3.46x`) + Suite 6 `1.382 syl/w` vocabulary floor. |
| **3-Element Rule + `120–160px` Stamp Test** | **ADAPTED `[guess]`** | Visual cognitive-load best practice; not directly measured in our transcript/cut dataset. |
| **Zero-Redundancy Title/Thumb Split** | **ADAPTED `[guess]`** | Complementarity rule paired with `scripts/packaging_scorer.py` Confirm-the-Click keyword check. |
| **`3:4` Grid Core + `9:16` Dual-Safe Box** | **ADAPTED `[guess]`** | Platform UI geometry verified alongside `scripts/safe_zone_check.py`. |

---

## 4. Pre-Export Verification Commands

Run the unified Launch Readiness Gatekeeper or individual packaging/safe-zone checks before exporting:

```bash
# Unified 100-point Launch Readiness Report Card (Pre-Flight + Packaging + Retention + optional Safe-Zone)
python scripts/full_check.py library/examples/short_tool_replace.md --strict

# Standalone Title + Hook + Overlay A/B packaging check
python scripts/packaging_scorer.py --title "I Replaced 5 Paid Apps With 1 Free AI" --hook "You are paying $80 a month for apps one free browser tool replaces." --overlay "$0 / MO" --strict

# Standalone 1080x1920 vertical HUD safe-zone audit
python scripts/safe_zone_check.py timeline.json --platform all --strict
```

See also: [`CROSS_PLATFORM_ADAPTATION.md`](CROSS_PLATFORM_ADAPTATION.md), [`VIRAL_STORYTELLING_AND_HOOK_CRAFT.md`](VIRAL_STORYTELLING_AND_HOOK_CRAFT.md), and [`QA_CHECKLIST.md`](QA_CHECKLIST.md).
