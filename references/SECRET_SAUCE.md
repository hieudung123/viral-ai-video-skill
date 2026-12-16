# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=176` Cross-Creator Verified Corpus — `100%` Prosody Telemetry across `33` Creators):**
> - **Paired Same-Creator Proofs for BOTH `9:16` Shorts AND `16:9` Long-Form:**
>   - **`general_ai` Shorts (`N=110`):** `64` Viral (`>= 3.0x`) + **`43` Same-Creator Contrast Baselines (`<= 1.2x`)** + `3` Mid, spanning **`17` paired creators**.
>   - **`general_ai` Long-Form (`N=42` across `13` Long creators; `46` total Longs):** `19` Viral (`>= 3.0x`) + **`23` Same-Creator Contrast Baselines (`<= 1.2x`)**, spanning **`12` paired General-AI Long creators**.
>   - Developer-specialized videos (`20` Shorts + `4` Longs) are cleanly excluded from General-AI laws.
> - **Epistemic Rigor:** All ratios use medians and binary prevalence rates; small-subsample caveats (e.g. `n=4` viral vs `n=2` baseline for Long-Form `intro_cuts_per_10s`/`body_cuts_per_10s`) are explicitly disclosed, and causal inferences / beginner calibrations are tagged `[guess]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered:

| Gate | Rule | Verified `N=176` Cross-Creator Evidence | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`) OR Calm Ducked BGM (`<= -28 dBFS`)** | **`> 40%`** of viral GA Shorts and **`73.8%` (`31/42`)** of GA Longs run **pure dry voice (`0` BGM)**! When BGM is used on Shorts, active ducking lifts **`+0.76` vs `+0.39 dB`** (`r = +0.124`). `0/46` Longs run continuous loud body BGM. | `bgm: none` / `bgm_volume: 0` (pure dry voice PASS) OR `bgm_volume <= 0.30` (target `<= 0.28` / `<= -28 dBFS`) with `>= +10 dB` vocal clearance. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro (`-5.4 pp` Short Drag)** | `follow/subscribe` drags (`10.9%` viral vs `16.3%` baseline Shorts). Winning Short CTAs: `none`/`soft-loop`, `pinned-comment` (`20.3%` vs `16.3%`, `+4.0 pp`), or `comment-keyword` (`10.9%` viral). | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (audited across frontmatter, shot props, and outro narration). |
| **`V03`** | **Immediate Voice + Hook Velocity (`0–5 s` `>= 2` Cuts)** | **`64/64` (`100%`)** of viral GA Shorts start speaking `<= 500 ms` (med **`120 ms`**). **`>= 2` cuts in `0–5 s`** lifts BOTH Shorts (**`+22.8 pp`**: `48.4%` vs `25.6%`, `r = +0.293`) AND Long-Form (**`+11.7 pp`**: `42.1%` vs `30.4%`)! | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`) + `>= 2` cuts in `0–5 s` (`>= 1` minimum for `16:9` intro). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | Real visual receipts lift Shorts **`+10.5 pp`** (`54.7%` vs `44.2%`), and clean `-15..-19 LUFS` vocal presence avoids the weak `-22.8..-27.9 LUFS` flop cluster. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime, `0` promo buzzword dumps, and crisp `-16` to `-19 LUFS` vocals. |

---

## 2. General-AI Shorts (`9:16`): 7 Universal Invariants (`718/770 = 93.25%`, `N=110`)

1. **Immediate Voice Entry (`108/110 = 98.2%`; `64/64 = 100.0%` Viral):** First spoken word lands in `70–200 ms` (`<= 500 ms` ceiling, viral med `120 ms`), zero greetings.
2. **Spoken Filler Hygiene (`107/110 = 97.3%`):** Keep fillers `<= 4.0/min` (median `0.00/min`).
3. **Native `1080×1920` Vertical (`106/110 = 96.4%`):** Clean full-HD `9:16` vertical framing.
4. **Brisk Conversational Tempo (`101/110 = 91.8%`; `95.3%` Viral):** `160–265 WPM` overall (`180–225 WPM` sweet spot; `170–195 WPM` beginner clarity band `[guess]`).
5. **Tight Silence Trimming (`91.8%` ASR `>= 0.65` / `89.1%` Low Dead Air):** Hold `active_speech_ratio 0.75–0.85` and `dead_air (> 600 ms) = 0/min`.
6. **Burned-In Phrase-Chunk Captions (`97/110 = 88.2%`):** Non-karaoke phrase chunks in safe zones (`60%–80%` Y full-frame / `44%–51%` Y split seam **`+12.1 pp`**).
7. **Hook Velocity (`+22.8 pp`) + Mid-Video Re-Hook Floor (`89.1%` Viral vs `81.4%` Baseline, `+7.7 pp`):** Combine `>= 2` cuts in `0–5 s` with a curiosity/stakes reset at `35%–55%` runtime.

### Optional Creator House-Style Levers (`~56%–67%` — Style Amplifiers, NOT Prerequisites)
- **BGM (`~56%`) vs Pure Dry Voice (`> 40%` Viral):** Clean dry voice + crisp SFX matches or beats BGM.
- **`50/50` Split-Screen (`67.2%` Viral, `+11.4 pp`) vs Full-Frame ↔ Screen Demo.**
- **Custom Motion Graphics (`~67%`) vs Raw Zoomed UI / Physical Props.**

---

## 3. `12`-Creator Paired Long-Form (`16:9`): Suite 4 Invariants (`273/286 = 95.45%`, `N=46`) & Paired Contrast

### Universal Long-Form Invariants (`46` Longs across `13` Creators)
- `16:9` framing (`100%`), low fillers `<= 4/min` (`100%`), TTFW `<= 1500 ms` (`95.7%`), Active Speech Ratio `>= 0.65` (`95.7%`), `145–255 WPM` (`95.7%`), **Zero Burned-In Captions (`41/46 = 89.1%`)**, intro faster than body (`8/10 = 80.0%`), and **Pure Dry Voice (`31/42 = 73.8%` GA Longs) OR Two-Zone BGM Drop (`-9` to `-34 dB` after intro; `0/46` loud body BGM)**.

### `12`-Creator Paired Long-Form Viral (`n=19`) vs. Baseline (`n=23`) Discriminators
| Long-Form Signal | Viral GA (`n=19`) | Baseline GA (`n=23`) | Lift / Effect | Rule |
|---|---:|---:|---:|---|
| **Overall Visual Cadence (`Cuts/10s`)** | **`1.50 / 10s`** (`6.61 s` shot) | `1.24 / 10s` (`7.94 s` shot) | **`+0.26/10s` (`r = +0.265`)** | **#1 Visual Driver:** Stay dynamically paced (`1.2–2.2/10s`); never collapse into static `< 0.7/10s` screen slogs! |
| **Beat Pauses (`150–300 ms`) / min** | **`18.18 / min`** | `13.74 / min` | **`+4.44/min` (`r = +0.213`)** | **#1 Prosody Driver:** Crisp conversational beat-pauses beat rushed wall-of-text delivery `[guess]`. |
| **Tempo Variance (`CV`)** | **`0.184`** | `0.178` | `+0.006` (`r = +0.172`) | Expressive vocal dynamics sustain attention over `10–20 min`. |
| **Hook Cuts `0–5 s >= 2`** | **`42.1%` (`8/19`)** | `30.4%` (`7/23`) | **`+11.7 pp` (`r = +0.153`)** | Show visual state changes in the first `5 s` (no `0`-cut cold opens). |
| **Bimodal Two-Speed Pacing** *(caveat: `n=4` V vs `n=2` B)* | Intro `3.38` → Body `1.51/10s` | Intro `2.75` → Body `2.15/10s` | `r = +0.250` / `-0.750` | Fast visual proof intro (`3.0–5.0/10s`) → calm walkthrough body (`1.2–2.2/10s`). |
| **Comprehensive Depth** | **`14.4 min`** | `12.5 min` | **`+1.97 min` (`r = +0.094`)** | Complete A-to-Z systems (`10–22 min`, `8–17` chapters) beat shallow recaps `[guess]`. |

*(Honest v4 Calibration: At `12` paired creators, `Active Speech Ratio >= 0.65` [`95.7%`] and tight silence trimming are proven **hygiene floors**—necessary, but insufficient to rescue a visually static `< 0.7/10s` screen slog or generic listicle.)*

### 4 Proven Long-Form Flop Traps (`0.38x–1.10x`, `23` Verified Baselines Across `12` Creators)
1. **Static `< 0.7 cuts/10s` Screen Slogs & `0`-Cut `0–10 s` Openings (`0.15–0.68 cuts/10s`, `0.59x–0.84x`)** — even fast `235–257 WPM` speech cannot save a frozen screen!
2. **Delayed Silent Cold Opens (`> 1,500–2,500 ms` TTFW) + Early Ad / Sponsor Bloat (`0.73x–1.10x`).**
3. **Under-Mastered Quiet Vocals (`-22.8` to `-27.9 LUFS`, `0.63x–0.91x`)** — target `-15` to `-19 LUFS` broadcast clarity.
4. **Generic Tool-Lists (*"Only AI Tools You Need"*, `0.38x`), Over-Stuffed Hacks (*"40 Hacks"*, `0.48x`), or Narrow News Recaps (`0.63x–0.83x`)** instead of structured single-system masterclasses with a `35%–70%` macro re-hook and copyable description resource.

---

## 4. Honest Boundary Conditions (`N=176`)

- **World-class visual choreography or physical props** can transcend speed/TTFW floors (e.g. a tactile typing cold-open at `165 WPM` hitting `20x` Long-Form, or a `5`-cut visual-proof Short at `158 WPM` hitting `142x`).
- **Extreme topic novelty** can override burned-in captions or generic `follow` CTA drags (`-5.4 pp` average drag, not an absolute impossibility).
- **Rare captioned Long-Form tutorials (`5/46 = 10.9%`)** only succeed when captions stay strictly clear of UI text.
