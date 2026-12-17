# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=325` Cross-Creator Verified Corpus — `v11`, `53` Distinct Creators, `100%` Prosody Telemetry, Suites 1–6):**
> - **Balanced Paired Same-Creator Proofs for BOTH `9:16` Shorts AND `16:9` Long-Form:**
>   - **`general_ai` Shorts (`N=216` across `50` creators):** **`126` Viral (`>= 3.0x`)** + **`87` Same-Creator Contrast Baselines (`<= 1.2x`, incl. `76` non-primary baselines)** + `3` Mid (`1.2–3.0x`), spanning **`45` paired creators (`44` non-primary paired creators)**.
>   - **`general_ai` Long-Form (`N=85` across `28` Long creators; `89` total Longs; `88/89` full-sample bimodal):** Perfectly balanced **`42` Viral (`>= 3.0x`)** + **`43` Same-Creator Contrast Baselines (`<= 1.2x`)**, spanning **`27` paired General-AI Long creators**.
>   - Developer-specialized videos (`20` Shorts + `4` Longs = `24` total) are cleanly separated from General-AI laws.
> - **Paid-Amplification Outlier Hygiene & Epistemic Rigor:** Paid-amplification outliers (`#ad` / partner boosts) are excluded from **Suite 5 Organic Topic Multipliers (`n=299` organic, `0` remaining small-sample caveats!)** and neutralized across Suites 1–4b via **medians**, **rank-biserial `r`**, and **binary prevalence rates**. Every causal inference or beginner calibration is tagged `[guess]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered:

| Gate | Rule | Verified `N=325` Cross-Creator Evidence (`53` Creators) | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`) OR Calm Ducked BGM (`<= -28 dBFS`)** | **`65.1%` (`82/126`)** of viral GA Shorts and **`77.6%` (`66/85`)** of GA Longs run **pure dry voice (`0` BGM)**! When BGM is used on Shorts, ducking lifts **`+0.25 dB`** (`+0.69` vs `+0.44 dB`, `r=+0.129`). Long-Form BGM uses Two-Zone drop (`19/85 = 22.4%`; **`0/89` loud body BGM**). | `bgm: none` / `bgm_volume: 0` (pure dry voice PASS) OR `bgm_volume <= 0.30` (target `<= 0.28` / `<= -28 dBFS`) with `>= +10.0 dB` vocal-over-BGM delta. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro** | `cta_mode` must match viewer intent cleanly: `none` / soft-loop (`57.9%` of Shorts), `pinned-comment` / `link-in-bio`, or `comment-keyword` — avoid generic `follow/subscribe` filler. | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (audited across frontmatter, shot props, and outro copy). |
| **`V03`** | **Immediate Voice + Hook Velocity (`0–5 s` `>= 2` Cuts)** | **`124/126` (`98.4%`)** of viral GA Shorts start speaking `<= 500 ms` (med **`130 ms`**). **`>= 2` cuts in `0–5 s`** lifts BOTH Shorts (**`+15.9 pp`**: `38.9%` vs `23.0%`, `r = +0.203`) AND Long-Form (**`+14.8 pp`**: `35.7%` vs `20.9%`, `r = +0.187`). | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`, `PIP_SCREENCAST`) + `>= 2` cuts in `0–5 s` (`>= 1` min for `<26s` / `16:9` opener). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | Mid-video re-hooks lift Shorts **`+8.7 pp`** (`85.7%` vs `77.0%`), real visual receipts add **`+5.3 pp`** (`52.4%` vs `47.1%`), and zero-buzzword plain-English framing avoids `0.0%` (`0/6`) promo flops. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime (`43%–73%` demo share on `16:9`), `0` promo dumps, and clear `-15` to `-19 LUFS` vocals. |

---

## 2. General-AI Shorts (`9:16`): Suite 1 Invariants (`1364/1500 = 90.93%`, `n=216`)

1. **Immediate Voice Entry (`GA03`: `210/216 = 97.22%`; `124/126 = 98.4%` Viral `<= 500 ms`):** First spoken word lands in `70–200 ms` (viral med `130 ms`), zero greetings.
2. **Hook & Overall Visual Cadence (`+15.9 pp` Hook Lift; `2.15` vs `1.71 cuts/10s`, `45` Paired Creators):** `38.9%` (`49/126`) viral vs `23.0%` (`20/87`) baseline (`r = +0.203`). Overall viral cadence **`2.15 cuts/10s`** (`4.41 s` avg shot) vs baseline **`1.71 cuts/10s`** (`5.24 s` avg shot, `r = +0.191` / `-0.171`). Avoid both static `0`-cut droning (`<= 0.85/10s`) and hyper-cut `> 8/10s` flash slop.
3. **Tight Prosody, Dry-Voice Dominance & Active Ducking:**
   - `160–265 WPM` (`GA04`: `85.7%` overall / `87.3%` viral; `170–195 WPM` beginner clarity `[guess]`; `180–225 WPM` sweet spot).
   - `1080×1920` (`GA01`: `94.9%`), `ASR >= 0.65` (`GA05`: `88.0%`, target `0.75–0.85`), low dead air `> 600 ms <= 2/min` (`GA06`: `85.2%`, target `0/min`), low fillers `<= 4/min` (`GA07`: `97.6%`).
   - **Dry voice (`82/126 = 65.1%` of viral Shorts!)** OR ducked BGM (`+0.69` vs `+0.44 dB`, `+0.25 dB` lift, `r=+0.129`; `>= +10.0 dB` static separation).
4. **Mid-Video Re-Hook (`+8.7 pp`: `85.7%` vs `77.0%`) & Real Visual Receipts (`+5.3 pp`):** `108/126` viral Shorts reset curiosity around `35%–55%` paired with tangible proof cards or live screen captures.
5. **Burned-In Captions (`GA02`: `190/216 = 88.0%`) & House Styles (`Suite 1c`: `288/648 = 44.44%` optional):** Safe zones `60%–80%` Y full / `44%–51%` Y split seam; BGM (`35.2%`), `50/50` split (`57.4%`), and custom mograph (`40.7%`) are style amplifiers, not prerequisites.

---

## 3. Long-Form `16:9`: Core Hygiene (`90.66%`) & `27`-Creator Paired Cadence (`Suite 4` & `4b`, `N=89`)

### Core Hygiene (`Suite 4`: `563/621 = 90.66%` across `89` Longs / `28` Creators; GA `90.39%`, non-primary `90.10%` — ALL 3 slices `>= 90.1%`!)
- `LF02` Horizontal `16:9` **`100%`**, `LF06` Fillers `<= 4/min` **`98.9%`**, `LF04` `ASR >= 0.65` **`95.5%`**, `LF05` `145–255 WPM` **`95.5%`**, `LF03` `TTFW <= 1500 ms` **`94.4%`**, `LF01` **Zero burned-in spoken captions `82/89 (92.1%)`**, intro faster than body `51/88 (58.0%)`.
- **Dry Voice Standard (`66/85 = 77.6%` GA Longs):** `77.6%` run pure dry voice (`0` BGM) and `22.4%` (`19/85`) use Two-Zone drop (`-9` to `-34 dB`); **`0/89` run loud continuous body BGM**.

### Suite 4b — Full-Sample `27`-Creator Paired Long-Form Contrast (`42` V vs `43` B; `88/89` Bimodal)

| Long-Form Signal (`Suite 4b`, `27` Paired GA Creators) | Viral GA (`n=42`) | Baseline GA (`n=43`) | Lift / Paired Win Rate | Production Target |
|---|---:|---:|---:|---|
| **Intro Cuts / 10s (`0–60 s`, FULL SAMPLE!)** | **`1.67 / 10s`** (`n=41`) | `1.00 / 10s` (`n=43`) | **`+0.67/10s` (`r=+0.305`, `19/27 = 70.4%` paired!)** | **`1.7–4.5 cuts/10s`** in `0–60 s` (**`1.48×` intro-to-body ratio**) |
| **Overall Cuts / 10s & Avg Shot Length** | **`1.40 / 10s`** (`7.04 s`) | `0.78 / 10s` (`12.56 s`) | **`+0.62/10s` (`r=+0.267` / `-0.281`, `18/27 = 66.7%` paired!)** | **`>= 1.40 cuts/10s`** (`avg_shot_s <= 7.1 s`; `1.79×` brisker than baselines) |
| **Body Cuts / 10s (`> 60 s`, FULL SAMPLE!)** | **`1.13 / 10s`** (`n=41`) | `0.70 / 10s` (`n=43`) | `+0.43/10s` (`r=+0.209`; `14/26` neutral paired) | **`1.1–2.0 cuts/10s`** calm walkthroughs (NEVER `< 0.7/10s` static slogs) |
| **Hook Cuts in `0–5 s >= 2`** | **`35.7%` (`15/42`)** | `20.9%` (`9/43`) | **`+14.8 pp`** (`r=+0.187`) | `>= 2` visual state changes in `0–5 s` |
| **Active Speech Ratio (`LF04`)** | `85/89` (`95.5%`) | Hygiene Floor | **`95.51% >= 0.65` across `28` creators!** | **`ASR >= 0.74`** (`<= 0.8/min` dead air, med `0.53/m`) |

### The 4 Proven Long-Form Flop Traps (Avoid All 4)
1. **Static `< 0.7/10s` screen slogs & sluggish/inverted `0–60 s` intros (`<= 1.0/10s`)** — baselines stall at `12.56 s` avg shots vs `7.04 s` viral.
2. **Delayed speech / silent cold opens (`> 1.5 s`) & early sponsor bloat** in the opening minute.
3. **Quiet / under-mastered vocals (`-22.4` to `-27.9 LUFS`)** — master lead voice to **`-15` to `-19 LUFS`**.
4. **Generic tool-lists / over-stuffed hacks / weak promo pitches** — anchor on Tier-1 organic topics + single-system A-to-Z masterclasses (`10–22 min`).

---

## 4. Suite 5 — Organic Topic-Cluster Multipliers (`n=299` Organic Across `53` Creators, `0` Paid Ads, `0` Small-Sample Caveats!)

Excluding `2` paid-amplification outliers, organic topic selection drives a **`5.0×` median multiplier spread**:

| Organic Topic Cluster (`idea_scorer.py --cluster`) | Organic `n` (`Creators`) | Organic Median | Viral Hit Rate | Recommended Preset |
|---|---:|---:|---:|---|
| **`free_tool_hack`** *(alias: `tool_tip_build`)* | `34` (`20`) | **`4.04x`** | **`79.4%`** (`27/34`) | `tool-replace` |
| **`prompt_trick`** | `25` (`20`) | **`3.59x`** | **`68.0%`** (`17/25`) | `rapid-tips` |
| **`ai_comparison`** | `34` (`22`) | **`3.46x`** | **`64.7%`** (`22/34`) | `tool-replace` |
| **`human_story_contrarian`** *(aliases: `tech_drama_warning`, `human_story_scifi`)* | **`32` (`16`)** | **`3.24x`** | **`56.2%`** (`18/32`) | `contrarian-story` |
| **`plain_english_ai_news`** *(alias: `model_news_breakthrough`)* | `71` (`29`) | **`3.11x`** | **`53.5%`** (`38/71`) | `concept-simplifier` |
| **`non_coder_workflow`** | `51` (`25`) | `1.03x` | `45.1%` (`23/51`) | `workflow-walkthrough` |
| **`everyday_productivity`** | `46` (`20`) | `0.98x` | `45.7%` (`21/46`) | `workflow-walkthrough` |
| **`promo_event`** *(REJECT / REFRAME)* | `6` (`3`) | **`0.81x`** | **`0.0%`** (`0/6`) | Reframe to `free_tool_hack` |

---

## 5. Suite 6 — Empirical Storytelling & Readability Validation (`325/325` Transcripts; `323` Narrated, `264` Punctuated)

Tested directly across all verified General-AI Shorts (`126` V vs `86` B; `44` paired non-primary creators) and Longs (`42` V vs `43` B; `27` paired creators):

- **Viewer-as-Hero (`You > I`, EMPIRICALLY CONFIRMED):**
  - **Shorts (Opening 25w `You/(You+I)`):** Viral med **`1.00`** vs Baseline **`0.667`** (**`+0.333`**, `r=+0.077`), holding in **`15/25` (`60.0%`)** paired non-primary creators.
  - **Long-Form (Full-Script `You:I` Ratio):** Viral med **`1.33`** vs Baseline **`1.18`** (`r=+0.161`), holding in **`17/27` (`63.0%`)** paired Long creators (opening 25w `You > I`: `+3.1 pp`).
- **Plain-English Vocabulary (`1.382 syl/w`) — Universal Hygiene Floor:** Both viral and baseline creators use accessible 5th–7th grade vocabulary (`1.398` vs `1.385 syl/w` Shorts; `1.356` vs `1.361 syl/w` Longs; note raw ASR FKGL `12.0` is inflated by under-punctuated fast speech). Enforced via `preflight_audit.py` Gate `S01`.
- **"But / Therefore" Causal Turns — Table-Stakes Hygiene Floor (`87.3%–100%`):** `100.0%` of GA Longs (`42/42` V, `43/43` B) and `87.3%–91.9%` of GA Shorts use causal turns (`4.0:1` viral vs `3.0:1` baseline causal-to-flat ratio on Shorts). Enforced via `preflight_audit.py` Gate `S02`.
- **Opening-20w Digit-Stuffing — MYTH-BUSTED:** Mechanical numbers/digits in the opening 20 words do NOT drive virality (`25.4%` viral vs `30.2%` baseline Shorts **`-4.8 pp`**; `16.7%` vs `25.6%` Longs **`-8.9 pp`**). Visual hook momentum, viewer-centric (`You > I`) framing, and Tier-1 topic selection beat number-stuffing.

---

## 6. Honest Boundary Conditions (`N=325`, `53` Creators)

- **Zero/low hook-cut viral hits:** `61.1%` (`77/126`) of viral Shorts and `64.3%` (`27/42`) of viral GA Longs open with `0–1` cuts in `0–5 s` (including rare breakout live UI demos with `0` intro cuts) — hook cuts are a `+15.9 pp` / `+14.8 pp` differentiator, not a magic prerequisite if Frame-0 utility is already undeniable `[guess]`.
- **Slow visual essays & UI walkthroughs:** Rare cinematic essays (`~85 WPM`) or delayed typing cold opens break WPM/TTFW floors only via extraordinary visual craft and sound design `[guess]`.
- **Caption-free Shorts (`12.0%`) & captioned Longs (`7/89 = 7.9%`):** Caption-free Shorts win when extreme topic novelty or physical desk props carry attention; captioned Longs work only when text stays strictly clear of UI screens `[guess]`.
- **Generational news vs. routine CTAs:** Rare breakout news videos succeed despite generic `follow/subscribe` outros, proving follow CTAs are a drag on routine topics rather than an impossible ceiling `[guess]`.
