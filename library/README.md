# Viral AI Video — Modular Remotion Library

Data-driven Remotion production library supporting 6 generalized presets across Vertical Shorts (`1080x1920 @ 30fps`) and Horizontal Long-Form Tutorials (`1920x1080 @ 30fps`).

## Presets

1. `tool-replace` (`ToolReplace`) — Light-editorial tool showcase & app replacement.
2. `workflow-walkthrough` (`WorkflowWalkthrough`) — Step-by-step screen demo with highlight sweeps.
3. `concept-simplifier` (`ConceptSimplifier`) — Pure-white calm conceptual explainer with collision-lifted captions.
4. `contrarian-story` (`ContrarianStory`) — Immediate 50/50 split opener + floating proof cards.
5. `rapid-tips` (`RapidTips`) — High-utility 3–5 tip listicle with utility CTA.
6. `deep-tutorial-16x9` (`DeepTutorial16x9`) — Two-Zone 16:9 documentary tutorial with radial roadmap, PiP screencast, and zero burned-in captions.

## Commands

```powershell
npm install --no-audit --no-fund
npm run audit          # Run 4-Gate pre-flight audit on active script
npm run audit:all      # Run --strict 4-Gate audit across all 6 bundled examples
npm run prepare        # Compile script.md -> src/generated/timeline.json + seek-safe proxies
npm run prepare:long   # Compile 16:9 script -> src/generated/timeline_long.json
npm run align          # Offline voice/face alignment (faster_whisper + DP word match)
npm run apply:cuts     # Inject cut_planner.py --json punchInMarkers & deadAirTrims into timeline.json
npm run plan:sfx       # Idempotently place editorial SFX cues (<= -12 dB under vocals; preserves dry-voice mode)
npm run studio         # Open Remotion Studio
npm run render:preview # Fast 5-second preview render -> out/preview_5s.mp4
npm run render         # Full Shorts render -> out/short.mp4
npm run render:long    # Full 16:9 render -> out/long_16x9.mp4
npm run qa:sheet       # Generate 4x3 visual QA contact sheet via ffmpeg
npm run e2e:smoke      # Cold-start 9:16 Short scaffold -> audit -> 3s MP4 -> ffprobe check
npm run e2e:smoke:long # Cold-start 16:9 Long scaffold -> audit -> 3s MP4 -> ffprobe check
npm run qa:suite       # One-command full CI suite (tsc -> audit:all -> apply:cuts -> plan:sfx -> e2e:smoke -> e2e:smoke:long)
```

## Prosody-Triggered Spring Zoom

When `npm run apply:cuts` injects `meta.punchInMarkers` from `cut_planner.py --json` into a timeline, `punchInSpringScale()` in `src/core/motion.ts` automatically drives damped `1.0x -> 1.15x` spring zoom pulses with smooth ease-out returns on talking-head layers (`TalkingHeadSplit`, `FullFaceShot`, and `PiPScreencast` host cam). When `meta.punchInMarkers` is empty or absent, it is a clean `1.0x` no-op.

## Primitive Recipe Quick-Reference

All primitives adapt automatically to `9:16` (`1080x1920`, clearing right-rail `x <= 948px` & bottom caption zone) and `16:9` (`1920x1080`, clearing bottom scrubber `y <= 960px` with zero burned-in captions).

### 1. `ChecklistReceiptCard` (`CHECKLIST_RECEIPT`)
```tsx
<ChecklistReceiptCard
  title="60-Second Free AI Setup"
  items={['Open 1 free browser tab', 'Drop raw voice memo', 'Paste 3-line plain-English prompt']}
  totalLabel="TOTAL: 55 SEC"
  costTag="COST: $0.00"
/>
```

### 2. `LiveBrowserFrame` (`LIVE_BROWSER`)
```tsx
<LiveBrowserFrame
  url="free-ai-tool.app/workspace"
  pageTitle="Instant Voice-to-Brief Workspace"
  promptText="Summarize this meeting memo into 3 decisions and 1 next action."
  buttonLabel="Generate 1-Page Brief"
  doneLabel="✓ Brief Ready (18s)"
/>
```

### 3. `BentoStatGrid` (`BENTO_GRID`)
```tsx
<BentoStatGrid
  kicker="WORKFLOW RESULTS"
  headline="4 Numbers That Matter"
  items={[
    { label: 'TIME SAVED', value: '42 MIN', note: 'Per weekly brief' },
    { label: 'COST', value: '$0/MO', note: 'Free browser tab' },
    { label: 'STEPS', value: '3 CLICKS', note: 'Zero installs' },
    { label: 'ACCURACY', value: '99%', note: 'Verified live' },
  ]}
/>
```

### 4. `PromptCopyCard` (`PROMPT_COPY`)
```tsx
<PromptCopyCard
  title="Copy-Paste Meeting Brief Prompt"
  promptText="Turn these raw notes into 3 decisions, 1 owner per task, and 1 next step."
  copiedLabel="✓ COPIED TO CLIPBOARD"
/>
```

### 5. `ResourceDropCard` (`RESOURCE_DROP`)
```tsx
<ResourceDropCard
  badge="FREE RESOURCE DROP"
  title="Get the 1-Page Browser Workflow Checklist"
  subtitle="Ready to copy in 10 seconds · Zero email gate required"
  keyword="CHECKLIST"
  locationLabel="PINNED COMMENT BELOW"
  items={[
    '1-page browser prompt checklist (PDF + copy text)',
    '3 tested plain-English workflow templates',
    'Zero-install free-tier setup links',
  ]}
/>
```

### 6. `PricingSavingsReceipt` (`SAVINGS_RECEIPT`)
```tsx
<PricingSavingsReceipt
  kicker="FREE STACK AUDIT"
  title="Replace 4 Paid Monthly Tools"
  subtitle="Same daily output · Zero recurring card charges"
  items={[
    { name: 'Tool A · Writing Assistant', category: 'DOCS', monthlyPrice: 20 },
    { name: 'Tool B · Meeting Notes', category: 'AUDIO', monthlyPrice: 15 },
    { name: 'Tool C · Research Search', category: 'WEB', monthlyPrice: 20 },
    { name: 'Tool D · Slide Builder', category: 'DECKS', monthlyPrice: 15 },
  ]}
  freeStackTitle="Free Stack"
  freeStackSubtitle="Free Alternative · 1 browser tab"
  freePriceLabel="$0/mo"
  savingsBadge="Save $840/yr"
  theme="light"
/>
```
