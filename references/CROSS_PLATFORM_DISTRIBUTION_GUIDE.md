# Multi-Platform Cross-Posting & Distribution Guide

> **Purpose:** Turn one clean `9:16` vertical master render into three native, high-retention uploads across **YouTube Shorts**, **Instagram Reels**, and **TikTok**—with zero watermark penalties, zero UI safe-zone collisions, and platform-tailored titles, covers, captions, audio, and hashtags.
> **Evidence Base:** Grounded in `N=325` verified videos (`236` Shorts + `89` Long-Form across `53` creators; `GA01` `1080×1920` `94.9%`, `GA02` burned-in captions `88.0%`, `V01` dry voice `65.1%` viral Shorts) plus tri-platform distribution specifications (external platform mechanics explicitly marked `[guess]`).
> **Automated Generator:** Run `python scripts/pipeline.py crosspost --script <script.md>` or `python scripts/pipeline.py crosspost --topic "<topic>" --format short`.

---

## 1. The Golden Rule: One Clean Master, Three Native Uploads

Never download a published video from one platform and re-upload it to another. Platform watermarks (visible logos, end-cards, or embedded metadata signatures) suppress reach on competing feeds `[guess]`.

### Master Export Specification (Render Once)
- **Canvas & Frame Rate:** `1080×1920` (`9:16`), `30 fps`, H.264 `.mp4`, zero platform watermarks.
- **Audio Master & Copyright-Safe Portability:** `-14.0 LUFS` integrated, `-1.0 dBTP` true peak (run `python scripts/pipeline.py normalize <voice.wav> --apply`). Because **`82/126 = 65.1%`** of viral General-AI Shorts in `N=325` run **pure dry voice (`0` BGM)**, General-AI Shorts are naturally 100% copyright-safe across all 3 platforms—avoiding commercial TikTok sound mutes/claims on YouTube Shorts (or use royalty-free ducked beds `<= -28 dBFS` only).
- **Universal Safe-Zone Envelope:** Keep all captions, headlines, proof cards, and resource drops strictly inside the tri-platform safe box (see [CROSS_PLATFORM_ADAPTATION.md](CROSS_PLATFORM_ADAPTATION.md) and `library/src/components/PlatformSafeZoneOverlay.tsx`):
  - **Top clearance:** `y >= 220 px` (`11.5%`; conservative `~288 px` / `15%` when top search/channel pills expand `[guess]`).
  - **Bottom clearance:** `y <= 1455 px` (`75.8%`; conservative `~1248 px` / bottom `35%` when multi-line Reels/Shorts descriptions expand `[guess]`).
  - **Right-rail clearance:** `x <= 948 px` (`87.8%`; conservative `~875 px` / `205 px` rail clearance for wide action icons `[guess]`).
  - **Left margin:** `x >= 48–65 px` — prevents bezel clipping on curved mobile screens.

---

## 2. Tri-Platform Adaptation Matrix

| Element | YouTube Shorts | Instagram Reels | TikTok |
| :--- | :--- | :--- | :--- |
| **Title / Caption** | Concise search-friendly title (`<= 70` chars) + 2-line description | Hook-first caption (`<= 125` chars above fold) + resource prompt | Search-intent caption with primary plain-English keyword in Sentence 1 `[guess]` |
| **Hashtags** | **3 plain-English hashtags max** (`#AIWorkflow`) | **3–5 niche hashtags** (avoid generic `#viral` / `#explorepage` spam) `[guess]` | **3–5 focused topical tags** matching viewer search queries `[guess]` |
| **Cover / Grid Crop** | Select sharpest Frame-0 proof frame in YouTube Studio mobile | Upload custom `1080×1920` cover with all text inside center **`3:4` (`1080×1440`)** profile grid box (see [THUMBNAIL_AND_COVER_DESIGN.md](THUMBNAIL_AND_COVER_DESIGN.md)) | Select high-contrast proof frame + optional 3–5 word native cover label inside safe zone |
| **Captions** | Clean burned-in safe-zone captions (`GA02` `88.0%`) + optional `.srt` (`pipeline.py captions`) | Burned-in safe-zone captions (essential for muted autoplay) | Burned-in safe-zone captions (`y <= 1455 px` so bottom description never overlaps) |
| **Audio Strategy** | Pure dry voice (`65.1%` viral) or calm ducked BGM | Dry voice or subtle native trending audio mixed at `<= 5–8%` in-app `[guess]` | Dry voice or subtle native sound at `<= 5%` volume to retain vocal clarity `[guess]` |
| **Primary CTA** | Seamless Loop / Pinned-Comment Resource / Related Video link | Comment-Keyword Trigger (1–4 letter keyword) or Trial Reels A/B test `[guess]` | Seamless Loop / Save-for-later utility / Pinned Comment question `[guess]` |

---

## 3. Native Re-Upload vs. Recut Decision Tree `[guess]`

1. **Direct Native Re-Upload (90% of Shorts):** If your master export already obeys the Universal Tri-Platform Safe-Zone Envelope (`y: 220–1455 px`, `x: 48–948 px`), has `<= 60 s` runtime, and uses a retention-safe closing beat (Seamless Loop or `<= 3 s` visual resource cue), upload the exact clean `.mp4` natively to all 3 platforms—changing ONLY the platform-specific title/caption, cover crop, hashtags, and pinned comment.
2. **Fast 3-Second Hook Recut (When Testing Angles):** Use `pipeline.py hooks --topic "<topic>"` or Instagram Trial Reels to test 2 different opening hooks on cold audiences before scaling the winner to YouTube Shorts and TikTok (see [DISTRIBUTION_AND_ANALYTICS_LOOP.md](DISTRIBUTION_AND_ANALYTICS_LOOP.md)).
3. **Long-Form `16:9` -> Tri-Platform Funnel:** Never upload raw `16:9` letterboxed clips to Shorts/Reels/TikTok. Extract 4–5 native `9:16` standalone clips with `pipeline.py repurpose` (see [LONG_TO_SHORTS_REPURPOSING.md](LONG_TO_SHORTS_REPURPOSING.md)).

---

## 4. Staggered Cross-Post Workflow (15-Minute Publish Routine) `[guess]`

1. **T+0 min (Master Export & Safe-Zone Audit):** Render clean watermark-free `1080×1920` `.mp4` + run `python scripts/pipeline.py safe-zone <timeline.json> --platform all --strict`.
2. **T+5 min (Generate 3-Platform Pack):** Run `python scripts/pipeline.py crosspost --script <script.md> --out out/crosspost_pack.md`.
3. **T+10 min (Native Uploads):**
   - **YouTube Shorts:** Upload clean master, paste Title + 3 hashtags, attach Related Long-Form Video, post Pinned Comment within 5 minutes.
   - **Instagram Reels:** Upload clean master (or Trial Reel first), upload `3:4`-safe cover frame, paste Hook Caption + 3–5 niche tags + Comment-Keyword prompt.
   - **TikTok:** Upload clean master, set high-contrast proof cover, paste Search-Keyword Caption + 3–5 topical tags, post Pinned Comment.
4. **T+48 hrs (Log Cross-Platform Lift):** Record early retention & share/save winners in `python scripts/pipeline.py ab-log` to feed next week's sprint.

---

## 5. Automated 3-Platform Kit (`pipeline.py crosspost`)

```bash
# Generate a complete 3-platform cross-posting kit from any script.md
python scripts/pipeline.py crosspost --script library/examples/short_tool_replace.md --out out/crosspost_pack.md

# Generate from a raw topic without a script file
python scripts/pipeline.py crosspost --topic "Free Browser Invoice Sorter" --format short

# Export structured JSON for automation or CI
python scripts/pipeline.py crosspost --script library/examples/short_tool_replace.md --json
```
