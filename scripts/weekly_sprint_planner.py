#!/usr/bin/env python3
"""
Zero-Dependency Weekly Batch Sprint Planner for the Viral AI Video Skill.

Generates a balanced solo-creator weekly operating sprint:
  - 1 Anchor Long-Form (`16:9`, `deep-tutorial-16x9`)
  - 4 High-Lift Shorts (`9:16`) prioritizing verified `N=325` Suite 5 viral clusters:
    1. `free_tool_hack` (4.04x)
    2. `prompt_trick` (3.59x)
    3. `ai_comparison` (3.46x)
    4. `human_story_contrarian` (3.24x)
  - 90-Minute Studio Recording Block checklist (`0-60m` Long + `60-90m` 4 Shorts)
  - `-14.0 LUFS / -1.0 dBTP` Audio Lock-In check
  - Mon-Sun Staggered Release Calendar + 3-Week Rolling Buffer tracker
  - 3-Column Weekly Friction Log (`Keep Doing / Stop Doing / Test Next`)

Exit codes:
  0 = Weekly sprint generated cleanly
  2 = Invalid arguments, missing bank, or invalid date/JSON
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any

PRIORITY_CLUSTERS = (
    ("free_tool_hack", "4.04x", "tool-replace"),
    ("prompt_trick", "3.59x", "rapid-tips"),
    ("ai_comparison", "3.46x", "tool-replace"),
    ("human_story_contrarian", "3.24x", "contrarian-story"),
)


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def _parse_week_start(raw: str | None) -> dt.date:
    if raw:
        return dt.date.fromisoformat(raw.strip())
    today = dt.date.today()
    days_ahead = (0 - today.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    return today + dt.timedelta(days=days_ahead)


def _schedule_dates(week_start: dt.date) -> dict[str, str]:
    return {
        "short_1": (week_start + dt.timedelta(days=0)).isoformat() + " (Mon)",
        "anchor_long": (week_start + dt.timedelta(days=1)).isoformat() + " (Tue)",
        "short_2": (week_start + dt.timedelta(days=2)).isoformat() + " (Wed)",
        "short_3": (week_start + dt.timedelta(days=4)).isoformat() + " (Fri)",
        "short_4": (week_start + dt.timedelta(days=6)).isoformat() + " (Sun)",
    }


def _build_from_theme(theme: str, week_start: dt.date) -> dict[str, Any]:
    dates = _schedule_dates(week_start)
    anchor_title = _clean(f"Complete {theme}: Free Step-by-Step Guide (12 Min)")[:60]
    shorts = [
        {
            "slot": "Short 1",
            "id": "WK-S1",
            "cluster": "free_tool_hack",
            "multiplier": "4.04x",
            "preset": "tool-replace",
            "title": _clean(f"Replace Paid Apps With Free {theme}")[:60],
            "publish_date": dates["short_1"],
        },
        {
            "slot": "Short 2",
            "id": "WK-S2",
            "cluster": "prompt_trick",
            "multiplier": "3.59x",
            "preset": "rapid-tips",
            "title": _clean(f"One 3-Line Prompt That Upgrades {theme}")[:60],
            "publish_date": dates["short_2"],
        },
        {
            "slot": "Short 3",
            "id": "WK-S3",
            "cluster": "ai_comparison",
            "multiplier": "3.46x",
            "preset": "tool-replace",
            "title": _clean(f"Free vs Paid {theme}: Real 60-Second Test")[:60],
            "publish_date": dates["short_3"],
        },
        {
            "slot": "Short 4",
            "id": "WK-S4",
            "cluster": "human_story_contrarian",
            "multiplier": "3.24x",
            "preset": "contrarian-story",
            "title": _clean(f"Why Most People Waste Hours on {theme}")[:60],
            "publish_date": dates["short_4"],
        },
    ]
    return _assemble_plan(
        title=f"Weekly Batch Sprint — {theme}",
        source="custom-theme",
        week_start=week_start,
        anchor={
            "id": "WK-L1",
            "preset": "deep-tutorial-16x9",
            "title": anchor_title,
            "publish_date": dates["anchor_long"],
        },
        shorts=shorts,
    )


def _build_from_bank(bank_path: Path, theme: str | None, week_start: dt.date) -> dict[str, Any]:
    raw = json.loads(bank_path.read_text(encoding="utf-8-sig"))
    items = raw if isinstance(raw, list) else (raw.get("ideas") or [])
    if not items:
        raise ValueError(f"No ideas found in {bank_path}")

    longs = [it for it in items if isinstance(it, dict) and str(it.get("format") or "").lower().startswith("long")]
    shorts_pool = [it for it in items if isinstance(it, dict) and not str(it.get("format") or "").lower().startswith("long")]
    if not longs or len(shorts_pool) < 4:
        raise ValueError("Idea bank must contain at least 1 Long-Form and 4 Short-Form ideas.")

    if theme:
        t_toks = [t for t in re.findall(r"[a-z0-9]+", theme.lower()) if len(t) >= 3]
        matching_longs = [
            it for it in longs
            if any(tok in f"{it.get('working_title') or it.get('title') or ''} {it.get('pillar') or ''}".lower() for tok in t_toks)
        ]
        anchor_item = matching_longs[0] if matching_longs else longs[0]
    else:
        anchor_item = longs[0]

    dates = _schedule_dates(week_start)
    anchor_title = _clean(str(anchor_item.get("working_title") or anchor_item.get("title") or "Anchor Tutorial"))
    used_ids = {str(anchor_item.get("id") or "")}

    selected_shorts: list[dict[str, Any]] = []
    date_keys = ("short_1", "short_2", "short_3", "short_4")

    for idx, (cluster_key, mult, default_preset) in enumerate(PRIORITY_CLUSTERS):
        pick = None
        for cand in shorts_pool:
            cid = str(cand.get("id") or "")
            if cid in used_ids:
                continue
            c_cluster = str(cand.get("topic_cluster") or cand.get("cluster") or "").strip().lower()
            if c_cluster == cluster_key:
                pick = cand
                break
        if pick is None:
            for cand in shorts_pool:
                cid = str(cand.get("id") or "")
                if cid not in used_ids:
                    pick = cand
                    break
        if pick is not None:
            cid = str(pick.get("id") or f"S{idx + 1}")
            used_ids.add(cid)
            selected_shorts.append(
                {
                    "slot": f"Short {idx + 1}",
                    "id": cid,
                    "cluster": str(pick.get("topic_cluster") or pick.get("cluster") or cluster_key),
                    "multiplier": mult,
                    "preset": str(pick.get("remotion_preset") or pick.get("preset") or default_preset),
                    "title": _clean(str(pick.get("working_title") or pick.get("title") or f"Short {idx + 1}")),
                    "publish_date": dates[date_keys[idx]],
                }
            )

    return _assemble_plan(
        title=f"Weekly Batch Sprint ({week_start.isoformat()})",
        source=str(bank_path),
        week_start=week_start,
        anchor={
            "id": str(anchor_item.get("id") or "L1"),
            "preset": "deep-tutorial-16x9",
            "title": anchor_title,
            "publish_date": dates["anchor_long"],
        },
        shorts=selected_shorts,
    )


def _assemble_plan(
    *,
    title: str,
    source: str,
    week_start: dt.date,
    anchor: dict[str, Any],
    shorts: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "sprint_title": title,
        "week_start": week_start.isoformat(),
        "source": source,
        "buffer_target_weeks": 3,
        "anchor_long": anchor,
        "high_lift_shorts": shorts,
        "studio_batch_90min": [
            "Pre-flight (5 min): Toggle permanent Live Set key/rim lights, verify fixed mic gain, run `python scripts/doctor.py`.",
            "Minutes 0-60: Film Anchor Long-Form in one continuous rolling take (pause 2s on stumbles, never hit Stop).",
            "Minutes 60-90: Swap outer layer/accent light, tighten framing slightly, record all 4 High-Lift Shorts back-to-back.",
            "Audio Lock-In: Normalize all 5 masters with `python scripts/normalize_audio.py <file> --apply --out <norm>` (-14.0 LUFS / -1.0 dBTP).",
        ],
        "friction_log_template": {
            "keep_doing": "High-leverage habits that saved time or boosted Viewed-vs-Swiped / Sends-per-Reach.",
            "stop_doing": "Slow manual edits or fancy transitions taking >30 min with zero retention lift.",
            "test_next": "1 focused Trial Reels hook variant or packaging test for next week's sprint.",
        },
    }


def render_markdown(plan: dict[str, Any]) -> str:
    anchor = plan["anchor_long"]
    lines = [
        f"# {plan['sprint_title']}",
        "",
        f"- **Week Starting:** `{plan['week_start']}` (Target Rolling Buffer: `{plan['buffer_target_weeks']}` weeks ahead)",
        f"- **Source:** `{plan['source']}`",
        "",
        "## 1. Mon–Sun Staggered Release Calendar (1 Anchor Long + 4 High-Lift Shorts)",
        "",
        "| Publish Day | Slot | ID | Cluster (Suite 5) | Preset | Title |",
        "|---|---|---|---|---|---|",
        f"| {anchor['publish_date']} | **Anchor Long (16:9)** | `{anchor['id']}` | `anchor_system` | `{anchor['preset']}` | **{anchor['title']}** |",
    ]
    for sh in plan["high_lift_shorts"]:
        lines.append(
            f"| {sh['publish_date']} | {sh['slot']} (9:16) | `{sh['id']}` | `{sh['cluster']}` ({sh['multiplier']}) | `{sh['preset']}` | {sh['title']} |"
        )
    lines.extend(["", "## 2. 90-Minute Studio Recording Block & `-14.0 LUFS` Audio Lock", ""])
    for step in plan["studio_batch_90min"]:
        lines.append(f"- [ ] {step}")
    fl = plan["friction_log_template"]
    lines.extend(
        [
            "",
            "## 3. Weekly 3-Column Friction Log",
            "",
            "| Keep Doing | Stop Doing | Test Next |",
            "|---|---|---|",
            f"| {fl['keep_doing']} | {fl['stop_doing']} | {fl['test_next']} |",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a balanced 1-Anchor-Long + 4-High-Lift-Shorts weekly batch production sprint."
    )
    parser.add_argument("--idea-json", "--bank", dest="idea_json", type=Path, default=None, help="Optional video_ideas.json bank")
    parser.add_argument("--theme", default=None, help="Theme for custom sprint (or optional filter when using --idea-json)")
    parser.add_argument("--week-start", default=None, help="Sprint Monday date (YYYY-MM-DD; defaults to next Monday)")
    parser.add_argument("--format", choices=("md", "json"), default="md", help="Output format (default: md)")
    parser.add_argument("--out", type=Path, default=None, help="Optional output file path")
    args = parser.parse_args()

    try:
        week_start = _parse_week_start(args.week_start)
    except Exception as exc:
        print(f"ERROR: Invalid --week-start date (expected YYYY-MM-DD): {exc}", file=sys.stderr)
        return 2

    if args.idea_json is not None:
        if not args.idea_json.exists():
            print(f"ERROR: Idea bank not found: {args.idea_json}", file=sys.stderr)
            return 2
        try:
            plan = _build_from_bank(args.idea_json, args.theme, week_start)
        except Exception as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
    else:
        if not args.theme:
            print("ERROR: Provide --theme or --idea-json.", file=sys.stderr)
            return 2
        plan = _build_from_theme(args.theme, week_start)

    rendered = json.dumps(plan, indent=2, ensure_ascii=False) if args.format == "json" else render_markdown(plan)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote weekly batch sprint plan to {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
