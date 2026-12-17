# Voice Audio Chain, SFX Restraint & Talking-Head Camera Craft

> **Empirical Grounding:** Combines broadcast/mobile phone-speaker audio engineering and talking-head visual trust mechanics with our verified **`N=325`** General-AI corpus (`53` creators, Suites 1–6). Audio EQ, compression, and lighting specs without direct studio telemetry in our corpus are explicitly tagged `[guess]`.

---

## 1. Mobile Phone-Speaker Loudness & Vocal Chain (`-14.0 LUFS / -1.0 dBTP`)

Most Shorts and Reels viewers listen on **tiny phone speakers** in noisy rooms. A muddy or overly quiet vocal track triggers instant swipe-away before your hook even lands.

### 1.1 Broadcast & Mobile Loudness Targets `[guess]`
| Metric | Target | Why It Matters |
|---|---|---|
| **Integrated Loudness** | **`-14.0 LUFS`** (`±1.5 LU`) | YouTube normalizes louder mixes *down* to `-14 LUFS`, but will **not** boost quiet mixes up. |
| **True Peak Ceiling** | **`<= -1.0 dBTP`** | Prevents AAC/Opus mobile re-encoding inter-sample clipping and harsh crackling. |
| **Export Audio Spec** | **`48 kHz`**, `320 kbps` stereo AAC (in MP4) | Clean sample-rate match for YouTube, Instagram Reels, and TikTok pipelines. |

### 1.2 Phone-Speaker Vocal EQ Blueprint (`1–4 kHz` Intelligibility Core) `[guess]`
1. **High-Pass Filter (HPF):** Cut below **`80–100 Hz`** to strip desk rumble and HVAC hum that waste phone-speaker headroom.
2. **Boxy / Mud Dip:** Narrow cut **`-2 to -4 dB` at `300–500 Hz`** to remove untreated-room cardboard resonance.
3. **Presence Boost:** Gentle wide lift **`+2 to +3 dB` at `2–4 kHz`** where human consonants cut through mobile speakers.
4. **Sibilance Control:** Gentle de-ess at **`5–8 kHz`** if `'S'` and `'T'` transients pierce on earbuds.

### 1.3 Dialogue Compression & The "50% Phone Speaker Test" `[guess]`
- **Compressor Settings:** `3:1` to `4:1` ratio, `3–6 dB` average gain reduction, `~10 ms` attack, `100–200 ms` release, followed by clean make-up gain into a `-1.0 dBTP` true-peak limiter.
- **Mandatory QC:** Play the exported clip on a bare phone speaker (no headphones) at **50% volume**. Every syllable must stay effortlessly clear without ear fatigue.

---

## 2. SFX Restraint & Dry-Voice Authority

- **Empirically Confirmed in `N=325`:** **`65.1%`** (`82/126`) of viral General-AI Shorts and **`77.6%`** (`66/85`) of viral General-AI Long-Form videos run **pure dry voice** in the body, with **`0/89`** Longs using loud body BGM.
- **Anti-Fatigue SFX Rule `[guess]`:** Constant word-by-word whooshes, loud pops, and bass drops trigger subconscious manipulation fatigue in general-AI learners.
- **Purposeful Cues Only:** Cap subtle SFX (soft paper slide, crisp UI click, gentle thud) at **`<= -12 dB` below vocal RMS** and reserve them strictly for **major cognitive transitions** (proof reveal, `BeforeAfterWipe`, chapter pivot). Keep direct-to-camera explanations clean and dry.

---

## 3. Talking-Head Camera, Eye-Line & Lighting Trust Cues

1. **Direct-to-Lens Eye-Line `[guess]`:** Viewers instantly detect off-axis screen or script glances as insincerity. Lock your eyes directly onto the active camera lens (or place a beam-splitter teleprompter over the lens).
2. **Mid-Chest Framing + Calm Holds (`CONFIRMED` + `[guess]`):**
   - Frame from **mid-chest to head** with comfortable headroom — avoid claustrophobic constant punch-ins.
   - Pair high-energy `0–5s` hook cuts (**`+15.9 pp`** Shorts / **`+14.8 pp`** Longs in `N=325`) with **intentional calm holds** during UI/prompt walkthroughs (**`1.48×`** Long-Form intro-to-body pacing ratio, `19/27 = 70.4%` paired).
3. **Directional Lighting & Depth Separation `[guess]`:**
   - Replace flat shadowless ring lights with a **45-degree soft key light**, subtle rim/hair separation, and a softly dimmed or blurred background (`f/1.4–f/2.8` or physical distance) so you pop crisply against `#0f0f0f` dark-mode feeds.

---

## 4. Offline Loudness Measurement & Two-Pass Normalization CLI

Use the zero-dependency `ffmpeg` wrapper [`scripts/normalize_audio.py`](../scripts/normalize_audio.py) to measure or two-pass normalize any `.wav` or `.mp4` before final upload:

```powershell
# 1. Measure Integrated LUFS, LRA & True Peak (default --measure-only mode)
python scripts/normalize_audio.py path/to/voice.wav --json

# 2. Apply two-pass linear EBU R128 loudness normalization to -14.0 LUFS / -1.0 dBTP
python scripts/normalize_audio.py path/to/voice.wav --apply --out path/to/voice_norm.wav

# 3. Audit prosody, dead air & BGM ducking alongside loudness
python scripts/prosody_check.py path/to/voice_norm.wav --json
```

---

## 5. Studio Teleprompter & Breath-Cue Pacing (`scripts/teleprompter_pacer.py`)

Before hitting record on a beam-splitter teleprompter or direct-to-lens camera take, compile any `script.md` (or raw prose draft) into a **Studio Teleprompter & Breath-Cue Sheet** (`--format md|json|html`):

- **0:00.0 Launch & Zero-Greeting Guard:** Verifies `<= 200 ms` opening launch and flags filler greetings (`"Hey guys..."`, `"Welcome back..."`) plus `I > You` creator-centered openers.
- **Breath-Run Guard (`<= 22 words`):** Inserts `[PAUSE 350ms]` at sentence/beat resets and `[BREATHE]` at natural comma breaks, flagging any single breath run exceeding `22` words.
- **Beat-Calibrated WPM Shifts & Edit Cues:** Shifts target delivery pace per beat around `--wpm 205` (`Hook +8%`, `Setup 0%`, `Body -7%`, `Payoff +4%`, `CTA 0%`), overlays `[CUT]` / `[ZOOM 115%]` reminders, and exports a dark-mode, mirror-flippable **HTML teleprompter view**.

```powershell
# Export dark-mode, mirror-capable HTML teleprompter + beat cues
python scripts/pipeline.py prompter path/to/script.md --wpm 205 --format html --out out/prompter.html

# Print Markdown cue sheet & enforce zero breath/greeting/opener flags
python scripts/teleprompter_pacer.py path/to/script.md --format md --strict
```

See also: [`PROSODY_AND_PACING_GUIDE.md`](PROSODY_AND_PACING_GUIDE.md), [`THUMBNAIL_AND_COVER_DESIGN.md`](THUMBNAIL_AND_COVER_DESIGN.md), and [`QA_CHECKLIST.md`](QA_CHECKLIST.md).
