# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=118` Cross-Creator Verified Corpus — `100%` Prosody Telemetry):**
> - **Clean Cohort Separation:** All general-AI laws below are validated strictly on the **`general_ai` cohort (`N=97`)**: **`88` Shorts across `19` creators** (`54` Viral `>= 3.0x` across `18` creators, `3` Mid `1.2–3.0x`, **`31` same-creator contrast Baselines `<= 1.2x` across `13` creators**) + **`9` Long-Form `16:9` tutorials across `8` creators** (`12` total verified Longs including `3` dev-specialized). Developer-specialized Shorts (`18`) are cleanly excluded from general-AI laws.
> - **Known Remaining Gap:** All `12` verified Long-Form tutorials (`5.58x–41.82x`) are viral outperformers; Long-Form contrast baselines (`<= 1.2x`) are not yet represented.
> - **Notation:** Causal hypotheses and beginner-clarity overrides are explicitly tagged `[guess]` or `[best-practice]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered. Every gate aligns with verified cross-creator `general_ai` discriminators (`12`-creator paired within-creator audit):

| Gate | Rule | Cross-Creator `general_ai` Evidence (`N=88` Shorts, `19` Creators) | Implementation Target |
|---|---|---|---|
| **`V01`** | **Calm Ducked BGM (`<= -28.0 dBFS`) OR Pure Dry Voice** | **`42.6%` (`23/54`)** of viral GA Shorts use **zero BGM (pure dry voice + SFX)**. When BGM is used, active speech ducking holds in **`3/3` (`100%`) paired creators** (`+0.69 dB` viral med vs `+0.25 dB` baseline, `r = +0.212`). | `bgm_volume <= 0.30` (target `0.20–0.24`, `-28` to `-38 LUFS`) with `>= +10 dB` vocal clearance, OR clean dry voice (`0` BGM). |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro (`-11.5 pp` Drag)** | Generic `follow/subscribe` CTAs appear in `6/54` (`11.1%`) viral vs `7/31` (`22.6%`) baseline Shorts (`-11.5 pp` drag). Winning Shorts use `none`/`soft-loop` (`53.7%`), `pinned-comment` (`20.4%`), or `comment-keyword` (`11.1%` GA / `38.9%` technical). | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (audited across frontmatter, shot props, and outro narration). |
| **`V03`** | **Immediate Voice + Hook Velocity (`0–5 s`)** | **`54/54` (`100%`)** of viral GA Shorts across `18/18` creators start speaking `<= 340 ms` (med **`100 ms`**). **`>= 2` visual cuts in `0–5 s`** is the **`#1` viral flag discriminator (`+17.7 pp`**: `50.0%` viral vs `32.3%` baseline, `7/12` paired creators). | Open on Frame 0 with immediate visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`) + `>= 2` purposeful cuts in `0–5 s` (`>= 1` for `16:9` intro). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | General-AI viral Shorts average **`37.3%` talking-head** + **`32.4%` screen/proof demo** (`>= 24%` demo floor), with zero promo dumps and clear vocal presence (`-17` to `-20 LUFS`; weak `-23..-25 LUFS` vocals characterize passive flops). | `>= 1` primary proof shot, `>= 24%` proof/demo runtime, `0` promo buzzword dumps, and crisp `-17` to `-20 LUFS` vocals. |

---

## 2. The 7 Universal General-AI Shorts Invariants (`582/616 = 94.48%` Across `19` Creators)

1. **Immediate Voice Entry (`87/88 = 98.86%`; `54/54 = 100.0%` Viral):** First spoken word lands at `<= 500 ms` (viral median **`100 ms`**, range `40–340 ms`), with zero greetings (*"Hey guys"*, *"Welcome back"*).
2. **Native Vertical `1080×1920` (`85/88 = 96.59%`; `88/88` `9:16` Vertical):** Clean full-HD `9:16` vertical framing.
3. **Spoken Filler Hygiene (`85/88 = 96.59%`):** Keep spoken fillers `<= 4.0/min` (median `0.00/min`), while preserving natural conversational emphasis over sterile robotics `[guess]`.
4. **Brisk Conversational Tempo (`83/88 = 94.32%`; `96.3%` Viral):** Deliver narration inside `160–265 WPM` overall (viral median **`209.9 WPM`**, active speech `263.4 WPM`; `170–195 WPM` beginner clarity band `[guess]`).
5. **Tight Silence Trimming & Zero Dead Air (`93.2%` Active Speech / `92.1%` Zero Dead Air):** Hold `active_speech_ratio >= 0.65` (viral median **`0.799`**) and `dead_air (> 600 ms) = 0.00/min` median (`<= 2.0/min` ceiling).
6. **Burned-In Phrase-Chunk Captions (`79/88 = 89.77%`):** Non-karaoke phrase chunks in safe zones (`60%–80%` Y full-frame, `44%–51%` Y split seam).
7. **Hook Velocity (`0–5 s`) + Mandatory Mid-Video Re-Hook (`35%–55%`):** Pair `>= 2` visual cuts/state changes in `0–5 s` (`+17.7 pp`) with a mid-video curiosity/stakes reset (`87.0%` viral vs `74.2%` baseline — a mandatory hygiene floor).

### Optional House-Style Axes (`57%–72%` — Choose Deliberately, Never Cargo-Cult)
Expanding to `19` creators proved these three elements are **valid house styles**, NOT universal requirements:
- **BGM (`61.4%`) vs Pure Dry Voice (`42.6%` of Viral Shorts):** Clean dry voice + selective UI SFX wins at the highest tier just as often as calm tucked BGM (`-28` to `-38 LUFS`).
- **`50/50` Split-Screen (`67.1%`) vs Mixed Full-Frame ↔ Screen Demo (`32.9%`):** Both architectures produce `20x–140x` hits.
- **Custom Motion Graphics (`67.1%`) vs Raw Screen / Desk Proof (`32.9%`):** Use custom vector diagrams for abstract concepts; use live zoomed UI or physical props for practical demos.

---

## 3. Paired Within-Creator Viral Drivers vs. Flop Traps (`12` Paired Creators)

| Driver | Paired Within-Creator Result | Operational Rule |
|---|---|---|
| **Hook Cuts `0–5 s >= 2`** | **`7/12` `V>B`** (`+17.7 pp` overall) | Deliver `>= 2` purposeful visual changes in the opening `5 s`. |
| **Calm Cut Engagement** | **`8/12` `V>B`** (`med 2.83` vs `2.46/10s`) | Keep Shorts brisk and legible (`2.0–4.8 cuts/10s`, `0% < 1s`); avoid static `<= 0.85/10s` holds AND hyper-cut `> 8/10s` slop. |
| **Climax / Payoff WPM Surge** | **`8/12` `V>B`** (`+10–16 WPM` lift) | Accelerate energy into the core payoff rather than staying flat. |
| **Active BGM Ducking** | **`3/3` `V>B`** (`+0.69` vs `+0.25 dB`) | When using BGM, duck actively under speech; never let music compete with consonants. |

### Why Polished Baselines Still Flop (`0.45x–1.10x`)
1. **Passive / Textbook Hooks (`0–5 s`):** *"Common AI terms explained, part one"* with `<= 1` cut and zero immediate stakes (`0.72x–1.00x`).
2. **Static Visual Holds (`<= 0.85 cuts/10s`):** Starving visual momentum across `45–150 s` (`0.80x–1.00x`).
3. **Weak Vocal Presence (`-23` to `-25 LUFS`) or Dim Unreadable Cards:** Lacks authority and scroll-stopping contrast in `0–10 s` (`0.72x–0.88x`).
4. **Promo / Skit Intros (`0.45x–0.57x`) & Hyper-Cut Promo Dumps (`11+ cuts/10s`, `0.64x`).**
5. **Generic `follow/subscribe` Outros on Routine News (`-11.5 pp` drag).**

---

## 4. Multi-Creator Long-Form `16:9` Laws (`12` Verified Longs Across `8` Creators)

- **Screen/Diagrams + Host PiP (`12/12 = 100%`):** Median `30.0%` talking-head + `46.8%` screen/diagram demo, alternating anchor beats with rounded PiP walkthroughs.
- **Caption-Free Canvas (`11/12 = 91.7%`):** Keep spoken captions OFF (`captions: none`; rely on platform CC) so UI and prompts stay 100% legible.
- **Two-Zone BGM Drop (`7/12`) OR Pure Dry Voice (`5/12`):** Either run an energetic intro bed (`-21` to `-26 LUFS`) that drops `-9` to `-34 dB` into whisper/silence for teaching, OR run pure dry voice (`0` BGM) — never loud body music.
- **Two-Speed Pacing:** Front-load `2–4` visual proof cuts in `0–10 s`, then settle into calm `0.9–2.3 cuts/10s` (`med 1.79`) chapters (`6–17` chapters) with a decisive **mid-video macro re-hook (`35%–70%`, `12/12`)** and a **copyable description resource (`10/12`)**.

---

## 5. Honest Boundary Conditions

- **Hygiene is a floor, not a substitute for topic urgency:** Polished baselines with `0` dead air and mid-video re-hooks still flop when the `0–5 s` hook lacks tension or everyday stakes.
- **Rare generational news or raw insider-authority outliers** can break caption (`89.8%`) or CTA (`-11.5 pp` drag) norms when the core insight or physical demo is unmistakably compelling.
- **General-AI vs Developer-Specialized Contrast:** General-AI Shorts hold shots **`1.6×` longer** (`3.01 s` vs `1.92 s`), cut calmer (`3.10` vs `5.04 cuts/10s`), modulate tempo more (`CV 0.166` vs `0.125`), and rely much more heavily on mid-video re-hooks (`75.0%` vs `38.9%`) and frictionless loops (`51.1%` vs `22.2%`).
