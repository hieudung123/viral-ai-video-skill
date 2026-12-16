# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=160` Cross-Creator Verified Corpus — `100%` Prosody Telemetry across `33` Creators):**
> - **Paired Same-Creator Proofs for BOTH `9:16` Shorts AND `16:9` Long-Form:**
>   - **`general_ai` Shorts (`N=107`):** `64` Viral (`>= 3.0x`) + **`40` Same-Creator Contrast Baselines (`<= 1.2x`)** + `3` Mid, spanning **`17` paired creators**.
>   - **`general_ai` Long-Form (`N=29` across `13` Long creators; `33` total Longs):** `19` Viral (`>= 3.0x`) + **`10` Same-Creator Contrast Baselines (`<= 1.2x`)**, spanning **`6` paired General-AI Long creators**.
>   - Developer-specialized videos (`20` Shorts + `4` Longs) are cleanly excluded from General-AI laws.
> - **Epistemic Rigor:** All ratios use medians and binary prevalence rates; small-subsample caveats (e.g. `n=4` viral vs `n=1` baseline for Long-Form `intro_cuts_per_10s`) are explicitly disclosed, and causal inferences / beginner calibrations are tagged `[guess]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered:

| Gate | Rule | Verified `N=160` Cross-Creator Evidence | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`) OR Calm Ducked BGM (`<= -28 dBFS`)** | **`> 40%`** of viral GA Shorts and **`73.7%` (`14/19`)** of viral GA Longs run **pure dry voice (`0` BGM)**! When BGM is used on Shorts, active ducking lifts **`+0.76` vs `+0.35 dB`** (`r = +0.139`). `0/33` Longs run continuous loud body BGM. | `bgm: none` / `bgm_volume: 0` (pure dry voice PASS) OR `bgm_volume <= 0.30` (target `<= 0.28` / `<= -28 dBFS`) with `>= +10 dB` vocal clearance. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro (`-6.6 pp` Short Drag)** | `follow/subscribe` drags (`10.9%` viral vs `17.5%` baseline Shorts). Winning Short CTAs: `none`/`soft-loop`, `pinned-comment` (`20.3%`, `+2.8 pp`), or `comment-keyword` (`10.9%` vs `5.0%`, `+5.9 pp` — doubling baseline share!). | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (audited across frontmatter, shot props, and outro narration). |
| **`V03`** | **Immediate Voice + Hook Velocity (`0–5 s` `>= 2` Cuts)** | **`64/64` (`100%`)** of viral GA Shorts start speaking `<= 500 ms` (med **`120 ms`**). **`>= 2` cuts in `0–5 s`** is the **`#1` binary discriminator** on BOTH Shorts (**`+20.9 pp`**: `48.4%` vs `27.5%`) AND Long-Form (**`+22.1 pp`**: `42.1%` vs `20.0%`)! | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`) + `>= 2` cuts in `0–5 s` (`>= 1` minimum for `16:9` intro). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | Real visual receipts lift Shorts (`+7.2 pp`), and tight vocal presence (`-16..-19 LUFS`) avoids the weak `-24..-28 LUFS` flop cluster seen in both Short and Long baselines. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime, `0` promo buzzword dumps, and crisp `-16` to `-19 LUFS` vocals. |

---

## 2. General-AI Shorts (`9:16`): 7 Universal Invariants (`702/749 = 93.72%`, `N=107`)

1. **Immediate Voice Entry (`106/107 = 99.1%`; `64/64 = 100.0%` Viral):** First spoken word lands in `70–200 ms` (`<= 500 ms` ceiling, viral med `120 ms`), zero greetings.
2. **Spoken Filler Hygiene (`104/107 = 97.2%`):** Keep fillers `<= 4.0/min` (median `0.00/min`).
3. **Native `1080×1920` Vertical (`103/107 = 96.3%`):** Clean full-HD `9:16` vertical framing.
4. **Brisk Conversational Tempo (`100/107 = 93.5%`; `95.3%` Viral):** `160–265 WPM` overall (`180–225 WPM` sweet spot; `170–195 WPM` beginner clarity band `[guess]`).
5. **Tight Silence Trimming (`92.5%` ASR `>= 0.65` / `89.7%` Low Dead Air):** Hold `active_speech_ratio 0.75–0.85` and `dead_air (> 600 ms) = 0/min`.
6. **Burned-In Phrase-Chunk Captions (`94/107 = 87.9%`):** Non-karaoke phrase chunks in safe zones (`60%–80%` Y full-frame / `44%–51%` Y split seam `+9.1 pp`).
7. **Hook Velocity (`+20.9 pp`) + Mid-Video Re-Hook Floor (`89.1%` Viral vs `80.0%` Baseline, `+9.1 pp`):** Combine `>= 2` cuts in `0–5 s` with a curiosity/stakes reset at `35%–55%` runtime.

### Optional Creator House-Style Levers (`~58%–67%` — Style Amplifiers, NOT Prerequisites)
- **BGM (`~58%`) vs Pure Dry Voice (`> 40%` Viral):** Clean dry voice + crisp SFX matches or beats BGM.
- **`50/50` Split-Screen (`67.2%` Viral, `+7.2 pp`) vs Full-Frame ↔ Screen Demo.**
- **Custom Motion Graphics (`~67%`) vs Raw Zoomed UI / Physical Props.**

---

## 3. Multi-Creator Long-Form (`16:9`): Suite 4 Invariants (`197/207 = 95.17%`, `N=33`) & Paired Contrast (`6` Paired Creators)

### Universal Long-Form Invariants (`33` Longs across `13` Creators)
- `16:9` framing (`100%`), low fillers `<= 4/min` (`100%`), `145–255 WPM` (`97.0%`), TTFW `<= 1500 ms` (`93.9%`), Active Speech Ratio `>= 0.65` (`93.9%`), **Zero Burned-In Captions (`30/33 = 90.9%`)**, and **Pure Dry Voice (`22/29 = 75.9%` GA Longs) OR Two-Zone BGM Drop (`-9` to `-34 dB` after intro; `0/33` loud body BGM)**.

### Paired Same-Creator Long-Form Viral (`n=19`) vs. Baseline (`n=10`) Discriminators
| Long-Form Signal | Viral GA (`n=19`) | Baseline GA (`n=10`) | Lift / Effect | Rule |
|---|---:|---:|---:|---|
| **Active Speech Ratio (ASR)** | **`0.778`** | `0.715` | **`+0.063` (`r = +0.421`)** | **#1 Prosody Driver:** Edit pauses tightly (`>= 0.75`); never leave `loose` silence trim. |
| **Overall Narration WPM** | **`206.1 WPM`** | `191.1 WPM` | **`+15.0 WPM` (`r = +0.347`)** | Keep sustained energy (`185–222 WPM`); avoid sluggish `< 155 WPM` delivery. |
| **Hook Cuts `0–5 s >= 2`** | **`42.1%` (`8/19`)** | `20.0%` (`2/10`) | **`+22.1 pp` (`r = +0.263`)** | **#1 Binary Driver:** Show rapid visual proof in the first `5 s` (no `0`-cut cold opens). |
| **Bimodal Two-Speed Pacing** *(caveat: `n=4` V vs `n=1` B)* | Intro `3.38` → Body `1.51/10s` | Intro `1.50` → Body `1.87/10s` | `r = +0.500` / `-0.500` | Fast visual proof intro (`3.0–5.0/10s`) → calm walkthrough body (`1.2–2.2/10s`). |
| **TTFW & Dead Air** | `160 ms` / `0.71/min` | `185 ms` / `0.84/min` | `-25 ms` / `-0.13/min` | Enter `<= 250 ms`; keep dead air `<= 0.8/min`. |
| **Complete System Depth** | **`14.4 min`** | `11.6 min` | **`+2.9 min` (`r = +0.179`)** | Complete A-to-Z systems (`10–22 min`, `8–17` chapters) beat shallow `6–11 min` recaps `[guess]`. |

### 4 Proven Long-Form Flop Traps (`0.48x–0.91x`)
1. **`0`-Cut Static `0–10 s` Openings + `loose` Silence Trim + Sub-`150 WPM` Sluggishness (`0.59x–0.79x`).**
2. **Delayed Silent Cold Opens (`> 1,500–2,500 ms` TTFW) + Early Ad Bloat (`0.73x`).**
3. **Under-Mastered Quiet Vocals (`-23.8` to `-27.9 LUFS`) + Low Active Speech (`0.63–0.70`, `0.71x–0.91x`).**
4. **Bloated Unfocused Listicles (*"40 Hacks"*, `0.48x`) or Shallow News Recaps (`6.8 min`, `0.83x`)** instead of structured step-by-step systems with a `35%–70%` macro re-hook (`100%` of viral Longs) and a copyable description resource.

---

## 4. Honest Boundary Conditions (`N=160`)

- **World-class visual choreography or physical props** can transcend speed/TTFW floors (e.g. a tactile typing cold-open at `165 WPM` hitting `20x` Long-Form, or a `5`-cut visual-proof Short at `158 WPM` hitting `142x`).
- **Extreme topic novelty** can override burned-in captions or generic `follow` CTA drags (`-6.6 pp` average drag, not an absolute impossibility).
- **Rare captioned Long-Form tutorials (`3/33 = 9.1%`)** only succeed when captions stay strictly clear of UI text.
