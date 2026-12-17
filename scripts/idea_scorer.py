#!/usr/bin/env python3
"""
General-AI Video Idea Scorer (Calibrated to Suite 5 Organic Multipliers, N=325 / n=299 organic across 53 creators).

Scores candidate video ideas against:
  - Verified Suite 5 organic topic-cluster performance multipliers (paid-ad outliers excluded)
  - Hook constraints (<= 16 words, zero generic greeting, clear tension/payoff)
  - Visual proof receipt availability
  - Non-technical general-audience accessibility (jargon penalty)

Supports single-idea CLI flags or batch JSON (`--input ideas.json`).
Backward-compatible with legacy cluster keys (`tool_tip_build`, `tech_drama_warning`,
`human_story_scifi`, `model_news_breakthrough`).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

# Suite 5 verified organic general-AI topic-cluster multipliers (N=325 corpus / 53 creators, n=299 organic, paid-ad outliers excluded)
CLUSTER_CONFIG: dict[str, dict[str, Any]] = {
    "free_tool_hack": {
        "multiplier": 4.04,
        "viral_rate_pct": 79.4,
        "base_score": 32,
        "recommended_preset": "tool-replace",
        "note": "Tier-1 #1 organic multiplier & win rate (4.04x, 79.4% viral); pair with live browser demo + pinned/keyword CTA.",
    },
    "prompt_trick": {
        "multiplier": 3.59,
        "viral_rate_pct": 68.0,
        "base_score": 31,
        "recommended_preset": "rapid-tips",
        "note": "Tier-1 evergreen multiplier (3.59x, 68.0% viral); show clear before/after output on screen.",
    },
    "ai_comparison": {
        "multiplier": 3.46,
        "viral_rate_pct": 64.7,
        "base_score": 31,
        "recommended_preset": "tool-replace",
        "note": "Tier-1 high-certainty comparison (3.46x, 64.7% viral); run a real side-by-side live task test.",
    },
    "human_story_contrarian": {
        "multiplier": 3.24,
        "viral_rate_pct": 56.2,
        "base_score": 30,
        "recommended_preset": "contrarian-story",
        "note": "Tier-1 validated contrarian/human-stakes tier (3.24x med, 56.2% viral across 16 creators); lead with split-screen + none CTA.",
    },
    "plain_english_ai_news": {
        "multiplier": 3.11,
        "viral_rate_pct": 53.5,
        "base_score": 30,
        "recommended_preset": "concept-simplifier",
        "note": "High-upside plain-English news tier (3.11x med, 53.5% viral); rescue with an everyday analogy on white canvas.",
    },
    "non_coder_workflow": {
        "multiplier": 1.03,
        "viral_rate_pct": 45.1,
        "base_score": 22,
        "recommended_preset": "workflow-walkthrough",
        "note": "Execution-sensitive workflow tier (1.03x med, 45.1% viral); show finished result at Frame 0 + crisp steps.",
    },
    "everyday_productivity": {
        "multiplier": 0.98,
        "viral_rate_pct": 45.7,
        "base_score": 22,
        "recommended_preset": "workflow-walkthrough",
        "note": "Everyday utility tier (0.98x med, 45.7% viral); quantify exact time saved at Frame 0 with concrete proof.",
    },
    "promo_event": {
        "multiplier": 0.81,
        "viral_rate_pct": 0.0,
        "base_score": 6,
        "recommended_preset": "tool-replace",
        "note": "Reject/reframe tier (0.81x med, 0/6 = 0% viral): convert announcement into a concrete free user workflow.",
    },
}

LEGACY_CLUSTER_ALIASES: dict[str, str] = {
    "tool_tip_build": "free_tool_hack",
    "tech_drama_warning": "human_story_contrarian",
    "human_story_scifi": "human_story_contrarian",
    "model_news_breakthrough": "plain_english_ai_news",
}

ALL_VALID_CLUSTERS = sorted(set(CLUSTER_CONFIG.keys()) | set(LEGACY_CLUSTER_ALIASES.keys()))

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
    raw_cluster = str(idea.get("cluster") or "free_tool_hack").strip().lower()
    canonical_cluster = LEGACY_CLUSTER_ALIASES.get(raw_cluster, raw_cluster)
    fmt = str(idea.get("format") or "short").strip().lower()
    hook_val = idea.get("hook")
    if not hook_val and isinstance(idea.get("hooks"), list) and idea["hooks"]:
        hook_val = idea["hooks"][0]
    hook = str(hook_val or "").strip()
    proof = str(idea.get("proof") or idea.get("frame_0_proof") or idea.get("visual_proof") or "").strip()

    warnings: list[str] = []
    if canonical_cluster in CLUSTER_CONFIG:
        cluster_info = CLUSTER_CONFIG[canonical_cluster]
        alias_note = f" -> '{canonical_cluster}'" if raw_cluster != canonical_cluster else ""
        reasons: list[str] = [
            f"Cluster '{raw_cluster}'{alias_note} ({cluster_info['multiplier']}x Suite 5 organic tier): +{cluster_info['base_score']}"
        ]
    else:
        cluster_info = {
            "multiplier": 1.0,
            "viral_rate_pct": 0.0,
            "base_score": 12,
            "recommended_preset": "tool-replace",
            "note": f"Unknown cluster '{raw_cluster}'; classify into one of: {', '.join(sorted(CLUSTER_CONFIG.keys()))}.",
        }
        warnings.append(f"Unrecognized cluster '{raw_cluster}'; no cluster multiplier bonus awarded (+12 neutral base).")
        reasons = [f"Unknown cluster '{raw_cluster}' (1.0x neutral fallback): +12"]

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
        "cluster": canonical_cluster,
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
    parser = argparse.ArgumentParser(description="Score candidate general-AI video ideas against Suite 5 organic multipliers.")
    parser.add_argument("--title", default="", help="Candidate video title")
    parser.add_argument("--cluster", default="free_tool_hack", choices=ALL_VALID_CLUSTERS)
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
