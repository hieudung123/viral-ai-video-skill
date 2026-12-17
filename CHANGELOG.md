# Changelog

All notable changes to **Viral AI Video Skill** are documented in this file.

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
