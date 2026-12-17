#!/usr/bin/env python3
"""
Zero-Dependency Multi-Platform Cross-Posting Pack Generator (`crosspost`).

Generates a ready-to-publish 3-platform distribution kit (YouTube Shorts, Instagram Reels,
and TikTok) from any `script.md` or raw `--topic`, enforcing:
  - Watermark-free clean master export checklist (1080x1920 @ 30fps, -14 LUFS / -1 dBTP)
  - Universal Tri-Platform Safe-Zone Envelope (y: 220..1455px, x: 48..948px)
  - Platform-tailored Titles/Captions, Cover Crop Specs, Hashtag Caps, Audio & CTA Deltas

Exit codes:
  0 = Cross-post pack generated cleanly
  2 = Missing file or invalid arguments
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
    "by", "from", "up", "into", "over", "after", "this", "that", "your", "you", "my",
    "our", "how", "why", "what", "when", "where", "is", "are", "was", "were", "be",
    "it", "its", "as", "using", "use", "without", "step", "free", "new", "best", "top",
    "one", "two", "three", "every", "all", "just", "now", "more", "most", "can", "will",
    "not", "no", "zero", "minutes", "minute", "seconds", "second", "paid", "apps", "app",
}

FALLBACK_TAGS = ["#AIWorkflow", "#ProductivityTips", "#AITutorial", "#TimeSavingTips", "#EverydayAI"]


def _clean_text(text: str) -> str:
    cleaned = re.sub(r"[`*_#\[\]<>]", "", text or "").strip()
    return re.sub(r"\s+", " ", cleaned).strip(" .,:;-—")


def _extract_tags(title: str, topic: str, count: int) -> list[str]:
    combined = f"{topic} {title}"
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9]+", combined)
    kws: list[str] = []
    for tok in tokens:
        low = tok.lower()
        if low in STOPWORDS or len(low) < 3:
            continue
        if low not in {k.lower() for k in kws}:
            kws.append(tok)

    tags: list[str] = []
    if len(kws) >= 2:
        tags.append(f"#{kws[0].capitalize()}{kws[1].capitalize()}")
    elif len(kws) == 1:
        tags.append(f"#{kws[0].capitalize()}Workflow")
    if len(kws) >= 3:
        tags.append(f"#{kws[2].capitalize()}Tips")
    if len(kws) >= 4:
        tags.append(f"#{kws[3].capitalize()}Guide")

    for fb in FALLBACK_TAGS:
        if len(tags) >= count:
            break
        if fb.lower() not in {t.lower() for t in tags}:
            tags.append(fb)
    return tags[:count]


def _derive_keyword(title: str, topic: str) -> str:
    for tok in re.findall(r"[A-Za-z]{4,10}", f"{topic} {title}"):
        if tok.lower() not in STOPWORDS:
            return tok.upper()
    return "PLAN"


def build_crosspost_pack(
    *,
    title: str,
    topic: str,
    fmt: str,
    hook_line: str = "",
    duration_s: float | None = None,
    script_path: str | None = None,
) -> dict[str, Any]:
    full_title = _clean_text(title or topic or "Plain-English AI Workflow")
    full_topic = _clean_text(topic or full_title)
    clean_hook = _clean_text(hook_line) or f"Stop wasting hours on {full_topic.lower()} when this free workflow runs in seconds."
    keyword = _derive_keyword(full_title, full_topic)

    yt_title = full_title if len(full_title) <= 70 else (full_title[:67].rstrip() + "...")
    yt_tags = _extract_tags(full_title, full_topic, 3)
    ig_tags = _extract_tags(full_title, full_topic, 4)
    tt_tags = _extract_tags(full_title, full_topic, 4)

    safe_zone = {
        "canvas": "1080x1920 (9:16)",
        "top_min_px": 220,
        "bottom_max_px": 1455,
        "left_min_px": 48,
        "right_max_px": 948,
        "ig_grid_cover_crop": "1080x1440 (3:4) centered inside 1080x1920",
    }

    master_export_checklist = [
        "Export clean 1080x1920 @ 30fps H.264 MP4 with ZERO platform watermarks or end-logos.",
        "Normalize master voice to -14.0 LUFS / -1.0 dBTP (dry voice or ducked BGM <= -28 dBFS).",
        "Verify all captions, overlays, and cards stay within y=220..1455px and x=48..948px (pipeline.py safe-zone).",
        "Upload the clean master file natively to each platform — never rip watermarked MP4s across apps.",
    ]

    repurpose_note: str | None = None
    if fmt == "long":
        repurpose_note = (
            "Input is Long-Form (16:9). Do NOT letterbox 16:9 onto vertical feeds — run "
            "`python scripts/pipeline.py repurpose --in <script.md> --clips 4` to extract native 9:16 clips first."
        )

    platforms = {
        "youtube_shorts": {
            "platform": "YouTube Shorts",
            "title": yt_title,
            "description": (
                f"{full_title} — step-by-step plain-English workflow.\n"
                f"Free checklist & prompt template in the pinned comment.\n\n"
                f"{' '.join(yt_tags)}"
            ),
            "hashtags": yt_tags,
            "cover_spec": "Select sharpest Frame-0 proof frame via YouTube Studio mobile (zero cluttered text).",
            "caption_audio_rule": "Burned-in safe-zone captions (GA02) + dry voice or ducked BGM <= -28 dBFS.",
            "cta_action": "Attach Related Long-Form Video + post Pinned Comment within 5 minutes of upload.",
            "pinned_comment": (
                f'Free checklist for "{full_title}": [Add link]\n'
                f'Which repetitive step in "{full_title}" would you automate first?'
            ),
        },
        "instagram_reels": {
            "platform": "Instagram Reels",
            "caption": (
                f"{clean_hook}\n\n"
                f'Comment "{keyword}" to get the free checklist for "{full_title}".\n\n'
                f"{' '.join(ig_tags)}"
            ),
            "hashtags": ig_tags,
            "cover_spec": "Custom 1080x1920 cover with 0-3 word headline strictly inside center 3:4 (1080x1440) profile grid safe box.",
            "caption_audio_rule": "Burned-in safe-zone captions (essential for muted autoplay) + dry voice or subtle native sound <= 5-8%.",
            "cta_action": f'Single-word Comment-Keyword trigger ("{keyword}") or cold-audience Trial Reel A/B hook test.',
            "comment_keyword": keyword,
        },
        "tiktok": {
            "platform": "TikTok",
            "caption": (
                f"{full_title}: {clean_hook} "
                f"Save this to run the workflow later. {' '.join(tt_tags)}"
            ),
            "hashtags": tt_tags,
            "cover_spec": "High-contrast Frame-0 proof frame + optional 3-5 word native cover label inside y=220..1455px.",
            "caption_audio_rule": "Burned-in captions above y=1455px (clears bottom ticker) + dry voice or native sound <= 5%.",
            "cta_action": "Seamless Loop / Save-for-later utility + value-first Pinned Comment.",
            "pinned_comment": f'Want the step-by-step checklist for "{full_title}"? Drop a question below.',
        },
    }

    return {
        "source_script": script_path,
        "title": full_title,
        "topic": full_topic,
        "format": fmt,
        "estimated_duration_s": round(duration_s, 2) if duration_s is not None else None,
        "repurpose_note": repurpose_note,
        "safe_zone": safe_zone,
        "master_export_checklist": master_export_checklist,
        "platforms": platforms,
    }


def render_markdown(pack: dict[str, Any]) -> str:
    lines: list[str] = [
        f"# 3-Platform Cross-Posting Kit — {pack['title']}",
        "",
        f"- **Format:** `{pack['format']}`"
        + (f" | **Estimated Runtime:** `{pack['estimated_duration_s']}s`" if pack["estimated_duration_s"] else ""),
        f"- **Universal Tri-Platform Safe Zone (`1080x1920`):** `top >= {pack['safe_zone']['top_min_px']}px`, "
        f"`bottom <= {pack['safe_zone']['bottom_max_px']}px`, `left >= {pack['safe_zone']['left_min_px']}px`, "
        f"`right <= {pack['safe_zone']['right_max_px']}px`",
    ]
    if pack.get("repurpose_note"):
        lines.append(f"- **Repurpose Note:** {pack['repurpose_note']}")

    lines.extend(["", "## 1. Watermark-Free Master Export Checklist", ""])
    for item in pack["master_export_checklist"]:
        lines.append(f"- [ ] {item}")

    yt = pack["platforms"]["youtube_shorts"]
    lines.extend(
        [
            "",
            "## 2. YouTube Shorts",
            "",
            f"- **Title (`<= 70` chars):** `{yt['title']}`",
            f"- **Cover Spec:** {yt['cover_spec']}",
            f"- **Captions & Audio:** {yt['caption_audio_rule']}",
            f"- **CTA / Funnel:** {yt['cta_action']}",
            "- **Description:**",
            "```text",
            yt["description"],
            "```",
            "- **Pinned Comment:**",
            "```text",
            yt["pinned_comment"],
            "```",
        ]
    )

    ig = pack["platforms"]["instagram_reels"]
    lines.extend(
        [
            "",
            "## 3. Instagram Reels",
            "",
            f"- **Cover Spec (`3:4` Grid Safe):** {ig['cover_spec']}",
            f"- **Captions & Audio:** {ig['caption_audio_rule']}",
            f"- **CTA / Funnel:** {ig['cta_action']}",
            "- **Caption:**",
            "```text",
            ig["caption"],
            "```",
        ]
    )

    tt = pack["platforms"]["tiktok"]
    lines.extend(
        [
            "",
            "## 4. TikTok",
            "",
            f"- **Cover Spec:** {tt['cover_spec']}",
            f"- **Captions & Audio:** {tt['caption_audio_rule']}",
            f"- **CTA / Funnel:** {tt['cta_action']}",
            "- **Caption:**",
            "```text",
            tt["caption"],
            "```",
            "- **Pinned Comment:**",
            "```text",
            tt["pinned_comment"],
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Generate a 3-platform cross-posting kit (YouTube Shorts, Instagram Reels, TikTok)."
    )
    p.add_argument(
        "--script",
        type=Path,
        default=None,
        help="Optional input script.md to extract title, topic, format, and hook",
    )
    p.add_argument(
        "--topic",
        type=str,
        default="",
        help="Video topic or title when --script is omitted (or override)",
    )
    p.add_argument(
        "--format",
        choices=("short", "long"),
        default=None,
        help="Source format: short (default) or long (auto-detected when --script is provided)",
    )
    p.add_argument(
        "--wpm",
        type=float,
        default=185.0,
        help="Fallback narration speed in words per minute when --script is provided (default: 185.0)",
    )
    p.add_argument(
        "--json",
        action="store_true",
        help="Output structured JSON instead of Markdown",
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

    title = args.topic.strip()
    topic = args.topic.strip()
    fmt = args.format or "short"
    hook_line = ""
    duration_s: float | None = None
    script_str: str | None = None

    if args.script is not None:
        if not args.script.exists():
            print(f"ERROR: Script not found: {args.script}", file=sys.stderr)
            return 2
        script_str = str(args.script)
        raw_md = args.script.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(raw_md)
        shots = parse_shots(body)
        shots, total_s, _ = estimate_timings(shots, args.wpm, None)
        duration_s = total_s

        if not title:
            title = str(fm.get("title") or "").strip()
            if not title:
                m = re.search(r"^#\s+(.+)$", body, flags=re.MULTILINE)
                title = m.group(1).strip() if m else args.script.stem.replace("_", " ").title()
        if not topic:
            topic = str(fm.get("topic") or fm.get("pillar") or title).strip()
        if args.format is None:
            fm_fmt = str(fm.get("format") or "").strip().lower()
            preset = str(fm.get("preset") or "").lower()
            if fm_fmt in ("short", "long"):
                fmt = fm_fmt
            else:
                fmt = "long" if ("16x9" in preset or "long" in preset or total_s >= 90.0) else "short"
        if shots:
            hook_line = str(shots[0].get("narration") or "").strip()

    if not title and not topic:
        print("ERROR: Provide either --script <path> or --topic \"<topic>\".", file=sys.stderr)
        return 2

    pack = build_crosspost_pack(
        title=title,
        topic=topic,
        fmt=fmt,
        hook_line=hook_line,
        duration_s=duration_s,
        script_path=script_str,
    )
    rendered = json.dumps(pack, indent=2, ensure_ascii=False) if args.json else render_markdown(pack)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote 3-platform cross-posting kit to {args.out}")
    else:
        print(rendered)

    return 0


if __name__ == "__main__":
    sys.exit(main())
