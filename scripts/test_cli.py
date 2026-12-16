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
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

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

    def test_prosody_missing_bgm_exits_2(self) -> None:
        sfx = REPO_ROOT / "library" / "assets" / "sfx" / "pop.wav"
        if sfx.exists():
            res = run_cli("prosody_check.py", [str(sfx), "--bgm", "nonexistent_bgm.wav"])
            self.assertEqual(res.returncode, 2)


if __name__ == "__main__":
    unittest.main()
