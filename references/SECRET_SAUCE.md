# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=296` Cross-Creator Verified Corpus — `v8`, `100%` Prosody Telemetry across `45` Creators, Suites 1–5):**
> - **Balanced Paired Same-Creator Proofs for BOTH `9:16` Shorts AND `16:9` Long-Form:**
>   - **`general_ai` Shorts (`N=191` across `42` creators):** **`112` Viral (`>= 3.0x`)** + **`76` Same-Creator Contrast Baselines (`<= 1.2x`, incl. `65` non-primary baselines)** + `3` Mid (`1.2–3.0x`), spanning **`37` paired creators (`36` non-primary paired creators)**.
>   - **`general_ai` Long-Form (`N=81` across `26` Long creators; `85` total Longs; `84/85` full-sample bimodal):** Perfectly balanced **`40` Viral (`>= 3.0x`)** + **`41` Same-Creator Contrast Baselines (`<= 1.2x`)**, spanning **`25` paired General-AI Long creators**.
>   - Developer-specialized videos (`20` Shorts + `4` Longs = `24` total) are cleanly separated from General-AI laws.
> - **Paid-Amplification Outlier Hygiene & Epistemic Rigor:** Paid-amplification outliers (`#ad` / partner boosts) are excluded from **Suite 5 Organic Topic Multipliers (`n=270` organic, `0` remaining small-sample caveats!)** and neutralized across Suites 1–4b via **medians**, **rank-biserial `r`**, and **binary prevalence rates**. Every causal inference or beginner calibration is tagged `[guess]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered:

| Gate | Rule | Verified `N=296` Cross-Creator Evidence (`45` Creators) | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`) OR Calm Ducked BGM (`<= -28 dBFS`)** | **`62.5%` (`70/112`)** of viral GA Shorts and **`76.5%` (`62/81`)** of GA Longs run **pure dry voice (`0` BGM)**! When BGM is used on Shorts, ducking lifts **`+0.25 dB`** (`+0.69` vs `+0.44 dB`, `r=+0.129`). Long-Form BGM uses Two-Zone drop (`19/81 = 23.5%`; **`0/85` loud body BGM**). | `bgm: none` / `bgm_volume: 0` (pure dry voice PASS) OR `bgm_volume <= 0.30` (target `<= 0.28` / `<= -28 dBFS`) with `>= +10.0 dB` vocal-over-BGM delta. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro** | `cta_mode` must match viewer intent cleanly: `none` / soft-loop (`57.1%` of Shorts), `pinned-comment` / `link-in-bio`, or `comment-keyword` — avoid generic `follow/subscribe` filler. | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (audited across frontmatter, shot props, and outro copy). |
| **`V03`** | **Immediate Voice + Hook Velocity (`0–5 s` `>= 2` Cuts)** | **`111/112` (`99.1%`)** of viral GA Shorts start speaking `<= 500 ms` (med **`130 ms`**). **`>= 2` cuts in `0–5 s`** lifts BOTH Shorts (**`+18.7 pp`**: `41.1%` vs `22.4%`, `r = +0.227`) AND Long-Form (**`+13.0 pp`**: `35.0%` vs `22.0%`, `r = +0.155`). | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`, `PIP_SCREENCAST`) + `>= 2` cuts in `0–5 s` (`>= 1` min for `<26s` / `16:9` opener). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | Mid-video re-hooks lift Shorts **`+7.3 pp`** (`90.2%` vs `82.9%`), real visual receipts add **`+4.0 pp`** (`52.7%` vs `48.7%`), and zero-buzzword plain-English framing avoids `0.0%` (`0/6`) promo flops. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime (`43%–73%` demo share on `16:9`), `0` promo dumps, and clear `-15` to `-19 LUFS` vocals. |

---

## 2. General-AI Shorts (`9:16`): Suite 1 Invariants (`1215/1335 = 91.01%`, `n=191`)

1. **Immediate Voice Entry (`GA03`: `187/191 = 97.91%`; `111/112 = 99.1%` Viral `<= 500 ms`):** First spoken word lands in `70–200 ms` (viral med `130 ms`), zero greetings.
2. **Hook & Overall Visual Cadence (`+18.7 pp` Hook Lift; `2.25` vs `1.78 cuts/10s`, `37` Paired Creators):** `41.1%` (`46/112`) viral vs `22.4%` (`17/76`) baseline (`r = +0.227`). Overall viral cadence **`2.25 cuts/10s`** (`4.18 s` avg shot) vs baseline **`1.78 cuts/10s`** (`5.13 s` avg shot, `r = +0.184` / `-0.179`). Avoid both static `0`-cut droning (`<= 0.85/10s`) and hyper-cut `> 8/10s` flash slop.
3. **Tight Prosody, Dry-Voice Dominance & Active Ducking:**
   - `160–265 WPM` (`GA04`: `85.3%` overall / `87.5%` viral; `170–195 WPM` beginner clarity `[guess]`; `180–225 WPM` sweet spot).
   - `1080×1920` (`GA01`: `94.8%`), `ASR >= 0.65` (`GA05`: `89.0%`, target `0.75–0.85`), low dead air `> 600 ms <= 2/min` (`GA06`: `85.8%`, target `0/min`), low fillers `<= 4/min` (`GA07`: `97.4%`).
   - **Dry voice (`70/112 = 62.5%` of viral Shorts!)** OR ducked BGM (`+0.69` vs `+0.44 dB`, `+0.25 dB` lift, `r=+0.129`; `>= +10.0 dB` static separation).
4. **Mid-Video Re-Hook (`+7.3 pp`: `90.2%` vs `82.9%`) & Real Visual Receipts (`+4.0 pp`):** `101/112` viral Shorts reset curiosity around `35%–55%` paired with tangible proof cards or live screen captures.
5. **Burned-In Captions (`GA02`: `166/191 = 86.9%`) & House Styles (`Suite 1c`: `267/573 = 46.60%` optional):** Safe zones `60%–80%` Y full / `44%–51%` Y split seam; BGM (`38.2%`), `50/50` split (`58.6%`), and custom mograph (`42.9%`) are style amplifiers, not prerequisites.

---

## 3. Long-Form `16:9`: Core Hygiene (`90.56%`) & `25`-Creator Paired Cadence (`Suite 4` & `4b`, `N=85`)

### Core Hygiene (`Suite 4`: `537/593 = 90.56%` across `85` Longs / `26` Creators; GA `90.27%`, non-primary `89.96%`)
- `LF02` Horizontal `16:9` **`100%`**, `LF06` Fillers `<= 4/min` **`98.8%`**, `LF04` `ASR >= 0.65` **`95.3%`**, `LF05` `145–255 WPM` **`95.3%`**, `LF03` `TTFW <= 1500 ms` **`94.1%`**, `LF01` **Zero burned-in spoken captions `78/85 (91.8%)`**, intro faster than body `49/84 (58.3%)`.
- **Dry Voice Standard (`62/81 = 76.5%` GA Longs):** `76.5%` run pure dry voice (`0` BGM) and `23.5%` (`19/81`) use Two-Zone drop (`-9` to `-34 dB`); **`0/85` run loud continuous body BGM**.

### Suite 4b — Full-Sample `25`-Creator Paired Long-Form Contrast (`40` V vs `41` B; `84/85` Bimodal)

| Long-Form Signal (`Suite 4b`, `25` Paired GA Creators) | Viral GA (`n=40`) | Baseline GA (`n=41`) | Lift / Paired Win Rate | Production Target |
|---|---:|---:|---:|---|
| **Intro Cuts / 10s (`0–60 s`, FULL SAMPLE!)** | **`1.67 / 10s`** (`n=39`) | `1.00 / 10s` (`n=41`) | **`+0.67/10s` (`r=+0.280`, `17/25 = 68.0%` paired!)** | **`1.7–4.5 cuts/10s`** in `0–60 s` (**`1.48×` intro-to-body ratio**) |
| **Overall Cuts / 10s & Avg Shot Length** | **`1.40 / 10s`** (`7.04 s`) | `0.78 / 10s` (`12.56 s`) | **`+0.62/10s` (`r=+0.269` / `-0.283`, `16/25 = 64.0%` paired!)** | **`>= 1.40 cuts/10s`** (`avg_shot_s <= 7.1 s`; `1.79×` brisker than baselines) |
| **Body Cuts / 10s (`> 60 s`, FULL SAMPLE!)** | **`1.13 / 10s`** (`n=39`) | `0.70 / 10s` (`n=41`) | `+0.43/10s` (`r=+0.215`; `13/25` neutral paired) | **`1.1–2.0 cuts/10s`** calm walkthroughs (NEVER `< 0.7/10s` static slogs) |
| **Hook Cuts in `0–5 s >= 2`** | **`35.0%` (`14/40`)** | `22.0%` (`9/41`) | **`+13.0 pp`** (`r=+0.155`) | `>= 2` visual state changes in `0–5 s` |
| **Active Speech Ratio (`ASR`)** | Tighter | Looser | **`14/25` paired creators tighter!** | **`ASR >= 0.74`** (`<= 0.8/min` dead air) |

### The 4 Proven Long-Form Flop Traps (Avoid All 4)
1. **Static `< 0.7/10s` screen slogs & sluggish/inverted `0–60 s` intros (`<= 1.0/10s`)** — baselines stall at `12.56 s` avg shots vs `7.04 s` viral.
2. **Delayed speech / silent cold opens (`> 1.5 s`) & early sponsor bloat** in the opening minute.
3. **Quiet / under-mastered vocals (`-22.4` to `-27.9 LUFS`)** — master lead voice to **`-15` to `-19 LUFS`**.
4. **Generic tool-lists / over-stuffed hacks / weak promo pitches** — anchor on Tier-1 organic topics + single-system A-to-Z masterclasses (`10–22 min`).

---

## 4. Suite 5 — Organic Topic-Cluster Multipliers (`n=270` Organic Across `45` Creators, `0` Paid Ads, `0` Small-Sample Caveats!)

Excluding `2` paid-amplification outliers, organic topic selection drives a **`4.7×` median multiplier spread**:

| Organic Topic Cluster (`idea_scorer.py --cluster`) | Organic `n` (`Creators`) | Organic Median | Viral Hit Rate | Recommended Preset |
|---|---:|---:|---:|---|
| **`free_tool_hack`** *(alias: `tool_tip_build`)* | `31` (`18`) | **`3.79x`** | **`77.4%`** (`24/31`) | `tool-replace` |
| **`prompt_trick`** | `22` (`17`) | **`3.61x`** | **`68.2%`** (`15/22`) | `rapid-tips` |
| **`ai_comparison`** | `30` (`19`) | **`3.60x`** | **`70.0%`** (`21/30`) | `tool-replace` |
| **`human_story_contrarian`** *(aliases: `tech_drama_warning`, `human_story_scifi`)* | **`24` (`10`)** | **`3.47x`** | **`58.3%`** (`14/24`) | `contrarian-story` |
| **`plain_english_ai_news`** *(alias: `model_news_breakthrough`)* | `65` (`25`) | **`3.03x`** | **`50.8%`** (`33/65`) | `concept-simplifier` |
| **`non_coder_workflow`** | `50` (`24`) | `1.06x` | `46.0%` (`23/50`) | `workflow-walkthrough` |
| **`everyday_productivity`** | `42` (`17`) | `1.00x` | `47.6%` (`20/42`) | `workflow-walkthrough` |
| **`promo_event`** *(REJECT / REFRAME)* | `6` (`3`) | **`0.81x`** | **`0.0%`** (`0/6`) | Reframe to `free_tool_hack` |

---

## 5. Honest Boundary Conditions (`N=296`)

- **Zero/low hook-cut viral hits:** `58.9%` (`66/112`) of viral Shorts and `65.0%` (`26/40`) of viral GA Longs open with `0–1` cuts in `0–5 s` (including rare breakout live UI demos with `0` intro cuts) — hook cuts are a `+18.7 pp` / `+13.0 pp` differentiator, not a magic prerequisite if Frame-0 utility is already undeniable `[guess]`.
- **Slow visual essays & UI walkthroughs:** Rare cinematic essays (`~85 WPM`) or delayed typing cold opens break WPM/TTFW floors only via extraordinary visual craft and sound design `[guess]`.
- **Caption-free Shorts (`13.1%`) & captioned Longs (`7/85 = 8.2%`):** Caption-free Shorts win when extreme topic novelty or physical desk props carry attention; captioned Longs work only when text stays strictly clear of UI screens `[guess]`.
- **Generational news vs. routine CTAs:** Rare breakout news videos succeed despite generic `follow/subscribe` outros, proving follow CTAs are a drag on routine topics rather than an impossible ceiling `[guess]`.
