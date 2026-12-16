# Secret Sauce & 4-Gate Viral Filter

> **Evidence Baseline (`N=149` Verified Corpus — `125` Shorts across `25` Creators + `24` Long-Form Tutorials across `12` Creators; `100%` Audio Prosody Telemetry):**
> - **Clean Cohort Separation (`0` untagged):** All laws below are validated strictly on the **`general_ai` cohort (`N=126`: `105` Shorts [`62` Viral `>= 3.0x`, `3` Mid `1.2–3.0x`, `40` Baseline `<= 1.2x` incl. `29` non-primary baselines across `16` creators] + `21` General-AI Longs [`18` Viral + `3` Contrast Baselines])**, excluding `23` developer-specialized videos (`20` Shorts + `3` Longs).
> - **Suite 1 & Suite 4 Validation:** Suite 1 (`7` Universal General-AI Shorts Invariants, `n=105`) validates at **`689/735 = 93.74%`** (`Suite 1b` Viral `n=62`: **`402/434 = 92.63%`**; `GA03` immediate speech `<= 500 ms` = **`62/62 = 100.0%`**). Suite 4 (`24` Long-Form Tutorials across `12` creators) validates at **`147/151 = 97.35%`** (`21` GA Longs: `126/130 = 96.92%`; `19` non-primary Longs: `112/116 = 96.55%`).
> - **House Styles Separated (`Suite 1c`):** Has BGM (`57.14%`), 50/50 split-screen (`64.76%`), and custom motion graphics (`61.90%`) are deliberate style choices (`193/315 = 61.27%`), not universal prerequisites—**`45.2%` (`28/62`)** of viral GA Shorts and **`66.7%` (`12/18`)** of viral GA Longs run **pure dry voice (`0` BGM)**.
> - **Notation:** Causal inferences and beginner-clarity overrides are explicitly tagged `[guess]` or `[best-practice]`.

---

## 1. The 4-Gate Viral Pre-Flight Filter (Hard Gates)

Enforced deterministically by `scripts/preflight_audit.py` before any script is rendered across the `N=149` (`126` GA / `23` DS) corpus:

| Gate | Rule | Cross-Creator `general_ai` Evidence (`105` Shorts + `21` Longs) | Implementation Target |
|---|---|---|---|
| **`V01`** | **Pure Dry Voice (`0` BGM) OR Calm Ducked Bed (`<= -28.0 dBFS`)** | **`45.2%` (`28/62`)** of viral GA Shorts and **`66.7%` (`12/18`)** of viral GA Longs use **`0` BGM** (`pure-dry-voice`). When BGM is used in Shorts, viral hits hold `-27.9` to `-29.5 LUFS` with dynamic ducking **`bgm_ducking_delta_db >= +0.7 dB`** (`bgm_during_pause - bgm_during_speech`: `+0.755 dB` viral med vs `+0.345 dB` baseline, `r = +0.154`). | `bgm: none` / `bgm_volume: 0.0` (dry voice), OR `bgm_volume <= 0.30` (target `0.19–0.24` for `<= -28 dBFS`) with static mix separation **`vocal_over_bgm_delta_db >= +10.0 dB`**. |
| **`V02`** | **Avoid Generic Follow/Subscribe Outro (`-6.2 pp` Pooled Drag)** | Generic `follow/subscribe` CTAs appear in `11.3%` (`7/62`) viral GA Shorts vs `17.5%` (`7/40`) baseline (`-6.2 pp` pooled drag; `0/6` broke `1.50x` in a `20`-video chronological window). Winners favor `none`/`soft-loop` (`54.8%` viral), `link-in-bio`/`pinned-comment` (`19.4%`), or `comment-keyword` (`11.3%` vs `5.0%` baseline, `+6.3 pp`). | `cta_mode` MUST be `none`, `pinned-comment`, or `comment-keyword` (checked across frontmatter, shot props, and outro copy). |
| **`V03`** | **Immediate Visual Proof & Opening Rhythm (`0–5 s`)** | **`62/62` (`100.0%`)** viral GA Shorts start speaking `<= 500 ms` (`GA03`: `104/105 = 99.05%` overall, viral med `115.0 ms`), and **`>= 2` hook cuts in `0–5 s`** is the `#1` differentiating lever (**`50.0%` [`31/62`]** viral vs **`27.5%` [`11/40`]** baseline, **`+22.5 pp`**, `r = +0.283`; `+18.0 pp` across `15` paired creators). | Open on Frame 0 with visual proof (`SPLIT`, `SCREEN`, `PROOF_CARD`, `PIP_SCREENCAST`) and `>= 2` purposeful cuts in `0–5 s` (`>= 1` for `16:9` intro). |
| **`V04`** | **Editorial Clarity & Primary Proof Receipt (`>= 24%` Runtime)** | `56.5%` (`35/62`) of viral GA Shorts show real visual receipts vs `47.5%` (`19/40`) baseline (`+9.0 pp`); `61.9%` use custom graphics/UI callouts; `16:9` walkthrough tutorials sustain `43.3%–73.0%` screen-demo share + immediate `0–10 s` outcome proof. | `>= 1` primary proof shot, `>= 24%` proof/demo runtime, `0` promo buzzword dumps, and projected vocal loudness (`-17` to `-20 LUFS` Shorts / `-14` to `-20 LUFS` Longs). |

---

## 2. Seven Universal General-AI Shorts Invariants (`Suite 1`: `93.74%` Across `22` Creators)

1. **Law 1 — Immediate Voice Entry (`GA03`: `104/105 = 99.05%`; `62/62 = 100.0%` Viral):** First spoken word lands at `<= 500 ms` (viral median **`115.0 ms`**), with zero greetings.
2. **Law 2 — Native Vertical `1080×1920` (`GA01`: `102/105 = 97.14%`):** Full `9:16` vertical framing (`105/105`).
3. **Law 3 — Spoken Filler Hygiene (`GA07`: `102/105 = 97.14%`):** Fillers stay `<= 4.0 / min` (median `0.00 / min`).
4. **Law 4 — Brisk Conversational Tempo (`GA04`: `98/105 = 93.33%`):** `160–265 WPM` overall (viral median **`207.4 WPM`**, active-speech **`260.5 WPM`**; beginner clarity target `170–195 WPM` `[guess]`).
5. **Law 5 — Tight Silence Trimming & Low Dead Air (`GA05`: `97/105 = 92.38%`; `GA06`: `94/105 = 89.52%`):** `active_speech_ratio >= 0.65` (viral median **`0.798`**) and `dead_air (> 600 ms) <= 2.0 / min` (viral median **`0.00 / min`**).
6. **Law 6 — Burned-In Phrase-Chunk Captions (`GA02`: `92/105 = 87.62%`):** Phrase-chunk captions (dark charcoal pill `53.8%` or **pill-free editorial `34.3%`**) in safe zones (`60%–80%` Y full-frame, `44%–51%` Y split seam); rare caption-free exceptions rely on strong physical/screen context.
7. **Law 7 — Mandatory Mid-Video Re-Hook Floor + Calm Engagement Pacing:** `88.7%` (`55/62`) viral vs `80.0%` (`32/40`) baseline (`+8.7 pp`) include a `35%–55%` curiosity reset; calm **`2.0–4.8 cuts/10s`** (viral med `2.64` vs `2.04` baseline, `r = +0.144`) avoids static `< 0.85 cuts/10s` stalls and hyper-cut `11+ cuts/10s` slop.

---

## 3. Long-Form (`16:9`) Cross-Creator Invariants (`Suite 4`: `97.35%` Across `12` Creators, `24` Longs)

Validated across `24` Longs (`21` General-AI [`18` Viral + `3` Contrast Baselines] + `3` Dev-Specialized; `19` non-primary Longs):

| Long-Form Pillar | Empirical Evidence (`N=24` Longs) | Design Rule |
|---|---|---|
| **Zero Burned-In Captions (`LF01`)** | **`23/24` (`95.83%`)** overall (`20/21 = 95.24%` GA) `caption_presence: none` | Set `captions: none` in frontmatter; reserve on-screen text for chapter wheels/bumpers and copyable prompt cards. |
| **Dry Voice (`0` BGM) or Two-Zone Mix** | **`15/24` (`62.5%`)** pure dry voice (`12/18 = 66.7%` viral GA Longs); `7/24` Two-Zone (`-23 LUFS` intro -> `-56` to `-61 dBFS` body, `-32.3 dB` drop) | Set `bgm_volume: 0.0` for dry screen walkthroughs (`0` listener fatigue), or use `TwoZoneAudioMixer` (`0.24` intro -> quiet body). |
| **Screen-Demo Dominance + Corner PiP** | `21/24` screen/canvas + PiP; `43.3%–73.0%` screen-demo share in walkthroughs vs `15.0%–53.2%` talking-head | Lead with rounded screencast bezel (`~90%` width) + corner PiP (`~20%`); shift/hide PiP when UI edges need clearance. |
| **Vocal Presence & Filler Control** | Viral (`n=18`) med **`-19.35 LUFS`** vs baseline (`n=3`) **`-23.80 LUFS`** (`+4.45 LUFS`, `r = +0.426`); fillers **`0.55/min`** vs **`1.74/min`** (`r = -0.407`) | Project firm close-mic vocals (`-14` to `-20 LUFS`) and trim verbal fillers `<= 1.0/min`. |
| **Two-Speed or Steady Calm Pacing (`LF05`/`LF07`)** | `24/24` (`100%`) in `145–255 WPM` (med `208.95`; `165–188` clarity or `198–235` brisk); `7/7` (`100%`) segmented intro >= `1.3×` body; overall `1.52/10s` med | Open with concrete `0–10 s` outcome proof (`<= 260 ms` TTFW in `20/21` GA), then hold `0.6–2.3 cuts/10s` (`45–70 s` demo holds). |
| **Chapters, Mid-Re-Hook & Artifact** | `6–10` official chapters (med `8`); **`21/21` (`100%`)** GA Longs have mid-re-hooks (`45%–60%`); `16/24` (`66.7%`) attach free description resources | Structure `6–10` chapters, insert a `45%–60%` macro re-hook, and attach a free copyable template in the description (`10–20 min` viral depth, med `13.0 m`). |

---

## 4. Fatal Flop Traps & Honest Boundary Conditions (`N=149`)

### 4 Verified Flop Traps (Even When Basic Hygiene Passes)
1. **Passive / Low-Cut Openings (`0–1` cut in `0–5 s`, `23/28` non-primary paired Short baselines; static `>5 s` Long intros):** Routine openers or `0`-cut static openings fail to establish visual stakes early `[guess]`.
2. **Static / Starved Visual Pacing (`<= 0.85 cuts/10s`) OR Hyper-Cut Promo Slop (`11+ cuts/10s`):** Near-static talking-head reels (`0.00–0.85/10s`) and coral-pill `promo_event` ads (`0.45x–0.57x`, `970 ms` TTFW, `-24 dBFS` ad BGM) consistently underperform.
3. **Under-Projected Vocals (`-23` to `-28 LUFS`):** Quiet, unprojected narration drains authority in both Shorts and Longs (`-23.80 LUFS` Long baseline med vs `-19.35 LUFS` viral).
4. **Abstract Model/Math News Without Everyday Stakes:** Un-translated benchmarks flop unless reframed via a `6–7 s` plain-English analogy (`concept-simplifier`) `[guess]`.

### Honest Boundary Conditions
- **Hygiene is a floor, not a guarantee:** Passing `Suite 1` / `Suite 4` and mid-video re-hooks cannot rescue weak `0–10 s` visual proof or low-urgency topics (e.g., `0.72x` Short and `0.91x` Long baselines that passed all structural rules).
- **Low-cut or caption-free outliers succeed when visual/story proof is unmistakable:** `31/62` (`50.0%`) viral GA Shorts win with `0–1` hook cuts and `9/62` (`14.5%`) omit captions when physical/screen context carries comprehension `[guess]`.
