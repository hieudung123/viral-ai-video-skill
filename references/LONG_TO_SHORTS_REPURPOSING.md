# Long-Form to Standalone Viral Shorts Repurposing

> **Empirical Grounding:** Distills the human-in-the-loop **1 Long-Form -> 4–5 Standalone Viral Shorts** repurposing workflow, cross-validated against our **`N=325`** verified corpus (`53` creators, Suites 1–6). Scheduling and non-corpus conversion heuristics are explicitly tagged `[guess]`.

Lazy auto-clipping tools that slice random 30-second chunks from the middle of a 12-minute tutorial almost always flop in Short-Form feeds. High-retention repurposed Shorts are **re-packaged as standalone micro-wins**.

---

## 1. The Zero-Context Rule (`0–3 s`) & Standalone Micro-Ideas

1. **Zero-Context Rule (`0–3 s`) `[guess]`:** A moment that makes sense inside a 12-minute walkthrough fails instantly as a Short if it depends on earlier context. A cold scroller must grasp **what is at stake** and **why it matters** within 3 seconds without ever seeing the parent video.
2. **One Standalone Micro-Idea (`25–45 s`):** Never cut mid-thought or chop the payoff. Extract **4–5 discrete micro-wins** from one Long-Form tutorial where each Short solves one concrete everyday problem from Frame-0 hook to visual proof receipt.

---

## 2. The 3-Second "Hook Trinity" for Repurposed Clips

Every repurposed clip must stack all three hook layers simultaneously at `0.0 s`:

| Layer | Repurposing Rule | `N=325` Grounding |
|---|---|---|
| **1. Visual Pattern Interrupt (Frame 0)** | Never open on a static talking head — cut straight into UI proof, split-screen, or a crisp graphic flash. | **CONFIRMED:** `>= 2` hook cuts `0–5 s` delivers **`+15.9 pp`** paired Short lift. |
| **2. Headline Anchor Text** | Burn a bold **3–5 word** `HookContextOverlay` inside the dual-safe band (`x = 90..940, y = 320..1180`). | **ADAPTED `[guess]`:** Instant `< 0.5 s` cold-scroll stakes comprehension. |
| **3. Vocal Provocation (`<= 500 ms`)** | Strip all transitional filler (*"So next, as I mentioned earlier..."*) and open directly on the bold claim. | **CONFIRMED:** `GA03 <= 500 ms` TTFW holds in **`98.4%`** (`124/126`) of viral Shorts. |

---

## 3. Reframing, Pacing & Staggered Related-Video Distribution

1. **`16:9` -> `9:16` Vertical Reframing:** Use your video editor or Remotion's `TalkingHeadSplit` (top speaker + bottom zoomed UI demo), eliminate all dead air (`> 600 ms`), and insert visual resets every `4–7 s`.
2. **Captions & `-14.0 LUFS` Mastering:** Export punchy 1–3 word captions (`scripts/script_to_captions_srt.py`), normalize to **`-14.0 LUFS / -1.0 dBTP`** (`scripts/normalize_audio.py`), and keep body audio dry or restrained (`65.1%` of viral Shorts in `N=325` run pure dry voice).
3. **Staggered 2-Week Release + Related Video Funnel `[guess]`:**
   - Do **not** publish all 4–5 clips on the same day. Stagger **2–3 clips per week over 1–2 weeks** (e.g., Day 1, Day 4, Day 8, Day 11) testing distinct opening hooks for the same parent Long-Form.
   - Attach YouTube's native **Related Video** link on every clip back to the parent Anchor Long-Form to drive `Short -> Related Long -> 10+ min` Session Watch Time.

---

## 4. One-Command Long-to-Shorts Extraction CLI

Use [`scripts/repurpose_long_to_shorts.py`](../scripts/repurpose_long_to_shorts.py) to extract up to 4–5 preflight-passing standalone Short scripts + a staggered 2-week `release_schedule.md` from any Long-Form `script.md`:

```powershell
# Extract 4 standalone 9:16 Shorts + staggered 2-week release schedule
python scripts/repurpose_long_to_shorts.py --in library/examples/long_deep_tutorial.md --clips 4 --out-dir out/repurposed_clips

# Verify any extracted clip with the 4-Gate Pre-Flight auditor
python scripts/preflight_audit.py out/repurposed_clips/clip_01.md --strict
```

See also: [`SERIES_AND_BINGE_ARCHITECTURE.md`](SERIES_AND_BINGE_ARCHITECTURE.md), [`CROSS_PLATFORM_ADAPTATION.md`](CROSS_PLATFORM_ADAPTATION.md), and [`VOICE_AUDIO_AND_CAMERA_CRAFT.md`](VOICE_AUDIO_AND_CAMERA_CRAFT.md).
