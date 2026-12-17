#!/usr/bin/env python3
"""
Idea Bank Search, Filter, Rank & Export CLI (Zero External Dependencies).

Searches and filters any `video_ideas.json` (array or `{"ideas": [...]}`),
scores every candidate via `idea_scorer.py`, ranks by `(score DESC, Suite 5
multiplier DESC, id ASC)`, and prints or exports Markdown, CSV, or JSON.

Exit codes:
  0 = One or more matching ideas found
  1 = Zero matching ideas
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

from idea_scorer import LEGACY_CLUSTER_ALIASES, score_idea  # noqa: E402


def _norm_format(idea: dict[str, Any], scored: dict[str, Any]) -> str:
    raw = str(idea.get("format") or scored.get("format") or "short").strip().lower()
    if "long" in raw or "16" in raw:
        return "long"
    return "short"


def _extract_first_hook(idea: dict[str, Any]) -> str:
    hooks = idea.get("hooks")
    if isinstance(hooks, list) and hooks:
        return str(hooks[0]).strip()
    return str(idea.get("hook") or "").strip()


def _searchable_blob(idea: dict[str, Any], scored: dict[str, Any]) -> str:
    parts = [
        str(idea.get("id") or ""),
        str(idea.get("title") or idea.get("working_title") or ""),
        str(idea.get("pillar") or ""),
        str(idea.get("cluster") or ""),
        str(scored.get("cluster") or ""),
        str(idea.get("preset") or scored.get("recommended_preset") or ""),
        str(idea.get("proof") or idea.get("frame_0_proof") or idea.get("visual_proof") or ""),
        str(idea.get("angle") or idea.get("premise") or idea.get("summary") or ""),
        _extract_first_hook(idea),
    ]
    hooks = idea.get("hooks")
    if isinstance(hooks, list):
        parts.extend(str(h) for h in hooks)
    return " ".join(parts).lower()


def filter_ideas(
    ideas: list[dict[str, Any]],
    *,
    query: str = "",
    pillar: str = "",
    fmt: str = "",
    preset: str = "",
    cluster: str = "",
    min_score: int = 0,
    top: int | None = None,
) -> list[dict[str, Any]]:
    q_norm = query.strip().lower()
    pillar_norm = pillar.strip().lower()
    fmt_norm = fmt.strip().lower()
    preset_norm = preset.strip().lower()
    cluster_norm = cluster.strip().lower()
    if cluster_norm:
        cluster_norm = LEGACY_CLUSTER_ALIASES.get(cluster_norm, cluster_norm)

    matched: list[dict[str, Any]] = []
    for idx, idea in enumerate(ideas, 1):
        scored = score_idea(idea)
        item_fmt = _norm_format(idea, scored)
        item_preset = str(idea.get("preset") or scored.get("recommended_preset") or "").strip().lower()
        item_cluster = str(scored.get("cluster") or "").strip().lower()
        item_pillar = str(idea.get("pillar") or "").strip()
        item_score = int(scored["score"])

        if item_score < min_score:
            continue
        if fmt_norm and item_fmt != fmt_norm:
            continue
        if preset_norm and item_preset != preset_norm:
            continue
        if cluster_norm and item_cluster != cluster_norm:
            continue
        if pillar_norm and pillar_norm not in item_pillar.lower():
            continue
        if q_norm and q_norm not in _searchable_blob(idea, scored):
            continue

        matched.append(
            {
                "id": str(idea.get("id") or f"IDEA-{idx:03d}"),
                "title": scored["title"],
                "pillar": item_pillar,
                "format": item_fmt,
                "preset": item_preset,
                "cluster": item_cluster,
                "cluster_multiplier": float(scored["cluster_multiplier"]),
                "score": item_score,
                "verdict": scored["verdict"],
                "hook_1": _extract_first_hook(idea),
                "proof": str(idea.get("proof") or idea.get("frame_0_proof") or idea.get("visual_proof") or "").strip(),
            }
        )

    matched.sort(key=lambda r: (-r["score"], -r["cluster_multiplier"], r["id"]))
    if top is not None and top > 0:
        matched = matched[:top]
    return matched


def render_markdown(items: list[dict[str, Any]], total_scanned: int) -> str:
    lines = [
        f"# Filtered Idea Bank (`{len(items)}` matched / `{total_scanned}` scanned)",
        "",
        "| ID | Score | Mult | Format | Preset | Cluster | Title |",
        "|---|---:|---:|---|---|---|---|",
    ]
    for it in items:
        lines.append(
            f"| `{it['id']}` | `{it['score']}` | `{it['cluster_multiplier']:.2f}x` | "
            f"`{it['format']}` | `{it['preset']}` | `{it['cluster']}` | {it['title']} |"
        )
    return "\n".join(lines) + "\n"


def write_csv(path: Path, items: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "id",
        "score",
        "verdict",
        "cluster",
        "cluster_multiplier",
        "format",
        "preset",
        "pillar",
        "title",
        "hook_1",
        "proof",
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for it in items:
            writer.writerow({k: it.get(k, "") for k in fieldnames})


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Search, filter, rank, and export ideas from a video_ideas.json bank."
    )
    parser.add_argument("--bank", type=Path, required=True, help="Path to video_ideas.json bank")
    parser.add_argument("--query", default="", help="Case-insensitive keyword search across title, hooks, proof, pillar")
    parser.add_argument("--pillar", default="", help="Filter by pillar substring (case-insensitive)")
    parser.add_argument("--format", default="", choices=["", "short", "long"], help="Filter by format (short | long)")
    parser.add_argument("--preset", default="", help="Filter by Remotion preset ID")
    parser.add_argument("--cluster", default="", help="Filter by Suite 5 topic cluster (supports legacy aliases)")
    parser.add_argument("--min-score", type=int, default=0, help="Minimum idea_scorer.py score (default: 0)")
    parser.add_argument("--top", type=int, default=None, help="Limit output to top N ranked results")
    parser.add_argument("--export-csv", type=Path, default=None, help="Optional CSV export file path")
    parser.add_argument("--export-md", type=Path, default=None, help="Optional Markdown export file path")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    if not args.bank.exists() or not args.bank.is_file():
        print(f"Error: ideas bank not found: {args.bank}", file=sys.stderr)
        return 2
    try:
        raw = json.loads(args.bank.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc:
        print(f"Error: invalid JSON in {args.bank}: {exc}", file=sys.stderr)
        return 2

    ideas = raw if isinstance(raw, list) else raw.get("ideas", [])
    if not isinstance(ideas, list):
        print(f"Error: expected JSON list or {{'ideas': [...]}} in {args.bank}", file=sys.stderr)
        return 2

    matched = filter_ideas(
        ideas,
        query=args.query,
        pillar=args.pillar,
        fmt=args.format,
        preset=args.preset,
        cluster=args.cluster,
        min_score=args.min_score,
        top=args.top,
    )

    if args.export_csv is not None:
        write_csv(args.export_csv, matched)
    if args.export_md is not None:
        args.export_md.parent.mkdir(parents=True, exist_ok=True)
        args.export_md.write_text(render_markdown(matched, len(ideas)), encoding="utf-8")

    payload = {
        "bank": str(args.bank),
        "total_scanned": len(ideas),
        "matched_count": len(matched),
        "filters": {
            "query": args.query,
            "pillar": args.pillar,
            "format": args.format,
            "preset": args.preset,
            "cluster": args.cluster,
            "min_score": args.min_score,
            "top": args.top,
        },
        "items": matched,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(render_markdown(matched, len(ideas)), end="")

    return 0 if matched else 1


if __name__ == "__main__":
    sys.exit(main())
