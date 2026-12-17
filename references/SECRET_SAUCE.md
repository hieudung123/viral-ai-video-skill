# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=319` Cross-Creator Verified Corpus — `v9`, `50` Distinct Creators, `100%` Prosody Telemetry, Suites 1–5):**
> - **Balanced Paired Same-Creator Proofs for BOTH `9:16` Shorts AND `16:9` Long-Form:**
>   - **`general_ai` Shorts (`N=210` across `47` creators):** **`123` Viral (`>= 3.0x`)** + **`84` Same-Creator Contrast Baselines (`<= 1.2x`, incl. `73` non-primary baselines)** + `3` Mid (`1.2–3.0x`), spanning **`42` paired creators (`41` non-primary paired creators)**.
>   - **`general_ai` Long-Form (`N=85` across `28` Long creators; `89` total Longs; `88/89` full-sample bimodal):** Perfectly balanced **`42` Viral (`>= 3.0x`)** + **`43` Same-Creator Contrast Baselines (`<= 1.2x`)**, spanning **`27` paired General-AI Long creators**.
>   - Developer-specialized videos (`20` Shorts + `4` Longs = `24` total) are cleanly separated from General-AI laws.
> - **Paid-Amplification Outlier Hygiene & Epistemic Rigor:** Paid-amplification outliers (`#ad` / partner boosts) are excluded from **Suite 5 Organic Topic Multipliers (`n=293` organic across `50`-creator corpus: `human_story_contrarian` `n=31`; only flop-trap `promo_event` `n=6`)** and neutralized across Suites 1–4b via **medians**, **rank-biserial `r`**, and **binary prevalence rates**. Every causal inference or beginner calibration is tagged `[guess]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered:

| Gate | Rule | Verified `N=319` Cross-Creator Evidence (`50` Creators) | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`bgm_volume: 0` / `bgm: none`) OR Calm Ducked BGM (`<= -28 dBFS`)** | **`65.9%` (`81/123` `meta.has_bgm=false`; `94/123 = 76.4%` acoustic `bgm_lufs=None`)** of viral GA Shorts and **`77.6%` (`66/85`)** of GA Longs run **pure dry voice (`0` BGM)**! When BGM is used on Shorts, ducking lifts **`+0.25 dB`** (`+0.69` vs `+0.44 dB`, `r=+0.129`). Long-Form BGM uses Two-Zone drop (`19/85 = 22.4%`; **`0/89` loud body BGM**). | `bgm: none` / `bgm_volume: 0` (pure dry voice PASS) OR `bgm_volume <= 0.30` (target `<= 0.28` / `<= -28 dBFS`) with `>= +10.0 dB` vocal-over-BGM delta. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro** | `cta_mode` must match viewer intent cleanly: `none` / soft-loop (`56.9%` of Shorts), `pinned-comment` / `link-in-bio`, or `comment-keyword` — avoid generic `follow/subscribe` filler. | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (audited across frontmatter, shot props, and outro copy). |
| **`V03`** | **Immediate Voice + Hook Velocity (`0–5 s` `>= 2` Cuts)** | **`121/123` (`98.4%`)** of viral GA Shorts start speaking `<= 500 ms` (med **`130 ms`**). **`>= 2` cuts in `0–5 s`** is the **#1 Probabilistic Short Differentiator** (**`+17.2 pp`**: `39.8%` vs `22.6%`, `r = +0.218`, not a universal law) and also lifts Long-Form (**`+14.8 pp`**: `35.7%` vs `20.9%`, `r = +0.187`). | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`, `PIP_SCREENCAST`) + `>= 2` cuts in `0–5 s` (`>= 1` min for `<26s` / `16:9` opener). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | Mid-video re-hooks lift Shorts **`+9.6 pp`** (`87.0%` vs `77.4%`), real visual receipts add **`+4.0 pp`** (`52.8%` vs `48.8%`), and zero-buzzword plain-English framing avoids `0.0%` (`0/6`) promo flops. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime (`43%–73%` demo share on `16:9`), `0` promo dumps, and clear `-15` to `-19 LUFS` vocals. |

---

## 2. General-AI Shorts (`9:16`): Suite 1 Invariants (`1330/1460 = 91.10%`, `n=210`)

1. **Immediate Voice Entry (`GA03`: `205/210 = 97.62%`; `121/123 = 98.4%` Viral `<= 500 ms`):** First spoken word lands in `70–200 ms` (viral med `130 ms`), zero greetings.
2. **Hook & Overall Visual Cadence (#1 Probabilistic Short Differentiator `+17.2 pp`; `2.20` vs `1.72 cuts/10s`, `42` Paired Creators):** `39.8%` (`49/123`) viral vs `22.6%` (`19/84`) baseline (`r = +0.218`). Overall viral cadence **`2.20 cuts/10s`** (`4.30 s` avg shot) vs baseline **`1.72 cuts/10s`** (`5.22 s` avg shot, `r = +0.203` / `-0.188`). Avoid both static `0`-cut droning (`<= 0.85/10s`) and hyper-cut `> 8/10s` flash slop.
3. **Tight Prosody, Dry-Voice Dominance & Active Ducking:**
   - `160–265 WPM` (`GA04`: `85.7%` overall / `87.8%` viral; `170–195 WPM` beginner clarity `[guess]`; `180–225 WPM` sweet spot).
   - `1080×1920` (`GA01`: `94.8%`), `ASR >= 0.65` (`GA05`: `88.1%`, target `0.75–0.85`), low dead air `> 600 ms <= 2/min` (`GA06`: `85.9%`, target `0/min`), low fillers `<= 4/min` (`GA07`: `97.6%`).
   - **Dry voice (`81/123 = 65.9%` `meta.has_bgm=false`; `94/123 = 76.4%` acoustic `bgm_lufs=None` of viral Shorts!)** OR ducked BGM (`+0.69` vs `+0.44 dB`, `+0.25 dB` lift, `r=+0.129`; `>= +10.0 dB` static separation).
4. **Mid-Video Re-Hook (`+9.6 pp`: `87.0%` vs `77.4%`) & Real Visual Receipts (`+4.0 pp`):** `107/123` viral Shorts reset curiosity around `35%–55%` paired with tangible proof cards or live screen captures.
5. **Burned-In Captions (`GA02`: `185/210 = 88.1%` overall / `84.6%` viral) & House Styles (`Suite 1c`: `282/630 = 44.76%` optional):** Safe zones `60%–80%` Y full / `44%–51%` Y split seam; BGM (`35.7%`), `50/50` split (`58.1%`), and custom mograph (`40.5%`) are style amplifiers, not prerequisites.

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

## 4. Suite 5 — Organic Topic-Cluster Multipliers (`n=293` Organic, `0` Paid Ads, 50-Creator Corpus: `human_story_contrarian` `n=31`; Only Flop-Trap `promo_event` `n=6`)

Excluding `2` paid-amplification outliers, organic topic selection drives a **`5.0×` median multiplier spread**:

| Organic Topic Cluster (`idea_scorer.py --cluster`) | Organic `n` (`Creators`) | Organic Median | Viral Hit Rate | Recommended Preset |
|---|---:|---:|---:|---|
| **`free_tool_hack`** *(alias: `tool_tip_build`)* | `34` (`20`) | **`4.04x`** | **`79.4%`** (`27/34`) | `tool-replace` |
| **`ai_comparison`** | `30` (`19`) | **`3.60x`** | **`70.0%`** (`21/30`) | `tool-replace` |
| **`prompt_trick`** | `25` (`20`) | **`3.59x`** | **`68.0%`** (`17/25`) | `rapid-tips` |
| **`plain_english_ai_news`** *(alias: `model_news_breakthrough`)* | `70` (`28`) | **`3.09x`** | **`52.9%`** (`37/70`) | `concept-simplifier` |
| **`human_story_contrarian`** *(aliases: `tech_drama_warning`, `human_story_scifi`)* | **`31` (`15`)** | **`3.08x`** | **`54.8%`** (`17/31`) | `contrarian-story` |
| **`non_coder_workflow`** | `51` (`25`) | `1.03x` | `45.1%` (`23/51`) | `workflow-walkthrough` |
| **`everyday_productivity`** | `46` (`20`) | `0.98x` | `45.7%` (`21/46`) | `workflow-walkthrough` |
| **`promo_event`** *(REJECT / REFRAME)* | `6` (`3`) | **`0.81x`** | **`0.0%`** (`0/6`) | Reframe to `free_tool_hack` |

---

## 5. Honest Boundary Conditions (`N=319`, `50` Creators)

- **Zero/low hook-cut viral hits:** `60.2%` (`74/123`) of viral Shorts and `64.3%` (`27/42`) of viral GA Longs open with `0–1` cuts in `0–5 s` (including rare breakout live UI demos with `0` intro cuts) — hook cuts are a `+17.2 pp` / `+14.8 pp` differentiator, not a magic prerequisite if Frame-0 utility is already undeniable `[guess]`.
- **Slow visual essays & UI walkthroughs:** Rare cinematic essays (`~85 WPM`) or delayed typing cold opens break WPM/TTFW floors only via extraordinary visual craft and sound design `[guess]`.
- **Caption-free Shorts (`11.9%`) & captioned Longs (`7/89 = 7.9%`):** Caption-free Shorts win when extreme topic novelty or physical desk props carry attention; captioned Longs work only when text stays strictly clear of UI screens `[guess]`.
- **Generational news vs. routine CTAs:** Rare breakout news videos succeed despite generic `follow/subscribe` outros, proving follow CTAs are a drag on routine topics rather than an impossible ceiling `[guess]`.
