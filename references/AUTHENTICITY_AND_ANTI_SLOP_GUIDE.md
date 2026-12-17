# Human Authenticity & Anti-Slop Guide

> **Empirical Grounding:** Codifies the verbal, visual, and editorial trust signals that separate credible human AI educators from mass-produced synthetic "AI slop" — cross-validated against our **`N=325`** verified corpus (**Real Receipt Proof `+5.3 pp`** paired lift, **`65.1%`** pure dry viral Shorts, **`77.6%`** pure dry GA Longs, **`human_story_contrarian 3.24x`**). Qualitative audience-trust heuristics without direct corpus telemetry are explicitly tagged `[guess]`.

---

## 1. Break the Synthetic Mold (Human Voice & Delivery)

1. **Purge Robotic Filler Clichés `[guess]`:** Strip telltale LLM buzzwords before recording:
   | Synthetic Slop Cliché | Plain-English Human Rewrite |
   |---|---|
   | *"In today's fast-paced world..."* | *"Every Monday morning..."* or jump straight to the problem |
   | *"Game-changer"* / *"Revolutionize"* | *"Saves 40 minutes a week"* or *"Replaces 3 paid apps"* |
   | *"Delve into"* / *"Unlock the power of"* | *"Open"*, *"Look at"*, or *"Test"* |
   | *"On autopilot"* / *"Seamless synergy"* | *"Automatically"* or *"In one click"* |
   | *"Elevate your workflow"* / *"Tapestry"* | *"Cut half your cleanup time"* |
2. **Preserve Idiosyncratic Human Cadence:** Keep natural `150–300 ms` micro-pauses, genuine vocal emphasis, and real dry voice (`65.1%` viral Shorts / `77.6%` GA Longs in `N=325`) instead of over-smoothing into flat synthetic narration.
3. **POV & Real Failures Over Fact-Recitation `[guess]`:** Replace generic listicles (*"Here are 3 ways to..."*) with lived experiments and honest caveats (*"I tested 4 free tools on a messy 18-page PDF — 3 failed on page 7, here is the 1 that worked"*).

---

## 2. Specific, Non-Replicable Proof ("Artifacts of Reality")

1. **Show Raw Working Artifacts:** Show real browser workspaces, actual receipts, timestamps, and live before/after outputs (`LiveBrowserFrame`, `SourceCitationBadge`, `BeforeAfterWipe`) rather than glossy stock B-roll (**Real Receipt Proof `+5.3 pp`** in `N=325`).
2. **Granular Specificity `[guess]`:** Anchor every claim to measurable deltas (`$147/mo -> $0/mo`, `42 min -> 18 sec`, exact test date/file size).
3. **Physical Grounding:** Showing your real face, voice, and workspace (`TalkingHeadSplit`) builds immediate trust that faceless avatar templates cannot replicate.

---

## 3. The 3-Question Anti-Slop Gate (Before Pressing Record) `[guess]`

1. **Real Human Anchor:** Does this video feature my real voice/face and live screen capture (not a generic faceless template)?
2. **Non-Promptable Specificity:** Does it include a real test, honest caveat, or concrete visual receipt that a single generic prompt could not invent?
3. **Active Community Signal:** Does it close with a genuine, low-friction `pinned_comment_loop` where I reply to early viewers in the first 1–2 hours?

---

## 4. Automated Anti-Slop Authenticity Auditor CLI

Run [`scripts/authenticity_audit.py`](../scripts/authenticity_audit.py) (or `python scripts/pipeline.py anti-slop`) on any `script.md` before filming:

```powershell
# Audit a script for AI-slop clichés, concrete specificity & plain-English rewrites
python scripts/pipeline.py anti-slop library/examples/short_tool_replace.md --strict

# Emit structured JSON score & rewrite table
python scripts/pipeline.py anti-slop path/to/script.md --min-score 80 --json
```

See also: [`VIRAL_STORYTELLING_AND_HOOK_CRAFT.md`](VIRAL_STORYTELLING_AND_HOOK_CRAFT.md), [`VOICE_AUDIO_AND_CAMERA_CRAFT.md`](VOICE_AUDIO_AND_CAMERA_CRAFT.md), and [`AB_TESTING_AND_COMMENT_MINING.md`](AB_TESTING_AND_COMMENT_MINING.md).
