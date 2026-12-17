#!/usr/bin/env python3
"""
Cross-Platform Vertical Safe-Zone Auditor (Zero External Dependencies).

Audits a Remotion `timeline.json` against YouTube Shorts, Instagram Reels,
and TikTok UI exclusion zones (`1080x1920` vertical canvas):
  - Caption vertical placement (`captionZone` or numeric `captionPositionY` / `captionY`)
  - Optional `meta.hookOverlay` (`HookContextOverlay`) vertical/horizontal bounds
  - Optional `meta.stakesBadge` (`StakesBadge`) top/left/right bounds
  - Optional shot `cardBox` / `safeBox` explicit bounding boxes (`{x, y, width, height}`)

Horizontal `16:9` timelines (`width > height`) pass cleanly with a note that
vertical short-form UI exclusion zones do not apply.

Exit codes:
  0 = All checked elements clear active platform safe zones
  1 = One or more safe-zone violations (or warnings under `--strict`)
  2 = Missing file, invalid JSON, or invalid arguments
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

# Platform exclusion specs normalized to a 1080x1920 reference canvas
PLATFORM_SPECS: dict[str, dict[str, Any]] = {
    "shorts": {
        "label": "YouTube Shorts",
        "top_min_y": 110,       # 5.7%
        "bottom_max_y": 1555,   # 81.0%
        "left_min_x": 40,       # 3.7%
        "right_max_x": 948,     # 87.8%
        "right_rail_y": (860, 1620),
    },
    "reels": {
        "label": "Instagram Reels",
        "top_min_y": 115,       # 6.0%
        "bottom_max_y": 1536,   # 80.0%
        "left_min_x": 40,       # 3.7%
        "right_max_x": 936,     # 86.7%
        "right_rail_y": (880, 1640),
    },
    "tiktok": {
        "label": "TikTok",
        "top_min_y": 130,       # 6.8%
        "bottom_max_y": 1536,   # 80.0%
        "left_min_x": 40,       # 3.7%
        "right_max_x": 928,     # 85.9%
        "right_rail_y": (780, 1580),
    },
}

CAPTION_ZONE_Y_PCT: dict[str, float | None] = {
    "seam": 49.7,
    "collision-lift": 60.1,
    "host": 70.0,
    "ui": 78.0,
    "center": 50.0,
    "none": None,
    "off": None,
}


def _to_px_y(val: float, height: float) -> float:
    return (val / 100.0) * height if val <= 100.0 else val


def _to_px_x(val: float, width: float) -> float:
    return (val / 100.0) * width if val <= 100.0 else val


def audit_timeline(timeline: dict[str, Any], platform: str = "all") -> dict[str, Any]:
    meta = timeline.get("meta") or {}
    shots = timeline.get("shots") or []
    width = float(meta.get("width") or 1080)
    height = float(meta.get("height") or 1920)

    if width > height:
        return {
            "format": f"{int(width)}x{int(height)} (horizontal)",
            "platform": platform,
            "applicable": False,
            "pass": True,
            "violations": [],
            "warnings": [],
            "checked_elements": 0,
            "note": "Horizontal 16:9 timeline — vertical Shorts/Reels/TikTok UI exclusions do not apply.",
        }

    scale_x = width / 1080.0
    scale_y = height / 1920.0
    target_platforms = list(PLATFORM_SPECS.keys()) if platform == "all" else [platform]

    violations: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    checked = 0

    def _check_box(
        element: str,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        *,
        advisory_top_slack_px: float = 0.0,
    ) -> None:
        nonlocal checked
        checked += 1
        for pkey in target_platforms:
            spec = PLATFORM_SPECS[pkey]
            top_min = spec["top_min_y"] * scale_y
            bot_max = spec["bottom_max_y"] * scale_y
            left_min = spec["left_min_x"] * scale_x
            right_max = spec["right_max_x"] * scale_x
            rail_y1 = spec["right_rail_y"][0] * scale_y
            rail_y2 = spec["right_rail_y"][1] * scale_y

            if y1 < top_min:
                if advisory_top_slack_px > 0 and (top_min - y1) <= advisory_top_slack_px * scale_y:
                    warnings.append(
                        {
                            "platform": pkey,
                            "element": element,
                            "zone": "top_chrome",
                            "detail": f"{element} top y={round(y1, 1)}px is within {round(top_min - y1, 1)}px of {spec['label']} top chrome ({round(top_min, 1)}px).",
                        }
                    )
                else:
                    violations.append(
                        {
                            "platform": pkey,
                            "element": element,
                            "zone": "top_chrome",
                            "detail": f"{element} top y={round(y1, 1)}px intrudes into {spec['label']} top bar (< {round(top_min, 1)}px).",
                        }
                    )
            if y2 > bot_max:
                violations.append(
                    {
                        "platform": pkey,
                        "element": element,
                        "zone": "bottom_overlay",
                        "detail": f"{element} bottom y={round(y2, 1)}px intrudes into {spec['label']} bottom UI (> {round(bot_max, 1)}px).",
                    }
                )
            if x1 < left_min:
                violations.append(
                    {
                        "platform": pkey,
                        "element": element,
                        "zone": "left_margin",
                        "detail": f"{element} left x={round(x1, 1)}px intrudes into {spec['label']} left margin (< {round(left_min, 1)}px).",
                    }
                )
            if x2 > right_max and not (y2 < rail_y1 or y1 > rail_y2):
                violations.append(
                    {
                        "platform": pkey,
                        "element": element,
                        "zone": "right_action_rail",
                        "detail": f"{element} right x={round(x2, 1)}px collides with {spec['label']} right action rail (> {round(right_max, 1)}px in y={round(rail_y1)}..{round(rail_y2)}px).",
                    }
                )

    # 1. Check optional HookContextOverlay
    hook_overlay = meta.get("hookOverlay")
    if isinstance(hook_overlay, dict) and hook_overlay.get("text"):
        y_pct = float(hook_overlay.get("yPct", 13.2))
        y1 = _to_px_y(y_pct, height)
        h_px = float(hook_overlay.get("heightPx", 96)) * scale_y
        x1 = float(hook_overlay.get("leftPx", 56)) * scale_x
        x2 = float(hook_overlay.get("rightPx", 910)) * scale_x
        _check_box("meta.hookOverlay", x1, y1, x2, y1 + h_px)

    # 2. Check optional StakesBadge
    stakes_badge = meta.get("stakesBadge")
    if isinstance(stakes_badge, dict) and stakes_badge.get("text"):
        x1 = float(stakes_badge.get("xPx", 48)) * scale_x
        y1 = float(stakes_badge.get("yPx", 120)) * scale_y
        w_px = float(stakes_badge.get("widthPx", 340)) * scale_x
        h_px = float(stakes_badge.get("heightPx", 48)) * scale_y
        # Default y=120 clears Shorts (110) & Reels (115) and is 10px advisory slack on TikTok (130)
        _check_box("meta.stakesBadge", x1, y1, x1 + w_px, y1 + h_px, advisory_top_slack_px=12.0)

    # 3. Check per-shot caption positions & optional card boxes
    for idx, shot in enumerate(shots):
        sid = str(shot.get("id") or f"S{idx + 1:02d}")
        props = shot.get("props") or {}

        # Caption vertical band
        raw_cap_y = shot.get("captionPositionY", shot.get("captionY", props.get("captionPositionY")))
        if raw_cap_y is not None:
            cap_y_px = _to_px_y(float(raw_cap_y), height)
            _check_box(f"shot[{sid}].caption", 60 * scale_x, cap_y_px - 24 * scale_y, 900 * scale_x, cap_y_px + 24 * scale_y)
        else:
            zone = str(shot.get("captionZone") or "none").strip().lower()
            zone_pct = CAPTION_ZONE_Y_PCT.get(zone)
            if zone_pct is not None:
                cap_y_px = (zone_pct / 100.0) * height
                _check_box(f"shot[{sid}].caption({zone})", 60 * scale_x, cap_y_px - 24 * scale_y, 900 * scale_x, cap_y_px + 24 * scale_y)

        # Optional explicit cardBox {x, y, width, height}
        card_box = shot.get("cardBox") or props.get("cardBox")
        if isinstance(card_box, dict):
            cx1 = _to_px_x(float(card_box.get("x", 56)), width)
            cy1 = _to_px_y(float(card_box.get("y", 260)), height)
            cw = float(card_box.get("width", 850))
            ch = float(card_box.get("height", 300))
            _check_box(f"shot[{sid}].cardBox", cx1, cy1, cx1 + cw, cy1 + ch)

    return {
        "format": f"{int(width)}x{int(height)} (vertical)",
        "platform": platform,
        "platforms_checked": target_platforms,
        "applicable": True,
        "checked_elements": checked,
        "violation_count": len(violations),
        "warning_count": len(warnings),
        "pass": len(violations) == 0,
        "violations": violations,
        "warnings": warnings,
    }


def print_human(report: dict[str, Any]) -> None:
    status = "PASS" if report["pass"] else "FAIL"
    print(f"=== Cross-Platform Safe-Zone Audit [{status}] ===")
    print(f"Format   : {report['format']} | Platform: {report['platform']}")
    if not report["applicable"]:
        print(f"Note     : {report['note']}")
        return
    print(
        f"Checked  : {report['checked_elements']} element(s) | "
        f"Violations: {report['violation_count']} | Warnings: {report['warning_count']}"
    )
    if report["violations"]:
        print("\nViolations:")
        for v in report["violations"]:
            print(f"  [FAIL][{v['platform']}] {v['detail']}")
    if report["warnings"]:
        print("\nAdvisory Warnings:")
        for w in report["warnings"]:
            print(f"  [WARN][{w['platform']}] {w['detail']}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit a Remotion timeline.json against Shorts, Reels, and TikTok safe zones."
    )
    parser.add_argument("timeline", type=Path, help="Path to Remotion timeline.json")
    parser.add_argument(
        "--platform",
        default="all",
        choices=["all", "shorts", "reels", "tiktok"],
        help="Target platform UI exclusions (default: all)",
    )
    parser.add_argument("--strict", action="store_true", help="Exit 1 on advisory warnings as well as violations")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    if not args.timeline.exists() or not args.timeline.is_file():
        print(f"Error: timeline JSON not found: {args.timeline}", file=sys.stderr)
        return 2
    try:
        timeline = json.loads(args.timeline.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc:
        print(f"Error: invalid JSON in {args.timeline}: {exc}", file=sys.stderr)
        return 2

    report = audit_timeline(timeline, platform=args.platform)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_human(report)

    if not report["pass"]:
        return 1
    if args.strict and report.get("warnings"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
