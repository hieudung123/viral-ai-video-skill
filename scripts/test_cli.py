#!/usr/bin/env python3
"""
Portable regression test suite for the Viral AI Video Skill CLI auditors.

Verifies:
  - Gate V01: pure dry voice (`bgm_volume: 0` and `bgm: none`) -> PASS (exit 0)
  - Gate V01: calm ducked BGM (`bgm_volume: 0.22`) -> PASS (exit 0)
  - Gate V01: loud un-ducked BGM (`bgm_volume: 0.45`) -> FAIL (exit 1)
  - Gate V02: generic follow/subscribe prop or outro copy -> FAIL (exit 1)
  - Gate V04: low proof share (< 24%) -> FAIL (exit 1)
  - All bundled `library/examples/*.md` scripts -> PASS (exit 0)
  - `idea_scorer.py` greenlight vs promo/jargon reject & unknown cluster neutral fallback
  - `prosody_check.py` missing `--bgm` -> exit 2
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
EXAMPLES_DIR = REPO_ROOT / "library" / "examples"


def run_cli(script_name: str, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / script_name), *args],
        cwd=str(REPO_ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )


class TestPreflightAudit(unittest.TestCase):
    def _run_temp_script(self, content: str) -> tuple[int, dict]:
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as tf:
            tf.write(content)
            tmp_path = Path(tf.name)
        try:
            res = run_cli("preflight_audit.py", [str(tmp_path), "--json"])
            data = json.loads(res.stdout) if res.stdout.strip() else {}
            return res.returncode, data
        finally:
            tmp_path.unlink(missing_ok=True)

    def test_v01_dry_voice_by_volume_zero(self) -> None:
        code, data = self._run_temp_script(
            """---
title: Dry Voice Workflow Demo
preset: workflow-walkthrough
bgm_volume: 0
cta_mode: comment-keyword
---
## [HOOK]
### [SPLIT | id=S01 | duration_s=2.0]
Stop sorting notes by hand every evening.
### [SCREEN | id=S02 | duration_s=2.5]
Drop your notes into this free workspace instead.
## [CTA]
### [END_LOOP | id=S03 | ctaMode="comment-keyword" | duration_s=3.0]
Comment NOTES for the free checklist.
"""
        )
        self.assertEqual(code, 0)
        self.assertTrue(data["gates"]["V01_calm_bgm"]["pass"])
        self.assertEqual(data["metrics"]["bgm_mode"], "pure-dry-voice")

    def test_v01_dry_voice_by_bgm_none(self) -> None:
        code, data = self._run_temp_script(
            """---
title: Dry Voice By Flag
preset: tool-replace
bgm: none
bgm_volume: 0.22
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | duration_s=2.0]
Replace three paid apps with one free browser tool.
### [SCREEN | id=S02 | duration_s=2.5]
Watch it build a clean summary in seconds.
## [CTA]
### [END_LOOP | id=S03 | ctaMode="none" | duration_s=3.0]
Now every weekly report takes two minutes instead of two hours.
"""
        )
        self.assertEqual(code, 0)
        self.assertTrue(data["gates"]["V01_calm_bgm"]["pass"])
        self.assertEqual(data["metrics"]["bgm_mode"], "pure-dry-voice")

    def test_v01_loud_bgm_fails(self) -> None:
        code, data = self._run_temp_script(
            """---
title: Loud BGM Fail
preset: tool-replace
bgm_volume: 0.45
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | duration_s=2.0]
Replace three paid apps with one free browser tool.
### [SCREEN | id=S02 | duration_s=2.5]
Watch it build a clean summary in seconds.
"""
        )
        self.assertEqual(code, 1)
        self.assertFalse(data["gates"]["V01_calm_bgm"]["pass"])
        self.assertEqual(data["metrics"]["bgm_mode"], "loud-bgm-fail")

    def test_v02_follow_outro_fails(self) -> None:
        code, data = self._run_temp_script(
            """---
title: Generic Follow Fail
preset: tool-replace
bgm_volume: 0.20
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | duration_s=2.0]
Fast hook line here.
### [SCREEN | id=S02 | duration_s=2.5]
Live browser demo proof.
## [CTA]
### [END_LOOP | id=S03 | ctaMode="none" | duration_s=2.5]
Make sure to like and subscribe for more AI tips!
"""
        )
        self.assertEqual(code, 1)
        self.assertFalse(data["gates"]["V02_no_generic_follow"]["pass"])

    def test_v04_low_proof_share_fails(self) -> None:
        code, data = self._run_temp_script(
            """---
title: Low Proof Share
preset: tool-replace
bgm_volume: 0.20
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | duration_s=1.5]
Quick opener.
### [FACE | id=S02 | duration_s=2.0]
Second cut.
### [FACE | id=S03 | duration_s=45.0]
Forty five seconds of talking head with zero proof.
"""
        )
        self.assertEqual(code, 1)
        self.assertFalse(data["gates"]["V04_editorial_proof"]["pass"])

    def test_all_library_examples_pass(self) -> None:
        examples = sorted(EXAMPLES_DIR.glob("*.md"))
        self.assertGreaterEqual(len(examples), 2)
        for ex in examples:
            res = run_cli("preflight_audit.py", [str(ex), "--json"])
            self.assertEqual(res.returncode, 0, msg=f"{ex.name} failed: {res.stdout}\n{res.stderr}")


class TestIdeaScorerAndProsody(unittest.TestCase):
    def test_idea_scorer_greenlight_and_reject(self) -> None:
        res_ok = run_cli(
            "idea_scorer.py",
            [
                "--title", "Replace 3 paid apps with 1 free AI workflow",
                "--cluster", "tool_tip_build",
                "--hook", "Stop paying $60 a month for three apps when one free browser tool works.",
                "--proof", "Live side-by-side browser demo",
                "--min-score", "75",
                "--json",
            ],
        )
        self.assertEqual(res_ok.returncode, 0)
        res_bad = run_cli(
            "idea_scorer.py",
            [
                "--title", "New CUDA LoRA promo",
                "--cluster", "promo_event",
                "--hook", "Hey guys buy our limited course today",
                "--json",
            ],
        )
        self.assertEqual(res_bad.returncode, 1)

    def test_suite5_organic_cluster_ranking_and_promo_penalty(self) -> None:
        ordered_clusters = [
            ("free_tool_hack", 4.04),
            ("prompt_trick", 3.59),
            ("ai_comparison", 3.46),
            ("human_story_contrarian", 3.24),
            ("plain_english_ai_news", 3.11),
            ("non_coder_workflow", 1.03),
            ("everyday_productivity", 0.98),
            ("promo_event", 0.81),
        ]
        scores = {}
        for cluster, expected_mult in ordered_clusters:
            res = run_cli(
                "idea_scorer.py",
                [
                    "--title", f"Plain English AI Test for {cluster}",
                    "--cluster", cluster,
                    "--hook", "Watch this free browser workflow save two hours every single week.",
                    "--proof", "Live side-by-side browser demo",
                    "--json",
                ],
            )
            data = json.loads(res.stdout)
            self.assertEqual(data[0]["cluster"], cluster)
            self.assertAlmostEqual(data[0]["cluster_multiplier"], expected_mult, places=2)
            scores[cluster] = data[0]["score"]

        self.assertGreater(scores["free_tool_hack"], scores["everyday_productivity"])
        self.assertGreater(scores["ai_comparison"], scores["human_story_contrarian"])
        self.assertGreater(scores["everyday_productivity"], scores["promo_event"])
        self.assertGreaterEqual(scores["free_tool_hack"] - scores["promo_event"], 25)

    def test_prosody_missing_bgm_exits_2(self) -> None:
        sfx = REPO_ROOT / "library" / "assets" / "sfx" / "pop.wav"
        if sfx.exists():
            res = run_cli("prosody_check.py", [str(sfx), "--bgm", "nonexistent_bgm.wav"])
            self.assertEqual(res.returncode, 2)

    def test_prosody_long_format_pass_and_fail(self) -> None:
        sr = 16000
        with tempfile.TemporaryDirectory() as tmpdir:
            good_wav = Path(tmpdir) / "good_long.wav"
            bad_wav = Path(tmpdir) / "bad_long.wav"
            t_good = np.linspace(0, 4.0, int(sr * 4.0), endpoint=False)
            # Clean ~ -16 LUFS, continuous active speech (ASR ~ 1.0), zero dead air
            pcm_good = (0.22 * np.sin(2 * math.pi * 440 * t_good) * 32767).astype(np.int16)
            with wave.open(str(good_wav), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(pcm_good.tobytes())

            # Quiet (-28 dBFS) + loose silence (50% active speech -> ASR ~ 0.50 < 0.74)
            tone = (0.04 * np.sin(2 * math.pi * 440 * np.linspace(0, 0.5, int(sr * 0.5), endpoint=False)) * 32767).astype(np.int16)
            sil = np.zeros(int(sr * 0.5), dtype=np.int16)
            pcm_bad = np.concatenate([tone, sil, tone, sil, tone, sil, tone, sil])
            with wave.open(str(bad_wav), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(pcm_bad.tobytes())

            res_ok = run_cli("prosody_check.py", [str(good_wav), "--format", "long", "--json"])
            self.assertEqual(res_ok.returncode, 0, msg=res_ok.stdout + res_ok.stderr)
            ok_data = json.loads(res_ok.stdout)
            self.assertEqual(ok_data["format"], "long")
            self.assertGreaterEqual(ok_data["active_speech_ratio"], 0.74)

            res_bad = run_cli("prosody_check.py", [str(bad_wav), "--format", "long", "--json"])
            self.assertEqual(res_bad.returncode, 1, msg=res_bad.stdout + res_bad.stderr)
            bad_data = json.loads(res_bad.stdout)
            self.assertLess(bad_data["active_speech_ratio"], 0.74)
            self.assertTrue(any("active speech ratio" in msg.lower() for msg in bad_data["issues"]))
            self.assertTrue(any("too quiet" in msg.lower() for msg in bad_data["issues"]))


class TestScaffoldScript(unittest.TestCase):
    def test_scaffold_all_6_presets_pass_preflight_100(self) -> None:
        presets = [
            "tool-replace",
            "workflow-walkthrough",
            "concept-simplifier",
            "contrarian-story",
            "rapid-tips",
            "deep-tutorial-16x9",
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            for preset in presets:
                for bgm_mode in ("calm", "dry"):
                    out_md = Path(tmpdir) / f"{preset}_{bgm_mode}.md"
                    res_scaf = run_cli(
                        "scaffold_script.py",
                        [
                            "--preset", preset,
                            "--title", f"Free AI Workflow Test ({preset})",
                            "--bgm-mode", bgm_mode,
                            "--out", str(out_md),
                        ],
                    )
                    self.assertEqual(res_scaf.returncode, 0, msg=res_scaf.stderr)
                    self.assertTrue(out_md.exists())

                    res_aud = run_cli("preflight_audit.py", [str(out_md), "--strict", "--json"])
                    self.assertEqual(
                        res_aud.returncode,
                        0,
                        msg=f"{preset} ({bgm_mode}) failed strict audit: {res_aud.stdout}\n{res_aud.stderr}",
                    )
                    data = json.loads(res_aud.stdout)
                    self.assertEqual(data["score"], 100, msg=f"{preset} ({bgm_mode}) score != 100: {data}")
                    expected_bgm = "pure-dry-voice" if bgm_mode == "dry" else "calm-ducked-bgm"
                    self.assertEqual(data["metrics"]["bgm_mode"], expected_bgm)


class TestIdeaToScript(unittest.TestCase):
    def test_compile_short_and_long_ideas_pass_preflight_100(self) -> None:
        sample_bank = {
            "ideas": [
                {
                    "id": "DEMO-S01",
                    "pillar": "Everyday Productivity Hacks",
                    "working_title": "Turn Messy Voice Notes Into Clean Action Lists",
                    "format": "Short",
                    "remotion_preset": "workflow-walkthrough",
                    "hook_variants": [
                        {"formula": "Time Savings", "text": "Turn a messy voice memo into a clean action list in twenty seconds."},
                        {"formula": "Cost Pain", "text": "Stop paying for meeting apps when this free browser tool works faster."},
                    ],
                    "frame_0_visual_proof": "Split screen showing raw voice memo converting into a clean 3-column task list.",
                    "mid_video_rehook": "At 45% runtime: 'Here is the one click that formats your Friday summary'",
                    "expected_cta": "comment-keyword ('Comment NOTES for the free checklist')",
                },
                {
                    "id": "DEMO-L01",
                    "pillar": "Non-Coder AI Workflows",
                    "working_title": "Build a Calm Personal Reading Workspace in 10 Minutes",
                    "format": "Long-form",
                    "remotion_preset": "deep-tutorial-16x9",
                    "hook_variants": [
                        {"formula": "Result Preview", "text": "If fifty saved articles sit unread in your tabs, this calm setup fixes it."},
                    ],
                    "frame_0_visual_proof": "Finished weekly reading digest dashboard running in a clean browser window.",
                    "mid_video_rehook": "At 50% runtime: 'Now turn those single summaries into an automatic Sunday digest'",
                    "expected_cta": "cta_mode: none (free copyable template in description)",
                },
            ]
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            bank_path = Path(tmpdir) / "ideas.json"
            bank_path.write_text(json.dumps(sample_bank, indent=2), encoding="utf-8")

            for idea_id, bgm_mode, expected_fmt in [
                ("DEMO-S01", "calm", "short-9x16"),
                ("DEMO-S01", "dry", "short-9x16"),
                ("DEMO-L01", "dry", "long-16x9"),
            ]:
                out_md = Path(tmpdir) / f"{idea_id}_{bgm_mode}.md"
                res_comp = run_cli(
                    "idea_to_script.py",
                    [
                        "--bank", str(bank_path),
                        "--id", idea_id,
                        "--hook-index", "1",
                        "--bgm-mode", bgm_mode,
                        "--out", str(out_md),
                    ],
                )
                self.assertEqual(res_comp.returncode, 0, msg=res_comp.stderr)
                res_aud = run_cli("preflight_audit.py", [str(out_md), "--strict", "--json"])
                self.assertEqual(
                    res_aud.returncode,
                    0,
                    msg=f"{idea_id} ({bgm_mode}) failed strict audit: {res_aud.stdout}\n{res_aud.stderr}",
                )
                data = json.loads(res_aud.stdout)
                self.assertEqual(data["score"], 100)
                self.assertEqual(data["format"], expected_fmt)
                self.assertGreaterEqual(data["metrics"]["cuts_first_5s"], 2)

            res_missing = run_cli("idea_to_script.py", ["--bank", str(bank_path), "--id", "NO-SUCH-ID"])
            self.assertEqual(res_missing.returncode, 2)

    def test_compile_strips_directives_preserves_title_case_and_hook_cuts(self) -> None:
        bank = {
            "ideas": [
                {
                    "id": "DIR-S01",
                    "pillar": "Free Tool Replacements",
                    "working_title": "Replace Three Paid Apps With One Browser Workflow",
                    "format": "Short",
                    "remotion_preset": "tool-replace",
                    "hook_variants": [
                        {"formula": "Cost Pain", "text": "Stop paying sixty dollars monthly when one free browser workflow handles it."}
                    ],
                    "frame_0_visual_proof": "SPLIT directive: top shows cluttered inbox, bottom shows 1-click summary.",
                    "expected_cta": "pinned-comment",
                },
                {
                    "id": "DIR-S02",
                    "pillar": "AI News Simplified",
                    "working_title": "How Long Memory Changes Everyday AI Chats",
                    "format": "Short",
                    "remotion_preset": "concept-simplifier",
                    "hook_variants": [
                        {"formula": "Analogy", "text": "Imagine an assistant that remembers your project files before you even type."}
                    ],
                    "frame_0_visual_proof": "Clean white card showing a 3-step reading loop.",
                    "expected_cta": "none",
                },
                {
                    "id": "DIR-L01",
                    "pillar": "Non-Coder AI Workflows",
                    "working_title": "Build a Personal Notion AI Hub in 10 Minutes",
                    "format": "Long-form",
                    "remotion_preset": "deep-tutorial-16x9",
                    "hook_variants": [
                        {"formula": "Result", "text": "Turn scattered bookmarks into a calm Notion AI hub in ten minutes."}
                    ],
                    "frame_0_visual_proof": "16:9 PIP_SCREENCAST showing finished Notion AI workspace.",
                    "expected_cta": "none",
                },
            ]
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            bank_path = Path(tmpdir) / "dir_ideas.json"
            bank_path.write_text(json.dumps(bank, indent=2), encoding="utf-8")

            for idea_id, expected_label, expected_title_phrase in [
                ("DIR-S01", "Cluttered inbox, bottom shows 1-click summary.", None),
                ("DIR-S02", "A 3-step reading loop.", None),
                ("DIR-L01", "Finished Notion AI workspace.", "Build a Personal Notion AI Hub in 10 Minutes"),
            ]:
                out_md = Path(tmpdir) / f"{idea_id}.md"
                res_comp = run_cli(
                    "idea_to_script.py",
                    ["--bank", str(bank_path), "--id", idea_id, "--bgm-mode", "dry", "--out", str(out_md)],
                )
                self.assertEqual(res_comp.returncode, 0, msg=res_comp.stderr)
                compiled = out_md.read_text(encoding="utf-8")
                self.assertNotIn("SPLIT directive:", compiled)
                self.assertNotIn("PIP_SCREENCAST showing", compiled)
                self.assertNotIn("Clean white card", compiled)
                self.assertIn(expected_label, compiled)
                if expected_title_phrase:
                    self.assertIn(f"behind {expected_title_phrase} from scratch", compiled)
                    self.assertNotIn(expected_title_phrase.lower(), compiled)

                res_aud = run_cli("preflight_audit.py", [str(out_md), "--strict", "--json"])
                self.assertEqual(res_aud.returncode, 0, msg=res_aud.stdout + res_aud.stderr)
                data = json.loads(res_aud.stdout)
                self.assertEqual(data["score"], 100)
                self.assertGreaterEqual(data["metrics"]["cuts_first_5s"], 2)


class TestCutPlanner(unittest.TestCase):
    def test_cut_planner_short_timing_detects_dead_air_and_hook_cuts(self) -> None:
        timing_doc = {
            "duration_s": 12.0,
            "shots": [
                {
                    "id": "S01",
                    "words": [
                        {"word": "Stop", "start_s": 0.10, "end_s": 0.50},
                        {"word": "paying", "start_s": 0.55, "end_s": 1.10},
                        {"word": "now", "start_s": 1.45, "end_s": 1.80},
                        {"word": "watch", "start_s": 2.25, "end_s": 2.60},
                        {"word": "this", "start_s": 3.05, "end_s": 3.40},
                    ],
                },
                {
                    "id": "S02",
                    "words": [
                        {"word": "Dead", "start_s": 4.30, "end_s": 4.70},
                        {"word": "air", "start_s": 4.75, "end_s": 5.20},
                        {"word": "demo", "start_s": 5.65, "end_s": 6.10},
                    ],
                },
            ],
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            t_path = Path(tmpdir) / "audio_timing.json"
            t_path.write_text(json.dumps(timing_doc), encoding="utf-8")

            res = run_cli("cut_planner.py", ["--timing", str(t_path), "--format", "short", "--json"])
            self.assertEqual(res.returncode, 0, msg=res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["metrics"]["dead_air_trim_count"], 1)
            self.assertGreaterEqual(data["metrics"]["cuts_0_5s"], 2)
            self.assertTrue(data["metrics"]["hook_velocity_pass"])

            res_strict = run_cli("cut_planner.py", ["--timing", str(t_path), "--format", "short", "--strict", "--json"])
            self.assertEqual(res_strict.returncode, 1)

    def test_cut_planner_long_srt_sustained_cadence_pass_and_body_decay_fail(self) -> None:
        # 120s SRT: >=2 cuts in 0-5s, intro 0-60s >= 1.67/10s, AND sustained body >60s >= 1.20/10s
        # (avg shot <= 6.9s, overall >= 1.45/10s) even without an intro/body >= 1.35x ratio!
        def _fmt_ts(sec: float) -> str:
            m, rem = divmod(sec, 60.0)
            s = int(rem)
            ms = int(round((rem - s) * 1000))
            if ms >= 1000:
                s += 1
                ms -= 1000
            return f"00:{int(m):02d}:{s:02d},{ms:03d}"

        srt_lines = []
        idx = 1
        t = 0.10
        for i in range(2):
            end = t + 1.80
            srt_lines.append(f"{idx}\n{_fmt_ts(t)} --> {_fmt_ts(end)}\nHook beat {i}\n")
            idx += 1
            t = end + 0.35
        for i in range(10):
            end = t + 5.05
            srt_lines.append(f"{idx}\n{_fmt_ts(t)} --> {_fmt_ts(end)}\nIntro beat {i}\n")
            idx += 1
            t = end + 0.38
        # 60-120s sustained body walkthrough (~9 cuts -> 1.50/10s >= 1.20/10s, 380ms pauses)
        for i in range(10):
            end = t + 5.60
            srt_lines.append(f"{idx}\n{_fmt_ts(t)} --> {_fmt_ts(end)}\nBody walkthrough {i}\n")
            idx += 1
            t = end + 0.38

        with tempfile.TemporaryDirectory() as tmpdir:
            srt_path = Path(tmpdir) / "captions.srt"
            srt_path.write_text("\n".join(srt_lines), encoding="utf-8")

            res = run_cli("cut_planner.py", ["--srt", str(srt_path), "--format", "long", "--strict", "--json"])
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["metrics"]["dead_air_trim_count"], 0)
            self.assertGreaterEqual(data["metrics"]["cuts_0_5s"], 2)
            self.assertIsNotNone(data["long_bimodal"])
            self.assertTrue(data["long_bimodal"]["sustained_pass"])
            self.assertGreaterEqual(data["long_bimodal"]["overall_cuts_per_10s"], 1.45)
            self.assertGreaterEqual(data["long_bimodal"]["body_cuts_per_10s"], 1.20)
            self.assertLessEqual(data["long_bimodal"]["avg_shot_s"], 6.9)

            # Verify body-decay (<1.13/10s) fails even when intro/body ratio >= 1.35x
            decay_lines = list(srt_lines[:12])
            t_d = 60.5
            for i in range(4):
                end = t_d + 14.0
                decay_lines.append(f"{13 + i}\n{_fmt_ts(t_d)} --> {_fmt_ts(end)}\nSlow body {i}\n")
                t_d = end + 0.38
            decay_srt = Path(tmpdir) / "decay.srt"
            decay_srt.write_text("\n".join(decay_lines), encoding="utf-8")
            res_decay = run_cli("cut_planner.py", ["--srt", str(decay_srt), "--format", "long", "--strict", "--json"])
            self.assertEqual(res_decay.returncode, 1)
            decay_data = json.loads(res_decay.stdout)
            self.assertFalse(decay_data["long_bimodal"]["sustained_pass"])


class TestBatchAudit(unittest.TestCase):
    def test_batch_audit_scripts_dir_pass_and_fail(self) -> None:
        res_ok = run_cli(
            "batch_audit.py",
            ["--scripts-dir", str(EXAMPLES_DIR), "--min-score", "95", "--strict", "--json"],
        )
        self.assertEqual(res_ok.returncode, 0, msg=f"examples failed: {res_ok.stdout}\n{res_ok.stderr}")
        data_ok = json.loads(res_ok.stdout)
        self.assertTrue(data_ok["all_passed"])
        self.assertGreaterEqual(data_ok["summary"]["total"], 6)
        self.assertEqual(data_ok["summary"]["failed"], 0)

        with tempfile.TemporaryDirectory() as tmpdir:
            bad_md = Path(tmpdir) / "bad_loud.md"
            bad_md.write_text(
                "---\ntitle: Loud Fail\npreset: tool-replace\nbgm_volume: 0.55\ncta_mode: follow\n---\n"
                "## [HOOK]\n### [FACE | id=S01 | duration_s=5.0]\nHey guys subscribe now.\n",
                encoding="utf-8",
            )
            res_bad = run_cli("batch_audit.py", ["--scripts-dir", tmpdir, "--json"])
            self.assertEqual(res_bad.returncode, 1)
            data_bad = json.loads(res_bad.stdout)
            self.assertFalse(data_bad["all_passed"])
            self.assertEqual(data_bad["summary"]["failed"], 1)

    def test_batch_audit_ideas_json_ranking_and_threshold(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            good_json = Path(tmpdir) / "good_ideas.json"
            good_json.write_text(
                json.dumps(
                    {
                        "ideas": [
                            {
                                "id": "ID-01",
                                "title": "Free AI Tool Replaces Paid Meeting Notes",
                                "cluster": "free_tool_hack",
                                "format": "short",
                                "hook": "Stop paying $40 a month when one free browser tab handles meeting notes.",
                                "proof": "Live split screen browser demo",
                            },
                            {
                                "id": "ID-02",
                                "title": "One Prompt Rule That Fixes Generic AI Emails",
                                "cluster": "prompt_trick",
                                "format": "short",
                                "hook": "Change four words in your prompt to erase robotic AI emails immediately.",
                                "proof": "Side-by-side before and after email card",
                            },
                        ]
                    }
                ),
                encoding="utf-8",
            )
            res_ok = run_cli(
                "batch_audit.py",
                ["--ideas-json", str(good_json), "--min-score", "85", "--strict", "--json"],
            )
            self.assertEqual(res_ok.returncode, 0, msg=res_ok.stdout)
            data_ok = json.loads(res_ok.stdout)
            self.assertTrue(data_ok["all_passed"])
            self.assertEqual(data_ok["items"][0]["id"], "ID-01")
            self.assertAlmostEqual(data_ok["items"][0]["cluster_multiplier"], 4.04, places=2)

            mixed_json = Path(tmpdir) / "mixed_ideas.json"
            mixed_json.write_text(
                json.dumps(
                    [
                        {
                            "id": "BAD-01",
                            "title": "New CUDA LoRA Webinar Promo",
                            "cluster": "promo_event",
                            "hook": "Hey guys join our paid workshop today",
                            "proof": "",
                        }
                    ]
                ),
                encoding="utf-8",
            )
            res_bad = run_cli("batch_audit.py", ["--ideas-json", str(mixed_json), "--json"])
            self.assertEqual(res_bad.returncode, 1)
            data_bad = json.loads(res_bad.stdout)
            self.assertFalse(data_bad["all_passed"])
            self.assertIn("promo_event", data_bad["items"][0]["fail_reasons"])

    def test_batch_audit_cli_markdown_on_library_examples(self) -> None:
        res = run_cli("batch_audit.py", ["--scripts-dir", str(EXAMPLES_DIR), "--strict"])
        self.assertEqual(res.returncode, 0, msg=f"Markdown batch audit failed:\n{res.stdout}\n{res.stderr}")
        self.assertIn("Batch Audit Report (`scripts-dir` — PASS)", res.stdout)
        self.assertIn("**Total:** `6` | **Passed:** `6` | **Failed:** `0` | **Avg Score:** `100.0/100`", res.stdout)


class TestIdeaFilter(unittest.TestCase):
    def _write_sample_bank(self, tmpdir: str) -> Path:
        bank = Path(tmpdir) / "sample_bank.json"
        bank.write_text(
            json.dumps(
                {
                    "ideas": [
                        {
                            "id": "FT-01",
                            "title": "Replace 3 Paid Meeting Apps With 1 Free Browser Tab",
                            "pillar": "Free Tool Replacements",
                            "format": "short",
                            "preset": "tool-replace",
                            "cluster": "free_tool_hack",
                            "hooks": ["Stop paying $60 a month when one free browser tab sorts your notes."],
                            "proof": "Live split screen browser demo",
                        },
                        {
                            "id": "PS-01",
                            "title": "The 4-Word Prompt Fix for Cleaner Weekly Reports",
                            "pillar": "Prompting Secrets",
                            "format": "short",
                            "preset": "rapid-tips",
                            "cluster": "prompt_trick",
                            "hooks": ["Add these four plain words to erase robotic AI reports immediately."],
                            "proof": "Side-by-side before and after report card",
                        },
                        {
                            "id": "NC-01",
                            "title": "Build a Complete Weekly Planning Workspace in 12 Minutes",
                            "pillar": "Non-Coder AI Workflows",
                            "format": "long",
                            "preset": "deep-tutorial-16x9",
                            "cluster": "non_coder_workflow",
                            "hooks": ["Here is the free browser workspace that plans your whole week automatically."],
                            "proof": "Full-screen 16:9 finished dashboard preview",
                        },
                    ]
                }
            ),
            encoding="utf-8-sig",
        )
        return bank

    def test_idea_filter_query_cluster_format_and_exports(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bank = self._write_sample_bank(tmpdir)
            out_csv = Path(tmpdir) / "filtered.csv"
            out_md = Path(tmpdir) / "filtered.md"
            res = run_cli(
                "idea_filter.py",
                [
                    "--bank", str(bank),
                    "--format", "short",
                    "--min-score", "85",
                    "--top", "2",
                    "--export-csv", str(out_csv),
                    "--export-md", str(out_md),
                    "--json",
                ],
            )
            self.assertEqual(res.returncode, 0, msg=f"{res.stdout}\n{res.stderr}")
            data = json.loads(res.stdout)
            self.assertEqual(data["matched_count"], 2)
            self.assertEqual(data["items"][0]["id"], "FT-01")
            self.assertTrue(out_csv.exists())
            self.assertTrue(out_md.exists())
            self.assertIn("FT-01", out_csv.read_text(encoding="utf-8"))
            self.assertIn("FT-01", out_md.read_text(encoding="utf-8"))

            res_q = run_cli(
                "idea_filter.py",
                ["--bank", str(bank), "--query", "planning", "--format", "long", "--json"],
            )
            self.assertEqual(res_q.returncode, 0)
            q_data = json.loads(res_q.stdout)
            self.assertEqual(q_data["matched_count"], 1)
            self.assertEqual(q_data["items"][0]["id"], "NC-01")

    def test_idea_filter_no_matches_exits_1(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bank = self._write_sample_bank(tmpdir)
            res = run_cli(
                "idea_filter.py",
                ["--bank", str(bank), "--query", "nonexistent_topic_xyz", "--json"],
            )
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertEqual(data["matched_count"], 0)


class TestStorytellingGates(unittest.TestCase):
    def _audit_temp(self, content: str, strict: bool = False) -> tuple[int, dict]:
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as tf:
            tf.write(content)
            tmp_path = Path(tf.name)
        try:
            args = [str(tmp_path), "--json"]
            if strict:
                args.append("--strict")
            res = run_cli("preflight_audit.py", args)
            data = json.loads(res.stdout) if res.stdout.strip() else {}
            return res.returncode, data
        finally:
            tmp_path.unlink(missing_ok=True)

    def test_s01_dense_academic_prose_fails_and_plain_english_passes(self) -> None:
        code_bad, data_bad = self._audit_temp(
            """---
title: Academic Prose Fail
preset: tool-replace
bgm: none
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | headline="Methodology" | duration_s=2.0]
Contemporary organizational prioritization necessitates multidimensional epistemological recalibration across heterogeneous administrative infrastructures.
### [SCREEN | id=S02 | duration_s=3.0]
Consequently, institutional implementation of algorithmic systematization substantially ameliorates operational inefficiencies throughout decentralized workflows.
"""
        )
        self.assertEqual(code_bad, 1)
        self.assertFalse(data_bad["storytelling_gates"]["S01_plain_english_readability"]["pass"])
        self.assertGreater(data_bad["metrics"]["fkgl"], 12.0)

        code_ok, data_ok = self._audit_temp(
            """---
title: Plain English Pass
preset: tool-replace
bgm: none
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | headline="$0 Tool" | duration_s=2.0]
Stop paying sixty bucks a month for three note apps.
### [SCREEN | id=S02 | duration_s=3.0]
Drop your notes into this free tab instead, because it sorts every task fast.
"""
        )
        self.assertEqual(code_ok, 0)
        self.assertTrue(data_ok["storytelling_gates"]["S01_plain_english_readability"]["pass"])
        self.assertLessEqual(data_ok["metrics"]["fkgl"], 9.5)

    def test_s02_flat_and_then_monologue_warns_vs_causal_but_therefore_passes(self) -> None:
        code_flat, data_flat = self._audit_temp(
            """---
title: Flat Additive Chain
preset: workflow-walkthrough
bgm: none
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | headline="Step List" | duration_s=2.0]
Open this free browser tab right now.
### [SCREEN | id=S02 | duration_s=3.0]
Paste your raw meeting notes into the box. And then click the blue button. After that copy the plain text list. And then paste the text into your folder.
### [PROOF_CARD | id=S03 | duration_s=3.0]
Next we save the draft file on your desk. And then you close the tab.
""",
            strict=True,
        )
        self.assertEqual(code_flat, 1)
        self.assertFalse(data_flat["storytelling_gates"]["S02_causal_tension"]["pass"])

        code_causal, data_causal = self._audit_temp(
            """---
title: Causal Turn Pass
preset: workflow-walkthrough
bgm: none
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | headline="18-Sec Notes" | duration_s=3.5]
Stop sorting long meeting notes by hand every Friday.
## [PROOF]
### [SCREEN | id=S02 | duration_s=6.0]
Paste your raw notes here, but do not click summarize yet because default settings miss deadlines.
### [PROOF_CARD | id=S03 | duration_s=5.5]
Therefore, add one short line first so every due date lands in a clean table.
""",
            strict=True,
        )
        self.assertEqual(code_causal, 0, msg=f"Causal script failed: {data_causal}")
        self.assertTrue(data_causal["storytelling_gates"]["S02_causal_tension"]["pass"])

    def test_s03_three_layer_hook_alignment_detects_missing_text_reframe_and_accepts_overlay(self) -> None:
        code_miss, data_miss = self._audit_temp(
            """---
title: Missing Text Reframe
preset: tool-replace
bgm: none
cta_mode: none
---
## [HOOK]
### [SPLIT | id=S01 | duration_s=3.5]
Stop paying sixty dollars a month for three separate apps.
## [PROOF]
### [SCREEN | id=S02 | duration_s=6.0]
This free browser tab does the exact same job, but it finishes in ten seconds instead of an hour.
### [PROOF_CARD | id=S03 | duration_s=6.0]
Watch every messy note turn into a clean checklist right on screen so you save hours.
""",
            strict=True,
        )
        self.assertEqual(code_miss, 1)
        self.assertFalse(data_miss["storytelling_gates"]["S03_three_layer_hook_alignment"]["pass"])
        self.assertNotIn("text_reframe", data_miss["metrics"]["hook_layers_present"])

        code_ok, data_ok = self._audit_temp(
            """---
title: Explicit Overlay Cue
preset: tool-replace
bgm: none
cta_mode: none
---
## [HOOK]
Overlay: $60/MO -> $0/MO
### [SPLIT | id=S01 | duration_s=3.5]
Stop paying sixty dollars a month for three separate apps.
## [PROOF]
### [SCREEN | id=S02 | duration_s=6.0]
This free browser tab does the exact same job, but it finishes in ten seconds instead of an hour.
### [PROOF_CARD | id=S03 | duration_s=6.0]
Watch every messy note turn into a clean checklist right on screen so you save hours.
""",
            strict=True,
        )
        self.assertEqual(code_ok, 0, msg=f"Overlay script failed: {data_ok}")
        self.assertTrue(data_ok["storytelling_gates"]["S03_three_layer_hook_alignment"]["pass"])
        self.assertEqual(len(data_ok["metrics"]["hook_layers_present"]), 3)


class TestSafeZoneCheck(unittest.TestCase):
    def _run_timeline(self, timeline: dict, extra_args: list[str] | None = None) -> tuple[int, dict]:
        with tempfile.TemporaryDirectory() as tmpdir:
            tf = Path(tmpdir) / "timeline.json"
            tf.write_text(json.dumps(timeline), encoding="utf-8")
            args = [str(tf), "--json", *(extra_args or [])]
            res = run_cli("safe_zone_check.py", args)
            data = json.loads(res.stdout) if res.stdout.strip() else {}
            return res.returncode, data

    def test_safe_zone_check_clean_timeline_passes(self) -> None:
        clean_tl = {
            "meta": {
                "width": 1080,
                "height": 1920,
                "hookOverlay": {"text": "Replace $60/mo apps", "yPct": 13.2},
                "stakesBadge": {"text": "$0 BUDGET · 60S TEST", "xPx": 48, "yPx": 136},
            },
            "shots": [
                {"id": "S01", "type": "SPLIT", "captionZone": "seam"},
                {"id": "S02", "type": "SCREEN", "captionZone": "ui"},
                {"id": "S03", "type": "FACE", "captionZone": "host"},
            ],
        }
        code, data = self._run_timeline(clean_tl, ["--platform", "all", "--strict"])
        self.assertEqual(code, 0, msg=f"Clean timeline failed: {data}")
        self.assertTrue(data["pass"])
        self.assertEqual(data["violation_count"], 0)
        self.assertEqual(data["checked_elements"], 5)

        # Also verify horizontal 16:9 passes cleanly as N/A
        long_tl = {"meta": {"width": 1920, "height": 1080}, "shots": [{"id": "L01", "type": "PIP_SCREENCAST"}]}
        code_l, data_l = self._run_timeline(long_tl, ["--platform", "all"])
        self.assertEqual(code_l, 0)
        self.assertFalse(data_l["applicable"])

    def test_safe_zone_check_detects_bottom_and_right_rail_violations(self) -> None:
        bad_tl = {
            "meta": {"width": 1080, "height": 1920},
            "shots": [
                {"id": "S01", "type": "SCREEN", "captionPositionY": 88.0},
                {"id": "S02", "type": "PROOF_CARD", "cardBox": {"x": 600, "y": 1000, "width": 440, "height": 300}},
            ],
        }
        code, data = self._run_timeline(bad_tl, ["--platform", "all"])
        self.assertEqual(code, 1)
        self.assertFalse(data["pass"])
        zones = {v["zone"] for v in data["violations"]}
        self.assertIn("bottom_overlay", zones)
        self.assertIn("right_action_rail", zones)


class TestPackagingScorer(unittest.TestCase):
    def test_packaging_scorer_ab_compare_ranks_winner_over_clickbait_jargon(self) -> None:
        res = run_cli(
            "packaging_scorer.py",
            [
                "--variant",
                "Fine-Tune LoRA CUDA Embeddings || Hey guys check out my weekend vlog about coffee",
                "--variant",
                "Replace 3 Paid Note Apps With 1 Free Browser Tab || Stop paying for note apps when your free browser tab sorts every meeting. || $60/MO -> $0/MO",
                "--min-score",
                "80",
                "--strict",
                "--json",
            ],
        )
        self.assertEqual(res.returncode, 0, msg=f"Winner failed: {res.stdout}\n{res.stderr}")
        data = json.loads(res.stdout)
        self.assertTrue(data["pass"])
        self.assertEqual(data["winner_id"], "V2")
        self.assertGreaterEqual(data["winner_score"], 90)
        loser = [v for v in data["variants"] if v["id"] == "V1"][0]
        self.assertLess(loser["score"], 50)
        self.assertGreater(len(loser["metrics"]["jargon_hits"]), 0)
        self.assertEqual(len(loser["metrics"]["shared_keywords"]), 0)

    def test_packaging_scorer_compare_json_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            jf = Path(tmpdir) / "variants.json"
            jf.write_text(
                json.dumps(
                    {
                        "variants": [
                            {
                                "id": "A",
                                "title": "Fix Robotic AI Emails With 4 Plain Words",
                                "hook": "Add four plain words to your prompt so every email sounds human.",
                                "overlay": "4-WORD PROMPT FIX",
                            },
                            {
                                "id": "B",
                                "title": "My Personal Story About 10 Tools",
                                "hook": "I tested 10 apps with 20 prompts and 50 settings for 100 days.",
                            },
                        ]
                    }
                ),
                encoding="utf-8-sig",
            )
            res = run_cli("packaging_scorer.py", ["--compare", str(jf), "--min-score", "80", "--json"])
            self.assertEqual(res.returncode, 0, msg=res.stdout)
            data = json.loads(res.stdout)
            self.assertEqual(data["winner_id"], "A")
            self.assertGreater(data["variants"][0]["score"], data["variants"][1]["score"])


class TestRetentionDiagnose(unittest.TestCase):
    def test_retention_diagnose_passes_bundled_example(self) -> None:
        ex = EXAMPLES_DIR / "short_tool_replace.md"
        res = run_cli("retention_diagnose.py", [str(ex), "--strict", "--json"])
        self.assertEqual(res.returncode, 0, msg=f"Bundled example failed: {res.stdout}\n{res.stderr}")
        data = json.loads(res.stdout)
        self.assertTrue(data["pass"])
        self.assertEqual(data["risk_zone_count"], 0)
        self.assertTrue(data["mid_rehook_found"])
        self.assertGreaterEqual(data["share_save_score"], 75)

    def test_retention_diagnose_flags_flat_span_and_missing_rehook(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            flat_md = Path(tmpdir) / "flat_monologue.md"
            flat_md.write_text(
                """---
title: Flat Talking Head
preset: tool-replace
bgm: none
cta_mode: none
---
## [HOOK]
### [FACE | id=S01 | duration_s=16.0]
Talking to the camera about general software trends for a long stretch with zero visual proof and zero turns.
### [FACE | id=S02 | duration_s=15.0]
Continuing the same calm monologue about random software updates with zero proof cards or screen views.
""",
                encoding="utf-8",
            )
            res = run_cli("retention_diagnose.py", [str(flat_md), "--json"])
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["pass"])
            self.assertGreaterEqual(data["risk_zone_count"], 2)
            rz_types = {r["type"] for r in data["risk_zones"]}
            self.assertIn("long_static_shot", rz_types)
            self.assertIn("missing_mid_rehook", rz_types)


class TestFullCheck(unittest.TestCase):
    def test_full_check_passes_bundled_long_example_with_safe_zone(self) -> None:
        ex = EXAMPLES_DIR / "long_deep_tutorial.md"
        with tempfile.TemporaryDirectory() as tmpdir:
            tl = Path(tmpdir) / "timeline_long.json"
            tl.write_text(
                json.dumps({"meta": {"width": 1920, "height": 1080}, "shots": []}),
                encoding="utf-8",
            )
            res = run_cli(
                "full_check.py",
                [str(ex), "--safe-zone", str(tl), "--platform", "all", "--strict", "--json"],
            )
            self.assertEqual(res.returncode, 0, msg=f"full_check failed: {res.stdout}\n{res.stderr}")
            data = json.loads(res.stdout)
            self.assertTrue(data["pass"])
            self.assertGreaterEqual(data["unified_score"], 90)
            self.assertIn("safe_zone", data["pillars"])
            self.assertEqual(data["pillars"]["safe_zone"]["score"], 100)

    def test_full_check_fails_on_hard_gate_and_safe_zone_violation(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_md = Path(tmpdir) / "bad_launch.md"
            bad_md.write_text(
                """---
title: Subscribe For My CUDA LoRA Promo
preset: tool-replace
bgm_volume: 0.65
cta_mode: follow
---
## [HOOK]
### [FACE | id=S01 | duration_s=16.0]
Hey guys welcome back please subscribe for my webinar about abstract things with zero proof.
""",
                encoding="utf-8",
            )
            bad_tl = Path(tmpdir) / "bad_timeline.json"
            bad_tl.write_text(
                json.dumps(
                    {
                        "meta": {"width": 1080, "height": 1920},
                        "shots": [{"id": "S01", "captionPositionY": 92}],
                    }
                ),
                encoding="utf-8",
            )
            res = run_cli(
                "full_check.py",
                [str(bad_md), "--safe-zone", str(bad_tl), "--platform", "reels", "--json"],
            )
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["pass"])
            self.assertGreaterEqual(len(data["hard_failures"]), 3)
            self.assertFalse(data["pillars"]["preflight"]["pass"])
            self.assertFalse(data["pillars"]["safe_zone"]["pass"])

    def test_full_check_pillar_4_anti_slop_blocks_cliches(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            slop_md = Path(tmpdir) / "slop_script.md"
            slop_md.write_text(
                """---
title: Replace 3 Paid Apps With 1 Free Browser AI
preset: tool-replace
bgm: none
cta_mode: pinned-comment
hook_overlay: "$0 / MO"
---
## [HOOK]
### [SPLIT | id=S01 | duration_s=2.4]
In today's fast-paced world, replace 3 paid apps with one free browser AI game-changer.
### [SCREEN | id=S02 | duration_s=4.0]
But actually you can delve into this free browser tab right now and save 20 minutes.
### [PROOF_CARD | id=S03 | duration_s=6.0]
Because this tested checklist replaces paid apps, your weekly notes finish in 18 seconds.
""",
                encoding="utf-8",
            )
            res = run_cli("full_check.py", [str(slop_md), "--json"])
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["pass"])
            self.assertIn("authenticity", data["pillars"])
            self.assertGreaterEqual(data["pillars"]["authenticity"]["cliches"], 2)
            self.assertTrue(any("AI-slop" in f for f in data["hard_failures"]))


class TestExportProductionPack(unittest.TestCase):
    def test_export_pack_from_scratch_passes_full_check_strict(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_dir = Path(tmpdir) / "pack_short"
            res = run_cli(
                "export_production_pack.py",
                [
                    "--title", "Replace 3 Paid Apps With 1 Free Browser AI",
                    "--preset", "tool-replace",
                    "--out-dir", str(out_dir),
                    "--json",
                ],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertTrue(data["full_check_strict_pass"], msg=f"Advisories: {data['advisories']}")
            self.assertGreaterEqual(data["unified_score"], 90)
            for fname in ("script.md", "shot_list.md", "cover_brief.md", "commands.ps1"):
                self.assertTrue((out_dir / fname).exists(), msg=f"Missing {fname}")
            chk = run_cli("full_check.py", [str(out_dir / "script.md"), "--strict", "--json"])
            self.assertEqual(chk.returncode, 0, msg=chk.stdout + chk.stderr)

    def test_export_pack_from_idea_json_long_format(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bank = Path(tmpdir) / "ideas.json"
            bank.write_text(
                json.dumps(
                    {
                        "ideas": [
                            {
                                "id": "EP-99",
                                "working_title": "Build a Free Weekly Notes System in Minutes",
                                "format": "long",
                                "remotion_preset": "deep-tutorial-16x9",
                                "hook_variants": [
                                    {"text": "Build a free weekly notes system in minutes so you never lose meeting tasks."}
                                ],
                                "visual_proof_frame0": "Live browser notes dashboard turning raw notes into checklist",
                                "mid_video_rehook": "But here is the reusable prompt trick that turns your messy notes into a weekly checklist.",
                                "cover_brief": {
                                    "three_elements": "Clean dark backdrop + surprised face + weekly checklist card",
                                    "cover_text_0_3_words": "ZERO CHAOS",
                                    "grid_3x4_safe_focus": "Center face and badge inside x=90..940, y=320..1180",
                                },
                            }
                        ]
                    }
                ),
                encoding="utf-8-sig",
            )
            out_dir = Path(tmpdir) / "pack_ep99"
            res = run_cli(
                "export_production_pack.py",
                [
                    "--idea-json", str(bank),
                    "--idea-id", "EP-99",
                    "--out-dir", str(out_dir),
                    "--json",
                ],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["format"], "long-16x9")
            self.assertEqual(data["cover_text"], "ZERO CHAOS")
            self.assertTrue(data["full_check_strict_pass"], msg=f"Advisories: {data['advisories']}")
            cover_md = (out_dir / "cover_brief.md").read_text(encoding="utf-8")
            self.assertIn("ZERO CHAOS", cover_md)
            shot_md = (out_dir / "shot_list.md").read_text(encoding="utf-8")
            self.assertIn("J-Cut", shot_md)


class TestNormalizeAudio(unittest.TestCase):
    def test_normalize_audio_help_exits_0(self) -> None:
        res = run_cli("normalize_audio.py", ["--help"])
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("--target-lufs", res.stdout)
        self.assertIn("--apply", res.stdout)

    def test_normalize_audio_measure_and_two_pass_apply_on_generated_wav(self) -> None:
        import math
        import shutil
        import struct
        import wave

        if not shutil.which("ffmpeg"):
            self.skipTest("ffmpeg not available on PATH")

        with tempfile.TemporaryDirectory() as tmpdir:
            quiet_wav = Path(tmpdir) / "quiet.wav"
            norm_wav = Path(tmpdir) / "norm.wav"
            sr = 48000
            dur_s = 2.0
            n_samples = int(sr * dur_s)
            # Generate a quiet ~ -28 LUFS 440Hz sine wave
            amp = int(32767 * 0.05)
            frames = bytearray()
            for i in range(n_samples):
                val = int(amp * math.sin(2.0 * math.pi * 440.0 * i / sr))
                frames.extend(struct.pack("<h", val))
            with wave.open(str(quiet_wav), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(bytes(frames))

            res_m = run_cli("normalize_audio.py", [str(quiet_wav), "--measure-only", "--json"])
            self.assertEqual(res_m.returncode, 1, msg=res_m.stdout + res_m.stderr)
            m_data = json.loads(res_m.stdout)
            self.assertFalse(m_data["pass"])
            self.assertLess(m_data["measured"]["input_i"], -20.0)

            res_a = run_cli(
                "normalize_audio.py",
                [str(quiet_wav), "--apply", "--out", str(norm_wav), "--json"],
            )
            self.assertEqual(res_a.returncode, 0, msg=res_a.stdout + res_a.stderr)
            a_data = json.loads(res_a.stdout)
            self.assertTrue(a_data["pass"])
            self.assertTrue(norm_wav.exists())
            self.assertAlmostEqual(a_data["after"]["input_i"], -14.0, delta=1.5)
            self.assertLessEqual(a_data["after"]["input_tp"], -0.8)


class TestScriptToCaptionsSrt(unittest.TestCase):
    def test_generates_valid_srt_and_vtt_with_max_3_words_per_cue(self) -> None:
        import re

        ex = EXAMPLES_DIR / "short_tool_replace.md"
        with tempfile.TemporaryDirectory() as tmpdir:
            res = run_cli(
                "script_to_captions_srt.py",
                [str(ex), "--format", "both", "--max-words-per-cue", "3", "--out-dir", tmpdir, "--json"],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertGreater(data["cue_count"], 5)
            self.assertLessEqual(data["max_observed_words"], 3)

            srt_text = (Path(tmpdir) / "short_tool_replace.srt").read_text(encoding="utf-8")
            vtt_text = (Path(tmpdir) / "short_tool_replace.vtt").read_text(encoding="utf-8")
            self.assertTrue(vtt_text.startswith("WEBVTT"))
            self.assertRegex(srt_text, r"\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3}")
            self.assertRegex(vtt_text, r"\d{2}:\d{2}:\d{2}\.\d{3} --> \d{2}:\d{2}:\d{2}\.\d{3}")

            # Verify every cue line in SRT has <= 3 words
            for block in [b.strip() for b in srt_text.strip().split("\n\n") if b.strip()]:
                lines = block.splitlines()
                self.assertGreaterEqual(len(lines), 3)
                cue_text = " ".join(lines[2:]).strip()
                self.assertLessEqual(len(cue_text.split()), 3, msg=f"Cue too long: {cue_text}")

    def test_word_level_timing_json_override(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            ex = EXAMPLES_DIR / "short_tool_replace.md"
            timing = Path(tmpdir) / "timing.json"
            timing.write_text(
                json.dumps(
                    {
                        "words": [
                            {"word": "Stop", "start_s": 0.0, "end_s": 0.25},
                            {"word": "paying", "start_s": 0.25, "end_s": 0.55},
                            {"word": "monthly", "start_s": 0.55, "end_s": 0.90},
                            {"word": "for", "start_s": 0.90, "end_s": 1.10},
                            {"word": "apps.", "start_s": 1.10, "end_s": 1.45},
                        ]
                    }
                ),
                encoding="utf-8",
            )
            res = run_cli(
                "script_to_captions_srt.py",
                [str(ex), "--timing", str(timing), "--format", "srt", "--max-words-per-cue", "3", "--out-dir", tmpdir, "--json"],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["cue_count"], 2)
            self.assertEqual(data["max_observed_words"], 3)
            srt_text = (Path(tmpdir) / "short_tool_replace.srt").read_text(encoding="utf-8")
            self.assertIn("00:00:00,000 --> 00:00:00,900\nStop paying monthly", srt_text)
            self.assertIn("00:00:00,900 --> 00:00:01,450\nfor apps.", srt_text)


class TestSeriesPlanner(unittest.TestCase):
    def test_series_planner_custom_theme_produces_5_part_binge_plan(self) -> None:
        res = run_cli(
            "series_planner.py",
            ["--pillar", "Free Tool Replacements", "--theme", "Free Browser AI Office Stack", "--format", "json"],
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(len(data["feeder_shorts"]), 4)
        titles = [data["anchor_long"]["title"]] + [s["title"] for s in data["feeder_shorts"]]
        self.assertEqual(len(set(t.lower() for t in titles)), 5, msg="Series titles must be distinct")
        bridge_blob = (
            data["anchor_long"]["end_screen_bridge_10_15s"]
            + " "
            + " ".join(s["watch_next_bridge"] for s in data["feeder_shorts"])
        ).lower()
        self.assertNotIn("thanks for watching", bridge_blob)
        self.assertNotIn("in conclusion", bridge_blob)

    def test_series_planner_from_idea_json_writes_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bank = Path(tmpdir) / "ideas.json"
            bank.write_text(
                json.dumps(
                    {
                        "ideas": [
                            {"id": "EP-L1", "pillar": "Everyday Productivity", "format": "long", "working_title": "Complete Free AI Workspace Setup (12 Min)", "next_video_bridge": "Now that your workspace is live, watch Short 1 next to cut your morning email time in half."},
                            {"id": "EP-S1", "pillar": "Everyday Productivity", "format": "short", "working_title": "Cut Morning Email Triage With 1 Free Prompt", "remotion_preset": "rapid-tips"},
                            {"id": "EP-S2", "pillar": "Everyday Productivity", "format": "short", "working_title": "Turn Voice Memos Into Clean Meeting Tasks", "remotion_preset": "workflow-walkthrough"},
                            {"id": "EP-S3", "pillar": "Everyday Productivity", "format": "short", "working_title": "Replace Paid Note Apps With 1 Browser Tab", "remotion_preset": "tool-replace"},
                            {"id": "EP-S4", "pillar": "Everyday Productivity", "format": "short", "working_title": "Why Long AI Prompts Slow Down Your Workday", "remotion_preset": "contrarian-story"},
                        ]
                    }
                ),
                encoding="utf-8-sig",
            )
            out_md = Path(tmpdir) / "series.md"
            res = run_cli(
                "series_planner.py",
                ["--idea-json", str(bank), "--pillar", "Everyday Productivity", "--format", "md", "--out", str(out_md)],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("Complete Free AI Workspace Setup (12 Min)", txt)
            self.assertIn("Related-Video Funnel Cue", txt)
            self.assertNotIn("thanks for watching", txt.lower())


class TestRepurposeLongToShorts(unittest.TestCase):
    def test_repurpose_bundled_long_example_passes_preflight(self) -> None:
        long_ex = EXAMPLES_DIR / "long_deep_tutorial.md"
        with tempfile.TemporaryDirectory() as tmpdir:
            res = run_cli(
                "repurpose_long_to_shorts.py",
                ["--in", str(long_ex), "--clips", "4", "--out-dir", tmpdir, "--json"],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["clip_count"], 4)
            self.assertTrue(data["all_preflight_passed"])
            self.assertTrue((Path(tmpdir) / "release_schedule.md").exists())
            for clip in data["clips"]:
                clip_path = Path(clip["path"])
                self.assertTrue(clip_path.exists())
                pf = run_cli("preflight_audit.py", [str(clip_path), "--strict", "--json"])
                self.assertEqual(pf.returncode, 0, msg=f"{clip['filename']} strict fail: {pf.stdout}")

    def test_repurpose_strips_transitional_filler_from_hooks(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            src = Path(tmpdir) / "long_src.md"
            src.write_text(
                """---
title: Complete Free AI Desk Setup
preset: deep-tutorial-16x9
bgm: none
cta_mode: none
---
## [PROOF]
### [SCREEN | id=S01 | title="Auto-Sort Messy Invoices" | duration_s=8.0]
So next, as I mentioned earlier, drop your messy PDF invoices into one free tab to export a clean budget table immediately.
""",
                encoding="utf-8",
            )
            out_dir = Path(tmpdir) / "clips"
            res = run_cli(
                "repurpose_long_to_shorts.py",
                ["--in", str(src), "--clips", "2", "--out-dir", str(out_dir), "--bgm-mode", "dry", "--json"],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["clip_count"], 2)
            hook = data["clips"][0]["opening_hook"].lower()
            self.assertFalse(hook.startswith("so next"))
            self.assertFalse(hook.startswith("as i mentioned"))
            self.assertLessEqual(len(hook.split()), 16)


class TestDoctor(unittest.TestCase):
    def test_doctor_help_exits_0(self) -> None:
        res = run_cli("doctor.py", ["--help"])
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("--strict", res.stdout)
        self.assertIn("--json", res.stdout)

    def test_doctor_json_report_passes_all_required_checks(self) -> None:
        res = run_cli("doctor.py", ["--json"])
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertTrue(data["pass"])
        self.assertEqual(data["summary"]["fail"], 0)
        by_name = {c["name"]: c for c in data["checks"]}
        self.assertEqual(by_name["python_version"]["status"], "PASS")
        self.assertEqual(by_name["cli_help_suite"]["status"], "PASS")
        self.assertEqual(by_name["cli_help_suite"]["checked_count"], 31)
        self.assertEqual(by_name["cli_help_suite"]["expected_count"], 31)
        self.assertEqual(by_name["full_check_smoke"]["status"], "PASS")


class TestWeeklySprintPlanner(unittest.TestCase):
    def test_weekly_sprint_custom_theme_covers_suite5_high_lift_clusters(self) -> None:
        res = run_cli(
            "weekly_sprint_planner.py",
            ["--theme", "Free Browser AI Office Stack", "--week-start", "2026-05-04", "--format", "json"],
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["week_start"], "2026-05-04")
        self.assertEqual(len(data["high_lift_shorts"]), 4)
        clusters = [s["cluster"] for s in data["high_lift_shorts"]]
        self.assertEqual(
            clusters,
            ["free_tool_hack", "prompt_trick", "ai_comparison", "human_story_contrarian"],
        )
        self.assertIn("keep_doing", data["friction_log_template"])
        self.assertTrue(any("-14.0 LUFS" in s for s in data["studio_batch_90min"]))

    def test_weekly_sprint_from_idea_json_writes_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bank = Path(tmpdir) / "ideas.json"
            bank.write_text(
                json.dumps(
                    {
                        "ideas": [
                            {"id": "L01", "format": "long", "working_title": "Complete Free AI Study Desk (12 Min)"},
                            {"id": "S01", "format": "short", "topic_cluster": "free_tool_hack", "working_title": "Replace Paid Notes App Free"},
                            {"id": "S02", "format": "short", "topic_cluster": "prompt_trick", "working_title": "3-Line Prompt Fixes Emails"},
                            {"id": "S03", "format": "short", "topic_cluster": "ai_comparison", "working_title": "Free vs Paid AI PDF Tools"},
                            {"id": "S04", "format": "short", "topic_cluster": "human_story_contrarian", "working_title": "Stop Using Long AI Prompts"},
                        ]
                    }
                ),
                encoding="utf-8-sig",
            )
            out_md = Path(tmpdir) / "sprint.md"
            res = run_cli(
                "weekly_sprint_planner.py",
                ["--idea-json", str(bank), "--week-start", "2026-05-04", "--format", "md", "--out", str(out_md)],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("Complete Free AI Study Desk (12 Min)", txt)
            self.assertIn("Keep Doing", txt)
            self.assertIn("90-Minute Studio Recording Block", txt)


class TestHookAbMatrix(unittest.TestCase):
    def test_hook_ab_matrix_from_topic_enforces_16w_and_viewer_as_hero(self) -> None:
        res = run_cli(
            "hook_ab_matrix.py",
            ["--topic", "Replace 3 Paid Meeting Notes Apps With 1 Free AI", "--format", "json"],
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(len(data["variants"]), 5)
        angles = {v["angle"] for v in data["variants"]}
        self.assertIn("Curiosity Gap", angles)
        self.assertIn("Cold Trial-Reel Non-Follower", angles)
        for v in data["variants"]:
            self.assertTrue(v["within_16w"], msg=f"Hook >16w: {v['hook']}")
            self.assertTrue(v["zero_greetings"], msg=f"Greeting in: {v['hook']}")
            self.assertTrue(v["viewer_as_hero_ok"], msg=f"Not You>I: {v['hook']}")
            self.assertGreaterEqual(v["score"], 80)

    def test_hook_ab_matrix_from_idea_json_writes_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bank = Path(tmpdir) / "ideas.json"
            bank.write_text(
                json.dumps(
                    {
                        "ideas": [
                            {
                                "id": "FT-72",
                                "working_title": "Stop Paying for Auto-Caption Video Apps — Use Free AI",
                                "before_after_metric": {"delta_label": "$19/mo to $0"},
                                "trial_reel_alt_hook": "Still paying monthly for video captions when your free browser writes them faster?",
                            }
                        ]
                    }
                ),
                encoding="utf-8-sig",
            )
            out_md = Path(tmpdir) / "hooks.md"
            res = run_cli(
                "hook_ab_matrix.py",
                ["--idea-json", str(bank), "--idea-id", "FT-72", "--format", "md", "--out", str(out_md)],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("5-Angle Hook A/B Test Matrix", txt)
            self.assertIn("Cold Trial-Reel Non-Follower", txt)
            self.assertIn("$19/mo to $0", txt)


class TestBrollShotlistGen(unittest.TestCase):
    def test_broll_shotlist_json_groups_aroll_broll_and_cards(self) -> None:
        ex = EXAMPLES_DIR / "short_tool_replace.md"
        res = run_cli("broll_shotlist_gen.py", [str(ex), "--format", "json"])
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertGreater(data["counts"]["total_shots"], 3)
        self.assertGreaterEqual(data["counts"]["a_roll_camera"], 1)
        self.assertGreaterEqual(data["counts"]["b_roll_screen"], 1)
        self.assertEqual(len(data["assembly"]), data["counts"]["total_shots"])

    def test_broll_shotlist_writes_markdown_runbook_with_jl_and_sfx(self) -> None:
        ex = EXAMPLES_DIR / "long_deep_tutorial.md"
        with tempfile.TemporaryDirectory() as tmpdir:
            out_md = Path(tmpdir) / "runbook.md"
            res = run_cli("broll_shotlist_gen.py", [str(ex), "--format", "md", "--out", str(out_md)])
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("Batch-Filming Shotlist & Runbook", txt)
            self.assertIn("Batch Block A", txt)
            self.assertIn("Batch Block B", txt)
            self.assertIn("J-Cut", txt)
            self.assertIn("SFX", txt)


class TestAbTestLogger(unittest.TestCase):
    def test_ab_test_logger_youtube_test_compare_computes_winner_and_lift(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger = Path(tmpdir) / "ab_ledger.json"
            res = run_cli(
                "ab_test_logger.py",
                [
                    "--ledger", str(ledger),
                    "--log",
                    "--platform", "youtube_test_compare",
                    "--title", "Replace 3 Paid Apps Free",
                    "--variant", "Safe Bet:30.0",
                    "--variant", "Curiosity Gap:39.0",
                    "--variant", "Clarity Play:31.0",
                    "--takeaway", "Curiosity contrast beat literal UI card.",
                    "--format", "json",
                ],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["winner_label"], "Curiosity Gap")
            self.assertAlmostEqual(data["abs_lift"], 8.0, places=2)
            self.assertEqual(data["decision"], "CLEAR_WINNER")
            self.assertTrue(ledger.exists())

    def test_ab_test_logger_report_writes_markdown_with_takeaways(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger = Path(tmpdir) / "ab_ledger.json"
            out_md = Path(tmpdir) / "report.md"
            res = run_cli(
                "ab_test_logger.py",
                [
                    "--ledger", str(ledger),
                    "--log",
                    "--report",
                    "--platform", "ig_trial_reels",
                    "--title", "Free PDF Scanner Workflow",
                    "--variant", "Hook A:68.0",
                    "--variant", "Hook B:77.5",
                    "--takeaway", "Zero-retyping visual hook lifted 3s hold by +9.5 pp.",
                    "--format", "md",
                    "--out", str(out_md),
                ],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("Packaging A/B Experiment Report", txt)
            self.assertIn("Hook B", txt)
            self.assertIn("Zero-retyping visual hook", txt)


class TestCommentMiner(unittest.TestCase):
    def test_comment_miner_txt_and_csv_clusters_questions_gaps_and_debates(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            txt_path = Path(tmpdir) / "comments.txt"
            txt_path.write_text(
                "\n".join(
                    [
                        "Can you export clean PDF notes without paying?",
                        "Does it export clean PDF notes on free plan?",
                        "How to export clean PDF notes fast?",
                        "Is the free browser tool better than paid scanner apps?",
                        "How do I start this as a total beginner with invoices?",
                    ]
                ),
                encoding="utf-8",
            )
            res = run_cli("comment_miner.py", ["--in", str(txt_path), "--format", "json"])
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["total_comments"], 5)
            self.assertGreaterEqual(data["cluster_count"], 3)
            self.assertEqual(data["ranked_clusters"][0]["priority"], "HIGH (3+ asks)")
            cats = {c["category"] for c in data["ranked_clusters"]}
            self.assertIn("tool_debate", cats)
            self.assertIn("beginner_gap", cats)
            self.assertIn("loop_a_polarizing_choice", data["pinned_comment_loops"])

            csv_path = Path(tmpdir) / "comments.csv"
            csv_path.write_text(
                "author,comment\n"
                "u1,\"Is free AI vs paid calendar better for weekly planning?\"\n"
                "u2,\"What if I am a beginner trying weekly planning?\"\n",
                encoding="utf-8",
            )
            out_md = Path(tmpdir) / "mined.md"
            res_csv = run_cli(
                "comment_miner.py",
                ["--in", str(csv_path), "--format", "md", "--out", str(out_md)],
            )
            self.assertEqual(res_csv.returncode, 0, msg=res_csv.stdout + res_csv.stderr)
            md_txt = out_md.read_text(encoding="utf-8")
            self.assertIn("Comment-Section Mining Report", md_txt)
            self.assertIn("Loop A (Polarizing Choice)", md_txt)

    def test_comment_miner_json_ingestion(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            jf = Path(tmpdir) / "comments.json"
            jf.write_text(
                json.dumps(
                    {
                        "comments": [
                            {"text": "Should I use free browser prompts instead of paid writing apps?"},
                            {"text": "How do I save prompts step by step for beginners?"},
                        ]
                    }
                ),
                encoding="utf-8-sig",
            )
            res = run_cli("comment_miner.py", ["--in", str(jf), "--format", "json"])
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["actionable_comments"], 2)
            self.assertIn("tool_debate", data["category_counts"])
            self.assertIn("beginner_gap", data["category_counts"])


class TestScreenDemoAudit(unittest.TestCase):
    def test_screen_demo_audit_help_exits_0(self) -> None:
        res = run_cli("screen_demo_audit.py", ["--help"])
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("--format", res.stdout)
        self.assertIn("--json", res.stdout)

    def test_screen_demo_audit_generated_mp4_short_pass_and_long_fail(self) -> None:
        import shutil
        import subprocess

        ffmpeg_bin = shutil.which("ffmpeg")
        ffprobe_bin = shutil.which("ffprobe")
        if not ffmpeg_bin or not ffprobe_bin:
            self.skipTest("ffmpeg/ffprobe not available on PATH")

        with tempfile.TemporaryDirectory() as tmpdir:
            vid = Path(tmpdir) / "vertical_1080p.mp4"
            gen = subprocess.run(
                [
                    ffmpeg_bin,
                    "-hide_banner",
                    "-y",
                    "-f", "lavfi",
                    "-i", "color=c=white:s=1080x1920:r=30:d=1.2",
                    "-c:v", "libx264",
                    "-pix_fmt", "yuv420p",
                    str(vid),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(gen.returncode, 0, msg=gen.stderr)

            res_ok = run_cli("screen_demo_audit.py", ["--in", str(vid), "--format", "short", "--json"])
            self.assertEqual(res_ok.returncode, 0, msg=res_ok.stdout + res_ok.stderr)
            d_ok = json.loads(res_ok.stdout)
            self.assertTrue(d_ok["pass"])
            self.assertEqual(d_ok["metrics"]["width"], 1080)
            self.assertEqual(d_ok["metrics"]["height"], 1920)
            self.assertEqual(len(d_ok["mobile_readability_checklist"]), 6)

            res_bad = run_cli("screen_demo_audit.py", ["--in", str(vid), "--format", "long", "--json"])
            self.assertEqual(res_bad.returncode, 1)
            d_bad = json.loads(res_bad.stdout)
            self.assertFalse(d_bad["pass"])


class TestPipelineCli(unittest.TestCase):
    def test_pipeline_list_returns_all_31_commands(self) -> None:
        res = run_cli("pipeline.py", ["--list", "--json"])
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["command_count"], 31)
        for key in ("doctor", "full-check", "anti-slop", "yt-meta", "cta", "crosspost", "graph-coach", "export-csv", "pack", "hooks", "repurpose", "series", "sprint", "comments", "ab-log", "screen-audit", "prompter"):
            self.assertIn(key, data["commands"])

    def test_pipeline_dispatches_subcommand_and_rejects_unknown(self) -> None:
        ex = EXAMPLES_DIR / "long_deep_tutorial.md"
        res_ok = run_cli("pipeline.py", ["full-check", str(ex), "--strict", "--json"])
        self.assertEqual(res_ok.returncode, 0, msg=res_ok.stdout + res_ok.stderr)
        data = json.loads(res_ok.stdout)
        self.assertTrue(data["pass"])
        self.assertGreaterEqual(data["unified_score"], 90)

        res_bad = run_cli("pipeline.py", ["nonexistent-cmd"])
        self.assertEqual(res_bad.returncode, 2)


class TestRetentionGraphCoach(unittest.TestCase):
    def test_graph_coach_detects_intro_drop_mid_dip_and_outro_cliff(self) -> None:
        res = run_cli(
            "retention_graph_coach.py",
            ["--format", "short", "--sec3", "60", "--mid", "38", "--end", "15", "--format-out", "json"],
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        shapes = set(data["detected_shapes"])
        self.assertIn("INTRO_DROP", shapes)
        self.assertIn("MID_VIDEO_DIP", shapes)
        self.assertIn("OUTRO_CLIFF", shapes)
        self.assertLessEqual(data["retention_health_score"], 40)

    def test_graph_coach_via_pipeline_long_plateau_and_spike_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_md = Path(tmpdir) / "graph.md"
            res = run_cli(
                "pipeline.py",
                [
                    "graph-coach",
                    "--format", "long",
                    "--sec30", "76",
                    "--mid", "64",
                    "--end", "55",
                    "--spike-at", "03:40",
                    "--format-out", "md",
                    "--out", str(out_md),
                ],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("FLATLINE_PLATEAU", txt)
            self.assertIn("SPIKE_DETECTED", txt)
            self.assertIn("03:40", txt)
            self.assertIn("100/100", txt)


class TestExportIdeasCsv(unittest.TestCase):
    def test_export_ideas_csv_writes_utf8_bom_with_all_13_columns(self) -> None:
        import csv

        with tempfile.TemporaryDirectory() as tmpdir:
            bank = Path(tmpdir) / "ideas.json"
            bank.write_text(
                json.dumps(
                    {
                        "ideas": [
                            {
                                "id": "FT-01",
                                "pillar": "Free Tool Replacements",
                                "format": "short",
                                "remotion_preset": "tool-replace",
                                "working_title": "Replace Paid PDF Apps With 1 Free Browser AI",
                                "hook_variants": [
                                    {"text": "Stop paying $20 a month for PDF apps."},
                                    {"text": "One free browser tab edits PDFs fast."},
                                    {"text": "Cancel your paid PDF app right now."},
                                ],
                                "cover_brief": {"cover_text_0_3_words": "$0 / MO"},
                                "share_trigger": "altruistic_utility",
                                "pinned_comment_loop": "Loop A: Free browser tab or paid PDF app?",
                                "viral_score": 98,
                            },
                            {
                                "id": "EP-08",
                                "pillar": "Everyday Productivity",
                                "format": "long",
                                "remotion_preset": "deep-tutorial-16x9",
                                "working_title": "Complete Free Weekly Planning System (12 Min)",
                                "hooks": ["Build a free weekly planning system in twelve minutes."],
                                "cover_brief": {"cover_text_0_3_words": "SAVE 4 HRS"},
                                "share_trigger": "bookmark_checklist",
                                "pinned_comment_loop": "Loop B: What weekly task should we automate next?",
                            },
                        ]
                    }
                ),
                encoding="utf-8-sig",
            )
            out_csv = Path(tmpdir) / "export.csv"
            res = run_cli(
                "pipeline.py",
                ["export-csv", "--in", str(bank), "--out", str(out_csv), "--json"],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            summary = json.loads(res.stdout)
            self.assertEqual(summary["exported_count"], 2)
            raw_bytes = out_csv.read_bytes()
            self.assertTrue(raw_bytes.startswith(b"\xef\xbb\xbf"), msg="CSV must include UTF-8 BOM")
            with out_csv.open("r", encoding="utf-8-sig", newline="") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["id"], "FT-01")
            self.assertEqual(rows[0]["cover_text"], "$0 / MO")
            self.assertEqual(rows[0]["viral_score"], "98")
            self.assertIn("pipeline.py pack", rows[0]["pack_cli_cmd"])

    def test_export_ideas_csv_filters_by_pillar_and_format_and_exits_1_when_empty(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bank = Path(tmpdir) / "ideas.json"
            bank.write_text(
                json.dumps(
                    [
                        {"id": "S1", "pillar": "Prompting Secrets", "format": "short", "working_title": "3-Line Prompt Fix", "hook": "Fix generic AI emails in three lines."},
                        {"id": "L1", "pillar": "Prompting Secrets", "format": "long", "working_title": "Master Plain-English Prompts (10m)", "hook": "Master plain-English prompts in ten minutes."},
                    ]
                ),
                encoding="utf-8",
            )
            out_csv = Path(tmpdir) / "filtered.csv"
            res = run_cli(
                "export_ideas_csv.py",
                ["--in", str(bank), "--pillar", "Prompting", "--format", "long", "--limit", "1", "--out", str(out_csv), "--json"],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            self.assertEqual(json.loads(res.stdout)["exported_count"], 1)

            res_empty = run_cli(
                "export_ideas_csv.py",
                ["--in", str(bank), "--pillar", "Nonexistent", "--out", str(Path(tmpdir) / "none.csv")],
            )
            self.assertEqual(res_empty.returncode, 1)


class TestAuthenticityAudit(unittest.TestCase):
    def test_authenticity_audit_passes_bundled_example_via_pipeline(self) -> None:
        ex = EXAMPLES_DIR / "short_tool_replace.md"
        res = run_cli("pipeline.py", ["anti-slop", str(ex), "--strict", "--json"])
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertTrue(data["pass"])
        self.assertEqual(data["cliche_count"], 0)
        self.assertEqual(data["authenticity_score"], 100)

    def test_authenticity_audit_flags_ai_slop_cliches_with_rewrites(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            slop_md = Path(tmpdir) / "slop.md"
            slop_md.write_text(
                """---
title: Unlock the Power of Game-Changer AI
preset: tool-replace
bgm: none
cta_mode: none
---
## [HOOK]
### [FACE | id=S01 | duration_s=5.0]
In today's fast-paced world, let us delve into how to revolutionize your workflow on autopilot with seamless synergy.
""",
                encoding="utf-8",
            )
            res = run_cli("authenticity_audit.py", [str(slop_md), "--json"])
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["pass"])
            self.assertGreaterEqual(data["cliche_count"], 5)
            cliches = {h["cliche"] for h in data["cliche_hits"]}
            self.assertIn("delve", cliches)
            self.assertIn("on autopilot", cliches)
            self.assertLess(data["authenticity_score"], 50)

    def test_authenticity_audit_raw_prose_draft_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            raw_md = Path(tmpdir) / "plain_draft.md"
            raw_md.write_text(
                "In today's fast-paced world, let us delve into a game-changer tool that puts your work on autopilot.\n",
                encoding="utf-8",
            )
            res = run_cli("authenticity_audit.py", [str(raw_md), "--json"])
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["pass"])
            cliches = {h["cliche"] for h in data["cliche_hits"]}
            self.assertIn("delve", cliches)
            self.assertIn("game-changer", cliches)
            self.assertIn("on autopilot", cliches)


class TestYoutubeMetadataGen(unittest.TestCase):
    def test_yt_meta_generates_valid_chapters_and_blocks_from_long_example(self) -> None:
        ex = EXAMPLES_DIR / "long_deep_tutorial.md"
        res = run_cli("youtube_metadata_gen.py", [str(ex), "--format", "json"])
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertTrue(data["chapter_validation"]["valid"])
        chapters = data["chapters"]
        self.assertGreaterEqual(len(chapters), 3)
        self.assertEqual(chapters[0]["timestamp"], "00:00")
        for i in range(1, len(chapters)):
            self.assertGreaterEqual(chapters[i]["start_s"] - chapters[i - 1]["start_s"], 10)
        self.assertEqual(len(data["above_the_fold"]), 2)
        self.assertEqual(len(data["hashtags"]), 3)
        for tag in data["hashtags"]:
            self.assertTrue(tag.startswith("#"))
        self.assertNotIn("thanks for watching", data["pinned_comment"].lower())
        self.assertIn("00:00 ", data["full_description"])

    def test_yt_meta_via_pipeline_with_frame_timing_and_md_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            script_md = Path(tmpdir) / "tutorial.md"
            script_md.write_text(
                """---
title: Build a Free Local Invoice Sorter in 5 Minutes
topic: Local Invoice Automation
format: long
preset: deep-tutorial-16x9
bgm: none
cta_mode: none
---
## [HOOK]
### [FACE | id=S01 | beat=Hook & Live Result | duration_s=15.0]
Watch this free folder workflow sort fifty invoices into a clean spreadsheet in five seconds.

## [BODY]
### [SCREEN | id=S02 | beat=Folder & Template Setup | duration_s=20.0]
Create one inbox folder and paste the plain-English sorting prompt into your local tool.

### [SCREEN | id=S03 | beat=Live Batch Run | duration_s=20.0]
Drop five sample receipts into the folder and watch the clean CSV populate automatically.

## [PAYOFF]
### [FACE | id=S04 | beat=Accuracy Check & Next Step | duration_s=15.0]
Verify totals with one formula check and save two hours every Friday afternoon.
""",
                encoding="utf-8",
            )
            timing_json = Path(tmpdir) / "timeline.json"
            timing_json.write_text(
                json.dumps(
                    {
                        "meta": {"fps": 30},
                        "shots": [
                            {"id": "S01", "startFrame": 0, "durationInFrames": 450},
                            {"id": "S02", "startFrame": 450, "durationInFrames": 600},
                            {"id": "S03", "startFrame": 1050, "durationInFrames": 600},
                            {"id": "S04", "startFrame": 1650, "durationInFrames": 450},
                        ],
                    }
                ),
                encoding="utf-8",
            )
            out_md = Path(tmpdir) / "yt_meta.md"
            res = run_cli(
                "pipeline.py",
                ["yt-meta", str(script_md), "--timing", str(timing_json), "--format", "md", "--out", str(out_md)],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("00:00 ", txt)
            self.assertIn("00:15 ", txt)
            self.assertIn("00:35 ", txt)
            self.assertIn("00:55 ", txt)
            self.assertIn("## 5. Pinned Comment", txt)


class TestCtaArchitect(unittest.TestCase):
    def test_cta_standalone_short_email_generates_4_variants_and_recommends_keyword(self) -> None:
        res = run_cli(
            "pipeline.py",
            [
                "cta",
                "--format", "short",
                "--goal", "email",
                "--topic", "Free Invoice Sorter",
                "--resource", "1-page sorting prompt sheet",
                "--json",
            ],
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["format"], "short")
        self.assertEqual(data["recommended_id"], "comment_keyword_trigger")
        self.assertEqual(len(data["variants"]), 4)
        ids = {v["id"] for v in data["variants"]}
        self.assertEqual(
            ids,
            {"seamless_loop", "pinned_comment_resource", "comment_keyword_trigger", "end_screen_binge_bridge"},
        )

    def test_cta_standalone_long_subscribers_recommends_binge_bridge_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_md = Path(tmpdir) / "cta_long.md"
            res = run_cli(
                "cta_architect.py",
                [
                    "--format", "long",
                    "--goal", "subscribers",
                    "--topic", "Local Reading Workspace",
                    "--resource", "starter template pack",
                    "--out", str(out_md),
                ],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("end_screen_binge_bridge", txt)
            self.assertIn("End-Screen Binge Bridge *(Recommended)*", txt)
            self.assertIn("Local Reading Workspace", txt)

    def test_cta_script_audit_passes_clean_bundled_example(self) -> None:
        for fname in ("short_concept_simplifier.md", "long_deep_tutorial.md"):
            ex = EXAMPLES_DIR / fname
            res = run_cli("cta_architect.py", ["--script", str(ex), "--json"])
            self.assertEqual(res.returncode, 0, msg=f"{fname} failed: {res.stdout}\n{res.stderr}")
            data = json.loads(res.stdout)
            self.assertTrue(data["audit"]["pass"])
            self.assertEqual(data["audit"]["violation_count"], 0)
            self.assertEqual(len(data["variants"]), 4)

    def test_cta_script_audit_flags_banned_outro_phrases_and_long_short_cta_window(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_md = Path(tmpdir) / "bad_outro.md"
            bad_md.write_text(
                """---
title: Free PDF Merger
preset: tool-replace
bgm: none
cta_mode: subscribe
---
## [HOOK]
### [SPLIT | id=S01 | duration_s=4.0]
Stop paying for PDF tools when this free tab merges files in two seconds.

## [CTA]
### [FACE | id=S02 | beat=OUTRO | duration_s=6.0]
Thanks for watching and don't forget to like and subscribe, see you in the next one, grab the free link in bio!
""",
                encoding="utf-8",
            )
            res = run_cli("cta_architect.py", ["--script", str(bad_md), "--json"])
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["audit"]["pass"])
            rules = {v["rule"] for v in data["audit"]["violations"]}
            self.assertIn("V02_BANNED_CTA_MODE", rules)
            self.assertIn("BANNED_EARLY_EXIT_PHRASE", rules)
            self.assertIn("SHORT_CTA_TIMING_WINDOW", rules)


class TestCrosspostPack(unittest.TestCase):
    def test_crosspost_from_bundled_short_script_json(self) -> None:
        ex = EXAMPLES_DIR / "short_tool_replace.md"
        res = run_cli("pipeline.py", ["crosspost", "--script", str(ex), "--json"])
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["format"], "short")
        self.assertIsNone(data["repurpose_note"])
        self.assertEqual(data["safe_zone"]["top_min_px"], 220)
        self.assertEqual(data["safe_zone"]["bottom_max_px"], 1455)
        self.assertEqual(data["safe_zone"]["right_max_px"], 948)
        self.assertEqual(set(data["platforms"].keys()), {"youtube_shorts", "instagram_reels", "tiktok"})
        self.assertEqual(len(data["platforms"]["youtube_shorts"]["hashtags"]), 3)
        self.assertLessEqual(len(data["platforms"]["youtube_shorts"]["title"]), 70)

    def test_crosspost_from_raw_topic_writes_markdown_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_md = Path(tmpdir) / "crosspost.md"
            res = run_cli(
                "crosspost_pack.py",
                ["--topic", "Free Browser Invoice Sorter", "--format", "short", "--out", str(out_md)],
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("## 1. Watermark-Free Master Export Checklist", txt)
            self.assertIn("## 2. YouTube Shorts", txt)
            self.assertIn("## 3. Instagram Reels", txt)
            self.assertIn("## 4. TikTok", txt)
            self.assertIn("3:4", txt)

    def test_crosspost_long_script_emits_repurpose_note(self) -> None:
        ex = EXAMPLES_DIR / "long_deep_tutorial.md"
        res = run_cli("crosspost_pack.py", ["--script", str(ex), "--json"])
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["format"], "long")
        self.assertIsNotNone(data["repurpose_note"])
        self.assertIn("repurpose", data["repurpose_note"])

    def test_crosspost_missing_inputs_exits_2(self) -> None:
        res = run_cli("crosspost_pack.py", [])
        self.assertEqual(res.returncode, 2)


class TestTeleprompterPacer(unittest.TestCase):
    def test_prompter_bundled_short_script_json_and_beat_wpm(self) -> None:
        ex = EXAMPLES_DIR / "short_tool_replace.md"
        res = run_cli("pipeline.py", ["prompter", str(ex), "--wpm", "205", "--format", "json"])
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["input_mode"], "directives")
        self.assertTrue(data["opening_launch"]["pass"])
        self.assertTrue(data["opening_launch"]["zero_greeting_pass"])
        self.assertEqual(data["opening_launch"]["start_ts"], "0:00.0")
        self.assertEqual(data["breath_check"]["flag_count"], 0)
        self.assertGreater(data["beat_wpm_targets"]["HOOK"]["target_wpm"], data["beat_wpm_targets"]["BODY"]["target_wpm"])
        self.assertGreater(data["estimated_runtime_s"], 10.0)
        all_annotated = " ".join(c["annotated_text"] for c in data["cues"])
        all_visual = " ".join(c["visual_cue"] for c in data["cues"])
        self.assertIn("[PAUSE 350ms]", all_annotated)
        self.assertIn("[BREATHE]", all_annotated)
        self.assertIn("[CUT", all_visual)
        self.assertIn("[ZOOM 115%]", all_visual)

    def test_prompter_raw_prose_markdown_and_you_vs_i_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            raw_md = Path(tmpdir) / "raw_draft.md"
            raw_md.write_text(
                "You spend two hours every Friday sorting your messy meeting receipts by hand.\n\n"
                "Drop those files into one free browser tab and watch your clean summary table appear in eighteen seconds.\n\n"
                "Check your total column once and save your whole afternoon.",
                encoding="utf-8",
            )
            out_md = Path(tmpdir) / "prompter.md"
            res = run_cli("teleprompter_pacer.py", [str(raw_md), "--wpm", "205", "--format", "md", "--out", str(out_md)])
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = out_md.read_text(encoding="utf-8")
            self.assertIn("# Studio Teleprompter & Breath-Cue Sheet", txt)
            self.assertIn("## Beat WPM Calibration", txt)
            self.assertIn("`0:00.0`", txt)
            self.assertIn("[PAUSE 350ms]", txt)
            self.assertIn("[BREATHE]", txt)
            self.assertIn("You vs I Opener Ratio", txt)
            self.assertIn("(`PASS`)", txt)

    def test_prompter_flags_opening_greeting_i_heavy_and_long_breath_run(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_md = Path(tmpdir) / "bad_pacing.md"
            bad_md.write_text(
                """---
title: Bad Teleprompter Draft
preset: tool-replace
---
## [HOOK]
### [FACE | id=S01]
Hey guys welcome back! I built my own workflow and I want to show my favorite setup.

## [BODY]
### [SCREEN | id=S02]
This single uninterrupted sentence keeps running on and on for twenty eight continuous spoken words without giving the speaker any natural clause boundary or pause to breathe cleanly.
""",
                encoding="utf-8",
            )
            res = run_cli("teleprompter_pacer.py", [str(bad_md), "--strict", "--json"])
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["pass"])
            self.assertFalse(data["opening_launch"]["zero_greeting_pass"])
            self.assertFalse(data["opener_you_vs_i"]["pass"])
            self.assertEqual(data["breath_check"]["flag_count"], 1)
            self.assertGreater(data["breath_check"]["longest_run_words"], 22)
            codes = {f["code"] for f in data["flags"]}
            self.assertIn("OPENING_GREETING_DETECTED", codes)
            self.assertIn("OPENER_I_HEAVY", codes)
            self.assertIn("LONG_BREATH_RUN", codes)
            self.assertIn("[! BREATH RUN", data["cues"][1]["annotated_text"])

    def test_prompter_html_output_self_contained_and_escaped(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            xss_md = Path(tmpdir) / "html_test.md"
            xss_md.write_text(
                """---
title: Clean <script>alert(1)</script> Workflow
preset: workflow-walkthrough
---
## [HOOK]
### [SPLIT | id=S01]
Your messy inbox clears in ten seconds with this free tab.

## [PAYOFF]
### [PROOF_CARD | id=S02 | sfx=pop]
You save four hours every single week without paid apps.
""",
                encoding="utf-8",
            )
            out_html = Path(tmpdir) / "prompter.html"
            res = run_cli("pipeline.py", ["prompter", str(xss_md), "--format", "html", "--out", str(out_html)])
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            doc = out_html.read_text(encoding="utf-8")
            self.assertIn("<!DOCTYPE html>", doc)
            self.assertIn("Play Scroll", doc)
            self.assertIn("Mirror", doc)
            self.assertIn("badge-pause", doc)
            self.assertIn("badge-zoom", doc)
            self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", doc)
            self.assertNotIn("<script>alert(1)</script>", doc)
            self.assertNotIn("https://", doc)

    def test_prompter_opening_delay_risk_flagged_under_strict(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            delay_md = Path(tmpdir) / "delay.md"
            delay_md.write_text(
                """---
title: Delayed Launch
preset: tool-replace
---
## [HOOK]
### [FACE | id=S01 | delay_ms=450]
Your calendar sorts itself in ten seconds.
""",
                encoding="utf-8",
            )
            res = run_cli("teleprompter_pacer.py", [str(delay_md), "--strict", "--json"])
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertFalse(data["opening_launch"]["estimated_ttfw_ok"])
            codes = {f["code"] for f in data["flags"]}
            self.assertIn("OPENING_LAUNCH_DELAY_RISK", codes)

    def test_prompter_missing_file_and_invalid_wpm_exit_2(self) -> None:
        res_missing = run_cli("teleprompter_pacer.py", ["nonexistent_script_123.md"])
        self.assertEqual(res_missing.returncode, 2)
        ex = EXAMPLES_DIR / "short_tool_replace.md"
        res_wpm = run_cli("teleprompter_pacer.py", [str(ex), "--wpm", "0"])
        self.assertEqual(res_wpm.returncode, 2)


if __name__ == "__main__":
    unittest.main()
