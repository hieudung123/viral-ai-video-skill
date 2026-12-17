# Viral AI Video — 1-Page Desk Quick Reference Card

> **Evidence Baseline:** `N=325` verified videos across **`53` distinct creators** (`v10`: `236` Shorts + `89` Longs; `45` paired Short & `27` paired GA Long creators; `100%` prosody telemetry; 53-creator corpus (`human_story_contrarian` `n=32`; only flop-trap `promo_event` `n=6`)). Keep this sheet open alongside [VIRAL_STORYTELLING_AND_HOOK_CRAFT.md](./VIRAL_STORYTELLING_AND_HOOK_CRAFT.md) and [CROSS_PLATFORM_ADAPTATION.md](./CROSS_PLATFORM_ADAPTATION.md) while scripting, recording, and auditing.

---

## 1. Shorts (`9:16`) vs. Long-Form (`16:9`) Exact Numeric Budgets

| Dimension | Short-Form `9:16` (`1080×1920`) | Long-Form `16:9` (`1920×1080`) | Hard Fail / Flop Trap |
|---|---|---|---|
| **Runtime & Structure** | `42–60 s` (4 beats: Hook -> Proof -> Demo -> CTA) | `10–22 min` (`6–10` chapters, `43%–73%` screen demo) | Generic tool-lists or padded intros |
| **Hook & TTFW** | `<= 16` words (`< 5 s`), `0` greetings, **`70–200 ms`** TTFW (`<= 350 ms`; `98.4%` viral `<= 500 ms`) | `< 16`-word outcome hook + `0–10 s` finished preview, **`<= 250 ms`** TTFW (`94.4% <= 1.5 s`) | *"Hey guys"*, silent cold opens, early ads |
| **Hook Cuts (`0–5 s`)** | **`>= 2` cuts** (**#1 Probabilistic Short Differentiator**: `+15.9 pp`, `38.9%` vs `23.0%` — not universal) | **`>= 2` cuts** (`+14.8 pp`: `35.7%` vs `20.9%`) | Static Frame-0 talking head |
| **Cut Cadence** | **`2.1–4.8 cuts/10s`** (med `2.15` / `4.41 s` shot; `0% < 1 s`) | **Bimodal (`1.48×` ratio, `19/27` paired):** Intro `0–60 s` **`1.7–4.5/10s`** -> Body `> 60 s` **`1.1–2.0/10s`** (`overall >= 1.40/10s`, `avg <= 7.1 s`) | Static `< 0.7/10s` screen slogs (`12.56 s` avg) or `> 8/10s` flash slop |
| **Speaking Rate (WPM)** | **`180–225 WPM`** (`170–195` beginner `[guess]`; `87.3%` viral `160–265`) | **`180–225 WPM`** (`175–205` beginner `[guess]`; `95.5%` in `145–255`) | Sluggish `< 155 WPM` rambling |
| **Active Speech (`ASR`)** | **`0.75–0.85`** (`88.0% >= 0.65`) | **`>= 0.74`** (`95.5% >= 0.65`) | Loose unedited pauses (`ASR < 0.70`) |
| **Pause Budgets (ms)** | Beat `150–300 ms`: `14–22/m` \| Emphasis `300–600 ms`: `4–12/m` \| **Dead air `> 600 ms`: `0/m`** | Beat `150–300 ms`: `12–20/m` \| Dramatic `300–600 ms`: `6–11/m` \| **Dead air `> 600 ms`: `<= 0.8/m`** | Any dead-air gap **`> 600 ms`** (`prosody_check.py` `exit 1`) |
| **Lead Vocal LUFS** | **`-16` to `-19 LUFS`** (true peak `<= -1.0 dBTP`, max `<= -0.1 dB`) | **`-15` to `-19 LUFS`** (`>= -20.0 LUFS` floor; true peak `<= -1.0 dBTP`) | Quiet `-22.4` to `-27.9 LUFS` mic flops |
| **Dry Voice vs. BGM (`V01`)** | **Pure Dry (`82/126 = 65.1%` viral!)** OR calm **`-28..-38 LUFS`** (`bgm_volume <= 0.24`, mix `>= +10 dB`, ducking `>= +0.7 dB`) | **Pure Dry (`77.6%` GA Longs!)** OR **Two-Zone `-9..-34 dB` drop** (`0/89` loud body BGM!) | Continuous loud body BGM (`> -25 dBFS`) |
| **Captions & Safe Zones** | **Burned-in (`GA02`: `88.0%` overall)**, phrase chunks: **`60–80%` Y** full / **`44–51%` Y** split seam | **`0%` burned-in spoken captions (`92.1%`)** — platform CC only | Captions colliding with UI or bottom icons |
| **Re-Hook & CTA (`V02`)** | Re-hook at **`35%–55%`** (`+8.7 pp`) \| CTA: `none`/`soft-loop` (`57.9%`), `pinned-comment`, `comment-keyword` | Macro re-hook **`35%–70%`** \| `< 15 s` `none` / `watch-next` + copyable description artifact | Generic *"like & subscribe"* filler |

---

## 2. Suite 5 Top-5 Organic Topic Multipliers (`n=299` Organic, `53` Creators, `0` Paid Ads)

| Priority | Organic Cluster (`--cluster`) | Median Ratio | Viral Hit Rate | Best Preset |
|---|---|---:|---:|---|
| **#1** | `free_tool_hack` | **`4.04x`** | **`79.4%`** (`27/34`) | `tool-replace` |
| **#2** | `prompt_trick` | **`3.59x`** | **`68.0%`** (`17/25`) | `rapid-tips` |
| **#3** | `ai_comparison` | **`3.46x`** | **`64.7%`** (`22/34`) | `tool-replace` |
| **#4** | `human_story_contrarian` (`16` creators) | **`3.24x`** | **`56.2%`** (`18/32`) | `contrarian-story` |
| **#5** | `plain_english_ai_news` *(analogy rescue)* | **`3.11x`** | `53.5%` (`38/71`) | `concept-simplifier` |
| **AVOID** | `promo_event` *(reframe to `#1`!)* | **`0.81x`** | **`0.0%`** (`0/6`) | Never pitch directly |

---

## 3. Top 8 CLI One-Liners (Windows PowerShell 5.1)

```powershell
# 1. Score a candidate idea (must exit 0 -> GREENLIGHT >= 75)
python scripts/idea_scorer.py --title "Replace 3 Paid Apps Free" --cluster free_tool_hack --hook "Stop paying $60 a month when one free browser tab works." --proof "Live split browser demo" --min-score 75

# 2. Scaffold a 100/100 4-Gate-compliant script (calm or dry voice)
python scripts/scaffold_script.py --preset tool-replace --title "Replace 3 Paid Apps Free" --bgm-mode dry --out work/script.md --overwrite

# 3. Run the 4-Gate Viral Pre-Flight Filter (--strict)
python scripts/preflight_audit.py work/script.md --strict

# 4. Batch-audit a folder of scripts or an ideas JSON bank
python scripts/batch_audit.py --scripts-dir library/examples --strict

# 5. Audit voice prosody, LUFS, dead air (>600ms) & BGM mix separation
python scripts/prosody_check.py work/voice.wav --format short --bgm work/bgm.wav --strict

# 6. Plan dead-air trims & 1.15x punch-in markers (Short or Long bimodal)
python scripts/cut_planner.py --timing work/audio_timing.json --format long --strict --json > work/cut_plan.json

# 7. Inject cut plan into Remotion timeline (live punchInSpringScale) & render
Set-Location library; npm run apply:cuts -- --plan=../work/cut_plan.json --timeline=src/generated/timeline.json; npm run render

# 8. Run full 5-check library QA suite + contact sheet & audio peak check
Set-Location library; npm run qa:suite; npm run qa:sheet -- out/short.mp4; ffmpeg -hide_banner -i out/short.mp4 -af volumedetect -f null NUL
```
