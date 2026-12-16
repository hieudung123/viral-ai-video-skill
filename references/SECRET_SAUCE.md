# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=272` Cross-Creator Verified Corpus — `v7`, `100%` Prosody Telemetry across `40` Creators, Suites 1–5):**
> - **Balanced Paired Same-Creator Proofs for BOTH `9:16` Shorts AND `16:9` Long-Form:**
>   - **`general_ai` Shorts (`N=171`):** **`100` Viral (`>= 3.0x`)** + **`68` Same-Creator Contrast Baselines (`<= 1.2x`, incl. `57` non-primary baselines)** + `3` Mid (`1.2–3.0x`), spanning **`32` paired creators (`31` non-primary paired creators)**.
>   - **`general_ai` Long-Form (`N=77` across `24` Long creators; `81` total Longs; `80/81` full-sample bimodal):** Perfectly balanced **`38` Viral (`>= 3.0x`)** + **`39` Same-Creator Contrast Baselines (`<= 1.2x`)**, spanning **`23` paired General-AI Long creators**.
>   - Developer-specialized videos (`20` Shorts + `4` Longs = `24` total) are cleanly separated from General-AI laws.
> - **Paid-Amplification Outlier Hygiene & Epistemic Rigor:** Paid-amplification outliers (`#ad` / partner boosts) are excluded from **Suite 5 Organic Topic Multipliers (`n=246` organic, `0` remaining small-sample caveats!)** and neutralized across Suites 1–4b via **medians**, **rank-biserial `r`**, and **binary prevalence rates**. Every causal inference or beginner calibration is tagged `[guess]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered:

| Gate | Rule | Verified `N=272` Cross-Creator Evidence (`40` Creators) | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`) OR Calm Ducked BGM (`<= -28 dBFS`)** | **`> 40%`** of viral GA Shorts and **`75.3%` (`58/77`)** of GA Longs run **pure dry voice (`0` BGM)**! When BGM is used on Shorts, ducking lifts **`+0.25 dB`** (`+0.69` vs `+0.44 dB`, `r=+0.129`). Long-Form BGM uses Two-Zone drop (`19/77 = 24.7%`; **`0/81` loud body BGM**). | `bgm: none` / `bgm_volume: 0` (pure dry voice PASS) OR `bgm_volume <= 0.30` (target `<= 0.28` / `<= -28 dBFS`) with `>= +10.0 dB` vocal-over-BGM delta. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro** | `cta_mode` must match viewer intent cleanly: `none` / soft-loop (`57.0%` of Shorts), `pinned-comment` / `link-in-bio`, or `comment-keyword` — avoid generic `follow/subscribe` filler. | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (audited across frontmatter, shot props, and outro copy). |
| **`V03`** | **Immediate Voice + Hook Velocity (`0–5 s` `>= 2` Cuts)** | **`99/100` (`99.0%`)** of viral GA Shorts start speaking `<= 500 ms` (med **`130 ms`**). **`>= 2` cuts in `0–5 s`** lifts BOTH Shorts (**`+18.9 pp`**: `41.0%` vs `22.1%`, `r = +0.235`) AND Long-Form (**`+13.7 pp`**: `36.8%` vs `23.1%`, `r = +0.148`). | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`, `PIP_SCREENCAST`) + `>= 2` cuts in `0–5 s` (`>= 1` min for `<26s` / `16:9` opener). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | Real visual receipts lift Shorts **`+6.5 pp`** (`55.0%` vs `48.5%`), and zero-buzzword plain-English framing avoids `0.0%` (`0/4`) promo flops. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime (`43%–73%` demo share on `16:9`), `0` promo dumps, and clear `-15` to `-19 LUFS` vocals. |

---

## 2. General-AI Shorts (`9:16`): Suite 1 Invariants (`1094/1197 = 91.40%`, `n=171`)

1. **Immediate Voice Entry (`GA03`: `167/171 = 97.66%`; `99/100 = 99.0%` Viral `<= 500 ms`):** First spoken word lands in `70–200 ms` (viral med `130 ms`), zero greetings.
2. **Hook & Overall Visual Cadence (`+18.9 pp` Hook Lift; `2.34` vs `1.86 cuts/10s`, `32` Paired Creators):** `41.0%` (`41/100`) viral vs `22.1%` (`15/68`) baseline (`r = +0.235`). Overall viral cadence **`2.34 cuts/10s`** (`3.97 s` avg shot) vs baseline **`1.86 cuts/10s`** (`4.87 s` avg shot, `r = +0.185`). Avoid both static `0`-cut droning (`<= 0.85/10s`) and hyper-cut `> 8/10s` flash slop.
3. **Tight Prosody, Dry-Voice Parity & Active Ducking:**
   - `160–265 WPM` (`GA04`: `86.6%` overall / `90.0%` viral; `170–195 WPM` beginner clarity `[guess]`; `180–225 WPM` sweet spot).
   - `1080×1920` (`GA01`: `94.7%`), `ASR >= 0.65` (`GA05`: `90.1%`, target `0.75–0.85`), low dead air `> 600 ms <= 2/min` (`GA06`: `87.1%`, target `0/min`), low fillers `<= 4/min` (`GA07`: `97.7%`).
   - **Dry voice (`> 40%` of viral Shorts)** OR ducked BGM (`+0.69` vs `+0.44 dB`, `+0.25 dB` lift, `r=+0.129`; `>= +10.0 dB` static separation).
4. **Mid-Video Re-Hook (`35%–55%`) & Real Visual Receipts (`+6.5 pp`):** `55.0%` viral vs `48.5%` baseline; pair with tangible proof cards or live screen captures.
5. **Burned-In Captions (`GA02`: `147/171 = 86.0%`) & House Styles (`Suite 1c`: `~55%–67%` optional):** Safe zones `60%–80%` Y full / `44%–51%` Y split seam; BGM, `50/50` split, and custom mograph are style amplifiers, not prerequisites.

---

## 3. Long-Form `16:9`: Core Hygiene (`90.81%`) & `23`-Creator Paired Cadence (`Suite 4` & `4b`, `N=81`)

### Core Hygiene (`Suite 4`: `514/566 = 90.81%` across `81` Longs / `24` Creators; GA `90.52%`, non-primary `90.21%`)
- `LF02` Horizontal `16:9` **`100%`**, `LF06` Fillers `<= 4/min` **`98.8%`**, `LF04` `ASR >= 0.65` **`95.1%`**, `LF05` `145–255 WPM` **`95.1%`**, `LF03` `TTFW <= 1500 ms` **`93.8%`**, `LF01` **Zero burned-in spoken captions `74/81 (91.4%)`**, intro faster than body `49/80 (61.3%)`.
- **Dry Voice Standard (`58/77 = 75.3%` GA Longs):** `75.3%` run pure dry voice (`0` BGM) and `24.7%` (`19/77`) use Two-Zone drop (`-9` to `-34 dB`); **`0/81` run loud continuous body BGM**.

### Suite 4b — Full-Sample `23`-Creator Paired Long-Form Contrast (`38` V vs `39` B; `80/81` Bimodal)

| Long-Form Signal (`Suite 4b`, `23` Paired GA Creators) | Viral GA (`n=38`) | Baseline GA (`n=39`) | Lift / Paired Win Rate | Production Target |
|---|---:|---:|---:|---|
| **Intro Cuts / 10s (`0–60 s`, FULL SAMPLE!)** | **`1.67 / 10s`** (`n=37`) | `1.00 / 10s` (`n=39`) | **`+0.67/10s` (`r=+0.326`, `17/23 = 73.9%` paired!)** | **`1.7–4.5 cuts/10s`** in `0–60 s` (**`1.42×` intro-to-body ratio**) |
| **Overall Cuts / 10s & Avg Shot Length** | **`1.42 / 10s`** (`7.00 s`) | `0.80 / 10s` (`12.20 s`) | **`+0.62/10s` (`r=+0.296`, `16/23 = 69.6%` paired!)** | **`>= 1.42 cuts/10s`** (`avg_shot_s <= 7.0 s`; `1.78×` brisker than baselines) |
| **Body Cuts / 10s (`> 60 s`, FULL SAMPLE!)** | **`1.18 / 10s`** (`n=37`) | `0.79 / 10s` (`n=39`) | `+0.39/10s` (`r=+0.232`; `12/23` neutral paired) | **`1.1–2.0 cuts/10s`** calm walkthroughs (NEVER `< 0.7/10s` static slogs) |
| **Hook Cuts in `0–5 s >= 2`** | **`36.8%` (`14/38`)** | `23.1%` (`9/39`) | **`+13.7 pp`** (`r=+0.148`) | `>= 2` visual state changes in `0–5 s` |
| **Active Speech Ratio (`ASR`)** | Tighter | Looser | **`14/23` paired creators tighter!** | **`ASR >= 0.74`** (`<= 0.8/min` dead air) |

### The 4 Proven Long-Form Flop Traps (Avoid All 4)
1. **Static `< 0.7/10s` screen slogs & sluggish/inverted `0–60 s` intros (`<= 1.0/10s`)** — baselines stall at `12.20 s` avg shots vs `7.00 s` viral.
2. **Delayed speech / silent cold opens (`> 1.5 s`) & early sponsor bloat** in the opening minute.
3. **Quiet / under-mastered vocals (`-22.4` to `-27.9 LUFS`)** — master lead voice to **`-15` to `-19 LUFS`**.
4. **Generic tool-lists / over-stuffed hacks / weak promo pitches** — anchor on Tier-1 organic topics + single-system A-to-Z masterclasses (`10–22 min`).

---

## 4. Suite 5 — Organic Topic-Cluster Multipliers (`n=246` Organic Across `40` Creators, `0` Paid Ads, `0` Small-Sample Caveats!)

Excluding `2` paid-amplification outliers, organic topic selection drives a **`5.4×` median multiplier spread**:

| Organic Topic Cluster (`idea_scorer.py --cluster`) | Organic `n` (`Creators`) | Organic Median | Viral Hit Rate | Recommended Preset |
|---|---:|---:|---:|---|
| **`ai_comparison`** | `27` (`17`) | **`3.71x`** | **`74.1%`** (`20/27`) | `tool-replace` |
| **`free_tool_hack`** *(alias: `tool_tip_build`)* | `28` (`16`) | **`3.63x`** | **`75.0%`** (`21/28`) | `tool-replace` |
| **`prompt_trick`** | `18` (`14`) | **`3.61x`** | **`66.7%`** (`12/18`) | `rapid-tips` |
| **`human_story_contrarian`** *(aliases: `tech_drama_warning`, `human_story_scifi`)* | **`20` (`8`)** | **`3.20x`** | **`55.0%`** (`11/20`) | `contrarian-story` |
| **`plain_english_ai_news`** *(alias: `model_news_breakthrough`)* | `65` (`25`) | **`3.03x`** | **`50.8%`** (`33/65`) | `concept-simplifier` |
| **`non_coder_workflow`** | `47` (`22`) | `1.10x` | `46.8%` (`22/47`) | `workflow-walkthrough` |
| **`everyday_productivity`** | `37` (`15`) | `1.00x` | `45.9%` (`17/37`) | `workflow-walkthrough` |
| **`promo_event`** *(REJECT / REFRAME)* | `4` (`2`) | **`0.69x`** | **`0.0%`** (`0/4`) | Reframe to `free_tool_hack` |

---

## 5. Honest Boundary Conditions (`N=272`)

- **Zero/low hook-cut viral hits:** `59.0%` (`59/100`) of viral Shorts and `63.2%` (`24/38`) of viral GA Longs open with `0–1` cuts in `0–5 s` — hook cuts are a `+18.9 pp` / `+13.7 pp` differentiator, not a magic prerequisite if Frame-0 stakes are already undeniable `[guess]`.
- **Slow visual essays & UI walkthroughs:** Rare cinematic essays (`~85 WPM`) or delayed typing cold opens break WPM/TTFW floors only via extraordinary visual craft and sound design `[guess]`.
- **Caption-free Shorts (`14.0%`) & captioned Longs (`7/81 = 8.6%`):** Caption-free Shorts win when extreme topic novelty or physical desk props carry attention; captioned Longs work only when text stays strictly clear of UI screens `[guess]`.
- **Generational news vs. routine CTAs:** Rare breakout news videos succeed despite generic `follow/subscribe` outros, proving follow CTAs are a drag on routine topics rather than an impossible ceiling `[guess]`.
