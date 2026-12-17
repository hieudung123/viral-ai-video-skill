#!/usr/bin/env python3
"""
Zero-Dependency Comment-Section Miner & Pinned-Comment Loop Generator.

Ingests exported YouTube / Instagram comments from:
  - `.txt`  (one comment per line)
  - `.csv`  (column named `comment`, `text`, `body`, or `message`)
  - `.json` (array of strings, array of `{comment|text}` dicts, or `{"comments": [...]}`)

Clusters comments into:
  1. Repeated Questions (`>= 3` asks highlighted as high-priority)
  2. Beginner Clarification Gaps ("how do I...", "beginner", "what if...")
  3. Tool Debates ("vs", "better than", "instead of" -> `ai_comparison 3.46x`)

Outputs ranked next-video seed premises + ready-to-paste Wave 9 Pinned-Comment
Loops A-D (`--in`, `--format md|json`, `--out`).

Exit codes:
  0 = Comments mined and report generated cleanly
  2 = Missing file, empty input, or invalid CSV/JSON
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

DEBATE_RE = re.compile(
    r"\b(?:vs\.?|versus|better\s+than|instead\s+of|compared\s+to|worth\s+paying|over\s+paying)\b",
    re.IGNORECASE,
)
BEGINNER_GAP_RE = re.compile(
    r"\b(?:how\s+do\s+i|beginner|for\s+beginners|what\s+if|step\s+by\s+step|does\s+(?:it|this)\s+work|can\s+you\s+show|how\s+to\s+start)\b",
    re.IGNORECASE,
)
QUESTION_RE = re.compile(
    r"(?:\?|^(?:how|what|why|can|does|do|is|are|which|where|when)\b)",
    re.IGNORECASE,
)

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "better", "but", "by", "can", "do",
    "does", "for", "from", "get", "have", "how", "i", "if", "in", "instead", "into",
    "is", "it", "just", "me", "more", "my", "need", "not", "of", "on", "one", "or",
    "our", "please", "really", "show", "so", "start", "step", "than", "that", "the",
    "this", "to", "use", "using", "video", "vs", "want", "what", "when", "where",
    "which", "why", "will", "with", "work", "would", "you", "your", "beginner", "beginners",
}


def load_comments(path: Path) -> list[str]:
    ext = path.suffix.lower()
    comments: list[str] = []
    if ext == ".txt":
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            clean = re.sub(r"\s+", " ", line).strip()
            if clean:
                comments.append(clean)
    elif ext == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                raise ValueError("CSV file has no header row.")
            col = None
            for cand in ("comment", "text", "body", "message"):
                for fn in reader.fieldnames:
                    if fn and fn.strip().lower() == cand:
                        col = fn
                        break
                if col:
                    break
            if not col:
                col = reader.fieldnames[0]
            for row in reader:
                clean = re.sub(r"\s+", " ", str(row.get(col) or "")).strip()
                if clean:
                    comments.append(clean)
    elif ext == ".json":
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
        items = raw.get("comments", []) if isinstance(raw, dict) else raw
        if not isinstance(items, list):
            raise ValueError("JSON must be a list of comments or {'comments': [...]}.")
        for item in items:
            if isinstance(item, str):
                clean = re.sub(r"\s+", " ", item).strip()
            elif isinstance(item, dict):
                clean = re.sub(
                    r"\s+",
                    " ",
                    str(item.get("comment") or item.get("text") or item.get("body") or ""),
                ).strip()
            else:
                clean = ""
            if clean:
                comments.append(clean)
    else:
        raise ValueError(f"Unsupported input format '{ext}' (use .txt, .csv, or .json).")
    return comments


def _topic_key(text: str) -> str:
    tokens = [
        w.lower()
        for w in re.findall(r"[A-Za-z][A-Za-z0-9'-]+", text)
        if len(w) >= 3 and w.lower() not in STOP_WORDS
    ]
    if not tokens:
        return "general workflow"
    counts = Counter(tokens)
    top = [w for w, _ in counts.most_common(2)]
    return " ".join(sorted(top))


def mine_comments(comments: list[str], source: str) -> dict[str, Any]:
    buckets: dict[tuple[str, str], list[str]] = defaultdict(list)
    category_totals = Counter()

    for c in comments:
        if DEBATE_RE.search(c):
            cat = "tool_debate"
        elif BEGINNER_GAP_RE.search(c):
            cat = "beginner_gap"
        elif QUESTION_RE.search(c):
            cat = "repeated_question"
        else:
            continue
        category_totals[cat] += 1
        key = _topic_key(c)
        buckets[(cat, key)].append(c)

    cat_meta = {
        "tool_debate": ("Tool Debate", "ai_comparison (3.46x)", "tool-replace", 3),
        "repeated_question": ("Repeated Question", "free_tool_hack (4.04x)", "rapid-tips", 2),
        "beginner_gap": ("Beginner Clarification Gap", "non_coder_workflow", "workflow-walkthrough", 1),
    }

    clusters: list[dict[str, Any]] = []
    for (cat, topic), samples in buckets.items():
        label, suite5_route, preset, cat_weight = cat_meta[cat]
        count = len(samples)
        priority = "HIGH (3+ asks)" if count >= 3 else ("MEDIUM" if count == 2 else "SIGNAL")
        if cat == "tool_debate":
            seed = f"Free vs Paid {topic.title()}: Real 60-Second Test"
        elif cat == "beginner_gap":
            seed = f"Beginner Step-by-Step Guide to Free {topic.title()}"
        else:
            seed = f"How to Fix {topic.title()} Fast With 1 Free AI Step"
        clusters.append(
            {
                "category": cat,
                "category_label": label,
                "topic": topic,
                "count": count,
                "priority": priority,
                "suite5_route": suite5_route,
                "recommended_preset": preset,
                "seed_premise": seed[:60],
                "samples": samples[:3],
                "_sort": (count >= 3, count, cat_weight),
            }
        )

    clusters.sort(key=lambda x: x["_sort"], reverse=True)
    for cl in clusters:
        del cl["_sort"]

    top_topic = clusters[0]["topic"] if clusters else "daily AI workflow"
    pinned_loops = {
        "loop_a_polarizing_choice": f"For {top_topic}, do you prefer the 1-click free browser tab or a dedicated paid app—which would you pick?",
        "loop_b_missing_piece": f"What is the #1 {top_topic} step you still want a plain-English free walkthrough for next week?",
        "loop_c_insider_update": f"Quick update since filming: the free {top_topic} export button now works without signing up—did you spot it yet?",
        "loop_d_value_bridge": f"Grab the free {top_topic} checklist above—which step on this list saves you the most time?",
    }

    return {
        "source": source,
        "total_comments": len(comments),
        "actionable_comments": sum(category_totals.values()),
        "category_counts": dict(category_totals),
        "cluster_count": len(clusters),
        "ranked_clusters": clusters,
        "pinned_comment_loops": pinned_loops,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Comment-Section Mining Report & Next-Video Seeds",
        "",
        f"- **Source:** `{report['source']}` (`{report['total_comments']}` total comments | `{report['actionable_comments']}` actionable)",
        "",
        "## 1. Ranked Next-Video Seed Premises",
        "",
        "| Rank | Priority | Category | Topic | Mentions | Suite 5 Route | Seed Premise |",
        "|---:|---|---|---|---:|---|---|",
    ]
    for idx, cl in enumerate(report["ranked_clusters"], start=1):
        lines.append(
            f"| {idx} | `{cl['priority']}` | {cl['category_label']} | `{cl['topic']}` | "
            f"{cl['count']} | `{cl['suite5_route']}` | **{cl['seed_premise']}** |"
        )
    if not report["ranked_clusters"]:
        lines.append("| - | - | No question/gap/debate signals found | - | 0 | - | - |")

    pl = report["pinned_comment_loops"]
    lines.extend(
        [
            "",
            "## 2. Ready-to-Paste Wave 9 Pinned-Comment Loops (A–D)",
            "",
            f"- **Loop A (Polarizing Choice):** *\"{pl['loop_a_polarizing_choice']}\"*",
            f"- **Loop B (Missing Piece):** *\"{pl['loop_b_missing_piece']}\"*",
            f"- **Loop C (Insider Update):** *\"{pl['loop_c_insider_update']}\"*",
            f"- **Loop D (Value Bridge):** *\"{pl['loop_d_value_bridge']}\"*",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Mine exported YouTube/IG comments (.txt/.csv/.json) into ranked next-video seeds & Wave 9 pinned-comment loops."
    )
    parser.add_argument("--in", dest="input_path", type=Path, required=True, help="Exported comments file (.txt, .csv, or .json)")
    parser.add_argument("--format", choices=("md", "json"), default="md", help="Output format (default: md)")
    parser.add_argument("--out", type=Path, default=None, help="Optional output file path")
    args = parser.parse_args()

    if not args.input_path.exists():
        print(f"ERROR: Comments file not found: {args.input_path}", file=sys.stderr)
        return 2

    try:
        comments = load_comments(args.input_path)
    except Exception as exc:
        print(f"ERROR: Failed to parse comments: {exc}", file=sys.stderr)
        return 2

    if not comments:
        print(f"ERROR: No non-empty comments found in {args.input_path}", file=sys.stderr)
        return 2

    report = mine_comments(comments, str(args.input_path))
    rendered = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else render_markdown(report)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote comment mining report to {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
