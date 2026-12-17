# Mobile-First Screen-Demo Readability & Ergonomics Guide

> **Empirical Grounding:** Ensures every talking-head + screen-demo tutorial (`9:16` Shorts and `16:9` Long-Form) is effortlessly readable on 6-inch mobile phones without squinting, cross-validated against our **`N=325`** verified corpus (**`ST02 57.4%`** split-screen Shorts, **`92.1%`** caption-free Longs, **`1.48×`** Long bimodal intro-to-body pacing ratio). Studio capture heuristics without direct corpus telemetry are explicitly tagged `[guess]`.

---

## 1. Native Framing First (Never Lazy-Crop a 16:9 Desktop) `[guess]`

1. **For `9:16` Shorts (`1080 × 1920`):** Record on a native vertical canvas or narrow browser window (`~40–55` characters wide / mobile-view breakpoint) in your screen recorder rather than capturing a tiny 27-inch desktop and cropping blindly in post.
2. **For `16:9` Long-Form (`1920 × 1080`):** Capture crisp `1920 × 1080` (`>= 30 fps`, high bitrate) so mobile viewers can read every button, prompt box, and menu label cleanly.
3. **Protect Platform Safe Zones:** Keep clickable UI buttons and prompt inputs inside the universal dual-safe band (`x = 90..940, y = 320..1180` for Shorts/Reels) away from platform HUDs and captions (verified alongside `scripts/safe_zone_check.py`).

---

## 2. Browser Zoom (`150%–200%`) & Zero-Clutter Studio Profile `[guess]`

1. **Pre-Record Zoom (`150%–200%`):** Zoom your browser or app window to **`150%–200%`** before pressing Record so text and buttons pop on a phone screen; verify key navigation does not collapse into an off-screen menu.
2. **Dedicated Clean Browser Profile:** Use a separate recording profile with bookmarks bars hidden, distracting extensions disabled, unrelated tabs closed, and OS **Do Not Disturb / Focus Mode** enabled so notification popups never ruin a clean take.
3. **High-Contrast Themes Only:** Stick to pure white + heavy dark ink OR deep charcoal + crisp white/bright accents; avoid muddy low-contrast pastels.

---

## 3. Purposeful Zooms, Cursor Discipline & Calm Holds

1. **Deliberate Cursor Movement `[guess]`:** Slightly enlarge the cursor with a subtle halo/click ripple in your screen recorder or auto-zoom tool; move directly to the target button, pause briefly, click, and avoid frantic mouse circling.
2. **Hold Zooms for Comprehension (`1.5–2.0 s`) (`CONFIRMED` + `[guess]`):** Hold every UI zoom for at least **`1.5–2.0 s`** so a non-technical viewer can read the prompt or button before pulling back to maintain spatial context — directly reinforcing our `N=325` Suite 4b bimodal pacing law (`1.48×` faster Long-Form intros `0–60 s` followed by calmer, readable body holds).

---

## 4. Automated Screen-Recording Pre-Edit Audit CLI

Run [`scripts/screen_demo_audit.py`](../scripts/screen_demo_audit.py) on any raw screen recording before editing to verify resolution, orientation, FPS, bitrate legibility, and print the 6-Point Mobile Readability Checklist:

```powershell
# Audit a vertical 9:16 Short screen capture
python scripts/screen_demo_audit.py --in path/to/screen_short.mp4 --format short

# Audit a horizontal 16:9 Long-Form tutorial capture (JSON output)
python scripts/screen_demo_audit.py --in path/to/screen_long.mp4 --format long --json
```

See also: [`CROSS_PLATFORM_ADAPTATION.md`](CROSS_PLATFORM_ADAPTATION.md), [`VOICE_AUDIO_AND_CAMERA_CRAFT.md`](VOICE_AUDIO_AND_CAMERA_CRAFT.md), and [`QA_CHECKLIST.md`](QA_CHECKLIST.md).
