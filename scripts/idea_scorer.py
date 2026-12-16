#!/usr/bin/env python3
"""
General-AI Video Idea Scorer.

Scores candidate video ideas against:
  - Topic-cluster performance multipliers
  - Hook constraints (<= 16 words, zero generic greeting, clear tension/payoff)
  - Visual proof receipt availability
  - Non-technical general-audience accessibility (jargon penalty)

Supports single-idea CLI flags or batch JSON (`--input ideas.json`).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

CLUSTER_CONFIG: dict[str, dict[str, Any]] = {
    "tool_tip_build": {
        "multiplier": 4.54,
        "base_score": 32,
        "recommended_preset": "tool-replace",
        "note": "Highest median utility tier; pair with live browser demo + pinned/keyword CTA.",
    },
    "tech_drama_warning": {
        "multiplier": 2.88,
        "base_score": 28,
        "recommended_preset": "contrarian-story",
        "note": "Strong floor; pair with immediate split-screen opener + none CTA.",
    },
    "human_story_scifi": {
        "multiplier": 3.80,
        "base_score": 30,
        "recommended_preset": "contrarian-story",
        "note": "High viral ceiling; lead with human stakes and loop cleanly.",
    },
    "model_news_breakthrough": {
        "multiplier": 0.92,
        "base_score": 16,
        "recommended_preset": "concept-simplifier",
        "note": "High dud risk unless rescued with an everyday plain-English analogy on white canvas.",
    },
    "promo_event": {
        "multiplier": 0.51,
        "base_score": 6,
        "recommended_preset": "tool-replace",
        "note": "Reject/reframe tier: convert announcement into a concrete free user workflow.",
    },
}

JARGON_TERMS = {
    "rag", "lora", "qlora", "cuda", "mcp", "vram", "gguf", "quantization",
    "fine-tuning", "fine-tune", "hyperparameter", "embeddings", "vector db", "docker",
    "kubernetes", "sql", "graphql", "oauth", "webhook", "api key", "json schema",
    "cli", "sdk", "ssh", "yaml", "backpropagation", "tokenization",
}

GREETING_RE = re.compile(
    r"^(hey|hi|hello|welcome|what's up|today we're going to|in this video)",
    re.IGNORECASE,
)


def score_idea(idea: dict[str, Any]) -> dict[str, Any]:
    title = str(idea.get("title") or idea.get("working_title") or "").strip()
    cluster = str(idea.get("cluster") or "tool_tip_build").strip().lower()
    fmt = str(idea.get("format") or "short").strip().lower()
    hook_val = idea.get("hook")
    if not hook_val and isinstance(idea.get("hooks"), list) and idea["hooks"]:
        hook_val = idea["hooks"][0]
    hook = str(hook_val or "").strip()
    proof = str(idea.get("proof") or idea.get("frame_0_proof") or idea.get("visual_proof") or "").strip()

    warnings: list[str] = []
    if cluster in CLUSTER_CONFIG:
        cluster_info = CLUSTER_CONFIG[cluster]
        reasons: list[str] = [f"Cluster '{cluster}' ({cluster_info['multiplier']}x tier): +{cluster_info['base_score']}"]
    else:
        cluster_info = {
            "multiplier": 1.0,
            "base_score": 12,
            "recommended_preset": "tool-replace",
            "note": f"Unknown cluster '{cluster}'; classify into one of: {', '.join(sorted(CLUSTER_CONFIG.keys()))}.",
        }
        warnings.append(f"Unrecognized cluster '{cluster}'; no cluster multiplier bonus awarded (+12 neutral base).")
        reasons = [f"Unknown cluster '{cluster}' (1.0x neutral fallback): +12"]
    recommended_preset = "deep-tutorial-16x9" if fmt in {"long", "long-form", "16:9"} else cluster_info["recommended_preset"]
    score = int(cluster_info["base_score"])

    # Hook evaluation (max 28 pts)
    hook_words = [w for w in hook.split() if w]
    hook_wc = len(hook_words)
    hook_pts = 0
    if 5 <= hook_wc <= 16:
        hook_pts += 20
        reasons.append(f"Hook length optimal ({hook_wc}w <= 16w): +20")
    elif hook_wc > 16:
        penalty = min(15, (hook_wc - 16) * 2)
        hook_pts += max(5, 20 - penalty)
        reasons.append(f"Hook too long ({hook_wc}w > 16w): +{max(5, 20 - penalty)}")
    else:
        hook_pts += 6
        reasons.append(f"Hook underdeveloped ({hook_wc}w): +6")

    if hook and not GREETING_RE.search(hook):
        hook_pts += 8
    else:
        reasons.append("Hook starts with greeting or is empty: +0")
    score += hook_pts

    # Visual proof receipt (max 22 pts)
    if len(proof) >= 12:
        score += 22
        reasons.append("Concrete visual proof receipt specified: +22")
    elif proof:
        score += 12
        reasons.append("Brief visual proof specified (make it more concrete): +12")
    else:
        reasons.append("Missing visual proof receipt (major retention risk): +0")

    # Non-technical accessibility (max 18 pts)
    combined = f"{title} {hook} {proof}".lower()
    jargon_hits = sorted(t for t in JARGON_TERMS if re.search(rf"\b{re.escape(t)}\b", combined))
    access_pts = max(0, 18 - len(jargon_hits) * 6)
    score += access_pts
    if jargon_hits:
        reasons.append(f"Technical jargon detected ({', '.join(jargon_hits)}): +{access_pts}/18")
    else:
        reasons.append("Plain-English general-audience framing: +18")

    score = max(0, min(100, score))
    verdict = "GREENLIGHT" if score >= 75 else "REVISE" if score >= 55 else "REJECT_OR_REFRAME"

    return {
        "title": title,
        "format": "long-16x9" if recommended_preset == "deep-tutorial-16x9" else "short-9x16",
        "cluster": cluster,
        "cluster_multiplier": cluster_info["multiplier"],
        "recommended_preset": recommended_preset,
        "score": score,
        "verdict": verdict,
        "hook_word_count": hook_wc,
        "jargon_hits": jargon_hits,
        "reasons": reasons,
        "warnings": warnings,
        "guidance": cluster_info["note"],
    }


def print_human(results: list[dict[str, Any]]) -> None:
    for idx, r in enumerate(results, 1):
        print(f"[{idx}] {r['title'] or '(untitled)'} -> {r['score']}/100 ({r['verdict']})")
        print(f"    Cluster: {r['cluster']} ({r['cluster_multiplier']}x) | Preset: {r['recommended_preset']}")
        for reason in r["reasons"]:
            print(f"    - {reason}")
        for w in r.get("warnings", []):
            print(f"    ! WARNING: {w}")
        print(f"    Tip: {r['guidance']}\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Score candidate general-AI video ideas.")
    parser.add_argument("--title", default="", help="Candidate video title")
    parser.add_argument("--cluster", default="tool_tip_build", choices=sorted(CLUSTER_CONFIG.keys()))
    parser.add_argument("--format", default="short", choices=["short", "long"], help="Target video format (default: short)")
    parser.add_argument("--hook", default="", help="Opening spoken hook (aim <= 16 words)")
    parser.add_argument("--proof", default="", help="Concrete visual proof receipt shown in 0-3s")
    parser.add_argument("--input", type=Path, default=None, help="Optional JSON file with list of idea objects")
    parser.add_argument("--min-score", type=int, default=55, help="Minimum passing score for exit 0 (default: 55)")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    ideas: list[dict[str, Any]] = []
    if args.input:
        if not args.input.exists():
            print(f"Error: input JSON not found: {args.input}", file=sys.stderr)
            return 2
        raw = json.loads(args.input.read_text(encoding="utf-8-sig"))
        ideas = raw if isinstance(raw, list) else raw.get("ideas", [])
    else:
        ideas = [{"title": args.title, "cluster": args.cluster, "format": args.format, "hook": args.hook, "proof": args.proof}]

    results = [score_idea(item) for item in ideas]
    results.sort(key=lambda r: r["score"], reverse=True)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_human(results)

    return 0 if any(r["score"] >= args.min_score for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
