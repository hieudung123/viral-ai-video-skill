#!/usr/bin/env python3
"""
Retention-Drop & Share/Save Utility Diagnostic CLI (Zero External Dependencies).

Scans any `script.md` (+ optional `--timing <audio_timing.json>`) shot-by-shot to detect:
  1. Flat Retention-Drop Spans: continuous stretches > 12s (Shorts) or > 45s (Longs)
     without a shot change, causal "But / Therefore" turn, or visual proof shot.
  2. Missing Mid-Video Re-Hook: checks the 35%-55% (Shorts) or 35%-70% (Longs) window
     for a curiosity pivot or visual proof reset (+8.7 pp empirical Short lift).
  3. Share/Save Utility Readiness (0-100): scores Altruistic Utility, Social Currency,
     Relatable Validation, and Bookmarkable Checklist triggers with concrete fix hints.

Exit codes:
  0 = Clean (no flat-span risk zones, mid-video re-hook present, utility score >= 60)
  1 = Retention risk zones detected or low utility score (or warnings under `--strict`)
  2 = Missing file, parse error, or invalid arguments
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

from preflight_audit import (  # noqa: E402
    PROOF_SHOT_TYPES,
    estimate_timings,
    parse_frontmatter,
    parse_shots,
)

CAUSAL_RE = re.compile(
    r"\b(?:but|however|instead|so|because|therefore|until|except|yet|unless|while|when)\b|\bturns\s+out\b",
    re.IGNORECASE,
)
REHOOK_CUE_RE = re.compile(
    r"\b(?:but|instead|however|wait|twist|secret|better|here's|here\s+is|watch|now|step|rule|mistake|trap|actually|next|yet)\b",
    re.IGNORECASE,
)

SHARE_SAVE_PATTERNS: dict[str, tuple[str, re.Pattern[str]]] = {
    "altruistic_utility": (
        "Altruistic Utility (time/money-saving free shortcut)",
        re.compile(r"\b(?:free|save|saved|saving|replace|replaces|\$\d+|minutes|seconds|hours|shortcut|faster|zero\s+cost)\b", re.IGNORECASE),
    ),
    "social_currency": (
        "Social Currency (sharp insight, comparison, or myth-bust)",
        re.compile(r"\b(?:mistake|myth|wrong|beats|versus|vs\.?|actually|most\s+people|hidden|secret|default|instead)\b", re.IGNORECASE),
    ),
    "relatable_validation": (
        "Relatable Validation (viewer-centric lived frustration)",
        re.compile(r"\b(?:you|your|you're|messy|manual|manually|friday|inbox|meeting|notes|pdf|boring|robotic|generic)\b", re.IGNORECASE),
    ),
    "bookmark_checklist": (
        "Bookmarkable Checklist / Copyable Prompt (Save trigger)",
        re.compile(r"\b(?:step\s*\d|checklist|template|prompt|copy|paste|line|comment|link|pinned|guide|sheet|blueprint|3-step|three-step)\b", re.IGNORECASE),
    ),
}


def diagnose_script(script_path: Path, timing_path: Path | None = None) -> dict[str, Any]:
    raw_text = script_path.read_text(encoding="utf-8-sig")
    config, body = parse_frontmatter(raw_text)
    shots = parse_shots(body)
    if not shots:
        raise ValueError(f"No shot directives (### [TYPE]) found in {script_path}")

    timing_data = None
    if timing_path and timing_path.exists():
        timing_data = json.loads(timing_path.read_text(encoding="utf-8-sig"))

    preset = str(config.get("preset", "tool-replace")).lower()
    is_long = preset in {"deep-tutorial-16x9", "long-16x9"}
    target_wpm = float(config.get("target_wpm", 185 if is_long else 174))
    shots, total_s, _ = estimate_timings(shots, target_wpm, timing_data)

    flat_limit_s = 45.0 if is_long else 12.0
    risk_zones: list[dict[str, Any]] = []
    recommendations: list[str] = []

    # 1. Single-shot & contiguous flat-span scan
    run_start_s: float | None = None
    run_shot_ids: list[str] = []
    run_dur_s = 0.0

    def _flush_flat_run() -> None:
        nonlocal run_start_s, run_shot_ids, run_dur_s
        if run_start_s is not None and run_dur_s > flat_limit_s:
            risk_zones.append(
                {
                    "type": "flat_span",
                    "start_s": round(run_start_s, 2),
                    "end_s": round(run_start_s + run_dur_s, 2),
                    "duration_s": round(run_dur_s, 2),
                    "shots": list(run_shot_ids),
                    "detail": (
                        f"Flat span of {round(run_dur_s, 1)}s (> {flat_limit_s:.0f}s limit) across "
                        f"{', '.join(run_shot_ids)} with no visual proof shot or causal turn."
                    ),
                }
            )
            recommendations.append(
                f"Break up flat span at {round(run_start_s, 1)}s-{round(run_start_s + run_dur_s, 1)}s "
                f"({', '.join(run_shot_ids)}) with a SCREEN/PROOF_CARD cut, 1.15x punch-in, or 'But / Therefore' turn."
            )
        run_start_s = None
        run_shot_ids = []
        run_dur_s = 0.0

    for s in shots:
        sid = s["id"]
        stype = s["type"].upper()
        dur = float(s["duration_s"])
        narration = str(s.get("narration") or "")
        is_proof = stype in PROOF_SHOT_TYPES
        has_causal = bool(CAUSAL_RE.search(narration))

        # Any single static shot > flat_limit_s is itself a risk zone
        if dur > flat_limit_s:
            _flush_flat_run()
            risk_zones.append(
                {
                    "type": "long_static_shot",
                    "start_s": round(s["start_s"], 2),
                    "end_s": round(s["end_s"], 2),
                    "duration_s": round(dur, 2),
                    "shots": [sid],
                    "detail": f"Single shot {sid} ({stype}) holds for {round(dur, 1)}s (> {flat_limit_s:.0f}s limit).",
                }
            )
            recommendations.append(
                f"Split shot {sid} ({round(dur, 1)}s) into 2+ visual beats or add a mid-shot J-cut/zoom."
            )
            continue

        if is_proof or has_causal:
            _flush_flat_run()
        else:
            if run_start_s is None:
                run_start_s = float(s["start_s"])
            run_shot_ids.append(sid)
            run_dur_s += dur

    _flush_flat_run()

    # 2. Mid-video re-hook check (35%-55% Shorts / 35%-70% Longs)
    mid_lo = total_s * 0.35
    mid_hi = total_s * (0.70 if is_long else 0.55)
    mid_shots = [
        s for s in shots
        if not (float(s["end_s"]) < mid_lo or float(s["start_s"]) > mid_hi)
    ]
    mid_rehook_found = False
    mid_rehook_shots: list[str] = []
    for s in mid_shots:
        narration = str(s.get("narration") or "")
        stype = s["type"].upper()
        if stype in PROOF_SHOT_TYPES or REHOOK_CUE_RE.search(narration):
            mid_rehook_found = True
            mid_rehook_shots.append(s["id"])

    if total_s >= 15.0 and not mid_rehook_found:
        risk_zones.append(
            {
                "type": "missing_mid_rehook",
                "start_s": round(mid_lo, 2),
                "end_s": round(mid_hi, 2),
                "duration_s": round(mid_hi - mid_lo, 2),
                "shots": [s["id"] for s in mid_shots],
                "detail": (
                    f"No mid-video re-hook or proof reset detected in {round(mid_lo, 1)}s-{round(mid_hi, 1)}s "
                    f"({'35-70%' if is_long else '35-55%'} window)."
                ),
            }
        )
        recommendations.append(
            f"Insert a curiosity pivot ('But here is the real trick...') or PROOF_CARD around {round((mid_lo + mid_hi) / 2.0, 1)}s."
        )

    # 3. Share / Save Utility Readiness Score (0-100)
    full_text = f"{config.get('title', '')}\n" + "\n".join(str(s.get("narration") or "") for s in shots)
    triggers_detected: dict[str, dict[str, Any]] = {}
    utility_score = 0
    for key, (label, pat) in SHARE_SAVE_PATTERNS.items():
        hits = sorted({m.group(0).lower() for m in pat.finditer(full_text)})
        present = len(hits) > 0
        if present:
            utility_score += 25
        triggers_detected[key] = {
            "label": label,
            "present": present,
            "matches": hits[:6],
        }

    if utility_score < 75:
        missing = [k for k, v in triggers_detected.items() if not v["present"]]
        recommendations.append(
            f"Boost DM Share/Save readiness (currently {utility_score}/100) by adding: {', '.join(missing[:2])}."
        )

    passed = len(risk_zones) == 0 and utility_score >= 50

    return {
        "script": str(script_path),
        "title": config.get("title", ""),
        "preset": preset,
        "format": "long-16x9" if is_long else "short-9x16",
        "duration_s": total_s,
        "flat_limit_s": flat_limit_s,
        "pass": passed,
        "mid_rehook_found": mid_rehook_found,
        "mid_rehook_shots": mid_rehook_shots,
        "share_save_score": utility_score,
        "triggers": triggers_detected,
        "risk_zone_count": len(risk_zones),
        "risk_zones": risk_zones,
        "recommendations": recommendations,
    }


def print_human(report: dict[str, Any]) -> None:
    status = "PASS" if report["pass"] else "FAIL"
    print(f"=== Retention & Shareability Diagnostic [{status}] ===")
    print(f"Script : {report['script']} ({report['format']}, {report['duration_s']}s)")
    print(
        f"Summary: Risk Zones={report['risk_zone_count']} | "
        f"Mid-Rehook={'YES' if report['mid_rehook_found'] else 'NO'} | "
        f"Share/Save Readiness={report['share_save_score']}/100"
    )
    print("\nShare & Save Triggers:")
    for key, info in report["triggers"].items():
        tag = "YES" if info["present"] else "NO "
        sample = f" ({', '.join(info['matches'])})" if info["matches"] else ""
        print(f"  [{tag}] {info['label']}{sample}")
    if report["risk_zones"]:
        print("\nRetention-Drop Risk Zones:")
        for rz in report["risk_zones"]:
            print(f"  [RISK] {rz['type']}: {rz['detail']}")
    if report["recommendations"]:
        print("\nRecommended Fixes:")
        for rec in report["recommendations"]:
            print(f"  - {rec}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Diagnose retention-drop risk zones, mid-video re-hooks, and share/save utility in script.md."
    )
    parser.add_argument("script", type=Path, help="Path to script.md")
    parser.add_argument("--timing", type=Path, default=None, help="Optional audio_timing.json for exact durations")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any recommendations/risks exist or share/save < 75")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    if not args.script.exists() or not args.script.is_file():
        print(f"Error: script not found: {args.script}", file=sys.stderr)
        return 2

    try:
        report = diagnose_script(args.script, args.timing)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_human(report)

    if not report["pass"]:
        return 1
    if args.strict and (report["risk_zone_count"] > 0 or report["share_save_score"] < 75):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
