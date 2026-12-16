# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=182` Verified Corpus — `130` Shorts across `25` Creators + `52` Long-Form Tutorials across `15` Creators; `100%` Audio Prosody Telemetry):**
> - **Clean Cohort Separation (`0` untagged):** All laws below are validated strictly on the **`general_ai` cohort (`N=158`: `110` Shorts [`64` Viral `>= 3.0x`, `3` Mid `1.2–3.0x`, `43` Baseline `<= 1.2x` incl. `32` non-primary baselines across `16` creators] + `48` General-AI Longs [`21` Viral + `27` Contrast Baselines across `14` creators, `13` paired])**, excluding `24` developer-specialized videos (`20` Shorts + `4` Longs).
> - **Suite 1 & Suite 4 Validation:** Suite 1 (`7` Universal General-AI Shorts Invariants, `n=110`) validates at **`718/770 = 93.25%`** (`Suite 1b` Viral `n=64`: **`415/448 = 92.63%`**; `GA03` immediate speech `<= 500 ms` = **`64/64 = 100.0%`** across `22/22` creators). Suite 4 (`52` Long-Form Tutorials across `15` creators) validates Core 6 hygiene (`LF01–LF06`) at **`300/312 = 96.15%`** (pooled `LF01–LF07` **`328/360 = 91.11%`**, `48` GA Longs `301/332 = 90.66%`).
> - **House Styles Separated (`Suite 1c` & `LF07`):** Has BGM (`59.09%`), 50/50 split (`63.64%`), and custom mograph (`62.73%`) are optional style choices (`204/330 = 61.82%`), and `LF07` (`intro >= 1.3x body`) narrowed to `58.33%` (`28/48`)—meaning two-speed Long intros are an optional style, not a rigid rule. **`43.8%` (`28/64`)** of viral GA Shorts and **`70.8%` (`34/48`)** of GA Longs run **pure dry voice (`0` BGM)**.
> - **Notation:** Causal inferences and beginner-clarity overrides are explicitly tagged `[guess]` or `[best-practice]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered across the `N=182` (`158` GA / `24` DS) corpus:

| Gate | Rule | Cross-Creator `general_ai` Evidence (`110` Shorts + `48` Longs) | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`0` BGM) OR Calm Ducked Bed (`<= -28.0 dBFS`)** | **`43.8%` (`28/64`)** of viral GA Shorts and **`70.8%` (`34/48`)** of GA Longs (`14/21 = 66.7%` viral GA) use **`0` BGM** (`pure-dry-voice`). When BGM is used in Shorts, viral hits hold `-29.0 LUFS` med with dynamic ducking **`bgm_ducking_delta_db >= +0.7 dB`** (`+0.755 dB` viral med vs `+0.390 dB` baseline, `r = +0.124`). | `bgm: none` / `bgm_volume: 0.0` (dry voice), OR `bgm_volume <= 0.30` (target `0.19–0.24` for `<= -28 dBFS`) with static mix separation **`vocal_over_bgm_delta_db >= +10.0 dB`**. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro (`-5.4 pp` Pooled Drag)** | Generic `follow/subscribe` CTAs appear in `10.9%` (`7/64`) viral GA Shorts vs `16.3%` (`7/43`) baseline (`-5.4 pp` pooled drag; `0/6` broke `1.50x` in a `20`-video chronological window). Winners favor `none`/`soft-loop` (`54.7%` viral), `link-in-bio`/`pinned-comment` (`20.3%`), or `comment-keyword` (`10.9%` vs `9.3%` baseline). | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (checked across frontmatter, shot props, and outro copy). |
| **`V03`** | **Immediate Visual Proof & Opening Rhythm (`0–5 s`)** | **`64/64` (`100.0%`)** viral GA Shorts across `22/22` creators start speaking `<= 500 ms` (`GA03`: `108/110 = 98.18%` overall, viral med `120.0 ms`), and **`>= 2` hook cuts in `0–5 s`** is the `#1` differentiating lever (**`48.4%` [`31/64`]** viral vs **`25.6%` [`11/43`]** baseline, **`+22.8 pp`**, `r = +0.293`; Longs **`42.9%` vs `25.9%`**, **`+17.0 pp`**). | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`, `PIP_SCREENCAST`) and `>= 2` purposeful cuts in `0–5 s` (`>= 1` for `16:9` intro). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | `54.7%` (`35/64`) of viral GA Shorts show real visual receipts vs `44.2%` (`19/43`) baseline (`+10.5 pp`); `62.7%` use custom graphics/UI callouts; `16:9` walkthroughs sustain `43.3%–73.0%` screen-demo share + concrete `0–10 s` proof. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime, `0` promo buzzword dumps, and clean vocal headroom (`-17` to `-20 LUFS` Shorts / `-14` to `-22 LUFS` Longs). |

---

## 2. Seven Universal General-AI Shorts Invariants (`Suite 1`: `93.25%` Across `22` Creators)

1. **Law 1 — Immediate Voice Entry (`GA03`: `108/110 = 98.18%`; `64/64 = 100.0%` Viral):** First spoken word lands at `<= 500 ms` (viral median **`120.0 ms`**), with zero greetings.
2. **Law 2 — Spoken Filler Hygiene (`GA07`: `107/110 = 97.27%`):** Fillers stay `<= 4.0 / min` (median `0.00 / min`).
3. **Law 3 — Native Vertical `1080×1920` (`GA01`: `106/110 = 96.36%`):** Full `9:16` vertical framing (`110/110`).
4. **Law 4 — Brisk Conversational Tempo (`GA04`: `101/110 = 91.82%`; `95.31%` Viral):** `160–265 WPM` overall (viral median **`206.55 WPM`**, active-speech **`259.85 WPM`**; beginner clarity target `170–195 WPM` `[guess]`).
5. **Law 5 — Tight Silence Trimming & Low Dead Air (`GA05`: `101/110 = 91.82%`; `GA06`: `98/110 = 89.09%`):** `active_speech_ratio >= 0.65` (viral median **`0.798`**) and `dead_air (> 600 ms) <= 2.0 / min` (viral median **`0.00 / min`**).
6. **Law 6 — Burned-In Phrase-Chunk Captions (`GA02`: `97/110 = 88.18%`):** Phrase-chunk captions (dark charcoal pill `52.7%` or **pill-free editorial `35.5%`**) in safe zones (`60%–80%` Y full-frame, `44%–51%` Y split seam); caption-free outliers (`9/64` viral) rely on strong physical/screen context.
7. **Law 7 — Mandatory Mid-Video Re-Hook Floor + Calm Cut Pacing:** `89.1%` (`57/64`) viral vs `81.4%` (`35/43`) baseline (`+7.7 pp`) include a `35%–55%` curiosity reset; calm **`2.0–4.5 cuts/10s`** (viral med `2.565` vs `2.13` baseline, `r = +0.140`) beats static `< 0.85/10s` stalls and hyper-cut `11+/10s` slop.

---

## 3. Long-Form (`16:9`) Invariants & Viral Separators (`Suite 4` & `Suite 4b`: `52` Longs, `15` Creators)

Validated across `52` Longs (`48` General-AI [`21` Viral + `27` Contrast Baselines across `14` creators, `13` paired] + `4` Dev-Specialized; `47` non-primary Longs):
- **Core 6 Hygiene (`LF01–LF06`):** **`300/312 = 96.15%`** (`LF02` 16:9 **`52/52 = 100%`**, `LF06` Fillers `<=4/min` **`52/52 = 100%`**, `LF03` TTFW `<=1500 ms` `50/52 = 96.15%`, `LF04` ASR `>=0.65` `50/52 = 96.15%`, `LF05` `145–255 WPM` `50/52 = 96.15%`, `LF01` Zero Captions `46/52 = 88.46%` [`42/48 = 87.5%` GA]). Pooled `LF01–LF07`: `328/360 = 91.11%` (`LF07` `intro >= 1.3x body` narrowed to `58.33%` — optional style, not rigid rule).
- **Dry Voice Dominance:** **`70.8%` (`34/48`)** of GA Longs run pure dry voice (`0` BGM) + optional light SFX; remaining winners use Two-Zone BGM (`-23.2 LUFS` intro -> `-56` to `-61 dBFS` body).

### True Viral (`n=21`) vs. Contrast-Baseline (`n=27`) GA Long-Form Separators (`Suite 4b`, `13` Paired Creators)

| Long-Form Separator | Viral GA (`n=21`) | Baseline GA (`n=27`) | Effect (`r` / `lift`) | Design Rule |
|---|---:|---:|---:|---|
| **Average Shot Length** | **Med `6.61 s`** | Med `8.89 s` (`mean 17.84 s`) | **`-2.28 s` (`r = -0.386`)** | Avoid `15–60 s` static screens/talking-head monologues; keep visual state changing. |
| **Overall Cuts / 10 s** | **Med `1.50`** | Med `1.11` | **`+0.39` (`r = +0.384`)**, **`9/13` paired `V>B`** | Target **`1.2–2.5 cuts/10s`** overall (`< 0.7/10s` stalls retention `[guess]`). |
| **Intro Cuts / 10 s (`0–60 s`)** | **Med `1.83`** | Med `1.17` | **`+0.66` (`r = +0.284`)**, `8/12` paired | Cut `~1.6×` crisper in minute `1` (Two-Speed `1.3×` optional; steady-to-rising demo pacing also wins). |
| **Beat Pauses (`150–300 ms`/min)** | **Med `16.99`** | Med `13.32` | **`+3.67` (`r = +0.261`)**, `8/13` paired | Keep clause-boundary breath cadence crisp (`0` unedited waiting gaps). |
| **Hook Cuts `0–5 s >= 2`** | **`42.9%` (`9/21`)** | `25.9%` (`7/27`) | **`+17.0 pp`** (`r = +0.224`) | Pair `0–10 s` concrete outcome proof with early visual motion. |
| **Depth & Re-Hooks** | Med `13.8 m` (`21/21` re-hook) | Med `12.6 m` (`27/27` re-hook) | `+139.9 s` paired (`8/13` `V>B`) | Deliver `12–21 min` single-thesis depth + `6–10` chapters + `45%–60%` macro re-hook. |

*(Note: At `n=27` contrast baselines, vocal LUFS (`-19.1` vs `-19.4`, `r=+0.025`) and spoken fillers (`0.59` vs `0.60/min`, `r=+0.004`) are neutral hygiene floors, not viral separators.)*

---

## 4. Five Recurring Failure Patterns (`28` Baseline Longs + `43` Baseline Shorts) & Boundary Conditions

1. **Slow Static / Silent / Text-Wall `0–10 s` Openings:** Uncut `7–25 s` talking-head banter or delayed proof (`0–1` cut in `0–5 s`, `25.6%` Short / `25.9%` Long baseline rate).
2. **Dead-Air Waiting Gaps (`2.6–6.1/min > 600 ms`) & Starved Pacing (`<= 0.85 cuts/10s`):** Unedited clicking/reading pauses kill momentum.
3. **Grab-Bag News Recaps & Lukewarm Framing vs. Single-Thesis Payoff:** Multi-item weekly roundups lose to single concrete outcome hooks `[guess]`.
4. **Early / Mid-Roll Sponsor Reads Stacked on Weak Hooks:** First-minute or `60–90 s` mid-roll interruptions hurt when upfront value is delayed `[guess]`.
5. **Abstract Benchmarks or Audience Disqualification:** Never frame tutorials as *"Enterprise-only"* or raw math without everyday stakes `[guess]`.

### Honest Boundary Conditions
- **Hygiene is a floor, not a guarantee:** Both viral and baseline cohorts pass core hygiene (`Suite 1` / `LF01–06`) and mid-video re-hooks; single-thesis stakes + visual pacing decide the ceiling.
- **Low-cut or caption-free outliers succeed when visual/story proof is unmistakable:** `51.6%` (`33/64`) viral Shorts and `57.1%` (`12/21`) viral Longs open with `0–1` `0–5 s` cuts, and `9/64` viral Shorts omit captions when physical/screen context carries comprehension `[guess]`.
