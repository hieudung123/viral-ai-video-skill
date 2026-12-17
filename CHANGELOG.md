# Changelog

All notable changes to **Viral AI Video Skill** are documented in this file.

## [2.1.0] — Milestone Release (Unified 28-Tool Pipeline + 4-Pillar Anti-Slop + Showcase Reels)

### Added — References & Playbooks (`references/`)
- `AB_TESTING_AND_COMMENT_MINING.md`: YouTube Test & Compare (Watch Time Share %), comment-mining frameworks, and 4 Pinned-Comment Loop templates.
- `SCREEN_DEMO_READABILITY_GUIDE.md`: Native framing (`16:9` / `9:16`), `150–200%` browser zoom, clean demo profiles, `1.5–2.0 s` comprehension holds, and mobile readability checks.
- `RETENTION_GRAPH_DIAGNOSTICS.md`: Diagnostic matrix for 5 YouTube Studio retention graph shapes (`Intro Drop`, `Mid-Video Dip`, `Spike`, `Flatline Plateau`, `Outro Cliff`) mapped to actionable CLI & Remotion fixes.
- `AUTHENTICITY_AND_ANTI_SLOP_GUIDE.md`: Plain-English AI-cliché purge guide, Artifacts of Reality (tangible proof receipts), and the 3-Question Anti-Slop Gate.
- `YOUTUBE_SEO_AND_CHAPTERS_GUIDE.md`: Above-the-Fold 2-Line Description Rule, 4 Strict YouTube Chapter Rules (`00:00` anchor, `>= 3` ascending chapters, `>= 10 s` floor, `MM:SS` syntax), 3-hashtag cap, and Wave 9 Pinned Comment blueprint.

### Added & Upgraded — Unified Master Pipeline & Zero-Dependency CLIs (`scripts/`)
- `pipeline.py`: Single unified Master Subcommand Dispatcher routing all **28 CLI tools** (`python scripts/pipeline.py --list`, `--json`).
- `youtube_metadata_gen.py` (`pipeline.py yt-meta`): Generates YouTube Studio-ready Above-the-Fold 2-Line Descriptions, Resource Blocks, validated `00:00` `>= 10 s` Timestamped Chapters (with optional `--timing timeline.json`), 3 plain-English hashtags, and Wave 9 Pinned Comments.
- `authenticity_audit.py` (`pipeline.py anti-slop`): Scans `script.md` (including raw prose drafts) for AI-slop clichés, verifies human specificity/proof receipts, and outputs plain-English rewrites.
- `full_check.py` (Upgraded to **4-Pillar 100-pt Launch Gatekeeper**): Now enforces Pre-Flight (`V01–V04` + `S01–S03`), Packaging, Retention, **Anti-Slop Authenticity**, and optional Safe-Zone checks in one unified pass.
- `retention_graph_coach.py` (`pipeline.py graph-coach`): Diagnoses YouTube Studio retention checkpoints and generates concrete script/edit fixes.
- `export_ideas_csv.py` (`pipeline.py export-csv`): Exports any `video_ideas.json` bank to UTF-8-BOM CSV for 1-click import into Notion, Airtable, or Google Sheets.
- `ab_test_logger.py` (`pipeline.py ab-log`), `comment_miner.py` (`pipeline.py comments`), and `screen_demo_audit.py` (`pipeline.py screen-audit`).
- Expanded portable `unittest` regression suite (`scripts/test_cli.py`) to **67 automated tests** (`67/67 OK`) + CI smoke checks (`.github/workflows/ci.yml`) + `doctor.py --strict` (`28/28` CLI `--help` pass).

### Added — Editorial Remotion Primitives & Showcase Reels (`library/`)
- Added `ShowcaseReel.tsx` (`9:16`) and `ShowcaseReel16x9.tsx` (`16:9`, zero burned-in captions `LF01`) showcasing flagship primitives.
- Added 10+ modular visual primitives: `LiveBrowserFrame`, `BentoStatGrid`, `ChecklistReceiptCard`, `NotificationToastStack`, `KeyboardShortcutBadge`, `AudioWaveformPill`, `SourceCitationBadge`, `ProgressBar`, and supporting transitions/audio utilities.

## [2.0.0] — Milestone Release (N=325 Corpus + Full Production OS)

### Added — References & Playbooks (`references/`)
- `VIRAL_STORYTELLING_AND_HOOK_CRAFT.md`: 4-Layer Hook Stack, `But / Therefore` causal storytelling, CCN audience calibration, and `N=325` Suite 6 reality checks.
- `CROSS_PLATFORM_ADAPTATION.md`: Unified `1080×1920` UI safe-zone exclusion matrix across YouTube Shorts, Instagram Reels, and TikTok.
- `RETENTION_AND_SHAREABILITY_ENGINEERING.md`: 4 DM Shareability Triggers, 2 Save Triggers, `0.3–1.5 s` J/L-Cuts, "Breathe and Hit" cadence, and `30–45 s` stakes escalation.
- `THUMBNAIL_AND_COVER_DESIGN.md`: YouTube `16:9` 3-Element Rule, `#0f0f0f` dark-mode separation, `120–160 px` stamp test, and IG Reels `3:4` grid / `9:16` universal dual-safe box.
- `DISTRIBUTION_AND_ANALYTICS_LOOP.md`: YouTube Shorts Explore & Exploit diagnostics, IG Reels Big Three + Trial Reels A/B loop, and post-publish Kaizen mapping.
- `VOICE_AUDIO_AND_CAMERA_CRAFT.md`: `-14.0 LUFS / -1.0 dBTP` mobile vocal EQ/compression chain, SFX restraint, direct-to-lens eye-line, and directional lighting craft.
- `SERIES_AND_BINGE_ARCHITECTURE.md`: `10–15 s` 3-Step Outro Bridge Formula and 1-Anchor-Long + 4-Feeder-Shorts Related-Video binge funnels.
- `LONG_TO_SHORTS_REPURPOSING.md`: Zero-Context Rule (`0–3 s`), 3-Second Hook Trinity, and staggered 2-week Long-to-Shorts repurposing.
- `WEEKLY_BATCH_PRODUCTION_OS.md`: Permanent Live Set, 90-minute weekly recording block, 3-week rolling buffer, and 3-column friction log.
- `QUICK_REFERENCE_CARD.md` & `PRODUCTION_WORKFLOW_EXAMPLES.md`: 1-page printable numeric budgets and end-to-end CLI walkthroughs.

### Added — Portable Zero-Dependency CLI Suite (`scripts/`)
- `doctor.py`: 1-command cold-start environment & CLI health checker (`--strict`, `--json`).
- `full_check.py`: Unified 100-point Launch Readiness Gatekeeper combining Pre-Flight (`V01–V04` + `S01–S03`), Packaging, Retention, and optional Safe-Zone checks.
- `export_production_pack.py`: Exports ready-to-film folders (`script.md` passing `full_check --strict`, `shot_list.md`, `cover_brief.md`, `commands.ps1`).
- `hook_ab_matrix.py`: Generates and scores 5-Angle Hook A/B Test Matrices enforcing `<= 16 w`, zero greetings, and `You > I`.
- `packaging_scorer.py`, `retention_diagnose.py`, `safe_zone_check.py`, `normalize_audio.py`, `script_to_captions_srt.py`, `series_planner.py`, `repurpose_long_to_shorts.py`, `weekly_sprint_planner.py`, `broll_shotlist_gen.py`, `idea_filter.py`, `batch_audit.py`.
- Expanded portable `unittest` regression suite (`scripts/test_cli.py`) to `49+` automated tests + GitHub Actions CI (`.github/workflows/ci.yml`).

### Added — Modular Remotion Primitives (`library/`)
- Added `BeforeAfterWipe`, `CalloutArrow`, `NumberCounterCard`, `StepProgressRail`, `EndScreenBingeCard`, `QuoteProofCard`, `PromptCopyCard`, `SplitComparisonTable`, `ChapterTitleSlate`, `TimerCountdownBar`, `HookContextOverlay`, `StakesBadge`, `SafeZoneGuides`, `jCutFrames`/`lCutFrames`, `seamlessLoopTransition`, and `npm run plan:sfx`.

## [1.0.0] — Initial Open Release
- Open Agent Skills specification (`SKILL.md` + `references/` + `scripts/` + `library/`).
- 6 generalized Remotion presets (`5` Shorts `9:16` + `1` Long-Form `16:9`), 4-Gate Viral Pre-Flight Filter (`V01–V04`), `prosody_check.py`, `cut_planner.py`, `idea_scorer.py`, `scaffold_script.py`, `idea_to_script.py`, and `npm run qa:suite`.
