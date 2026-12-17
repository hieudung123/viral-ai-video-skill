#!/usr/bin/env python3
"""
Cold-Start Environment & Repository Health Checker (`doctor.py`) — Zero External Dependencies.

Verifies a fresh checkout of `viral-ai-video-skill` in one command:
  1. Python >= 3.10
  2. `ffmpeg` on PATH (warn if missing; needed for audio loudness & video QA)
  3. `node` & `npm` on PATH (warn if missing; needed for Remotion `library/`)
  4. `library/node_modules` installed (warn if missing; not fatal unless `--strict`)
  5. Every CLI in `scripts/*.py` responds cleanly to `--help` (exit 0)
  6. Live `scripts/full_check.py library/examples/long_deep_tutorial.md --strict` smoke check

Exit codes:
  0 = All required checks PASS (and 0 warnings under `--strict`)
  1 = One or more checks FAIL (or any WARN under `--strict`)
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parent


def _cmd_version(binary: str, args: list[str]) -> str | None:
    exe = shutil.which(binary)
    if not exe:
        return None
    try:
        proc = subprocess.run([exe, *args], capture_output=True, text=True, timeout=10, check=False)
        out = (proc.stdout or proc.stderr or "").strip().splitlines()
        return out[0].strip() if out else "available"
    except Exception:
        return "available"


def run_doctor(*, strict: bool = False) -> dict[str, Any]:
    checks: list[dict[str, Any]] = []

    # 1. Python >= 3.10
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    py_ok = sys.version_info >= (3, 10)
    checks.append(
        {
            "name": "python_version",
            "status": "PASS" if py_ok else "FAIL",
            "detail": f"Python {py_ver} ({'meets >= 3.10' if py_ok else 'requires Python >= 3.10'})",
        }
    )

    # 2. ffmpeg
    ff_ver = _cmd_version("ffmpeg", ["-version"])
    checks.append(
        {
            "name": "ffmpeg",
            "status": "PASS" if ff_ver else "WARN",
            "detail": ff_ver or "ffmpeg not found on PATH (needed for normalize_audio.py / prosody_check.py).",
        }
    )

    # 3. Node & npm
    node_ver = _cmd_version("node", ["--version"])
    npm_ver = _cmd_version("npm", ["--version"])
    node_ok = bool(node_ver and npm_ver)
    checks.append(
        {
            "name": "node_and_npm",
            "status": "PASS" if node_ok else "WARN",
            "detail": (
                f"node {node_ver}, npm {npm_ver}"
                if node_ok
                else "node/npm not found on PATH (needed for Remotion rendering in library/)."
            ),
        }
    )

    # 4. library/node_modules
    nm_dir = REPO_ROOT / "library" / "node_modules"
    nm_ok = nm_dir.exists() and nm_dir.is_dir()
    checks.append(
        {
            "name": "library_node_modules",
            "status": "PASS" if nm_ok else "WARN",
            "detail": (
                "library/node_modules installed."
                if nm_ok
                else "library/node_modules not installed yet (run `npm install --no-audit --no-fund` inside library/)."
            ),
        }
    )

    # 5. Every scripts/*.py CLI --help exit 0 (excluding test_cli.py & doctor.py itself)
    expected_cli_count = 31
    cli_scripts = sorted(
        p for p in SCRIPTS_DIR.glob("*.py")
        if p.name not in {"test_cli.py", "doctor.py", "__init__.py"}
    )
    failed_clis: list[str] = []
    for sp in cli_scripts:
        proc = subprocess.run(
            [sys.executable, str(sp), "--help"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        if proc.returncode != 0:
            failed_clis.append(f"{sp.name} (exit={proc.returncode})")
    count_ok = len(cli_scripts) == expected_cli_count
    suite_ok = not failed_clis and count_ok
    if failed_clis:
        detail = f"Failed CLI --help: {', '.join(failed_clis)}"
    elif not count_ok:
        detail = f"Expected {expected_cli_count} CLI scripts, found {len(cli_scripts)}."
    else:
        detail = f"{len(cli_scripts)}/{expected_cli_count} CLI scripts returned exit 0 on --help."
    checks.append(
        {
            "name": "cli_help_suite",
            "status": "PASS" if suite_ok else "FAIL",
            "checked_count": len(cli_scripts),
            "expected_count": expected_cli_count,
            "detail": detail,
        }
    )

    # 6. Live full_check.py smoke test on bundled Long-Form example
    long_ex = REPO_ROOT / "library" / "examples" / "long_deep_tutorial.md"
    full_check_py = SCRIPTS_DIR / "full_check.py"
    if not long_ex.exists() or not full_check_py.exists():
        checks.append(
            {
                "name": "full_check_smoke",
                "status": "FAIL",
                "detail": "Missing scripts/full_check.py or library/examples/long_deep_tutorial.md.",
            }
        )
    else:
        proc = subprocess.run(
            [sys.executable, str(full_check_py), str(long_ex), "--strict", "--json"],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        if proc.returncode == 0:
            try:
                fc = json.loads(proc.stdout)
                detail = f"full_check.py --strict PASS ({fc.get('unified_score')}/100) on long_deep_tutorial.md."
            except Exception:
                detail = "full_check.py --strict PASS on long_deep_tutorial.md."
            checks.append({"name": "full_check_smoke", "status": "PASS", "detail": detail})
        else:
            checks.append(
                {
                    "name": "full_check_smoke",
                    "status": "FAIL",
                    "detail": f"full_check.py --strict failed (exit={proc.returncode}).",
                }
            )

    fail_count = sum(1 for c in checks if c["status"] == "FAIL")
    warn_count = sum(1 for c in checks if c["status"] == "WARN")
    pass_count = sum(1 for c in checks if c["status"] == "PASS")
    overall_ok = fail_count == 0 and (not strict or warn_count == 0)

    return {
        "repo_root": str(REPO_ROOT),
        "strict": strict,
        "pass": overall_ok,
        "summary": {
            "pass": pass_count,
            "warn": warn_count,
            "fail": fail_count,
            "total": len(checks),
        },
        "checks": checks,
    }


def print_human(report: dict[str, Any]) -> None:
    status = "HEALTHY" if report["pass"] else "ISSUES FOUND"
    s = report["summary"]
    print(f"=== Viral AI Video Skill Doctor [{status}] ({s['pass']} PASS | {s['warn']} WARN | {s['fail']} FAIL) ===")
    for c in report["checks"]:
        print(f"  [{c['status']}] {c['name']}: {c['detail']}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Cold-start environment & CLI health checker for viral-ai-video-skill."
    )
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any WARN or FAIL check occurs")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON health report")
    args = parser.parse_args()

    report = run_doctor(strict=args.strict)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_human(report)

    return 0 if report["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
