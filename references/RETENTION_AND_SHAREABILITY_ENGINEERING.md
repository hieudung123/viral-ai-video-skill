# Retention & Shareability Engineering Playbook

> **Audit Tool:** Run `python scripts/retention_diagnose.py <script.md> [--timing <audio_timing.json>] [--strict]` to flag flat retention-drop spans, missing mid-video re-hooks, and weak share/save triggers before filming.
> **Evidence Baseline:** Cross-validated against **`N=325` (`53` creators, Suites 1–6)**; cross-platform behavioral heuristics are explicitly tagged `[guess]`.

---

## 1. The Unconnected-Reach Ranking Trinity

To break out beyond existing subscribers on short-form feeds (Shorts, Reels, TikTok), three signals compound together `[guess]`:
1. **Watch Time & Completion:** Decided in the first `3 seconds` (TTFW `<= 500 ms` in **`98.4%`** of viral Shorts; `>= 2` hook cuts `+15.9 pp`) and protected by a mid-video re-hook (`+8.7 pp` lift).
2. **Sends Per Reach (DM Shareability):** The #1 non-follower discovery multiplier on Reels/Explore—sending a video in a private DM puts the sender's social reputation on the line, so platforms weight DM shares far above public comments `[guess]`.
3. **Likes & Saves Per Reach + Originality Floor:** Aggregated or recycled clips are actively demoted; 100% original screen proofs and host takes earn clean distribution.

---

## 2. The 4 DM Shareability Triggers & 2 Save Triggers

Design every General-AI script around at least **one outward DM Share Trigger** and **one inward Save Trigger**:

### 4 DM Share Triggers (Why Viewers Send It to a Friend or Coworker)
| Trigger | Behavioral Mechanism | General-AI Execution & `N=325` Link |
|---|---|---|
| **1. Altruistic Utility** | *"Thought of you—stop wasting time/money on this."* | Free replacements for `$20–$60/mo` paid apps (`free_tool_hack`: **`4.04x` median, `79.4%` viral** — #1 organic tier in `N=325`!). |
| **2. Social Currency** | Makes the sender look sharp, informed, and ahead of the curve. | Plain-English analogies decoding new AI shifts (`plain_english_ai_news`: **`3.11x`**) or crisp head-to-head tool winners (`ai_comparison`: **`3.46x`**). |
| **3. Relatable Validation** | Names a hyper-specific shared frustration (*"this is literally our Friday"*). | Micro-scenario hooks targeting messy meeting notes, 40-page PDFs, or robotic AI emails (`You > I` Viewer-as-Hero confirmed in `60.0%` Shorts / `63.0%` Longs!). |
| **4. Emotional Contagion** | Spikes of surprise, relief, or myth-busting shock. | Contrarian live tests exposing bad prompt habits or privacy defaults (`human_story_contrarian`: **`3.24x`**, `56.2%` viral). |

### 2 Save Triggers (Why Viewers Bookmark the Video)
1. **Aspirational Self-Image:** Saving a clean 3-step browser workflow feels like becoming a calmer, more organized version of oneself `[guess]`.
2. **Delayed Consumption Bookmarking:** Copyable 3–5 line prompt rules (`prompt_trick`: **`3.59x`, `68.0%` viral**) and step checklists that viewers bookmark mid-scroll so they can paste them at their desk later `[guess]`.

---

## 3. Invisible Retention Glue: J-Cuts & L-Cuts (`0.3–1.5 s` Overlap)

Hard audio-and-video cuts landing on the exact same frame create a tiny subconscious "chapter-ended" cue where viewers swipe away. Smooth transitions with `0.3–1.5 s` audio-visual overlaps `[guess]`:
- **J-Cut (Audio Leads Visual by `0.3–1.5 s`):** Start the spoken voice of Shot `N+1` slightly before the screen/camera cuts—**"ears pull eyes forward"** across the cut boundary.
- **L-Cut (Visual Lingers `0.3–1.5 s` Over Next Audio):** Hold a key `PROOF_CARD` or finished screen output for `0.5–1.0 s` while the next spoken sentence opens the next curiosity loop, giving the viewer's eyes time to finish reading the receipt.

---

## 4. "Breathe and Hit" Rhythm, Paradoxes & Stakes Escalation

- **"Breathe and Hit" Rhythm & Contrast:** Cutting hyper-fast everywhere (`> 8 cuts/10s`) causes sensory numbness (confirmed flop pattern in `N=325`). Instead, trim dead air ruthlessly (`> 600 ms` = `0/min` hard ban) while preserving crisp **`300–600 ms` dramatic emphasis pauses** (`4–12/min` Shorts; `6–11/min` Longs) and **bimodal Long-Form pacing** (`1.7–4.5/10s` fast `0–60 s` intro -> calm `1.1–2.0/10s` body walkthroughs, **`1.48×` ratio in `19/27 = 70.4%` paired Long creators**!).
- **Prediction-vs-Reality Paradoxes:** Open with a counterintuitive claim (*"Longer prompts make AI dumber—watch this live test"*) so the viewer's brain stays locked in to check whether their prediction was right, then drop the live screen proof right before cognitive overload `[guess]`.
- **Multi-Loop Stakes Escalation (`30–45 s` Shifts):** Open a primary loop at `0:00`, reset curiosity with a **Mid-Video Re-Hook (`35%–55%` Shorts, `+8.7 pp` lift; `35%–70%` Longs)**, and shift visual or stakes framing every `30–45 s` in Long-Form (`RADIAL_ROADMAP` -> `PIP_SCREENCAST` -> live before/after output) so the middle never goes flat.

---

## 5. Pre-Filming Diagnostic (`scripts/retention_diagnose.py`)

Run `retention_diagnose.py` on every drafted `script.md` to catch monotonous stretches before recording:

```powershell
python scripts/retention_diagnose.py path/to/script.md --strict
python scripts/retention_diagnose.py path/to/script.md --timing path/to/audio_timing.json --json
```

It flags:
1. **Flat Retention-Drop Spans:** Any stretch `> 12 s` (Shorts) or `> 45 s` (Longs) without a shot change, causal `"But / Therefore"` turn, or visual proof cue.
2. **Missing Mid-Video Re-Hook:** Checks the `35%–55%` (Shorts) or `35%–70%` (Longs) window for a curiosity pivot or proof reset.
3. **Share/Save Utility Readiness:** Scores Altruistic Utility, Social Currency, Relatable Validation, and Bookmarkable Checklist signals with concrete placement recommendations.
