#!/usr/bin/env python3
"""
Zero-Dependency 5-Angle Hook A/B Test Matrix Generator & Scorer.

Takes `--topic` (or `--idea-json` + `--idea-id`) and generates + scores a
5-Angle Hook A/B Test Matrix:
  1. Curiosity Gap
  2. Contrarian Shock
  3. Quantified Before/After
  4. Instant Proof Receipt
  5. Cold Trial-Reel Non-Follower

Every variant enforces:
  - <= 16 words (3-5s hook budget)
  - Zero greeting intros (`GA03 <= 500ms`)
  - Suite 6 Viewer-as-Hero (`You > I`) framing
  - Deterministic packaging score via `packaging_scorer.py`

Exit codes:
  0 = Matrix generated and scored cleanly
  2 = Invalid arguments, missing file, or invalid JSON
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

from idea_scorer import GREETING_RE  # noqa: E402
from packaging_scorer import FIRST_PERSON_RE, SECOND_PERSON_RE, score_packaging  # noqa: E402

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from", "how",
    "in", "into", "is", "it", "of", "on", "or", "that", "the", "this", "to", "use",
    "with", "your", "you", "my", "our", "one", "1", "2", "3", "4", "5", "free", "ai",
}


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


_LEADING_TITLE_VERBS_RE = re.compile(
    r"^(?:replace\s+paid\s+|stop\s+paying\s+(?:[$€£]?\d+(?:/\w+)?\s+)?for\s+|stop\s+using\s+|"
    r"turn\s+any\s+|compare\s+\d+\s+|how\s+ai\s+|why\s+|"
    r"ditch\s+paid\s+|build\s+a\s+|add\s+)+",
    re.IGNORECASE,
)


def _topic_keywords(topic: str) -> str:
    stripped = _LEADING_TITLE_VERBS_RE.sub("", _clean(topic)).strip()
    words = re.findall(r"[A-Za-z][A-Za-z0-9'-]+", stripped or topic)
    picked: list[str] = []
    for w in words:
        lw = w.lower()
        if len(lw) >= 3 and lw not in STOP_WORDS and lw not in picked:
            picked.append(lw)
        if len(picked) >= 3:
            break
    return " ".join(picked) if picked else "daily browser workflow"


def _enforce_16w_hero(text: str, fallback: str) -> str:
    cand = _clean(text)
    if not cand or GREETING_RE.search(cand):
        cand = fallback
    words = cand.split()
    if len(words) > 16:
        cand = " ".join(words[:16]).rstrip(",;:-") + "."
    you_c = len(SECOND_PERSON_RE.findall(cand))
    i_c = len(FIRST_PERSON_RE.findall(cand))
    if you_c <= i_c:
        cand = fallback
    if not cand.endswith((".", "!", "?")):
        cand += "."
    return cand


def _load_idea(bank_path: Path, idea_id: str) -> dict[str, Any]:
    raw = json.loads(bank_path.read_text(encoding="utf-8-sig"))
    items = raw if isinstance(raw, list) else (raw.get("ideas") or [])
    target = idea_id.strip().lower()
    for item in items:
        if isinstance(item, dict) and str(item.get("id") or "").strip().lower() == target:
            return item
    raise KeyError(f"Idea ID '{idea_id}' not found in {bank_path}")


def build_matrix(topic: str, idea: dict[str, Any] | None = None) -> dict[str, Any]:
    title = _clean(topic)[:60]
    kw = _topic_keywords(title)

    bam = idea.get("before_after_metric") if (idea and isinstance(idea.get("before_after_metric"), dict)) else {}
    delta_phrase = _clean(str(bam.get("delta_label") or "45 minutes to 20 seconds"))
    if len(delta_phrase.split()) > 5:
        delta_phrase = "45 minutes to 20 seconds"

    raw_trial = _clean(str(idea.get("trial_reel_alt_hook") or "")) if idea else ""

    specs = [
        (
            "A1",
            "Curiosity Gap",
            "HIDDEN SHORTCUT",
            f"You are missing one free browser setting that handles {kw} in seconds.",
        ),
        (
            "A2",
            "Contrarian Shock",
            "STOP PAYING",
            f"Stop paying monthly apps for {kw} when your free browser works faster.",
        ),
        (
            "A3",
            "Quantified Before/After",
            "TIME SAVED",
            f"Cut your {kw} from {delta_phrase} with one plain free prompt.",
        ),
        (
            "A4",
            "Instant Proof Receipt",
            "LIVE PROOF",
            f"Watch this free browser tab finish your entire {kw} in twenty seconds.",
        ),
        (
            "A5",
            "Cold Trial-Reel Non-Follower",
            "TRY THIS FREE",
            _enforce_16w_hero(
                raw_trial,
                f"Still handling {kw} manually every week? Try your free browser tab instead.",
            ),
        ),
    ]

    variants: list[dict[str, Any]] = []
    for vid, angle, overlay, hook_raw in specs:
        fallback = f"You can finish {kw} faster today with one free browser shortcut."
        hook = _enforce_16w_hero(hook_raw, fallback)
        scored = score_packaging({"id": vid, "title": title, "hook": hook, "overlay": overlay})
        wc = len(hook.split())
        you_c = len(SECOND_PERSON_RE.findall(hook))
        i_c = len(FIRST_PERSON_RE.findall(hook))
        variants.append(
            {
                "id": vid,
                "angle": angle,
                "overlay": overlay,
                "hook": hook,
                "word_count": wc,
                "within_16w": wc <= 16,
                "zero_greetings": not bool(GREETING_RE.search(hook)),
                "you_count": you_c,
                "i_count": i_c,
                "viewer_as_hero_ok": you_c > i_c,
                "score": int(scored["score"]),
                "warnings": scored["warnings"],
            }
        )

    ranked = sorted(variants, key=lambda v: (-v["score"], v["word_count"], v["id"]))
    return {
        "topic": title,
        "source": str(idea.get("id")) if idea else "custom-topic",
        "winner_id": ranked[0]["id"],
        "winner_angle": ranked[0]["angle"],
        "winner_score": ranked[0]["score"],
        "variants": ranked,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# 5-Angle Hook A/B Test Matrix — {report['topic']}",
        "",
        f"- **Source:** `{report['source']}`",
        f"- **Top Ranked Angle:** **`{report['winner_id']}` ({report['winner_angle']} — `{report['winner_score']}/100`)**",
        "",
        "| Rank | ID | Angle | Overlay (2-4w) | Hook (<= 16w, You > I) | Words | You/I | Score |",
        "|---:|---|---|---|---|---:|---|---:|",
    ]
    for idx, v in enumerate(report["variants"], start=1):
        lines.append(
            f"| {idx} | `{v['id']}` | {v['angle']} | `{v['overlay']}` | {v['hook']} | "
            f"{v['word_count']}w | {v['you_count']}/{v['i_count']} | **{v['score']}/100** |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate and score a 5-Angle Hook A/B Test Matrix enforcing <=16w, zero greetings, and You > I."
    )
    parser.add_argument("--topic", default=None, help="Working topic or video title")
    parser.add_argument("--idea-json", "--bank", dest="idea_json", type=Path, default=None, help="Optional video_ideas.json bank")
    parser.add_argument("--idea-id", "--id", dest="idea_id", default=None, help="Idea ID inside --idea-json")
    parser.add_argument("--format", choices=("md", "json"), default="md", help="Output format (default: md)")
    parser.add_argument("--out", type=Path, default=None, help="Optional output file path")
    args = parser.parse_args()

    idea: dict[str, Any] | None = None
    if args.idea_json is not None:
        if not args.idea_json.exists():
            print(f"ERROR: Idea bank not found: {args.idea_json}", file=sys.stderr)
            return 2
        if not args.idea_id:
            print("ERROR: --idea-id is required when --idea-json is provided.", file=sys.stderr)
            return 2
        try:
            idea = _load_idea(args.idea_json, args.idea_id)
        except Exception as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
        topic = args.topic or str(idea.get("working_title") or idea.get("title") or "")
    else:
        if not args.topic:
            print("ERROR: Provide --topic or (--idea-json and --idea-id).", file=sys.stderr)
            return 2
        topic = args.topic

    report = build_matrix(topic, idea)
    rendered = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else render_markdown(report)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote 5-Angle Hook A/B Test Matrix to {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
