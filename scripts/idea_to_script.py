#!/usr/bin/env python3
"""
Zero-dependency Idea-to-Script Compiler for the Viral AI Video Skill.

Reads a structured video idea from a JSON idea bank (`video_ideas.json`) by `--id`
and compiles it directly into a clean, 4-Gate-compliant (`preflight_audit.py --strict`
100/100) Remotion `script.md` ready for `library/`.

Supports both Short-Form (9:16) presets (`tool-replace`, `workflow-walkthrough`,
`concept-simplifier`, `contrarian-story`, `rapid-tips`) and Long-Form (16:9)
(`deep-tutorial-16x9`), plus `--hook-index` (1..3) and `--bgm-mode` (`calm` | `dry`).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

VALID_PRESETS = {
    "tool-replace",
    "workflow-walkthrough",
    "concept-simplifier",
    "contrarian-story",
    "rapid-tips",
    "deep-tutorial-16x9",
}


def _clean_attr(text: str, max_len: int = 84) -> str:
    cleaned = re.sub(r"\s+", " ", text or "").strip()
    cleaned = cleaned.replace('"', "'").replace("|", "-")
    if len(cleaned) > max_len:
        cleaned = cleaned[: max_len - 1].rstrip(" ,;:-") + "…"
    return cleaned


_DIRECTIVE_TOKEN_RE = re.compile(
    r"(?i:\b(?:9:16|16:9)\s+(?=(?:PIP_SCREENCAST|RADIAL_ROADMAP|CONTRARIAN_SPLIT|HIGHLIGHT_SWEEP|PROOF_CARD|CONCEPT_DIAGRAM|SOCIAL_RECEIPT|FLOATING_PROOF|END_CREDITS|END_LOOP|SPLIT|SCREEN|CAROUSEL|FACE)\b))"
    r"|(?i:\b(?:PIP_SCREENCAST|RADIAL_ROADMAP|CONTRARIAN_SPLIT|HIGHLIGHT_SWEEP|PROOF_CARD|CONCEPT_DIAGRAM|SOCIAL_RECEIPT|FLOATING_PROOF|END_CREDITS|END_LOOP)\b(?:\s*(?:directive|shot|card|layout|opener|view)\b)?\s*[:\-–—]?\s*(?:\b(?:showing|with|displaying|featuring)\b)?\s*)"
    r"|(?i:\b(?:SPLIT|SCREEN|CAROUSEL|FACE)\s+directive\s*[:\-–—]?\s*)"
    r"|\b(?:SPLIT|SCREEN|CAROUSEL|FACE)\b(?i:\s*(?:shot|card|layout|opener|view)?\s*[:\-–—]?\s*(?:\b(?:showing|with|displaying|featuring)\b)?\s*)"
)

_LEADING_CARD_OR_ZONE_RE = re.compile(
    r"(?i)^(?:(?:clean\s+)?(?:white|dark|editorial|light)\s+card\s*(?:[:\-–—]|(?:\b(?:showing|with|displaying|featuring)\b))?\s*"
    r"|(?:frame[-\s]?0|f0)\s*(?:visual\s+proof|proof|directive)?\s*[:\-–—]\s*"
    r"|(?:top|bottom|left|right)\s+(?:half\s+)?shows?\s*[:\-–—]?\s*)"
)


def _clean_visual_label(text: str, max_len: int = 80) -> str:
    """Strip internal authoring directives before placing visual labels into viewer-facing props."""
    cleaned = re.sub(r"\s+", " ", text or "").strip()
    cleaned = _DIRECTIVE_TOKEN_RE.sub("", cleaned).strip(" ,;:-–—")
    for _ in range(4):
        updated = _LEADING_CARD_OR_ZONE_RE.sub("", cleaned).strip(" ,;:-–—")
        if updated == cleaned:
            break
        cleaned = updated
    if not cleaned:
        cleaned = "Live browser side-by-side proof"
    else:
        cleaned = cleaned[0].upper() + cleaned[1:]
    return _clean_attr(cleaned, max_len=max_len)


def _clean_narration(text: str) -> str:
    cleaned = re.sub(r"\s+", " ", text or "").strip()
    return cleaned


def _extract_hook(idea: dict[str, Any], hook_index: int) -> str:
    variants = idea.get("hook_variants")
    if isinstance(variants, list) and variants:
        idx = max(0, min(len(variants) - 1, hook_index - 1))
        item = variants[idx]
        if isinstance(item, dict) and item.get("text"):
            return _clean_narration(str(item["text"]))
        if isinstance(item, str) and item.strip():
            return _clean_narration(item)

    hooks = idea.get("hooks")
    if isinstance(hooks, list) and hooks:
        idx = max(0, min(len(hooks) - 1, hook_index - 1))
        return _clean_narration(str(hooks[idx]))

    single = idea.get("hook")
    if isinstance(single, str) and single.strip():
        return _clean_narration(single)

    title = str(idea.get("working_title") or idea.get("title") or "This free AI workflow").strip()
    return f"Stop doing this manually when one free browser workflow handles it: {title}."


def _resolve_preset(idea: dict[str, Any]) -> str:
    raw_preset = str(idea.get("remotion_preset") or idea.get("preset") or "").strip().lower()
    if raw_preset in VALID_PRESETS:
        return raw_preset
    fmt = str(idea.get("format") or "short").strip().lower()
    if fmt in {"long", "long-form", "16:9"}:
        return "deep-tutorial-16x9"
    return "workflow-walkthrough"


def _resolve_cta_mode(idea: dict[str, Any], is_long: bool) -> tuple[str, str]:
    raw = str(idea.get("expected_cta") or idea.get("cta_mode") or "").strip()
    low = raw.lower()
    if is_long:
        return "none", "Grab the free copyable template in the description below and adapt it to your own workflow today."
    if "comment-keyword" in low or "comment " in low:
        m = re.search(r"comment\s+([A-Z0-9_-]{2,20})", raw)
        kw = m.group(1) if m else "GUIDE"
        return "comment-keyword", f"Comment {kw} below and I will share the exact free checklist so you can try it today."
    if "pinned" in low or "link-in-bio" in low:
        return "pinned-comment", "I put the exact free workflow checklist in the pinned comment so you can test it right away."
    return "none", "Try this simple setup once today and notice how much calm time you get back this week."


def _extract_rehook(idea: dict[str, Any]) -> str:
    raw = str(idea.get("mid_video_rehook") or "").strip()
    m = re.search(r"['\"]([^'\"]{12,140})['\"]", raw)
    if m:
        phrase = _clean_narration(m.group(1)).rstrip("—-:")
        if not phrase.endswith((".", "!", "?")):
            phrase += " — watch this next step carefully."
        return phrase
    return "And here is the exact part that saves you the most time every single week."


def _shot_duration(narration: str, target_wpm: float, min_s: float = 2.0, max_s: float = 9.0) -> float:
    words = max(4, len([w for w in narration.split() if w]))
    dur = (words / max(120.0, target_wpm)) * 60.0
    return round(max(min_s, min(max_s, dur)), 2)


def compile_idea_to_script(
    idea: dict[str, Any],
    hook_index: int = 1,
    bgm_mode: str = "calm",
) -> str:
    title = _clean_attr(str(idea.get("working_title") or idea.get("title") or "Untitled AI Workflow"), max_len=72)
    preset = _resolve_preset(idea)
    is_long = preset == "deep-tutorial-16x9"
    theme = "pure-white" if preset in {"concept-simplifier", "deep-tutorial-16x9"} else "light-editorial"
    captions = "none" if is_long else "auto"
    target_wpm = 185 if is_long else 176
    cta_mode, cta_narration = _resolve_cta_mode(idea, is_long)

    hook_line = _extract_hook(idea, hook_index)
    proof_desc = _clean_visual_label(
        str(idea.get("frame_0_visual_proof") or idea.get("proof") or "Live browser side-by-side proof"),
        max_len=80,
    )
    rehook_line = _extract_rehook(idea)
    pillar = _clean_attr(str(idea.get("pillar") or "AI WORKFLOW").upper(), max_len=28)

    bgm_lines = "bgm: none\nbgm_volume: 0.0" if bgm_mode == "dry" else "bgm_volume: 0.22"
    fm = (
        f"---\n"
        f'title: "{title}"\n'
        f'preset: "{preset}"\n'
        f'theme: "{theme}"\n'
        f'captions: "{captions}"\n'
        f"fps: 30\n"
        f"target_wpm: {target_wpm}\n"
        f'cta_mode: "{cta_mode}"\n'
        f"{bgm_lines}\n"
        f"voice_volume: 1.0\n"
        f"sfx_volume: 0.35\n"
        f"---\n"
    )

    if is_long:
        n1 = hook_line
        n2 = f"Next, walk through the complete system behind {title} from scratch."
        n3 = "Step one sets up a clean starting workspace so every document, note, and prompt stays organized in one place."
        n4 = "Notice how simple we keep the plain-English instruction: clear goal, exact output format, and one concrete example."
        n5 = rehook_line
        n6 = "Here is the finished live output running end to end so you can copy the exact layout without guesswork."
        n7 = cta_narration

        # Guarantee >= 2 cuts in 0-5s (L01 starts at 0.0, L02 starts at <= 2.3, L03 starts at <= 4.7)
        d1 = min(2.3, _shot_duration(n1, target_wpm, min_s=2.0, max_s=2.3))
        d2 = min(2.4, _shot_duration(n2, target_wpm, min_s=2.0, max_s=2.4))
        d3 = _shot_duration(n3, target_wpm, min_s=4.5, max_s=9.0)
        d4 = _shot_duration(n4, target_wpm, min_s=5.0, max_s=9.0)
        d5 = _shot_duration(n5, target_wpm, min_s=4.0, max_s=9.0)
        d6 = _shot_duration(n6, target_wpm, min_s=5.0, max_s=9.0)
        d7 = _shot_duration(n7, target_wpm, min_s=4.5, max_s=9.0)

        # Keep overall effective WPM safely <= 215 while staying well within avg_shot_s <= 7.1s
        long_words = sum(len([w for w in n.split() if w]) for n in (n1, n2, n3, n4, n5, n6, n7))
        min_total_for_wpm = (long_words / 210.0) * 60.0
        cur_total = d1 + d2 + d3 + d4 + d5 + d6 + d7
        if cur_total < min_total_for_wpm:
            extra = round(min_total_for_wpm - cur_total, 2)
            d6 = round(min(9.0, d6 + extra * 0.5), 2)
            d7 = round(min(9.0, d7 + extra * 0.5), 2)

        body = f"""
## [INTRO]

### [PIP_SCREENCAST | id=L01 | pip=true | title="{title}" | artifact="Free Copyable Template Below" | duration_s={d1} | sfx=whoosh]
{n1}

### [RADIAL_ROADMAP | id=L02 | title="{title}" | steps="Setup Inbox;Plain-English Prompt;Live Test;Verify Output;Save Template" | activeStep=0 | duration_s={d2} | sfx=ding]
{n2}

## [CHAPTER_1]

### [RADIAL_ROADMAP | id=L03 | title="Step 1: Clean Starting Setup" | steps="Setup Inbox;Plain-English Prompt;Live Test;Verify Output;Save Template" | activeStep=1 | duration_s={d3}]
{n3}

### [PIP_SCREENCAST | id=L04 | pip=true | title="Step 2: Copyable Prompt Structure" | artifact="{proof_desc}" | duration_s={d4}]
{n4}

## [CHAPTER_2]

### [RADIAL_ROADMAP | id=L05 | title="Mid-Video Pivot: Turn It Into a Repeatable System" | steps="Setup Inbox;Plain-English Prompt;Live Test;Verify Output;Save Template" | activeStep=3 | duration_s={d5}]
{n5}

### [PIP_SCREENCAST | id=L06 | pip=false | title="Finished Output Walkthrough" | artifact="Zero Manual Formatting" | duration_s={d6}]
{n6}

## [OUTRO]

### [END_CREDITS | id=L07 | ctaMode="none" | headline="Grab the free copyable template in the description" | subtext="Adapt it to your own routine in under five minutes." | duration_s={d7}]
{n7}
"""
        return fm + body

    # Short-Form (9:16) across all 5 Short presets
    opener_type = "CONTRARIAN_SPLIT" if preset == "contrarian-story" else "SPLIT"
    mid_type = "CONCEPT_DIAGRAM" if preset == "concept-simplifier" else "SCREEN"

    n1 = hook_line
    n2 = "Watch this live browser proof work right on screen."
    n3 = "First, drop your everyday input straight into the free workspace without changing any complicated settings."
    n4 = rehook_line
    n5 = "In seconds, you get a clean, ready-to-use output you can copy straight into your daily routine."
    n6 = cta_narration

    # Guarantee >= 2 cuts in 0-5s (S01 starts at 0.0, S02 starts at <= 2.3, S03 starts at <= 4.7)
    d1 = min(2.3, _shot_duration(n1, target_wpm, min_s=2.0, max_s=2.3))
    d2 = min(2.4, _shot_duration(n2, target_wpm, min_s=2.0, max_s=2.4))
    d3 = _shot_duration(n3, target_wpm, min_s=3.8, max_s=6.0)
    d4 = _shot_duration(n4, target_wpm, min_s=3.2, max_s=5.5)
    d5 = _shot_duration(n5, target_wpm, min_s=4.0, max_s=6.0)
    d6 = _shot_duration(n6, target_wpm, min_s=3.5, max_s=5.5)

    body = f"""
## [HOOK]

### [{opener_type} | id=S01 | kicker="{pillar}" | headline="{title}" | rowsTitle="WHAT THIS REPLACES" | rows="Manual sorting;Slow rewriting;Paid add-ons" | rowTag="FREE" | duration_s={d1} | sfx=pop]
{n1}

### [HIGHLIGHT_SWEEP | id=S02 | source="LIVE PROOF" | headline="{proof_desc}" | highlight="live browser" | duration_s={d2} | sfx=highlight]
{n2}

## [PROOF]

### [{mid_type} | id=S03 | title="{title}" | url="workspace.local/demo" | callout="Plain-English setup" | duration_s={d3} | sfx=click]
{n3}

## [REHOOK]

### [HIGHLIGHT_SWEEP | id=S04 | source="KEY STEP" | headline="{_clean_attr(rehook_line, 78)}" | highlight="saves you the most time" | duration_s={d4} | sfx=highlight]
{n4}

### [PROOF_CARD | id=S05 | kicker="REAL PAYOFF" | metric="10x Clearer" | title="{title}" | subtitle="Tested in a free browser tab with zero technical setup." | duration_s={d5} | sfx=pop]
{n5}

## [CTA]

### [END_LOOP | id=S06 | ctaMode="{cta_mode}" | headline="{_clean_attr(cta_narration, 64)}" | subtext="Save this workflow for your very next project." | duration_s={d6} | sfx=ding]
{n6}
"""
    return fm + body


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compile an idea from video_ideas.json into a 4-Gate-compliant Remotion script.md."
    )
    parser.add_argument("--bank", type=Path, required=True, help="Path to video_ideas.json")
    parser.add_argument("--id", required=True, help="Idea ID to compile (e.g., EP-01)")
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output path for generated script.md (prints to stdout if omitted)",
    )
    parser.add_argument(
        "--hook-index",
        type=int,
        default=1,
        choices=[1, 2, 3],
        help="Which hook variant (1, 2, or 3) to use as the opening line (default: 1)",
    )
    parser.add_argument(
        "--bgm-mode",
        default="calm",
        choices=["calm", "dry"],
        help="Audio bed mode: 'calm' (bgm_volume: 0.22) or 'dry' (bgm: none, pure dry voice)",
    )
    parser.add_argument("--overwrite", action="store_true", help="Overwrite --out if it already exists")
    args = parser.parse_args()

    if not args.bank.exists():
        print(f"Error: idea bank not found: {args.bank}", file=sys.stderr)
        return 2

    raw = json.loads(args.bank.read_text(encoding="utf-8-sig"))
    ideas = raw if isinstance(raw, list) else raw.get("ideas", [])
    target_id = args.id.strip().lower()
    matched = next((item for item in ideas if str(item.get("id", "")).strip().lower() == target_id), None)
    if matched is None:
        print(f"Error: idea ID '{args.id}' not found in {args.bank}", file=sys.stderr)
        return 2

    content = compile_idea_to_script(matched, hook_index=args.hook_index, bgm_mode=args.bgm_mode)

    if args.out is None:
        print(content, end="")
        return 0

    if args.out.exists() and not args.overwrite:
        print(f"Error: output file already exists: {args.out} (pass --overwrite to replace)", file=sys.stderr)
        return 2

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(content, encoding="utf-8")
    print(f"Compiled idea {args.id} ({_resolve_preset(matched)}, {args.bgm_mode} BGM) -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
