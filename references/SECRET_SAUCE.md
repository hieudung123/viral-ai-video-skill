# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=249` Cross-Creator Verified Corpus — `v2.3`, `100%` Prosody Telemetry across `35` Short Creators & `22` Long Creators, Suites 1–5):**
> - **Balanced Paired Same-Creator Proofs for BOTH `9:16` Shorts AND `16:9` Long-Form:**
>   - **`general_ai` Shorts (`N=152` across `32` creators):** `88` Viral (`>= 3.0x`) + **`61` Same-Creator Contrast Baselines (`<= 1.2x` across `27` creators, incl. `50` non-primary baselines across `26` paired creators)** + `3` Mid.
>   - **`general_ai` Long-Form (`N=73` across `22` creators; `77` total Longs):** **`36` Viral (`>= 3.0x`)** + **`37` Same-Creator Contrast Baselines (`<= 1.2x`)**, spanning **`21/21` strictly paired General-AI Long creators** (`34` V vs `37` B in `Suite 4b`).
>   - Developer-specialized videos (`20` Shorts across `9` creators + `4` Longs across `2` creators) are cleanly separated from General-AI laws.
> - **Paid-Amplification Outlier Hygiene & Epistemic Rigor:** Paid-amplification outliers (`#ad` / partner boosts) are excluded from **Suite 5 Organic Topic Multipliers (`n=223` organic)** and neutralized across Suites 1–4b via **medians**, **rank-biserial `r`**, and **binary prevalence rates**. Every causal inference or beginner calibration is tagged `[guess]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered:

| Gate | Rule | Verified `N=249` Cross-Creator Evidence | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`) OR Calm Ducked BGM (`<= -28 dBFS`)** | **`54.5%` (`48/88`)** of viral GA Shorts and **`74.0%` (`54/73`)** of GA Longs run **pure dry voice (`0` BGM)**! When BGM is used on Shorts, ducking lifts **`+0.30 dB`** (`+0.690` vs `+0.390 dB`). Long-Form BGM stays `-22` to `-33 dB` / Two-Zone (`0` loud body BGM). | `bgm: none` / `bgm_volume: 0` (pure dry voice PASS) OR `bgm_volume <= 0.30` (target `<= 0.28` / `<= -28 dBFS`) with `>= +10.0 dB` vocal-over-BGM delta. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro** | `cta_mode` must match viewer intent cleanly: `none` / soft-loop, `pinned-comment`, or `comment-keyword` (heavy link/promo CTAs skew baseline on Longs `-12.5 pp`). | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (audited across frontmatter, shot props, and outro copy). |
| **`V03`** | **Immediate Voice + Hook Velocity (`0–5 s` `>= 2` Cuts)** | **`88/88` (`100.0%`)** of viral GA Shorts start speaking `<= 500 ms` (med **`130.0 ms`**). **`>= 2` cuts in `0–5 s`** lifts BOTH Shorts (**`+19.7 pp`**: `44.3%` vs `24.6%`, `r = +0.280`) AND Long-Form (**`+11.7 pp`**: `33.3%` vs `21.6%`). | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`, `PIP_SCREENCAST`) + `>= 2` cuts in `0–5 s` (`>= 1` min for `<26s` / `16:9` opener). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | Real visual receipts lift Shorts **`+9.8 pp`** (`55.7%` vs `45.9%`), and zero-buzzword plain-English framing avoids `0.0%` promo flops. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime (`43%–73%` demo share on `16:9`), `0` promo dumps, and clear `-14` to `-22 LUFS` vocals. |

---

## 2. General-AI Shorts (`9:16`): Suite 1 Invariants (`980/1064 = 92.11%`, `n=152`)

1. **Immediate Voice Entry (`GA03`: `149/152 = 98.03%`; `88/88 = 100.0%` Viral `<= 500 ms`):** First spoken word lands in `40–200 ms` (viral med `130.0 ms`), zero greetings.
2. **Hook & Overall Visual Cadence (`+19.7 pp` Hook Lift; `+0.735 cuts/10s`, `17/26` Paired `V>B`):** `44.3%` viral vs `24.6%` baseline (`r = +0.280`; `+15.8 pp` non-primary `Suite 2b`). Overall viral cadence **`2.615 cuts/10s`** (`3.49 s` avg shot) vs baseline **`1.880 cuts/10s`** (`4.80 s` avg shot, `r = +0.206` / `-0.200`).
3. **Tight Prosody, Dry-Voice Majority & Active Ducking:**
   - `160–265 WPM` (`GA04`: `86.84%` overall / `89.77%` viral; `170–195 WPM` beginner clarity `[guess]`; note `8` slow visual-walkthrough viral outliers win at `51–158 WPM` `[guess]`).
   - `ASR >= 0.65` (`GA05`: `90.79%`, viral med `0.796`), dead air `<= 2/min` (`GA06`: `88.16%`, med `0.00/min`), fillers `<= 4/min` (`GA07`: `97.37%`, med `0.00/min`).
   - **Dry voice (`54.5%` = `48/88` viral)** OR ducked BGM (`+0.690` vs `+0.390 dB`, `+0.300 dB` lift; `>= +10.0 dB` static separation).
4. **Mid-Video Re-Hook Floor (`92.0%` V / `86.9%` B) & Real Visual Receipts (`+9.8 pp`):** Mandatory `35%–55%` curiosity reset + tangible proof.
5. **Burned-In Captions (`GA02`: `86.84%`) & House Styles (`Suite 1c`: `53.07%`):** Safe zones `60%–80%` Y full / `44%–51%` Y split seam (`15/88 = 17.0%` caption-free viral hits exist for visual essays/demos); `50/50` split (`61.84%`), custom mograph (`50.66%`), and BGM (`46.71%`) are optional style choices.

---

## 3. Long-Form `16:9`: Core Hygiene (`95.45%`) & Sustained Cut Cadence (`Suite 4` & `4b`, `N=77`)

### Core Hygiene (`Suite 4`: `487/537 = 90.69%` across `77` Longs; Core 6 `LF01–LF06`: `441/462 = 95.45%`)
- `LF02` Horizontal `16:9` **`77/77 (100.0%)`**, `LF06` Fillers `<= 4/min` **`76/77 (98.70%)`**, `LF04` `ASR >= 0.65` **`73/77 (94.81%)`**, `LF05` `145–255 WPM` **`73/77 (94.81%)`**, `LF03` `TTFW <= 1500 ms` **`72/77 (93.51%)`**, `LF01` Zero burned-in spoken captions **`70/77 (90.91%)`** (`66/73 = 90.41%` GA).
- **Dry Voice Standard (`54/73 = 74.0%` GA Longs):** `72.2%` (`26/36`) viral and `75.7%` (`28/37`) baseline run **`0` BGM** (`27.8%` viral use restrained/Two-Zone `-22` to `-33 dB` beds).

### Refutation of `LF07` (`Intro >= 1.3x Body`) & `21/21`-Creator Sustained Cadence Laws (`Suite 4b`: `36` V vs `37` B)
> **Critical Scientific Refutation (`v2.3`):** Across `75` Longs with segment telemetry, **`LF07` (`intro >= 1.3x body`) failed at `46/75 = 61.33%`** (`43/71 = 60.56%` GA), and **viral (`22/35 = 62.9%`, med `1.62x`) vs baseline (`21/36 = 58.3%`, med `1.57x`) are statistically identical!** Do NOT gate Long-Form on an artificial intro-to-body ratio. Enforce **sustained absolute cut cadence across BOTH Intro AND Body**:

| Long-Form Signal (`Suite 4b`, `21/21` Paired) | Viral GA (`n=36`) | Baseline GA (`n=37`) | Lift / Paired Win Rate | Production Floor |
|---|---:|---:|---:|---|
| **Overall Cuts / 10s** | **`1.45 / 10s`** (`6.865 s` shot) | `0.82 / 10s` (`11.97 s` shot) | **`+0.63/10s` (`r=+0.288`, `14/21` `V>B`)** | **`>= 1.45 cuts/10s`** (`avg_shot_s <= 6.9 s`) |
| **Intro Cuts / 10s (`0–60 s`)** | **`1.67 / 10s`** (`n=35`) | `1.00 / 10s` (`n=36`) | **`+0.67/10s` (`r=+0.282`, `14/21` `V>B`)** | **`>= 1.67 cuts/10s`** in `0–60 s` |
| **Body Cuts / 10s (`> 60 s`)** | **`1.20 / 10s`** (`n=35`) | `0.745 / 10s` (`n=36`) | **`+0.455/10s` (`r=+0.263`, `11/21` `V>B`)** | **`>= 1.20 cuts/10s`** sustained past minute `1` |
| **Hook Cuts in `0–5 s >= 2`** | **`33.3%` (`12/36`)** | `21.6%` (`8/37`) | **`+11.7 pp`** (`r=+0.111`) | `>= 2` visual shifts in `0–5 s` when opening w/ proof |
| **Depth & Chapters** | `12.7 min` \| `1.50 ch` | `12.6 min` \| `0.49 ch` | **`14/21` paired `+33.8 s`** | `12–21 min`, `6–10` chapters, `45%–60%` macro re-hook |

---

## 4. Suite 5 — Organic Topic-Cluster Multipliers (`n=223` Organic, `2` Paid-Ad Outliers Excluded)

| Organic Topic Cluster (`idea_scorer.py --cluster`) | `N` (`Creators`) | Organic Median | Viral Hit Rate | Recommended Preset |
|---|---:|---:|---:|---|
| **`ai_comparison`** | `26` (`16`) | **`3.73x`** | **`76.9%`** (`20/26`) | `tool-replace` |
| **`free_tool_hack`** *(alias: `tool_tip_build`)* | `26` (`14`) | **`3.63x`** | **`73.1%`** (`19/26`) | `tool-replace` |
| **`prompt_trick`** | `16` (`13`) | **`3.61x`** | **`62.5%`** (`10/16`) | `rapid-tips` |
| **`plain_english_ai_news`** *(alias: `model_news_breakthrough`)* | `65` (`24`) | **`3.03x`** | **`50.8%`** (`33/65`) | `concept-simplifier` |
| **`human_story_contrarian`** *(aliases: `tech_drama_warning`, `human_story_scifi`)* | `7` (`2`) | **`2.88x`** | `42.9%` (`3/7`) | `contrarian-story` |
| **`everyday_productivity`** | `36` (`14`) | `1.00x` | `47.2%` (`17/36`) | `workflow-walkthrough` |
| **`non_coder_workflow`** | `43` (`19`) | `1.10x` | `46.5%` (`20/43`) | `workflow-walkthrough` |
| **`promo_event`** *(REJECT / REFRAME)* | `4` (`2`) | **`0.69x`** | **`0.0%`** (`0/4`) | Reframe to `free_tool_hack` |

---

## 5. Honest Boundary Conditions (`N=249`)

- **Zero/low hook-cut viral hits:** `55.7%` (`49/88`) of viral Shorts and `66.7%` (`24/36`) of viral GA Longs open with `0–1` cuts in `0–5 s` — hook cuts are a `+19.7 pp` / `+11.7 pp` differentiator, not a magic prerequisite if Frame-0 stakes are already undeniable `[guess]`.
- **Slow visual essays & UI walkthroughs:** `8` viral Shorts (`51–158 WPM`) and slow Long essays (`80–90 WPM`) succeed below `160 WPM` when visual choreography or step-by-step UI carries attention `[guess]`.
- **Rare captioned Long-Form tutorials (`7/77 = 9.1%`):** Only work when high-contrast captions never collide with on-screen UI text `[guess]`.
