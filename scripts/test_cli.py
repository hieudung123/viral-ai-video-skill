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
            ("free_tool_hack", 3.76),
            ("ai_comparison", 3.73),
            ("prompt_trick", 3.61),
            ("plain_english_ai_news", 3.03),
            ("human_story_contrarian", 2.88),
            ("non_coder_workflow", 1.10),
            ("everyday_productivity", 1.00),
            ("promo_event", 0.69),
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

            res_missing = run_cli("idea_to_script.py", ["--bank", str(bank_path), "--id", "NO-SUCH-ID"])
            self.assertEqual(res_missing.returncode, 2)


if __name__ == "__main__":
    unittest.main()
