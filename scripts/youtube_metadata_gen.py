#!/usr/bin/env python3
"""
Zero-Dependency YouTube SEO Description, Chapters & Pinned Comment Generator (`yt-meta`).

Parses any `script.md` (with optional `--timing timeline.json|audio_timing.json`) and generates
a YouTube Studio-ready upload package enforcing:
  1. Above-the-Fold 2-Line Description (primary plain-English keyword + concrete outcome, <=220 chars)
  2. Resource & Binge Block (free templates/checklist + next-video playlist)
  3. Valid Timestamped Chapters (strictly 00:00 start, >=3 chapters, every chapter >=10s, exact MM:SS)
  4. 3 Plain-English Hashtags (strict 3-tag cap)
  5. Wave 9 Pinned Comment (value-first prompt, zero generic sign-offs)

Exit codes:
  0 = Metadata generated and chapter rules validated cleanly
  2 = Missing file, invalid JSON, or invalid arguments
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

from preflight_audit import estimate_timings, parse_frontmatter, parse_shots  # noqa: E402

STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with",
    "by", "from", "up", "about", "into", "over", "after", "this", "that", "these",
    "those", "your", "you", "my", "our", "how", "why", "what", "when", "where", "is",
    "are", "was", "were", "be", "been", "being", "it", "its", "as", "using", "use",
    "without", "step", "free", "new", "best", "top", "one", "two", "three", "every",
    "all", "just", "now", "more", "most", "can", "will", "not", "no", "zero", "minutes",
    "minute", "seconds", "second", "min", "sec", "paid", "apps", "app",
}

DEFAULT_FALLBACK_TAGS = ["#AIWorkflow", "#AutomationTutorial", "#ProductivityTips"]


def format_chapter_ts(seconds: int, *, use_hours: bool = False) -> str:
    sec = max(0, int(seconds))
    hours = sec // 3600
    rem = sec % 3600
    minutes = rem // 60
    secs = rem % 60
    if use_hours or hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def _normalize_timing_data(raw: dict[str, Any]) -> dict[str, Any]:
    """Accept either audio_timing.json or Remotion timeline.json (frame-based)."""
    meta = raw.get("meta") or {}
    fps = float(meta.get("fps") or raw.get("fps") or 30.0)
    entries = raw.get("shots") or raw.get("scenes") or []
    norm_entries: list[dict[str, Any]] = []
    for e in entries:
        if not isinstance(e, dict):
            continue
        item = dict(e)
        if "start_s" not in item and "startSec" not in item:
            if "startFrame" in item and "durationInFrames" in item:
                sf = float(item["startFrame"])
                df = float(item["durationInFrames"])
                item["start_s"] = sf / fps
                item["end_s"] = (sf + df) / fps
            elif "from" in item and "durationInFrames" in item:
                sf = float(item["from"])
                df = float(item["durationInFrames"])
                item["start_s"] = sf / fps
                item["end_s"] = (sf + df) / fps
        norm_entries.append(item)
    return {"shots": norm_entries}


def _clean_phrase(text: str, max_words: int = 7) -> str:
    cleaned = re.sub(r"[`*_#\[\]<>]", "", text or "").strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    cleaned = re.sub(r"^(S\d+|Shot\s*\d+|Beat\s*\d+)\s*[:\-—]\s*", "", cleaned, flags=re.IGNORECASE)
    words = cleaned.split()
    if len(words) > max_words:
        words = words[:max_words]
    result = " ".join(words).strip(" .,:;-—")
    return result


def _shot_chapter_title(shot: dict[str, Any], index: int) -> str:
    for key in ("chapter", "label", "beat", "headline", "title"):
        val = shot.get(key)
        if isinstance(val, str) and val.strip():
            title = _clean_phrase(val, max_words=6)
            if len(title) >= 3:
                return title[0].upper() + title[1:]
    narration = str(shot.get("narration") or shot.get("text") or "").strip()
    if narration:
        first_clause = re.split(r"[.!?]", narration)[0]
        title = _clean_phrase(first_clause, max_words=6)
        if len(title) >= 3:
            return title[0].upper() + title[1:]
    defaults = [
        "Hook & Finished Result",
        "Core Workflow Setup",
        "Step-by-Step Walkthrough",
        "Verification & Next Steps",
    ]
    return defaults[min(index, len(defaults) - 1)]


def build_chapters(shots: list[dict[str, Any]], total_s: float) -> tuple[list[dict[str, Any]], str | None]:
    """
    Build YouTube-valid timestamped chapters:
      - First chapter strictly at 00:00
      - >= 3 chapters in strictly ascending order
      - Every individual chapter >= 10 seconds
      - Exact MM:SS (or H:MM:SS) colon syntax
    """
    use_hours = total_s >= 3600.0
    duration_note: str | None = None

    if not shots:
        raw_points = [
            (0, "Hook & Live Finished Result"),
            (10, "Core Step-by-Step Workflow"),
            (20, "Verification & Next Steps"),
        ]
        chapters = [
            {"start_s": s, "timestamp": format_chapter_ts(s, use_hours=use_hours), "title": t}
            for s, t in raw_points
        ]
        if total_s < 30.0:
            duration_note = (
                f"Estimated script duration is {total_s:.1f}s (<30s). "
                "Template 10s chapter anchors emitted; YouTube requires >=30s total runtime for 3 chapters of >=10s each."
            )
        return chapters, duration_note

    # First pass: greedy grouping from shot start times enforcing >=10s floor
    selected: list[tuple[int, str]] = [(0, _shot_chapter_title(shots[0], 0))]
    last_start = 0
    for idx, shot in enumerate(shots[1:], start=1):
        start_s = int(round(float(shot.get("start_s", 0.0))))
        if start_s - last_start >= 10 and (total_s - start_s) >= 10.0:
            title = _shot_chapter_title(shot, len(selected))
            if title.lower() == selected[-1][1].lower():
                title = f"Step {len(selected)}: {title}"
            selected.append((start_s, title))
            last_start = start_s

    # Guarantee >= 3 chapters with >= 10s spacing
    if len(selected) < 3:
        if total_s >= 30.0:
            t1 = max(10, int(total_s // 3))
            t2 = max(t1 + 10, int((2 * total_s) // 3))
            if total_s - t2 < 10.0:
                t2 = max(t1 + 10, int(total_s - 10))
            titles = [
                _shot_chapter_title(shots[0], 0),
                _shot_chapter_title(shots[len(shots) // 2], 1),
                _shot_chapter_title(shots[-1], 2),
            ]
            # Deduplicate identical titles
            for i in range(1, 3):
                if titles[i].lower() == titles[i - 1].lower():
                    titles[i] = f"Part {i + 1}: {titles[i]}"
            selected = [(0, titles[0]), (t1, titles[1]), (t2, titles[2])]
        else:
            titles = [
                _shot_chapter_title(shots[0], 0),
                _shot_chapter_title(shots[len(shots) // 2], 1),
                _shot_chapter_title(shots[-1], 2),
            ]
            for i in range(1, 3):
                if titles[i].lower() == titles[i - 1].lower():
                    titles[i] = f"Part {i + 1}: {titles[i]}"
            selected = [(0, titles[0]), (10, titles[1]), (20, titles[2])]
            duration_note = (
                f"Estimated script duration is {total_s:.1f}s (<30s). "
                "Template 10s chapter anchors emitted; extend runtime to >=30s before enabling YouTube chapters."
            )

    # Cap at 8 concise chapters for clean scrub-bar UX
    if len(selected) > 8:
        step = max(1, len(selected) // 7)
        trimmed = [selected[0]] + selected[step::step]
        if trimmed[-1] != selected[-1] and selected[-1][0] - trimmed[-1][0] >= 10:
            trimmed.append(selected[-1])
        selected = trimmed[:8]

    chapters = [
        {
            "start_s": start_s,
            "timestamp": format_chapter_ts(start_s, use_hours=use_hours),
            "title": title,
        }
        for start_s, title in selected
    ]
    return chapters, duration_note


def validate_chapters(chapters: list[dict[str, Any]]) -> dict[str, Any]:
    errors: list[str] = []
    if len(chapters) < 3:
        errors.append(f"Need >=3 chapters, found {len(chapters)}")
    if chapters and chapters[0]["timestamp"] not in ("00:00", "0:00:00", "00:00:00"):
        errors.append(f"First chapter must start at 00:00, got {chapters[0]['timestamp']}")

    ts_re = re.compile(r"^(\d{2}:\d{2}|\d+:\d{2}:\d{2})$")
    for idx, ch in enumerate(chapters):
        if not ts_re.match(ch["timestamp"]):
            errors.append(f"Invalid timestamp syntax at index {idx}: {ch['timestamp']}")
        if idx > 0:
            gap = int(ch["start_s"]) - int(chapters[idx - 1]["start_s"])
            if gap < 10:
                errors.append(
                    f"Chapter {idx} gap is {gap}s (<10s floor): "
                    f"{chapters[idx - 1]['timestamp']} -> {ch['timestamp']}"
                )

    return {"valid": len(errors) == 0, "chapter_count": len(chapters), "errors": errors}


def build_hashtags(title: str, topic: str, fmt: str) -> list[str]:
    """Generate strictly 3 plain-English CamelCase hashtags."""
    combined = f"{topic} {title}"
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9]+", combined)
    keywords: list[str] = []
    for tok in tokens:
        low = tok.lower()
        if low in STOPWORDS or len(low) < 3:
            continue
        if low not in {k.lower() for k in keywords}:
            keywords.append(tok)

    tags: list[str] = []
    if len(keywords) >= 2:
        t1 = f"#{keywords[0].capitalize()}{keywords[1].capitalize()}"
        tags.append(t1)
    elif len(keywords) == 1:
        tags.append(f"#{keywords[0].capitalize()}Workflow")

    if len(keywords) >= 3:
        tags.append(f"#{keywords[2].capitalize()}Tutorial")
    elif fmt == "short":
        tags.append("#AIWorkflowShorts")
    else:
        tags.append("#AIWorkflow")

    for fb in DEFAULT_FALLBACK_TAGS:
        if len(tags) >= 3:
            break
        if fb.lower() not in {t.lower() for t in tags}:
            tags.append(fb)

    return tags[:3]


def _clean_full_title(text: str) -> str:
    cleaned = re.sub(r"[`*_#\[\]<>]", "", text or "").strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip(" .,:;-—")


def build_above_the_fold(title: str, topic: str, shots: list[dict[str, Any]]) -> list[str]:
    full_title = _clean_full_title(title or topic or "AI Workflow Tutorial")
    full_topic = _clean_full_title(topic or full_title)

    line1 = f"{full_title} — step-by-step plain-English workflow you can run today."
    if len(line1) > 120:
        line1 = f"{full_title} — practical step-by-step workflow."

    # Quote complete untrimmed title cleanly (never slicing mid-title)
    outcome_hint = f'Walk away with a repeatable "{full_title}" workflow, verified output, and zero fluff.'
    if shots:
        last_narr = _clean_phrase(str(shots[-1].get("narration") or ""), max_words=12)
        if len(last_narr) >= 24 and "thanks for watching" not in last_narr.lower():
            outcome_hint = f'Save hours with this "{full_title}" system — live proof, repeatable setup, and zero fluff.'
    elif full_topic != full_title:
        outcome_hint = f'Save hours on {full_topic} with "{full_title}" — live proof and zero fluff.'

    return [line1, outcome_hint]


def build_pinned_comment(title: str, topic: str) -> str:
    full_title = _clean_full_title(title or topic or "this workflow")
    return (
        f'Free checklist & prompt template for "{full_title}": [Add resource link here]\n'
        f'Question for you: Which repetitive step in "{full_title}" eats the most time in your week? '
        "Drop it below and I will build the top-voted workflow next."
    )


def generate_metadata(
    script_path: Path,
    *,
    timing_data: dict[str, Any] | None = None,
    wpm: float = 185.0,
) -> dict[str, Any]:
    raw_md = script_path.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(raw_md)
    shots = parse_shots(body)

    norm_timing = _normalize_timing_data(timing_data) if timing_data else None
    shots, total_s, _ = estimate_timings(shots, wpm, norm_timing)

    title = str(fm.get("title") or "").strip()
    if not title:
        m = re.search(r"^#\s+(.+)$", body, flags=re.MULTILINE)
        title = m.group(1).strip() if m else script_path.stem.replace("_", " ").title()

    topic = str(fm.get("topic") or fm.get("pillar") or title).strip()
    fmt = str(fm.get("format") or "long").strip().lower()
    if fmt not in ("short", "long"):
        fmt = "short" if total_s < 75.0 else "long"

    above_the_fold = build_above_the_fold(title, topic, shots)
    resource_block = [
        "Free Checklist & Templates: [Add your resource link]",
        "Watch Next (Full Binge Series): [Add next episode or playlist link]",
    ]
    chapters, duration_note = build_chapters(shots, total_s)
    chapter_validation = validate_chapters(chapters)
    hashtags = build_hashtags(title, topic, fmt)
    pinned_comment = build_pinned_comment(title, topic)

    chapter_lines = [f"{ch['timestamp']} {ch['title']}" for ch in chapters]
    full_description = "\n".join(
        [
            above_the_fold[0],
            above_the_fold[1],
            "",
            *resource_block,
            "",
            "Chapters:",
            *chapter_lines,
            "",
            " ".join(hashtags),
        ]
    )

    return {
        "script": str(script_path),
        "title": title,
        "topic": topic,
        "format": fmt,
        "total_duration_s": round(total_s, 2),
        "above_the_fold": above_the_fold,
        "resource_block": resource_block,
        "chapters": chapters,
        "chapter_validation": chapter_validation,
        "duration_note": duration_note,
        "hashtags": hashtags,
        "pinned_comment": pinned_comment,
        "full_description": full_description,
    }


def render_markdown(data: dict[str, Any]) -> str:
    lines: list[str] = [
        f"# YouTube Studio Metadata Pack — {data['title']}",
        "",
        f"- **Format:** `{data['format']}` | **Estimated Runtime:** `{data['total_duration_s']}s`",
        f"- **Chapter Validation:** `{'PASS' if data['chapter_validation']['valid'] else 'FAIL'}` "
        f"({data['chapter_validation']['chapter_count']} chapters, `00:00` anchor, `>=10s` spacing)",
    ]
    if data.get("duration_note"):
        lines.append(f"- **Runtime Note:** {data['duration_note']}")

    lines.extend(
        [
            "",
            "## 1. Above-the-Fold 2-Line Description",
            "",
            data["above_the_fold"][0],
            data["above_the_fold"][1],
            "",
            "## 2. Resource & Binge Block",
            "",
            *[f"- {r}" for r in data["resource_block"]],
            "",
            "## 3. Timestamped Chapters",
            "",
            "```text",
            *[f"{ch['timestamp']} {ch['title']}" for ch in data["chapters"]],
            "```",
            "",
            "## 4. Plain-English Hashtags (3 Max)",
            "",
            " ".join(data["hashtags"]),
            "",
            "## 5. Pinned Comment (Wave 9)",
            "",
            "```text",
            data["pinned_comment"],
            "```",
            "",
            "## Copy-Paste Full YouTube Description",
            "",
            "```text",
            data["full_description"],
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Generate YouTube Studio SEO description, >=10s timestamped chapters, 3 hashtags & pinned comment."
    )
    p.add_argument("script", type=Path, help="Path to input script.md")
    p.add_argument(
        "--timing",
        type=Path,
        default=None,
        help="Optional Remotion timeline.json or audio_timing.json for exact chapter timestamps",
    )
    p.add_argument(
        "--wpm",
        type=float,
        default=185.0,
        help="Fallback narration speed in words per minute when --timing is omitted (default: 185.0)",
    )
    p.add_argument(
        "--format",
        choices=("md", "json"),
        default="md",
        help="Output format: md (default) or json",
    )
    p.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Optional output file path (writes UTF-8 file instead of stdout)",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.script.exists():
        print(f"ERROR: Script not found: {args.script}", file=sys.stderr)
        return 2

    timing_data: dict[str, Any] | None = None
    if args.timing is not None:
        if not args.timing.exists():
            print(f"ERROR: Timing JSON not found: {args.timing}", file=sys.stderr)
            return 2
        try:
            timing_data = json.loads(args.timing.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"ERROR: Failed to parse timing JSON: {exc}", file=sys.stderr)
            return 2

    data = generate_metadata(args.script, timing_data=timing_data, wpm=args.wpm)
    rendered = (
        json.dumps(data, indent=2, ensure_ascii=False)
        if args.format == "json"
        else render_markdown(data)
    )

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote YouTube metadata ({args.format}) to {args.out}")
    else:
        print(rendered)

    return 0 if data["chapter_validation"]["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
