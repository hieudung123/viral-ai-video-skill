#!/usr/bin/env python3
"""
Zero-Dependency UTF-8-BOM Ideas Bank CSV Exporter (`export_ideas_csv.py`).

Exports any `video_ideas.json` bank (with optional `--pillar`, `--format`, `--preset`,
and `--limit` filters) into a clean UTF-8-BOM CSV ready for instant 1-click import
into Notion, Airtable, Google Sheets, or Excel.

Columns:
  id, pillar, format, preset, title, hook_1, hook_2, hook_3,
  cover_text, share_trigger, pinned_comment_loop, viral_score, pack_cli_cmd

Exit codes:
  0 = CSV exported cleanly
  1 = Zero ideas matched the active filters
  2 = Missing file, invalid JSON, or invalid arguments
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from idea_scorer import score_idea  # noqa: E402

CSV_COLUMNS = [
    "id",
    "pillar",
    "format",
    "preset",
    "title",
    "hook_1",
    "hook_2",
    "hook_3",
    "cover_text",
    "share_trigger",
    "pinned_comment_loop",
    "viral_score",
    "pack_cli_cmd",
]


def _extract_hooks(idea: dict[str, Any]) -> tuple[str, str, str]:
    found: list[str] = []
    variants = idea.get("hook_variants")
    if isinstance(variants, list):
        for v in variants:
            if isinstance(v, dict) and v.get("text"):
                found.append(str(v["text"]).strip())
            elif isinstance(v, str) and v.strip():
                found.append(v.strip())
    if not found and isinstance(idea.get("hooks"), list):
        found = [str(h).strip() for h in idea["hooks"] if str(h).strip()]
    if not found and idea.get("hook"):
        found = [str(idea["hook"]).strip()]
    while len(found) < 3:
        found.append("")
    return found[0], found[1], found[2]


def _compute_score(idea: dict[str, Any]) -> int:
    for k in ("viral_score", "score"):
        val = idea.get(k)
        if isinstance(val, (int, float)):
            return int(round(val))
    try:
        res = score_idea(idea)
        return int(res.get("score", 0))
    except Exception:
        return 0


def export_csv(
    input_path: Path,
    out_path: Path,
    *,
    pillar: str | None = None,
    fmt: str | None = None,
    preset: str | None = None,
    limit: int | None = None,
) -> dict[str, Any]:
    raw = json.loads(input_path.read_text(encoding="utf-8-sig"))
    items = raw if isinstance(raw, list) else (raw.get("ideas") or [])
    if not isinstance(items, list):
        raise ValueError("Input JSON must be a list of ideas or {'ideas': [...]}.")

    p_low = (pillar or "").strip().lower()
    f_low = (fmt or "").strip().lower()
    pr_low = (preset or "").strip().lower()

    rows: list[dict[str, Any]] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        item_pillar = str(item.get("pillar") or "").strip()
        item_fmt = str(item.get("format") or "short").strip()
        item_preset = str(item.get("remotion_preset") or item.get("preset") or "").strip()

        if p_low and p_low not in item_pillar.lower():
            continue
        if f_low:
            is_long = item_fmt.lower().startswith("long")
            if f_low == "long" and not is_long:
                continue
            if f_low == "short" and is_long:
                continue
        if pr_low and pr_low != item_preset.lower():
            continue

        idea_id = str(item.get("id") or f"IDEA-{len(rows) + 1:03d}").strip()
        title = str(item.get("working_title") or item.get("title") or "").strip()
        h1, h2, h3 = _extract_hooks(item)
        cb = item.get("cover_brief") if isinstance(item.get("cover_brief"), dict) else {}
        cover_text = str(cb.get("cover_text_0_3_words") or item.get("cover_text") or "").strip()
        share_trigger = str(item.get("share_trigger") or "").strip()
        pinned_loop = str(item.get("pinned_comment_loop") or "").strip()
        v_score = _compute_score(item)
        pack_cmd = (
            f'python scripts/pipeline.py pack --idea-json "{input_path.as_posix()}" '
            f'--idea-id {idea_id} --out-dir "work/packs/{idea_id}"'
        )

        rows.append(
            {
                "id": idea_id,
                "pillar": item_pillar,
                "format": item_fmt,
                "preset": item_preset,
                "title": title,
                "hook_1": h1,
                "hook_2": h2,
                "hook_3": h3,
                "cover_text": cover_text,
                "share_trigger": share_trigger,
                "pinned_comment_loop": pinned_loop,
                "viral_score": v_score,
                "pack_cli_cmd": pack_cmd,
            }
        )
        if limit is not None and len(rows) >= limit:
            break

    if rows:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with out_path.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=CSV_COLUMNS)
            writer.writeheader()
            writer.writerows(rows)

    return {
        "input": str(input_path),
        "output": str(out_path),
        "exported_count": len(rows),
        "columns": CSV_COLUMNS,
        "filters": {
            "pillar": pillar,
            "format": fmt,
            "preset": preset,
            "limit": limit,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export any video_ideas.json bank to a UTF-8-BOM CSV for Notion, Airtable, or Google Sheets."
    )
    parser.add_argument("--in", dest="input_path", type=Path, required=True, help="Path to video_ideas.json")
    parser.add_argument("--pillar", default=None, help="Filter by pillar substring")
    parser.add_argument("--format", choices=("short", "long"), default=None, help="Filter by format (short or long)")
    parser.add_argument("--preset", default=None, help="Filter by Remotion preset")
    parser.add_argument("--limit", type=int, default=None, help="Maximum number of rows to export")
    parser.add_argument("--out", type=Path, required=True, help="Output CSV path")
    parser.add_argument("--json", action="store_true", help="Emit JSON summary")
    args = parser.parse_args()

    if not args.input_path.exists():
        print(f"ERROR: Input JSON not found: {args.input_path}", file=sys.stderr)
        return 2
    if args.limit is not None and args.limit < 1:
        print("ERROR: --limit must be >= 1.", file=sys.stderr)
        return 2

    try:
        summary = export_csv(
            args.input_path,
            args.out,
            pillar=args.pillar,
            fmt=args.format,
            preset=args.preset,
            limit=args.limit,
        )
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        if summary["exported_count"] == 0:
            print("No ideas matched the active filters; CSV not written.")
        else:
            print(f"Exported {summary['exported_count']} ideas (UTF-8-BOM CSV) -> {summary['output']}")

    return 0 if summary["exported_count"] > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
