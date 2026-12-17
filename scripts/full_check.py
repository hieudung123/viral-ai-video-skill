#!/usr/bin/env python3
"""
Unified Launch Readiness Gatekeeper (Zero External Dependencies).

Runs all core pre-publish checks in a single command on a `script.md`
(plus optional `--timing` JSON and `--safe-zone` Remotion `timeline.json`):
  1. Pre-Flight 4-Gate + Storytelling Craft (`S01`-`S03`) via `preflight_audit.py`
  2. Packaging (`CCN + Confirm-the-Click`) via `packaging_scorer.py`
  3. Retention & Shareability Diagnostic via `retention_diagnose.py`
  4. Optional Cross-Platform Safe-Zone Audit via `safe_zone_check.py`

Outputs a unified 100-point Launch Readiness Report Card (`--json` or human table).

Exit codes:
  0 = Launch Ready (all hard checks pass, unified score >= --min-score, and 0 warnings under --strict)
  1 = Not Ready (hard gate fail, retention risk zone, safe-zone violation, below --min-score, or strict warning)
  2 = Missing file, invalid JSON, or invalid arguments
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from authenticity_audit import audit_authenticity  # noqa: E402
from packaging_scorer import score_packaging  # noqa: E402
from preflight_audit import audit_script, parse_frontmatter, parse_shots  # noqa: E402
from retention_diagnose import diagnose_script  # noqa: E402
from safe_zone_check import audit_timeline  # noqa: E402


def _extract_packaging_inputs(
    script_path: Path,
    title_override: str | None,
    hook_override: str | None,
    overlay_override: str | None,
) -> tuple[str, str, str]:
    raw = script_path.read_text(encoding="utf-8")
    config, body = parse_frontmatter(raw)
    shots = parse_shots(body)

    title = (title_override or str(config.get("title") or "")).strip()
    first_shot = shots[0] if shots else {}
    hook = (hook_override or str(first_shot.get("narration") or "")).strip()

    if overlay_override is not None:
        overlay = overlay_override.strip()
    else:
        props = first_shot.get("props") or {}
        overlay = str(
            config.get("hook_overlay")
            or props.get("overlay")
            or props.get("text")
            or ""
        ).strip()
    return title, hook, overlay


def _compute_retention_pillar_score(ret_report: dict[str, Any]) -> int:
    base = int(ret_report.get("share_save_score", 0))
    risks = int(ret_report.get("risk_zone_count", 0))
    if risks == 0:
        return min(100, base + 25)
    return max(0, base - 25 * risks)


def _compute_safe_zone_pillar_score(sz_report: dict[str, Any]) -> int:
    violations = len(sz_report.get("violations") or [])
    warnings = len(sz_report.get("warnings") or [])
    if violations > 0:
        return max(0, 100 - 35 * violations)
    if warnings > 0:
        return max(70, 100 - 10 * warnings)
    return 100


def run_full_check(
    script_path: Path,
    *,
    timing_data: dict[str, Any] | None = None,
    title_override: str | None = None,
    hook_override: str | None = None,
    overlay_override: str | None = None,
    timeline_data: dict[str, Any] | None = None,
    platform: str = "all",
    min_score: int = 75,
    strict: bool = False,
) -> dict[str, Any]:
    preflight = audit_script(script_path, timing_data)
    retention = diagnose_script(script_path, timing_data)
    authenticity = audit_authenticity(script_path, min_score=75, strict=False)

    title, hook, overlay = _extract_packaging_inputs(
        script_path, title_override, hook_override, overlay_override
    )
    packaging = score_packaging(
        {"id": "SCRIPT", "title": title, "hook": hook, "overlay": overlay}
    )

    safe_zone: dict[str, Any] | None = None
    if timeline_data is not None:
        safe_zone = audit_timeline(timeline_data, platform=platform)

    pf_score = int(preflight.get("score", 0))
    pkg_score = int(packaging.get("score", 0))
    ret_score = _compute_retention_pillar_score(retention)
    auth_score = int(authenticity.get("authenticity_score", 0))

    if safe_zone is not None:
        sz_score = _compute_safe_zone_pillar_score(safe_zone)
        unified_score = round(
            pf_score * 0.30
            + pkg_score * 0.20
            + ret_score * 0.20
            + auth_score * 0.15
            + sz_score * 0.15
        )
    else:
        sz_score = None
        unified_score = round(
            pf_score * 0.35 + pkg_score * 0.25 + ret_score * 0.20 + auth_score * 0.20
        )

    hard_failures: list[str] = []
    if not preflight.get("hard_gates_passed"):
        hard_failures.append("Pre-Flight hard gates failed.")
    if retention.get("risk_zone_count", 0) > 0:
        hard_failures.append(f"Retention diagnostic found {retention['risk_zone_count']} risk zone(s).")
    if authenticity.get("cliche_count", 0) > 0:
        hard_failures.append(
            f"Anti-Slop Authenticity detected {authenticity['cliche_count']} AI-slop cliché(s)."
        )
    if safe_zone is not None and not safe_zone.get("pass"):
        hard_failures.append(
            f"Safe-Zone audit found {len(safe_zone.get('violations') or [])} violation(s)."
        )
    if unified_score < min_score:
        hard_failures.append(f"Unified Launch Readiness Score {unified_score} < min-score {min_score}.")

    advisories: list[str] = []
    advisories.extend(f"[preflight] {w}" for w in (preflight.get("warnings") or []))
    advisories.extend(f"[packaging] {w}" for w in (packaging.get("warnings") or []))
    advisories.extend(f"[retention] {r}" for r in (retention.get("recommendations") or []))
    advisories.extend(f"[anti-slop] {w}" for w in (authenticity.get("warnings") or []))
    if safe_zone is not None:
        for w in safe_zone.get("warnings") or []:
            msg = w.get("detail") if isinstance(w, dict) else str(w)
            advisories.append(f"[safe-zone] {msg}")

    passed = len(hard_failures) == 0 and (not strict or len(advisories) == 0)

    pillars: dict[str, Any] = {
        "preflight": {
            "score": pf_score,
            "pass": bool(preflight.get("hard_gates_passed")),
            "warnings": len(preflight.get("warnings") or []),
        },
        "packaging": {
            "score": pkg_score,
            "pass": pkg_score >= 70,
            "warnings": len(packaging.get("warnings") or []),
        },
        "retention": {
            "score": ret_score,
            "pass": bool(retention.get("pass")),
            "risk_zones": int(retention.get("risk_zone_count", 0)),
            "share_save_score": int(retention.get("share_save_score", 0)),
        },
        "authenticity": {
            "score": auth_score,
            "pass": bool(authenticity.get("pass")),
            "cliches": int(authenticity.get("cliche_count", 0)),
            "warnings": len(authenticity.get("warnings") or []),
        },
    }
    if safe_zone is not None:
        pillars["safe_zone"] = {
            "score": sz_score,
            "pass": bool(safe_zone.get("pass")),
            "violations": len(safe_zone.get("violations") or []),
            "warnings": len(safe_zone.get("warnings") or []),
            "platform": platform,
        }

    return {
        "script": str(script_path),
        "title": title,
        "format": preflight.get("format", "short-9x16"),
        "preset": preflight.get("preset", ""),
        "unified_score": unified_score,
        "min_score": min_score,
        "strict": strict,
        "pass": passed,
        "hard_failures": hard_failures,
        "advisories": advisories,
        "pillars": pillars,
        "details": {
            "preflight": preflight,
            "packaging": packaging,
            "retention": retention,
            "authenticity": authenticity,
            "safe_zone": safe_zone,
        },
    }


def print_human(report: dict[str, Any]) -> None:
    status = "LAUNCH READY" if report["pass"] else "NOT READY"
    print(f"=== Launch Readiness Report Card [{status}] ({report['unified_score']}/100) ===")
    print(f"Script : {report['script']} ({report['preset']} | {report['format']})")
    print(f"Title  : {report['title']}")
    print("\nPillar Breakdown:")
    p = report["pillars"]
    print(
        f"  [{'PASS' if p['preflight']['pass'] else 'FAIL'}] Pre-Flight (4-Gate + S01-S03): "
        f"{p['preflight']['score']}/100 (warnings={p['preflight']['warnings']})"
    )
    print(
        f"  [{'PASS' if p['packaging']['pass'] else 'FAIL'}] Packaging (CCN + Confirm-Click): "
        f"{p['packaging']['score']}/100 (warnings={p['packaging']['warnings']})"
    )
    print(
        f"  [{'PASS' if p['retention']['pass'] else 'FAIL'}] Retention & Shareability: "
        f"{p['retention']['score']}/100 (risk_zones={p['retention']['risk_zones']}, "
        f"share_save={p['retention']['share_save_score']}/100)"
    )
    print(
        f"  [{'PASS' if p['authenticity']['pass'] else 'FAIL'}] Anti-Slop Authenticity: "
        f"{p['authenticity']['score']}/100 (cliches={p['authenticity']['cliches']}, "
        f"warnings={p['authenticity']['warnings']})"
    )
    if "safe_zone" in p:
        sz = p["safe_zone"]
        print(
            f"  [{'PASS' if sz['pass'] else 'FAIL'}] Safe-Zone ({sz['platform']}): "
            f"{sz['score']}/100 (violations={sz['violations']}, warnings={sz['warnings']})"
        )

    if report["hard_failures"]:
        print("\nHard Failures:")
        for f in report["hard_failures"]:
            print(f"  [FAIL] {f}")
    if report["advisories"]:
        print("\nAdvisories / Warnings:")
        for a in report["advisories"]:
            print(f"  - {a}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Unified 100-point Launch Readiness Gatekeeper (Pre-Flight + Packaging + Retention + optional Safe-Zone)."
    )
    parser.add_argument("script", type=Path, help="Path to script.md")
    parser.add_argument("--timing", type=Path, default=None, help="Optional audio_timing.json")
    parser.add_argument("--title", default=None, help="Optional title override (defaults to script frontmatter title)")
    parser.add_argument("--hook", default=None, help="Optional opening hook override (defaults to Shot 1 narration)")
    parser.add_argument("--overlay", default=None, help="Optional opening overlay text override")
    parser.add_argument("--safe-zone", type=Path, default=None, dest="safe_zone", help="Optional Remotion timeline.json for safe-zone check")
    parser.add_argument("--platform", choices=("all", "shorts", "reels", "tiktok"), default="all", help="Target platform for --safe-zone")
    parser.add_argument("--min-score", type=int, default=75, help="Minimum unified Launch Readiness Score (default: 75)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any advisory/warning exists across any pillar")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    args = parser.parse_args()

    if not args.script.exists():
        print(f"ERROR: Script not found: {args.script}", file=sys.stderr)
        return 2

    timing_data = None
    if args.timing is not None:
        if not args.timing.exists():
            print(f"ERROR: Timing file not found: {args.timing}", file=sys.stderr)
            return 2
        try:
            timing_data = json.loads(args.timing.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"ERROR: Failed to parse timing JSON: {exc}", file=sys.stderr)
            return 2

    timeline_data = None
    if args.safe_zone is not None:
        if not args.safe_zone.exists():
            print(f"ERROR: Timeline file not found: {args.safe_zone}", file=sys.stderr)
            return 2
        try:
            timeline_data = json.loads(args.safe_zone.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"ERROR: Failed to parse timeline JSON: {exc}", file=sys.stderr)
            return 2

    report = run_full_check(
        args.script,
        timing_data=timing_data,
        title_override=args.title,
        hook_override=args.hook,
        overlay_override=args.overlay,
        timeline_data=timeline_data,
        platform=args.platform,
        min_score=args.min_score,
        strict=args.strict,
    )

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_human(report)

    return 0 if report["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
