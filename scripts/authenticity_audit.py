#!/usr/bin/env python3
"""
Zero-Dependency Anti-Slop Human Authenticity Auditor (`authenticity_audit.py`).

Scans any `script.md` for:
  1. Telltale AI-slop clichés ("delve", "game-changer", "revolutionize",
     "in today's fast-paced world", "unlock the power", "on autopilot",
     "tapestry", "elevate your", "in a world where", "seamless synergy")
     and suggests plain-English human rewrites.
  2. Concrete Human Specificity ("Artifacts of Reality"):
     - Quantified numbers, costs, or time deltas
     - Visual proof / receipt shot types (`SCREEN`, `PROOF_CARD`, `LIVE_BROWSER`, `SOURCE_CITATION`, etc.)
     - Lived-test / honest caveat cues ("actually", "tested", "without", "real", "but", "messy")

Computes an Authenticity Score (`0-100`).

Exit codes:
  0 = Clean (0 clichés, score >= --min-score, and 0 warnings under --strict)
  1 = Failed (cliché detected, score < --min-score, or strict warning)
  2 = Missing file or invalid arguments
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from preflight_audit import PROOF_SHOT_TYPES, parse_frontmatter, parse_shots  # noqa: E402

SLOP_CLICHES: list[tuple[str, re.Pattern[str], str]] = [
    ("delve", re.compile(r"\bdelve(?:\s+into)?\b", re.IGNORECASE), "Replace with 'look at', 'open', or 'test'."),
    ("game-changer", re.compile(r"\bgame[-\s]?changer\b", re.IGNORECASE), "Replace with a measurable result (e.g., 'saves 40 minutes a week')."),
    ("revolutionize", re.compile(r"\brevolutioniz(?:e|es|ed|ing)\b", re.IGNORECASE), "Replace with 'replaces' or 'cuts in half'."),
    ("in today's fast-paced world", re.compile(r"\bin\s+today'?s\s+fast[-\s]?paced\s+world\b", re.IGNORECASE), "Delete completely and open directly on the viewer's real problem."),
    ("unlock the power", re.compile(r"\bunlock\s+the\s+(?:full\s+)?power(?:\s+of)?\b", re.IGNORECASE), "Replace with 'use' or 'turn on'."),
    ("on autopilot", re.compile(r"\bon\s+autopilot\b", re.IGNORECASE), "Replace with 'automatically' or 'in one click'."),
    ("tapestry", re.compile(r"\btapestry\b", re.IGNORECASE), "Replace with 'mix', 'list', or plain concrete nouns."),
    ("elevate your", re.compile(r"\belevate\s+your\b", re.IGNORECASE), "Replace with 'speed up your' or 'clean up your'."),
    ("in a world where", re.compile(r"\bin\s+a\s+world\s+where\b", re.IGNORECASE), "Cut the movie-trailer opening; start with Frame-0 proof."),
    ("seamless synergy", re.compile(r"\bseamless\s+synergy\b", re.IGNORECASE), "Replace with 'works cleanly together' or 'one tab'."),
]

QUANTIFIED_RE = re.compile(
    r"(?:\$\d+|\d+%|\b\d+(?:\.\d+)?\s*(?:sec|seconds?|min|minutes?|hrs?|hours?|days?|weeks?|months?|apps?|tools?|lines?|steps?|pages?|x)\b|"
    r"\b(?:two|three|four|five|ten|fifteen|eighteen|twenty|thirty|forty|fifty|sixty)\s+(?:seconds?|minutes?|hours?|apps?|tools?|lines?|steps?|dollars?|bucks?)\b)",
    re.IGNORECASE,
)

CAVEAT_REALITY_RE = re.compile(
    r"\b(?:tested|actually|without|instead|messy|real|live|manual|zero\s+paid|no\s+paid|but|however|failed|caveat|honest|free\s+browser)\b",
    re.IGNORECASE,
)

EXTRA_RECEIPT_SHOTS = {
    "LIVE_BROWSER",
    "SOURCE_CITATION",
    "BEFORE_AFTER_WIPE",
    "SPLIT_COMPARISON",
    "CHECKLIST_RECEIPT",
    "NOTIFICATION_TOAST",
    "QUOTE_PROOF",
    "PROMPT_COPY",
    "NUMBER_COUNTER",
    "TIMER_COUNTDOWN",
}


def audit_authenticity(script_path: Path, *, min_score: int = 75, strict: bool = False) -> dict[str, Any]:
    raw_md = script_path.read_text(encoding="utf-8")
    config, body = parse_frontmatter(raw_md)
    shots = parse_shots(body)

    title = str(config.get("title") or "").strip()
    narration_all = "\n".join(str(s.get("narration") or "") for s in shots).strip()
    raw_prose_mode = not bool(narration_all)
    if raw_prose_mode:
        narration_all = body.strip()
    full_text = f"{title}\n{narration_all}".strip()

    cliche_hits: list[dict[str, str]] = []
    for label, pat, rewrite in SLOP_CLICHES:
        if pat.search(full_text):
            cliche_hits.append({"cliche": label, "rewrite": rewrite})

    quant_matches = sorted({m.group(0).strip() for m in QUANTIFIED_RE.finditer(full_text)})
    caveat_matches = sorted({m.group(0).strip().lower() for m in CAVEAT_REALITY_RE.finditer(full_text)})
    proof_shots = [
        s["id"]
        for s in shots
        if s["type"].upper() in PROOF_SHOT_TYPES or s["type"].upper() in EXTRA_RECEIPT_SHOTS
    ]

    score = 70
    warnings: list[str] = []

    if quant_matches:
        score += 10
    else:
        warnings.append("Missing quantified specificity (add exact time, cost, or step counts e.g. '18 sec' or '$0/mo').")

    if proof_shots:
        score += 10
    else:
        warnings.append("No visual proof / receipt shot detected (add SCREEN, PROOF_CARD, LIVE_BROWSER, or SOURCE_CITATION).")

    if caveat_matches:
        score += 10
    else:
        warnings.append("Missing lived-test or honest caveat cue (add concrete human friction like 'messy', 'tested', or 'without paid apps').")

    score = max(0, min(100, score - 18 * len(cliche_hits)))

    passed = (
        len(cliche_hits) == 0
        and score >= min_score
        and (not strict or len(warnings) == 0)
    )

    return {
        "script": str(script_path),
        "title": title,
        "authenticity_score": score,
        "min_score": min_score,
        "strict": strict,
        "pass": passed,
        "cliche_count": len(cliche_hits),
        "cliche_hits": cliche_hits,
        "specificity": {
            "quantified_cues": quant_matches[:8],
            "proof_receipt_shots": proof_shots[:8],
            "lived_reality_cues": caveat_matches[:8],
        },
        "warnings": warnings,
    }


def print_human(report: dict[str, Any]) -> None:
    status = "AUTHENTIC PASS" if report["pass"] else "SLOP RISK / FAIL"
    print(f"=== Anti-Slop Human Authenticity Audit [{status}] ({report['authenticity_score']}/100) ===")
    print(f"Script : {report['script']}")
    print(f"Title  : {report['title']}")
    sp = report["specificity"]
    print(
        f"Signals: Quantified={len(sp['quantified_cues'])} | "
        f"Proof Shots={len(sp['proof_receipt_shots'])} | "
        f"Reality Cues={len(sp['lived_reality_cues'])} | "
        f"AI Clichés={report['cliche_count']}"
    )
    if report["cliche_hits"]:
        print("\nDetected AI-Slop Clichés & Plain-English Rewrites:")
        for hit in report["cliche_hits"]:
            print(f"  [CLICHE] '{hit['cliche']}' -> {hit['rewrite']}")
    if report["warnings"]:
        print("\nSpecificity Advisories:")
        for w in report["warnings"]:
            print(f"  - {w}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit script.md for AI-slop clichés and verify concrete human specificity & proof receipts."
    )
    parser.add_argument("script", type=Path, help="Path to script.md")
    parser.add_argument("--min-score", type=int, default=75, help="Minimum Authenticity Score (default: 75)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any specificity warning exists")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON output")
    args = parser.parse_args()

    if not args.script.exists():
        print(f"ERROR: Script not found: {args.script}", file=sys.stderr)
        return 2

    report = audit_authenticity(args.script, min_score=args.min_score, strict=args.strict)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_human(report)

    return 0 if report["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
