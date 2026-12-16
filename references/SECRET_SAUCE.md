# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=62` Verified Corpus — `40` General-AI Shorts across `9` Creators + `2` General-AI Longs; `100%` Prosody Telemetry):**
> - **Clean Cohort Separation:** All laws below are validated strictly on the **`general_ai` cohort (`40` Shorts: `26` Viral `>= 3.0x`, `3` Mid `1.2–3.0x`, `11` Baseline `<= 1.2x`)**, excluding `20` developer-specialized videos (`dev_specialized`). Suite 1 General-AI Invariants validate at **`377/400 = 94.25%`** (`91.54%` across the `26` viral hits).
> - **Scope Disclosures:** (1) In this `N=62` snapshot, the `11` verified `general_ai` baseline Shorts (`<= 1.2x`) and the `5` verified Long-Form tutorials come from a single primary creator baseline prior; cross-creator baselines and cross-creator Long-Form benchmarks are queued for the next refresh. (2) Elements that reflect house style rather than universal viral rules are explicitly separated from laws that survive within-creator control.
> - **Notation:** Causal inferences and beginner-clarity overrides are explicitly tagged `[guess]` or `[best-practice]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered. In the controlled single-creator chronological baseline prior (`5` Viral `>= 3.0x` vs `12` Baseline `< 1.5x`), passing all 4 gates separated `5/5` (`100%`) of breakouts from `1/12` (`8.3%`) of baselines (`+91.7 pp`), and the core signals continue to hold across the `9`-creator `general_ai` cohort:

| Gate | Rule | Cross-Creator `general_ai` Evidence (`N=40` Shorts) | Implementation Target |
|---|---|---|---|
| **`V01`** | **Calm BGM Floor (`<= -28.0 dBFS`) or Clean Dry Voice** | Viral hits hold BGM `-28` to `-38 LUFS` with active ducking (`+0.68 dB` med vs `+0.20 dB` baseline, surviving within-creator control); `7/12` non-primary viral creators use near-silent/zero BGM + crisp SFX. | `bgm_volume <= 0.30` (target `0.20–0.24`, `-30` to `-35 dBFS`), vocal-over-BGM delta `>= +10 dB` when BGM is used. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro (`-30.1 pp` Drag)** | Generic `follow/subscribe` CTAs appear in only `4/26` (`15.4%`) viral Shorts vs `5/11` (`45.5%`) baseline Shorts (`-30.1 pp` drag). Winning Shorts use `none`/`soft-loop` (`46.2%`, `+18.9 pp`), `pinned-comment` (`23.1%`), or `comment-keyword` (`15.4%` GA / `57%` cross-creator). | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (checked across frontmatter, shot props, and outro narration). |
| **`V03`** | **Immediate Visual Proof & Opening Rhythm (`0–5 s`)** | `26/26` (`100%`) viral `general_ai` Shorts across `9/9` creators start speaking `<= 500 ms` (med `130 ms`), and carry `2.5` median cuts in `0–5 s` (vs `2.0` baseline). | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`) and `>= 2` purposeful cuts in `0–5 s` (`>= 1` for `16:9` intro). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | `37/40` (`92.5%`) use custom motion graphics/UI callouts; Round 6 exact-share telemetry shows `34.5%` med talking-head + `22.9%` med screen-demo (plus split-screen receipts). | `>= 1` primary proof shot, `>= 24%` proof/demo runtime, `0` promo buzzword dumps, and tight vocal loudness (`-18` to `-16 LUFS`). |

---

## 2. Six Universal General-AI Viral Laws (`9` Creators, `40` Shorts)

1. **Law 1 — Zero Dead Air & Sub-350 ms Voice Entry (`26/26 = 100%` Viral across `9/9` Creators):**
   - Viral median time-to-first-word is **`130 ms`** (range `40–340 ms`; `39/40 = 97.5% <= 500 ms`). Dead air `> 600 ms` has a **`0.00 / min`** median (`38/40 = 95.0% <= 2.0/min`).
   - **Rule:** First spoken word lands at `80–200 ms` (`<= 350 ms` hard ceiling) with zero greeting.
2. **Law 2 — Mid-Video Re-Hook Is the `#1` Structural Discriminator (`+45.8 pp` Lift):**
   - Explicit verbal or visual curiosity resets at `~35%–55%` runtime (*"Here's the catch..."*, *"Wait until step 3..."*) appear in **`19/26` (`73.1%`)** viral Shorts vs **`3/11` (`27.3%`)** baseline Shorts (**`+45.8 pp`**).
3. **Law 3 — Dynamic Tempo Modulation, Climax Surge & Micro-Rhythm Pauses Beat Monotone Delivery:**
   - Four prosody signals survive **within-creator control** AND hold cross-creator:
     - **Tempo Variance (`tempo_variance_cv`):** `0.160` viral med (`0.148` within-creator, `0.198` cross-creator) vs `0.122` flat baseline (`r = +0.455`).
     - **Climax / Payoff WPM Surge:** Viral Shorts accelerate into the climax (`232.6–245.1 WPM`) vs flat baselines (`216.8 WPM`).
     - **Micro-Rhythm Beat Pauses (`150–300 ms`):** `16.7 / min` viral med (`16.4` within-creator, `19.0` cross-creator) vs `14.6 / min` baseline (`r = +0.224`).
     - **Active BGM Ducking Delta:** `+0.68 dB` viral med (`+0.43 dB` within-creator, `+1.12 dB` cross-creator) vs `+0.20 dB` baseline (`r = +0.215`).
   - *(Note: Setup WPM dips and higher `300–600 ms` dramatic pause counts are creator-style/clarity choices `[guess]`, not universal viral discriminators.)*
4. **Law 4 — Replace Generic Follow Outros With Utility or Clean Loops (`-30.1 pp` Drag):**
   - Use `none`/`soft-loop` for stories, myths, and analogies; `pinned-comment` for single-URL free tools; `comment-keyword` for templates/checklists.
5. **Law 5 — Multi-Layer Visuals, Burned-In Captions & Calm Cut Cadence:**
   - `40/40` (`100%`) `9:16` vertical (`38/40` `1080×1920`), `39/40` (`97.5%`) burned-in captions (`8/9` creators; `60%–80%` Y full-frame / `44%–51%` Y split seam), `37/40` (`92.5%`) custom graphics/UI callouts.
   - Viral `general_ai` Shorts run at **`4.49 cuts/10s`** overall median—and non-primary general-AI creators run even calmer at **`3.06 cuts/10s`** median (`0%` sub-1s flash cuts).
6. **Law 6 — Controlled Vocal Loudness (`-17.3 LUFS` Med) & Clean Audio Separation:**
   - Viral `general_ai` Shorts sit at **`-17.3 LUFS`** median (vs hotter `-15.8 LUFS` baselines, `r = -0.416`), paired with either tucked BGM (`-28` to `-38 LUFS`) or clean dry voice + crisp UI SFX.

---

## 3. Fatal Flop Traps (`<= 1.2x` Baselines) & Honest Boundary Conditions

### 5 Verified Flop Traps
1. **Promo/Workshop Pitch Disguised as Content (`0.45x–0.57x`):** `0` cuts in `0–5 s`, delayed voice entry (`970 ms`), loud `-22` to `-24 LUFS` ad BGM, and promo copy.
2. **Hyper-Cut Promo Repackaging + Host Starvation (`0.64x`):** `11+ cuts/10s`, `66%` sub-1s flash cuts, and `< 10%` human host presence.
3. **Generic `follow/subscribe` Outro on Routine News (`5/11` Baselines = `45.5%`):** Signals viewers to swipe early `[guess]`.
4. **Monotone Robotic Cadence + Flat Climax (`CV <= 0.12`, No Re-Hook):** `8/11` (`72.7%`) baseline flops omit a mid-video re-hook and stay flat in tempo through the payoff.
5. **Abstract Model/Math News Without Everyday Stakes (`0.67x–1.02x`):** Even with clean `-32 LUFS` BGM and `0` dead air, abstract benchmarks flop unless translated into an everyday visual analogy (`concept-simplifier`) `[guess]`.

### Honest Boundary Conditions
- **Audio & editing hygiene are a necessary floor, NOT a magic bullet:** Clean BGM + zero dead air cannot rescue a weak hook or low-urgency topic.
- **Rare generational news outliers can survive a `follow` CTA:** `4/26` (`15.4%`) viral hits used a follow CTA (including a `50x` major hardware news outlier), confirming generic follow outros are a heavy average drag (`-30.1 pp`), not an impossible ceiling.
- **High-alpha insider advice or calm step-by-step screen demos** can occasionally win with raw minimal editing (`0.67–0.87 cuts/10s`, zero BGM) when the screen/advice value is unmistakably concrete.
