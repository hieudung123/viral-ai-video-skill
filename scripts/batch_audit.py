#!/usr/bin/env python3
"""
Batch Pre-Flight & Idea-Bank Auditor (Zero External Dependencies).

Audits either:
  - `--scripts-dir <dir>` : Recursively discovers `*.md` scripts, runs the 4-Gate
    Viral Pre-Flight Filter (`preflight_audit.py`), and prints a ranked Markdown
    or `--json` table with PASS/FAIL status, score, failed gates, and warnings.
  - `--ideas-json <file>` : Loads a JSON array (or `{"ideas": [...]}`) with UTF-8
    BOM safety, runs `idea_scorer.py` across every idea, ranks by `(score,
    Suite 5 multiplier)`, and prints a summary + failing gates/verdicts.

Exit codes:
  0 = All audited items passed (`>= --min-score`, zero hard-gate fails, and
      zero warnings when `--strict` is set)
  1 = One or more items failed
  2 = Invalid arguments, missing path, or empty input
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

# Ensure sibling scripts are importable regardless of current working directory
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from idea_scorer import score_idea  # noqa: E402
from preflight_audit import audit_script  # noqa: E402


def audit_scripts_dir(scripts_dir: Path, min_score: int, strict: bool) -> dict[str, Any]:
    md_files = sorted(scripts_dir.rglob("*.md"))
    items: list[dict[str, Any]] = []

    for md_path in md_files:
        res = audit_script(md_path, timing_path=None)
        failed_gates = [name for name, g in res["gates"].items() if not g["pass"]]
        warnings = res.get("warnings", [])
        passed = (
            bool(res["hard_gates_passed"])
            and int(res["score"]) >= min_score
            and (not strict or len(warnings) == 0)
        )
        rel_name = str(md_path.relative_to(scripts_dir)).replace("\\", "/")
        items.append(
            {
                "file": rel_name,
                "title": res.get("title", ""),
                "preset": res.get("preset", ""),
                "format": res.get("format", ""),
                "score": int(res["score"]),
                "hard_gates_passed": bool(res["hard_gates_passed"]),
                "failed_gates": failed_gates,
                "warning_count": len(warnings),
                "warnings": warnings,
                "bgm_mode": res.get("metrics", {}).get("bgm_mode", ""),
                "cta_mode": res.get("metrics", {}).get("cta_mode", ""),
                "pass": passed,
            }
        )

    items.sort(key=lambda r: (r["pass"], r["score"], -r["warning_count"]), reverse=True)
    passed_count = sum(1 for it in items if it["pass"])
    failed_count = len(items) - passed_count
    avg_score = round(sum(it["score"] for it in items) / len(items), 1) if items else 0.0

    return {
        "mode": "scripts-dir",
        "source": str(scripts_dir),
        "min_score": min_score,
        "strict": strict,
        "summary": {
            "total": len(items),
            "passed": passed_count,
            "failed": failed_count,
            "avg_score": avg_score,
        },
        "all_passed": len(items) > 0 and failed_count == 0,
        "items": items,
    }


def audit_ideas_json(ideas_path: Path, min_score: int, strict: bool) -> dict[str, Any]:
    raw = json.loads(ideas_path.read_text(encoding="utf-8-sig"))
    raw_ideas = raw if isinstance(raw, list) else raw.get("ideas", [])
    items: list[dict[str, Any]] = []

    for idx, idea in enumerate(raw_ideas, 1):
        res = score_idea(idea)
        idea_id = str(idea.get("id") or f"IDEA-{idx:02d}")
        warnings = res.get("warnings", [])
        jargon_hits = res.get("jargon_hits", [])
        fail_reasons: list[str] = []
        if int(res["score"]) < min_score:
            fail_reasons.append(f"score<{min_score}")
        if res["cluster"] == "promo_event":
            fail_reasons.append("promo_event")
        if jargon_hits:
            fail_reasons.append(f"jargon({','.join(jargon_hits)})")
        if strict and warnings:
            fail_reasons.append(f"warnings({len(warnings)})")
        passed = len(fail_reasons) == 0

        items.append(
            {
                "id": idea_id,
                "title": res.get("title", ""),
                "format": res.get("format", ""),
                "cluster": res.get("cluster", ""),
                "cluster_multiplier": float(res.get("cluster_multiplier", 1.0)),
                "recommended_preset": res.get("recommended_preset", ""),
                "score": int(res["score"]),
                "verdict": res.get("verdict", ""),
                "hook_word_count": int(res.get("hook_word_count", 0)),
                "jargon_hits": jargon_hits,
                "warnings": warnings,
                "fail_reasons": fail_reasons,
                "pass": passed,
            }
        )

    items.sort(key=lambda r: (r["score"], r["cluster_multiplier"]), reverse=True)
    passed_count = sum(1 for it in items if it["pass"])
    failed_count = len(items) - passed_count
    avg_score = round(sum(it["score"] for it in items) / len(items), 1) if items else 0.0

    return {
        "mode": "ideas-json",
        "source": str(ideas_path),
        "min_score": min_score,
        "strict": strict,
        "summary": {
            "total": len(items),
            "passed": passed_count,
            "failed": failed_count,
            "avg_score": avg_score,
        },
        "all_passed": len(items) > 0 and failed_count == 0,
        "items": items,
    }


def render_markdown(report: dict[str, Any]) -> str:
    s = report["summary"]
    status = "PASS" if report["all_passed"] else "FAIL"
    lines = [
        f"# Batch Audit Report (`{report['mode']}` — {status})",
        "",
        f"- **Total:** `{s['total']}` | **Passed:** `{s['passed']}` | **Failed:** `{s['failed']}` | **Avg Score:** `{s['avg_score']}/100`",
        f"- **Thresholds:** `min_score >= {report['min_score']}` | `strict = {report['strict']}`",
        "",
    ]

    if report["mode"] == "scripts-dir":
        lines.append("| Status | Score | File | Preset | BGM Mode | Failed Gates / Warnings |")
        lines.append("|---|---:|---|---|---|---|")
        for it in report["items"]:
            st = "PASS" if it["pass"] else "FAIL"
            issues = ", ".join(it["failed_gates"]) if it["failed_gates"] else (
                f"{it['warning_count']} warn(s)" if it["warning_count"] else "None"
            )
            lines.append(
                f"| **{st}** | `{it['score']}` | `{it['file']}` | `{it['preset']}` | `{it['bgm_mode']}` | {issues} |"
            )
    else:
        lines.append("| Status | Score | Mult | ID | Cluster | Verdict | Issues |")
        lines.append("|---|---:|---:|---|---|---|---|")
        for it in report["items"]:
            st = "PASS" if it["pass"] else "FAIL"
            issues = ", ".join(it["fail_reasons"]) if it["fail_reasons"] else "None"
            lines.append(
                f"| **{st}** | `{it['score']}` | `{it['cluster_multiplier']:.2f}x` | `{it['id']}` | `{it['cluster']}` | `{it['verdict']}` | {issues} |"
            )

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Batch-audit a directory of script.md files or an ideas JSON bank."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--scripts-dir", type=Path, help="Directory of script.md files to audit recursively")
    group.add_argument("--ideas-json", type=Path, help="Path to ideas JSON file (array or {'ideas': [...]})")
    parser.add_argument("--min-score", type=int, default=75, help="Minimum passing score (default: 75)")
    parser.add_argument("--strict", action="store_true", help="Fail on any soft warnings as well as hard gates")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    parser.add_argument("--out", type=Path, default=None, help="Optional file path to write Markdown or JSON output")
    args = parser.parse_args()

    if args.scripts_dir is not None:
        if not args.scripts_dir.exists() or not args.scripts_dir.is_dir():
            print(f"Error: scripts directory not found: {args.scripts_dir}", file=sys.stderr)
            return 2
        report = audit_scripts_dir(args.scripts_dir, args.min_score, args.strict)
    else:
        if not args.ideas_json.exists() or not args.ideas_json.is_file():
            print(f"Error: ideas JSON file not found: {args.ideas_json}", file=sys.stderr)
            return 2
        try:
            report = audit_ideas_json(args.ideas_json, args.min_score, args.strict)
        except json.JSONDecodeError as exc:
            print(f"Error: invalid JSON in {args.ideas_json}: {exc}", file=sys.stderr)
            return 2

    if report["summary"]["total"] == 0:
        print("Error: no items found to audit.", file=sys.stderr)
        return 2

    rendered = json.dumps(report, indent=2) if args.json else render_markdown(report)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="" if rendered.endswith("\n") else "\n")

    return 0 if report["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
