#!/usr/bin/env python3
"""
CCN + Confirm-the-Click Title/Hook A/B Packaging Scorer (Zero External Dependencies).

Scores and ranks 1 to N Title + Opening Hook (+ optional Overlay Text) variants on:
  - CCN Audience Fit (25 pts): penalizes Core-only dev jargon, rewards broad everyday outcomes
  - Confirm-the-Click Alignment (25 pts): measures content-keyword promise overlap between
    Title and Opening Hook, flagging clickbait disconnects
  - Title Craft (20 pts): mobile truncation (<= 60 chars), clarity, zero ALL-CAPS spam
  - Hook Craft (30 pts): 5-16w budget, zero greetings, Suite 6 Viewer-as-Hero (`You >= I`),
    Suite 6 Myth-6 digit-spam guard, and optional non-duplicate Overlay text reframe

Modes:
  - Single:   `--title "..." --hook "..." [--overlay "..."]`
  - Inline:   `--variant "Title A || Hook A" --variant "Title B || Hook B [|| Overlay B]"`
  - Batch:    `--compare variants.json` (array or `{"variants": [...]}`)

Exit codes:
  0 = Top-ranked variant passes (`>= --min-score`, and `0` warnings under `--strict`)
  1 = Top-ranked variant fails threshold (or has warnings under `--strict`)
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

from idea_scorer import GREETING_RE, JARGON_TERMS  # noqa: E402

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "can", "do", "does",
    "every", "for", "from", "get", "has", "have", "here", "how", "i", "if", "in",
    "into", "is", "it", "its", "just", "make", "me", "more", "most", "my", "no",
    "not", "now", "of", "on", "one", "only", "or", "our", "out", "right", "so",
    "stop", "that", "the", "their", "them", "then", "there", "these", "they",
    "this", "to", "two", "up", "use", "using", "watch", "we", "what", "when",
    "where", "which", "who", "why", "will", "with", "without", "you", "your",
    "you're", "youre",
}

EVERYDAY_OUTCOME_WORDS = {
    "free", "save", "hours", "minutes", "seconds", "week", "daily", "work",
    "notes", "meeting", "email", "emails", "pdf", "pdfs", "browser", "tab",
    "replace", "replaces", "paid", "apps", "app", "tool", "tools", "workflow",
    "prompt", "prompts", "plan", "planning", "study", "sheet", "checklist",
    "calendar", "inbox", "summary", "summaries", "write", "writing", "draft",
    "faster", "simple", "plain", "budget", "money", "month", "mistakes", "fix",
}

SECOND_PERSON_RE = re.compile(r"\b(?:you|your|you're|yours|yourself)\b", re.IGNORECASE)
FIRST_PERSON_RE = re.compile(r"\b(?:i|i'm|i've|my|me|mine|myself)\b", re.IGNORECASE)
DIGIT_TOKEN_RE = re.compile(r"(?:\$\d+|\d+%|\b\d+(?:\.\d+)?\b)")


def _stem(word: str) -> str:
    w = re.sub(r"[^a-z0-9]", "", word.lower())
    if len(w) > 4 and w.endswith("ing"):
        return w[:-3]
    if len(w) > 4 and w.endswith("ed"):
        return w[:-2]
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def _content_tokens(text: str) -> set[str]:
    raw = re.findall(r"[A-Za-z0-9']+", text.lower())
    tokens: set[str] = set()
    for w in raw:
        clean = w.strip("'")
        if len(clean) < 2 or clean in STOP_WORDS:
            continue
        tokens.add(_stem(clean))
    return tokens


def score_packaging(variant: dict[str, Any]) -> dict[str, Any]:
    vid = str(variant.get("id") or "V1").strip()
    title = str(variant.get("title") or "").strip()
    hook = str(variant.get("hook") or "").strip()
    overlay = str(variant.get("overlay") or "").strip()

    reasons: list[str] = []
    warnings: list[str] = []
    combined_lower = f"{title} {hook} {overlay}".lower()

    # 1. CCN Audience Fit (25 pts)
    jargon_hits = sorted(t for t in JARGON_TERMS if re.search(rf"\b{re.escape(t)}\b", combined_lower))
    everyday_hits = sorted(w for w in EVERYDAY_OUTCOME_WORDS if re.search(rf"\b{re.escape(w)}\b", combined_lower))
    ccn_pts = 20 if everyday_hits else 14
    if len(everyday_hits) >= 2:
        ccn_pts = 25
    if jargon_hits:
        penalty = min(20, len(jargon_hits) * 8)
        ccn_pts = max(0, ccn_pts - penalty)
        warnings.append(f"Core-only jargon hurts Casual/New (CCN) reach: {', '.join(jargon_hits)}.")
        reasons.append(f"CCN Audience Fit penalized for jargon ({', '.join(jargon_hits)}): +{ccn_pts}/25")
    else:
        reasons.append(f"CCN broad plain-English framing ({len(everyday_hits)} everyday outcome cues): +{ccn_pts}/25")

    # 2. Confirm-the-Click Alignment (25 pts)
    title_tokens = _content_tokens(title)
    hook_tokens = _content_tokens(hook)
    shared_tokens = sorted(title_tokens & hook_tokens)
    denom = max(1, min(len(title_tokens), len(hook_tokens)))
    overlap_ratio = round(len(shared_tokens) / denom, 2) if (title_tokens and hook_tokens) else 0.0

    if not title or not hook:
        align_pts = 0
        warnings.append("Missing title or opening hook; cannot verify Confirm-the-Click alignment.")
    elif len(shared_tokens) >= 2 or overlap_ratio >= 0.35:
        align_pts = 25
        reasons.append(f"Strong Confirm-the-Click alignment (shared: {', '.join(shared_tokens[:5])}): +25/25")
    elif len(shared_tokens) == 1:
        align_pts = 16
        reasons.append(f"Moderate Confirm-the-Click overlap (shared: {shared_tokens[0]}): +16/25")
    else:
        align_pts = 4
        warnings.append("Clickbait disconnect: 0 shared topic keywords between Title and Opening Hook.")
        reasons.append("Weak Confirm-the-Click alignment (0 shared keywords): +4/25")

    # 3. Title Craft (20 pts)
    title_len = len(title)
    title_pts = 20
    if title_len == 0:
        title_pts = 0
        warnings.append("Title is empty.")
    elif title_len <= 60:
        reasons.append(f"Title length mobile-safe ({title_len} <= 60 chars): +20/20")
    elif title_len <= 70:
        title_pts = 14
        warnings.append(f"Title slightly long for mobile ({title_len} chars; aim <= 60).")
        reasons.append(f"Title slightly long ({title_len} chars): +14/20")
    else:
        title_pts = 8
        warnings.append(f"Title truncates on mobile ({title_len} > 70 chars; trim to <= 60).")
        reasons.append(f"Title too long ({title_len} chars): +8/20")

    alpha_chars = [c for c in title if c.isalpha()]
    if len(alpha_chars) >= 8 and sum(1 for c in alpha_chars if c.isupper()) / len(alpha_chars) > 0.75:
        title_pts = max(0, title_pts - 6)
        warnings.append("Avoid ALL-CAPS shouting in Title.")

    # 4. Hook Craft + Suite 6 Viewer-as-Hero & Myth-6 Digit Check (30 pts)
    hook_words = re.findall(r"\S+", hook)
    hook_wc = len(hook_words)
    hook_pts = 0
    if 5 <= hook_wc <= 16:
        hook_pts += 16
        reasons.append(f"Hook length optimal ({hook_wc}w <= 16w): +16")
    elif 1 <= hook_wc < 5:
        hook_pts += 10
        warnings.append(f"Hook very short ({hook_wc}w); ensure full context + contrast.")
    elif hook_wc > 16:
        hook_pts += 6
        warnings.append(f"Hook exceeds 16-word short-form ceiling ({hook_wc}w).")

    if hook and GREETING_RE.search(hook):
        hook_pts = max(0, hook_pts - 10)
        warnings.append("Generic greeting in opening hook ('Hey guys' / 'Welcome' / 'In this video').")
    elif hook:
        hook_pts += 6

    you_count = len(SECOND_PERSON_RE.findall(hook))
    i_count = len(FIRST_PERSON_RE.findall(hook))
    viewer_centric = you_count > 0 and you_count >= i_count
    if viewer_centric:
        hook_pts += 6
        reasons.append(f"Suite 6 Viewer-as-Hero ('You'={you_count} >= 'I'={i_count}): +6")
    elif i_count > you_count and you_count == 0:
        hook_pts += 1
        warnings.append(f"Self-centric opener ('I'={i_count}, 'You'=0); reframe around the viewer (Suite 6).")
    else:
        hook_pts += 4

    digit_hits = DIGIT_TOKEN_RE.findall(hook)
    if len(digit_hits) >= 3:
        hook_pts = max(0, hook_pts - 4)
        warnings.append(
            f"Suite 6 Myth-6 warning: {len(digit_hits)} digit tokens in opening hook ({', '.join(digit_hits)}); avoid mechanical number-stuffing."
        )

    if overlay:
        ov_words = re.findall(r"\S+", overlay)
        if 2 <= len(ov_words) <= 7 and overlay.lower() not in hook.lower():
            hook_pts += 2
            reasons.append(f"Non-duplicate Overlay context reframe ({len(ov_words)}w): +2")
        elif overlay.lower() in hook.lower():
            warnings.append("Overlay text blindly duplicates spoken hook; use a short contrast reframe instead.")
    else:
        hook_pts += 2  # neutral when overlay not supplied

    hook_pts = max(0, min(30, hook_pts))
    total_score = max(0, min(100, ccn_pts + align_pts + title_pts + hook_pts))
    verdict = "SHIP" if total_score >= 80 else ("REVISE" if total_score >= 60 else "REWRITE")

    return {
        "id": vid,
        "title": title,
        "hook": hook,
        "overlay": overlay,
        "score": total_score,
        "verdict": verdict,
        "breakdown": {
            "ccn_audience_fit": ccn_pts,
            "confirm_the_click": align_pts,
            "title_craft": title_pts,
            "hook_craft": hook_pts,
        },
        "metrics": {
            "title_chars": title_len,
            "hook_words": hook_wc,
            "shared_keywords": shared_tokens,
            "overlap_ratio": overlap_ratio,
            "you_count": you_count,
            "i_count": i_count,
            "viewer_centric": viewer_centric,
            "digit_tokens": digit_hits,
            "jargon_hits": jargon_hits,
        },
        "reasons": reasons,
        "warnings": warnings,
    }


def parse_inline_variant(raw: str, idx: int) -> dict[str, Any]:
    parts = [p.strip() for p in raw.split("||")]
    return {
        "id": f"V{idx}",
        "title": parts[0] if len(parts) >= 1 else "",
        "hook": parts[1] if len(parts) >= 2 else "",
        "overlay": parts[2] if len(parts) >= 3 else "",
    }


def print_human(ranked: list[dict[str, Any]]) -> None:
    print(f"=== Packaging A/B Scoreboard ({len(ranked)} variant(s)) ===\n")
    for rank, r in enumerate(ranked, 1):
        winner_tag = " [WINNER]" if rank == 1 and len(ranked) > 1 else ""
        b = r["breakdown"]
        print(f"#{rank} [{r['id']}] {r['score']}/100 ({r['verdict']}){winner_tag}")
        print(f"    Title  : {r['title']} ({r['metrics']['title_chars']} chars)")
        print(f"    Hook   : {r['hook']} ({r['metrics']['hook_words']}w)")
        if r["overlay"]:
            print(f"    Overlay: {r['overlay']}")
        print(
            f"    Scores : CCN={b['ccn_audience_fit']}/25 | ConfirmClick={b['confirm_the_click']}/25 | "
            f"Title={b['title_craft']}/20 | Hook={b['hook_craft']}/30"
        )
        for w in r["warnings"]:
            print(f"    ! WARN : {w}")
        print()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score & A/B compare Title + Opening Hook packaging on CCN Fit, Confirm-the-Click, and Suite 6 craft."
    )
    parser.add_argument("--title", default="", help="Single candidate title")
    parser.add_argument("--hook", default="", help="Single candidate opening hook")
    parser.add_argument("--overlay", default="", help="Optional Frame-0 on-screen context overlay text")
    parser.add_argument(
        "--variant",
        action="append",
        default=[],
        help='Repeatable A/B variant formatted as "Title || Hook" or "Title || Hook || Overlay"',
    )
    parser.add_argument("--compare", type=Path, default=None, help="JSON file of variants (list or {'variants': [...]})")
    parser.add_argument("--min-score", type=int, default=70, help="Minimum winning score for exit 0 (default: 70)")
    parser.add_argument("--strict", action="store_true", help="Fail if winning variant has any warnings")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    variants: list[dict[str, Any]] = []
    if args.compare is not None:
        if not args.compare.exists() or not args.compare.is_file():
            print(f"Error: compare JSON not found: {args.compare}", file=sys.stderr)
            return 2
        try:
            raw = json.loads(args.compare.read_text(encoding="utf-8-sig"))
        except json.JSONDecodeError as exc:
            print(f"Error: invalid JSON in {args.compare}: {exc}", file=sys.stderr)
            return 2
        items = raw if isinstance(raw, list) else raw.get("variants", [])
        if not isinstance(items, list) or not items:
            print(f"Error: no variants found in {args.compare}", file=sys.stderr)
            return 2
        variants.extend(items)
    elif args.variant:
        for idx, raw_v in enumerate(args.variant, 1):
            variants.append(parse_inline_variant(raw_v, idx))
    elif args.title or args.hook:
        variants.append({"id": "V1", "title": args.title, "hook": args.hook, "overlay": args.overlay})
    else:
        print("Error: supply --title/--hook, --variant, or --compare <file.json>.", file=sys.stderr)
        return 2

    ranked = [score_packaging(v) for v in variants]
    ranked.sort(key=lambda r: (r["score"], -len(r["warnings"])), reverse=True)
    winner = ranked[0]
    passed = winner["score"] >= args.min_score and (not args.strict or len(winner["warnings"]) == 0)

    payload = {
        "winner_id": winner["id"],
        "winner_score": winner["score"],
        "pass": passed,
        "min_score": args.min_score,
        "strict": args.strict,
        "variants": ranked,
    }
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print_human(ranked)

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
