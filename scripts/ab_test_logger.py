#!/usr/bin/env python3
"""
Zero-Dependency A/B Packaging Experiment Logger & Lift Reporter.

Logs YouTube "Test & Compare" (Watch Time Share %) or Instagram Trial Reels
(3s Hold % / Sends-per-Reach) A/B experiments into a local JSON ledger,
computes exact winner + absolute/relative lift, and exports reusable
packaging takeaways (`--format md|json`, `--out`).

Exit codes:
  0 = Experiment logged and/or report generated cleanly
  2 = Invalid arguments, missing ledger, or malformed variant syntax
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any


def _parse_variant(raw: str) -> dict[str, Any]:
    if ":" not in raw:
        raise ValueError(f"Variant must use 'Label:Value' format, got: {raw!r}")
    label, val_str = raw.rsplit(":", 1)
    label = label.strip()
    if not label:
        raise ValueError(f"Variant label cannot be empty: {raw!r}")
    try:
        val = float(val_str.strip())
    except ValueError as exc:
        raise ValueError(f"Variant metric must be numeric in {raw!r}") from exc
    return {"label": label, "value": round(val, 3)}


def _evaluate_experiment(exp: dict[str, Any]) -> dict[str, Any]:
    variants = sorted(exp["variants"], key=lambda v: (-float(v["value"]), v["label"]))
    winner = variants[0]
    runner_up = variants[1]
    abs_lift = round(float(winner["value"]) - float(runner_up["value"]), 3)
    rel_lift_pct = (
        round((abs_lift / float(runner_up["value"])) * 100.0, 2)
        if float(runner_up["value"]) > 0
        else 0.0
    )
    decision = "CLEAR_WINNER" if abs_lift >= 1.5 else "NEAR_TIE"
    return {
        **exp,
        "ranked_variants": variants,
        "winner_label": winner["label"],
        "winner_value": winner["value"],
        "runner_up_label": runner_up["label"],
        "runner_up_value": runner_up["value"],
        "abs_lift": abs_lift,
        "rel_lift_pct": rel_lift_pct,
        "decision": decision,
    }


def _load_ledger(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    if isinstance(raw, list):
        return raw
    if isinstance(raw, dict) and isinstance(raw.get("experiments"), list):
        return raw["experiments"]
    raise ValueError(f"Unrecognized ledger JSON structure in {path}")


def _save_ledger(path: Path, experiments: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"schema_version": "1.0", "experiments": experiments}
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Packaging A/B Experiment Report & Takeaways",
        "",
        f"- **Ledger:** `{report['ledger']}` (`{report['experiment_count']}` experiments logged)",
        "",
        "| ID | Platform | Title | Winner | Runner-Up | Lift | Decision |",
        "|---|---|---|---|---|---:|---|",
    ]
    for e in report["experiments"]:
        lines.append(
            f"| `{e['id']}` | `{e['platform']}` | {e['title'].replace('|', '-')} | "
            f"**{e['winner_label']}** ({e['winner_value']}) | {e['runner_up_label']} ({e['runner_up_value']}) | "
            f"+{e['abs_lift']} (+{e['rel_lift_pct']}%) | `{e['decision']}` |"
        )
    takeaways = [e for e in report["experiments"] if e.get("takeaway")]
    if takeaways:
        lines.extend(["", "## Reusable Packaging Takeaways", ""])
        for e in takeaways:
            lines.append(f"- **`{e['id']}` ({e['winner_label']}):** {e['takeaway']}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Log and analyze YouTube Test & Compare or Instagram Trial Reels A/B packaging experiments."
    )
    parser.add_argument("--ledger", type=Path, required=True, help="Path to local JSON experiment ledger")
    parser.add_argument("--log", action="store_true", help="Log a new A/B experiment into --ledger")
    parser.add_argument("--report", action="store_true", help="Generate winner/lift/takeaways report from --ledger")
    parser.add_argument("--id", dest="exp_id", default=None, help="Optional experiment ID (auto-assigned if omitted)")
    parser.add_argument(
        "--platform",
        choices=("youtube_test_compare", "ig_trial_reels"),
        default="youtube_test_compare",
        help="Experiment platform (default: youtube_test_compare)",
    )
    parser.add_argument("--title", default=None, help="Video title or test subject (required with --log)")
    parser.add_argument("--metric", default=None, help="Metric name (e.g. watch_time_share_pct, hold_3s_pct)")
    parser.add_argument("--variant", action="append", default=[], help="Repeatable 'Label:Value' variant result (min 2)")
    parser.add_argument("--takeaway", default="", help="Reusable packaging lesson learned")
    parser.add_argument("--format", choices=("md", "json"), default="md", help="Report output format (default: md)")
    parser.add_argument("--out", type=Path, default=None, help="Optional file path to write report")
    args = parser.parse_args()

    if not args.log and not args.report:
        print("ERROR: Specify --log and/or --report.", file=sys.stderr)
        return 2

    try:
        experiments = _load_ledger(args.ledger)
    except Exception as exc:
        print(f"ERROR: Failed to read ledger: {exc}", file=sys.stderr)
        return 2

    if args.log:
        if not args.title:
            print("ERROR: --title is required when using --log.", file=sys.stderr)
            return 2
        if len(args.variant) < 2:
            print("ERROR: Provide at least 2 --variant 'Label:Value' arguments.", file=sys.stderr)
            return 2
        try:
            parsed_variants = [_parse_variant(v) for v in args.variant]
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

        exp_id = args.exp_id or f"EXP-{len(experiments) + 1:03d}"
        metric_name = args.metric or (
            "watch_time_share_pct" if args.platform == "youtube_test_compare" else "hold_3s_pct"
        )
        new_exp = _evaluate_experiment(
            {
                "id": exp_id,
                "logged_at": dt.date.today().isoformat(),
                "platform": args.platform,
                "title": args.title.strip(),
                "metric": metric_name,
                "variants": parsed_variants,
                "takeaway": args.takeaway.strip(),
            }
        )
        experiments.append(new_exp)
        _save_ledger(args.ledger, experiments)
        if not args.report:
            if args.format == "json":
                print(json.dumps(new_exp, indent=2, ensure_ascii=False))
            else:
                print(
                    f"Logged {new_exp['id']} ({new_exp['platform']}): "
                    f"Winner={new_exp['winner_label']} ({new_exp['winner_value']}, "
                    f"+{new_exp['abs_lift']} / +{new_exp['rel_lift_pct']}%, {new_exp['decision']})"
                )
            return 0

    if args.report:
        if not experiments:
            print(f"ERROR: No experiments found in ledger: {args.ledger}", file=sys.stderr)
            return 2
        evaluated = [_evaluate_experiment(e) for e in experiments]
        report = {
            "ledger": str(args.ledger),
            "experiment_count": len(evaluated),
            "experiments": evaluated,
        }
        rendered = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else render_markdown(report)
        if args.out is not None:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(rendered, encoding="utf-8")
            print(f"Wrote A/B test report to {args.out}")
        else:
            print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
