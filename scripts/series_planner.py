#!/usr/bin/env python3
"""
Zero-Dependency 5-Part Binge Series Planner for the Viral AI Video Skill.

Generates a cohesive 5-part multi-video binge curriculum:
  - 1 Anchor Long-Form (`16:9`, `deep-tutorial-16x9`)
  - 4 Feeder Shorts (`9:16`) with zero-overlap titles, self-contained micro-wins,
    Shorts->Long Related-Video funnel cues, and Watch-Next curiosity-gap bridge
    scripts (strictly avoiding "thanks for watching" / "in conclusion" outro killers).

Modes:
  - Custom theme: `--pillar "Free Tool Replacements" --theme "Free Browser AI Stack"`
  - Idea bank:    `--idea-json path/to/video_ideas.json --pillar "Everyday Productivity"`

Exit codes:
  0 = Series plan generated cleanly
  2 = Invalid arguments, missing file, or invalid JSON
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

BANNED_OUTRO_PHRASES = (
    "thanks for watching",
    "in conclusion",
    "that's it for today",
    "to recap",
    "don't forget to subscribe",
)


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def _safe_bridge(bridge: str, next_title: str) -> str:
    cleaned = _clean(bridge)
    lower = cleaned.lower()
    if not cleaned or any(p in lower for p in BANNED_OUTRO_PHRASES):
        return (
            f"Now that this step is running, the next bottleneck hits immediately—"
            f"watch '{next_title}' right here to fix it in minutes."
        )
    return cleaned


def _build_from_theme(pillar: str, theme: str) -> dict[str, Any]:
    anchor_title = _clean(f"Complete {theme}: Free Step-by-Step Guide (12 Min)")[:60]
    shorts = [
        {
            "slot": "Short 1 (Awareness Hook)",
            "id": "S1",
            "preset": "tool-replace",
            "title": _clean(f"Replace Paid Apps With Free {theme}")[:60],
            "micro_win": f"Cut one recurring monthly subscription immediately using a free {theme.lower()} browser tool.",
            "related_video_cue": f"Tap the related video right below for the full 12-minute '{anchor_title}' walkthrough.",
            "watch_next_bridge": f"Once you cancel the paid app, your prompts still sound generic—watch Short 2 right here to fix that in 30 seconds.",
        },
        {
            "slot": "Short 2 (Prompt Shortcut)",
            "id": "S2",
            "preset": "rapid-tips",
            "title": _clean(f"One 3-Line Prompt That Upgrades {theme}")[:60],
            "micro_win": "Copy one 3-line plain-English prompt that doubles output clarity on the first try.",
            "related_video_cue": f"Tap the related video below to copy all templates inside '{anchor_title}'.",
            "watch_next_bridge": "Now that your output is clean, one hidden mistake breaks repeatability—watch Short 3 next to avoid it.",
        },
        {
            "slot": "Short 3 (Contrarian Myth-Bust)",
            "id": "S3",
            "preset": "contrarian-story",
            "title": _clean(f"Why Most People Waste Hours on {theme}")[:60],
            "micro_win": "Eliminate the #1 manual copy-paste bottleneck that slows down everyday workflows.",
            "related_video_cue": f"Tap the related video below for the complete automated setup in '{anchor_title}'.",
            "watch_next_bridge": "With that mistake gone, you can turn this into a reusable weekly habit—watch Short 4 next.",
        },
        {
            "slot": "Short 4 (Workflow Proof)",
            "id": "S4",
            "preset": "workflow-walkthrough",
            "title": _clean(f"My 2-Minute Daily {theme} Checklist")[:60],
            "micro_win": "Walk through a crisp 2-minute daily routine that runs on any free browser tab.",
            "related_video_cue": f"Want every template and live demo? Tap the related video below to watch '{anchor_title}'.",
            "watch_next_bridge": f"You just saw the 2-minute daily loop—tap '{anchor_title}' right below to build the complete system from scratch.",
        },
    ]
    anchor = {
        "slot": "Anchor Long-Form (16:9)",
        "id": "L1",
        "preset": "deep-tutorial-16x9",
        "title": anchor_title,
        "end_screen_bridge_10_15s": (
            f"Your {theme.lower()} system is live, but keeping it fast every week takes one 3-line prompt—"
            f"click the card on screen right now to grab that shortcut next."
        ),
        "end_screen_elements": [
            "1x High-Relevance Next Video Card (matched to immediate next obstacle)",
            "1x Curated 5-Part Binge Series Playlist (or Subscribe circle, clear of bottom scrubber)",
        ],
    }
    return {
        "series_title": f"{theme} — 5-Part Binge Series",
        "pillar": pillar,
        "theme": theme,
        "source": "custom-theme",
        "anchor_long": anchor,
        "feeder_shorts": shorts,
        "funnel_architecture": {
            "shorts_to_long_related_video": f"Bind all 4 Feeder Shorts' native Related Video link to '{anchor_title}'.",
            "shorts_series_playlist": "Group Shorts 1->4 into a sequential Shorts Series for vertical binge sessions.",
            "outro_rule": "10-15s 3-Step Bridge (Micro-Payoff -> Curiosity-Gap Pivot -> Point & Cut); zero generic sign-off or wrap-up phrases.",
        },
    }


def _build_from_bank(bank_path: Path, pillar: str | None, theme: str | None) -> dict[str, Any]:
    raw = json.loads(bank_path.read_text(encoding="utf-8-sig"))
    items = raw if isinstance(raw, list) else (raw.get("ideas") or [])
    if not items:
        raise ValueError(f"No ideas found in {bank_path}")

    p_low = (pillar or "").strip().lower()
    t_low = (theme or "").strip().lower()

    def _matches(it: dict[str, Any]) -> bool:
        if p_low and p_low not in str(it.get("pillar") or "").lower():
            return False
        if t_low:
            blob = f"{it.get('working_title') or it.get('title') or ''} {it.get('pillar') or ''}".lower()
            if not any(tok in blob for tok in re.findall(r"[a-z0-9]+", t_low) if len(tok) >= 3):
                return False
        return True

    filtered = [it for it in items if isinstance(it, dict) and _matches(it)]
    if not filtered:
        filtered = [it for it in items if isinstance(it, dict)]

    longs = [it for it in filtered if str(it.get("format") or "").lower().startswith("long")]
    shorts_pool = [it for it in filtered if not str(it.get("format") or "").lower().startswith("long")]

    # Fallback to full bank if pillar/theme narrowed out longs or shorts
    if not longs:
        longs = [it for it in items if isinstance(it, dict) and str(it.get("format") or "").lower().startswith("long")]
    if len(shorts_pool) < 4:
        shorts_pool = [it for it in items if isinstance(it, dict) and not str(it.get("format") or "").lower().startswith("long")]

    if not longs or len(shorts_pool) < 4:
        raise ValueError("Idea bank must contain at least 1 Long-Form and 4 Short-Form ideas.")

    anchor_item = longs[0]
    anchor_title = _clean(str(anchor_item.get("working_title") or anchor_item.get("title") or "Complete AI Guide"))
    used_titles = {anchor_title.lower()}
    chosen_shorts: list[dict[str, Any]] = []
    for cand in shorts_pool:
        ct = _clean(str(cand.get("working_title") or cand.get("title") or ""))
        if ct and ct.lower() not in used_titles:
            used_titles.add(ct.lower())
            chosen_shorts.append(cand)
        if len(chosen_shorts) == 4:
            break

    resolved_pillar = pillar or str(anchor_item.get("pillar") or "General AI")
    resolved_theme = theme or resolved_pillar

    feeder_shorts: list[dict[str, Any]] = []
    slot_names = [
        "Short 1 (Awareness Hook)",
        "Short 2 (Prompt Shortcut)",
        "Short 3 (Contrarian Myth-Bust)",
        "Short 4 (Workflow Proof)",
    ]
    for idx, sh in enumerate(chosen_shorts):
        stitle = _clean(str(sh.get("working_title") or sh.get("title") or f"Short {idx + 1}"))
        next_target = (
            _clean(str(chosen_shorts[idx + 1].get("working_title") or chosen_shorts[idx + 1].get("title")))
            if idx < 3
            else anchor_title
        )
        raw_bridge = str(sh.get("next_video_bridge") or "")
        feeder_shorts.append(
            {
                "slot": slot_names[idx],
                "id": str(sh.get("id") or f"S{idx + 1}"),
                "preset": str(sh.get("remotion_preset") or sh.get("preset") or "tool-replace"),
                "title": stitle,
                "micro_win": _clean(str(sh.get("visual_proof_frame0") or sh.get("proof") or "Self-contained live AI browser win.")),
                "related_video_cue": f"Tap the related video right below for the full walkthrough: '{anchor_title}'.",
                "watch_next_bridge": _safe_bridge(raw_bridge, next_target),
            }
        )

    anchor_bridge = _safe_bridge(
        str(anchor_item.get("next_video_bridge") or ""),
        feeder_shorts[0]["title"],
    )
    return {
        "series_title": f"{resolved_theme} — 5-Part Binge Series",
        "pillar": resolved_pillar,
        "theme": resolved_theme,
        "source": str(bank_path),
        "anchor_long": {
            "slot": "Anchor Long-Form (16:9)",
            "id": str(anchor_item.get("id") or "L1"),
            "preset": "deep-tutorial-16x9",
            "title": anchor_title,
            "end_screen_bridge_10_15s": anchor_bridge,
            "end_screen_elements": [
                "1x High-Relevance Next Video Card (matched to immediate next obstacle)",
                "1x Curated 5-Part Binge Series Playlist (or Subscribe circle, clear of bottom scrubber)",
            ],
        },
        "feeder_shorts": feeder_shorts,
        "funnel_architecture": {
            "shorts_to_long_related_video": f"Bind all 4 Feeder Shorts' native Related Video link to '{anchor_title}'.",
            "shorts_series_playlist": "Group Shorts 1->4 into a sequential Shorts Series for vertical binge sessions.",
            "outro_rule": "10-15s 3-Step Bridge (Micro-Payoff -> Curiosity-Gap Pivot -> Point & Cut); zero generic sign-off or wrap-up phrases.",
        },
    }


def render_markdown(plan: dict[str, Any]) -> str:
    anchor = plan["anchor_long"]
    lines = [
        f"# {plan['series_title']}",
        "",
        f"- **Pillar:** `{plan['pillar']}`",
        f"- **Source:** `{plan['source']}`",
        f"- **Outro Rule:** {plan['funnel_architecture']['outro_rule']}",
        "",
        "## 1. Anchor Long-Form (`16:9`)",
        f"- **ID / Preset:** `{anchor['id']}` (`{anchor['preset']}`)",
        f"- **Title:** **{anchor['title']}**",
        f"- **10–15s End-Screen Bridge:** *\"{anchor['end_screen_bridge_10_15s']}\"*",
        "- **End-Screen Elements:** " + " + ".join(anchor["end_screen_elements"]),
        "",
        "## 2. Four Feeder Shorts (`9:16` -> Related Video Funnel)",
        "",
        "| Slot | ID | Preset | Title | Related-Video Funnel Cue | Watch-Next Bridge |",
        "|---|---|---|---|---|---|",
    ]
    for sh in plan["feeder_shorts"]:
        lines.append(
            f"| {sh['slot']} | `{sh['id']}` | `{sh['preset']}` | {sh['title']} | "
            f"{sh['related_video_cue']} | {sh['watch_next_bridge']} |"
        )
    lines.extend(
        [
            "",
            "## 3. Session Watch-Time Loop",
            f"- **Related Video Link:** {plan['funnel_architecture']['shorts_to_long_related_video']}",
            f"- **Shorts Series:** {plan['funnel_architecture']['shorts_series_playlist']}",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a 5-part binge series plan (1 Anchor Long-Form + 4 Feeder Shorts with Watch-Next bridges)."
    )
    parser.add_argument("--pillar", default=None, help="Content pillar (e.g. 'Free Tool Replacements')")
    parser.add_argument("--theme", default=None, help="Series theme (e.g. 'Free Browser AI Office Stack')")
    parser.add_argument("--idea-json", "--bank", dest="idea_json", type=Path, default=None, help="Optional video_ideas.json bank")
    parser.add_argument("--format", choices=("md", "json"), default="md", help="Output format (default: md)")
    parser.add_argument("--out", type=Path, default=None, help="Optional output file path")
    args = parser.parse_args()

    if args.idea_json is not None:
        if not args.idea_json.exists():
            print(f"ERROR: Idea bank not found: {args.idea_json}", file=sys.stderr)
            return 2
        try:
            plan = _build_from_bank(args.idea_json, args.pillar, args.theme)
        except Exception as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
    else:
        if not args.pillar and not args.theme:
            print("ERROR: Provide --pillar / --theme or --idea-json.", file=sys.stderr)
            return 2
        pillar = args.pillar or "General AI"
        theme = args.theme or pillar
        plan = _build_from_theme(pillar, theme)

    rendered = json.dumps(plan, indent=2, ensure_ascii=False) if args.format == "json" else render_markdown(plan)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote 5-part binge series plan to {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
