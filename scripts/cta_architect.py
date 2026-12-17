#!/usr/bin/env python3
"""
Zero-Dependency Retention-Safe CTA & Lead-Magnet Architect (`cta`).

Audits any `script.md` for banned early-exit outro phrases and CTA timing violations
(<= 3.0s tail window for Shorts; bridge-only close for Long-Form), and generates 4
ready-to-speak retention-safe CTA variants:
  1. Seamless Loop
  2. Pinned-Comment Resource Bridge
  3. Comment-Keyword Trigger
  4. End-Screen Binge Bridge

Exit codes:
  0 = Clean audit pass (or standalone generator mode succeeded)
  1 = Script audit failed (banned early-exit phrase or CTA timing violation)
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

BANNED_OUTRO_PATTERNS: list[tuple[str, str]] = [
    (r"\bthanks?\s+for\s+watching\b", "thanks for watching"),
    (r"\bdon'?t\s+forget\s+to\s+like\s+and\s+subscribe\b", "don't forget to like and subscribe"),
    (r"\blike\s+and\s+subscribe\b", "like and subscribe"),
    (r"\bsmash\s+that\s+like\b", "smash that like"),
    (r"\bhit\s+that\s+subscribe\b", "hit that subscribe"),
    (r"\bsee\s+you\s+in\s+the\s+next\s+(one|video)\b", "see you in the next one"),
    (r"\bthat'?s\s+all\s+for\s+today\b", "that's all for today"),
    (r"\bin\s+conclusion\b", "in conclusion"),
    (r"\bto\s+wrap\s+up\b", "to wrap up"),
    (r"\bsubscribe\s+to\s+(the|my)\s+channel\b", "subscribe to the channel"),
    (r"\bfollow\s+for\s+more\b", "follow for more"),
]

CTA_HINT_RE = re.compile(
    r"\b(pinned\s+comment|comment\s+['\"]?[A-Z]{3,}|link\s+in\s+(bio|description)|watch\s+this\s+next|next\s+video|grab\s+the\s+free)\b",
    re.IGNORECASE,
)

STOPWORDS = {
    "a", "an", "the", "and", "or", "for", "of", "to", "in", "on", "with", "free",
    "ai", "your", "my", "our", "how", "build", "make", "using", "use", "this",
    "that", "step", "guide", "system", "workflow", "tool", "tools", "app", "apps",
}


def _normalize_timing_data(raw: dict[str, Any]) -> dict[str, Any]:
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


def _clean_text(text: str) -> str:
    cleaned = re.sub(r"[`*_#\[\]<>]", "", text or "").strip()
    return re.sub(r"\s+", " ", cleaned).strip(" .,:;-—")


def _derive_keyword(topic: str, resource: str) -> str:
    for source in (resource, topic):
        for tok in re.findall(r"[A-Za-z]{4,12}", source or ""):
            low = tok.lower()
            if low not in STOPWORDS:
                return tok.upper()
    return "CHECKLIST"


def _recommended_variant(fmt: str, goal: str) -> str:
    if fmt == "long":
        if goal == "subscribers":
            return "end_screen_binge_bridge"
        if goal in ("saves", "email"):
            return "pinned_comment_resource"
        return "end_screen_binge_bridge"
    # Short-Form 9:16
    if goal == "email":
        return "comment_keyword_trigger"
    if goal == "saves":
        return "pinned_comment_resource"
    if goal == "shares":
        return "seamless_loop"
    return "seamless_loop"


def generate_cta_variants(
    *,
    fmt: str,
    goal: str,
    topic: str,
    resource: str,
) -> dict[str, Any]:
    clean_topic = _clean_text(topic) or "this AI workflow"
    clean_resource = _clean_text(resource) or "free checklist & prompt template"
    keyword = _derive_keyword(clean_topic, clean_resource)
    recommended = _recommended_variant(fmt, goal)

    if fmt == "short":
        loop_script = (
            f"And that single tweak is the exact reason why—[cut straight into Frame 0 hook on {clean_topic}]"
        )
        pinned_script = (
            f"The {clean_resource} is in the pinned comment so you can run {clean_topic} in two minutes."
        )
        keyword_script = (
            f'Comment "{keyword}" and I will drop the {clean_resource} for {clean_topic}.'
        )
        binge_script = (
            f"Want the full step-by-step build? Tap the related video below to see the complete {clean_topic} setup."
        )
    else:
        loop_script = (
            f"Now that you have seen {clean_topic} run end-to-end, rewatch the 00:00 benchmark to verify your own output matches."
        )
        pinned_script = (
            f"Grab the {clean_resource} from the pinned comment so you can copy-paste every step of {clean_topic} right now."
        )
        keyword_script = (
            f'Drop "{keyword}" in the comments if you want the {clean_resource} and tell me which bottleneck to automate next.'
        )
        binge_script = (
            f"Now that {clean_topic} is running smoothly, the next bottleneck is automating your weekly review—click the video on screen to build that system in 8 minutes."
        )

    variants = [
        {
            "id": "seamless_loop",
            "label": "Seamless Loop",
            "timing_window": "Final 1.5–2.5s (Shorts) / Callback (Long)",
            "best_for": "Replay velocity, shares & zero retention cliff",
            "spoken_line": loop_script,
            "recommended": recommended == "seamless_loop",
        },
        {
            "id": "pinned_comment_resource",
            "label": "Pinned-Comment Resource Bridge",
            "timing_window": "<= 3.0s tail (Shorts) / Mid-video soft mention or final 5s (Long)",
            "best_for": "Saves, bookmarks & frictionless lead-magnet clicks",
            "spoken_line": pinned_script,
            "recommended": recommended == "pinned_comment_resource",
        },
        {
            "id": "comment_keyword_trigger",
            "label": "Comment-Keyword Trigger",
            "timing_window": "<= 3.0s right after visual proof lands",
            "best_for": "Email opt-ins & high comment velocity",
            "keyword": keyword,
            "spoken_line": keyword_script,
            "recommended": recommended == "comment_keyword_trigger",
        },
        {
            "id": "end_screen_binge_bridge",
            "label": "End-Screen Binge Bridge",
            "timing_window": "Final 10–15s bridge-only (Long) / Related Video tap (Shorts)",
            "best_for": "Subscribers & multi-video session time",
            "spoken_line": binge_script,
            "recommended": recommended == "end_screen_binge_bridge",
        },
    ]

    return {
        "format": fmt,
        "goal": goal,
        "topic": clean_topic,
        "resource": clean_resource,
        "recommended_id": recommended,
        "variants": variants,
    }


def audit_script_cta(
    script_path: Path,
    *,
    timing_data: dict[str, Any] | None = None,
    wpm: float = 185.0,
) -> tuple[dict[str, Any], str, str]:
    raw_md = script_path.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(raw_md)
    shots = parse_shots(body)

    norm_timing = _normalize_timing_data(timing_data) if timing_data else None
    shots, total_s, _ = estimate_timings(shots, wpm, norm_timing)

    title = str(fm.get("title") or "").strip()
    if not title:
        m = re.search(r"^#\s+(.+)$", body, flags=re.MULTILINE)
        title = m.group(1).strip() if m else script_path.stem.replace("_", " ").title()

    fmt = str(fm.get("format") or "").strip().lower()
    if fmt not in ("short", "long"):
        preset = str(fm.get("preset") or "").lower()
        fmt = "long" if ("16x9" in preset or "long" in preset or total_s >= 90.0) else "short"

    cta_mode = str(fm.get("cta_mode") or "none").strip().lower()
    violations: list[dict[str, Any]] = []
    warnings: list[str] = []

    # 1. Check frontmatter cta_mode
    if cta_mode in ("follow", "subscribe", "like-subscribe", "generic"):
        violations.append(
            {
                "rule": "V02_BANNED_CTA_MODE",
                "detail": f"Frontmatter cta_mode='{cta_mode}' is banned; use 'none', 'pinned-comment', or 'comment-keyword'.",
            }
        )

    # 2. Scan all shots (or raw body if no shots) for banned early-exit phrases
    if shots:
        for shot in shots:
            narr = str(shot.get("narration") or "")
            sid = str(shot.get("id") or "shot")
            for pat, label in BANNED_OUTRO_PATTERNS:
                if re.search(pat, narr, flags=re.IGNORECASE):
                    violations.append(
                        {
                            "rule": "BANNED_EARLY_EXIT_PHRASE",
                            "shot_id": sid,
                            "phrase": label,
                            "detail": f"Shot {sid} contains banned early-exit phrase '{label}' (triggers retention cliff).",
                        }
                    )
    else:
        for pat, label in BANNED_OUTRO_PATTERNS:
            if re.search(pat, body, flags=re.IGNORECASE):
                violations.append(
                    {
                        "rule": "BANNED_EARLY_EXIT_PHRASE",
                        "shot_id": "body",
                        "phrase": label,
                        "detail": f"Script body contains banned early-exit phrase '{label}' (triggers retention cliff).",
                    }
                )

    # 3. Check CTA timing window on final shot / CTA beats
    cta_timing_ok = True
    cta_tail_duration_s = 0.0
    if shots:
        last_shot = shots[-1]
        last_narr = str(last_shot.get("narration") or "")
        last_beat = str(last_shot.get("beat") or last_shot.get("section") or "").upper()
        last_start = float(last_shot.get("start_s", 0.0))
        last_end = float(last_shot.get("end_s", total_s))
        last_dur = max(0.0, last_end - last_start)

        is_cta_beat = (
            bool(CTA_HINT_RE.search(last_narr))
            or (cta_mode != "none" and ("CTA" in last_beat or "OUTRO" in last_beat))
        )
        if is_cta_beat:
            cta_tail_duration_s = round(last_dur, 2)
            if fmt == "short" and last_dur > 3.5:
                # Allow 0.5s grace over 3.0s for WPM estimation variance, flag > 3.5s
                cta_timing_ok = False
                violations.append(
                    {
                        "rule": "SHORT_CTA_TIMING_WINDOW",
                        "shot_id": str(last_shot.get("id") or "final"),
                        "duration_s": cta_tail_duration_s,
                        "detail": (
                            f"Short-Form CTA beat lasts {cta_tail_duration_s}s (> 3.0s retention-safe ceiling). "
                            "Trim CTA to <= 10 words / <= 3.0s or convert to a Seamless Loop."
                        ),
                    }
                )
            elif fmt == "long" and last_dur > 18.0:
                warnings.append(
                    f"Long-Form closing bridge is {cta_tail_duration_s}s (target 10–15s tight End-Screen Bridge)."
                )

    audit = {
        "script": str(script_path),
        "format": fmt,
        "cta_mode": cta_mode,
        "total_duration_s": round(total_s, 2),
        "cta_tail_duration_s": cta_tail_duration_s,
        "cta_timing_ok": cta_timing_ok,
        "pass": len(violations) == 0,
        "violation_count": len(violations),
        "violations": violations,
        "warnings": warnings,
    }
    return audit, fmt, title


def render_markdown(payload: dict[str, Any]) -> str:
    lines: list[str] = [
        f"# Retention-Safe CTA Architect — {payload['topic']}",
        "",
        f"- **Format:** `{payload['format']}` | **Goal:** `{payload['goal']}` | **Resource:** {payload['resource']}",
        f"- **Recommended Primary CTA:** `{payload['recommended_id']}`",
    ]

    audit = payload.get("audit")
    if audit:
        status = "PASS" if audit["pass"] else "FAIL"
        lines.extend(
            [
                "",
                f"## Script CTA Audit — `{status}`",
                "",
                f"- **Script:** `{audit['script']}` (`cta_mode: {audit['cta_mode']}`, runtime `{audit['total_duration_s']}s`)",
                f"- **Violations:** `{audit['violation_count']}`",
            ]
        )
        for v in audit["violations"]:
            lines.append(f"  - **[FAIL] `{v['rule']}`:** {v['detail']}")
        for w in audit["warnings"]:
            lines.append(f"  - **[WARN]:** {w}")

    lines.extend(["", "## 4 Ready-to-Speak Retention-Safe CTA Variants", ""])
    for idx, var in enumerate(payload["variants"], start=1):
        badge = " *(Recommended)*" if var["recommended"] else ""
        lines.extend(
            [
                f"### {idx}. {var['label']}{badge}",
                f"- **Timing Window:** {var['timing_window']}",
                f"- **Best For:** {var['best_for']}",
                f"- **Spoken Line:** > \"{var['spoken_line']}\"",
                "",
            ]
        )

    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Audit scripts for banned early-exit outros & generate 4 retention-safe CTA variants."
    )
    p.add_argument(
        "--script",
        type=Path,
        default=None,
        help="Optional script.md to audit for banned outro phrases and CTA timing window",
    )
    p.add_argument(
        "--timing",
        type=Path,
        default=None,
        help="Optional Remotion timeline.json or audio_timing.json when auditing --script",
    )
    p.add_argument(
        "--wpm",
        type=float,
        default=185.0,
        help="Fallback narration speed in words per minute (default: 185.0)",
    )
    p.add_argument(
        "--format",
        choices=("short", "long"),
        default=None,
        help="Video format: short (9:16) or long (16:9). Auto-detected if --script is provided.",
    )
    p.add_argument(
        "--goal",
        choices=("subscribers", "saves", "shares", "email"),
        default="saves",
        help="Primary conversion goal: subscribers, saves, shares, or email (default: saves)",
    )
    p.add_argument(
        "--topic",
        type=str,
        default="",
        help="Video topic or title (defaults to script title when --script is provided)",
    )
    p.add_argument(
        "--resource",
        type=str,
        default="free checklist & prompt template",
        help="Concrete freebie/lead magnet offered (default: 'free checklist & prompt template')",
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

    audit_result: dict[str, Any] | None = None
    detected_fmt = args.format or "short"
    detected_topic = args.topic.strip()

    if args.script is not None:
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
        audit_result, script_fmt, script_title = audit_script_cta(
            args.script, timing_data=timing_data, wpm=args.wpm
        )
        detected_fmt = args.format or script_fmt
        if not detected_topic:
            detected_topic = script_title

    payload = generate_cta_variants(
        fmt=detected_fmt,
        goal=args.goal,
        topic=detected_topic or "your AI workflow",
        resource=args.resource,
    )
    if audit_result is not None:
        payload["audit"] = audit_result

    rendered = (
        json.dumps(payload, indent=2, ensure_ascii=False)
        if args.json
        else render_markdown(payload)
    )

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote CTA Architect output to {args.out}")
    else:
        print(rendered)

    if audit_result is not None and not audit_result["pass"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
