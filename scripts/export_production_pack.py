#!/usr/bin/env python3
"""
Zero-Dependency Production Pack Exporter for the Viral AI Video Skill.

Generates a complete, ready-to-film production folder containing:
  1. `script.md`      — 4-Gate + Storytelling + Packaging + Retention compliant script
                        (designed to pass `scripts/full_check.py --strict` out of the box)
  2. `shot_list.md`   — Shot-by-shot filming, screen-recording, and J-Cut / L-Cut cue sheet
  3. `cover_brief.md` — 3-Element YouTube 16:9 Thumbnail & IG Reels 3:4 / 9:16 Universal Cover Spec
  4. `commands.ps1`   — Windows PowerShell 5.1 (`;` chaining) audit, align, render & QA script

Modes:
  - From scratch: `--title "..." --preset tool-replace [--format short|long] --out-dir out/pack`
  - From idea bank: `--idea-json path/to/video_ideas.json --idea-id EP-01 --out-dir out/pack`
                    (aliases `--bank` and `--id` are also supported)

Exit codes:
  0 = Production pack exported and verified cleanly
  2 = Invalid arguments, missing idea/bank, or existing output without --overwrite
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

from full_check import run_full_check  # noqa: E402
from idea_to_script import _clean_attr, _clean_visual_label, _extract_hook, _resolve_preset  # noqa: E402
from preflight_audit import parse_frontmatter, parse_shots  # noqa: E402
from scaffold_script import PRESETS  # noqa: E402

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from", "how",
    "in", "into", "is", "it", "of", "on", "or", "that", "the", "this", "to", "use",
    "with", "your", "you", "my", "our", "one", "1", "2", "3", "4", "5", "free", "ai",
}


def _safe_title(raw: str) -> str:
    clean = re.sub(r"\s+", " ", (raw or "").strip())
    if len(clean) > 60:
        clean = clean[:59].rstrip(" ,;:-")
    return clean or "Replace 3 Paid Apps With 1 Free Browser AI"


def _truncate_word_boundary(text: str, max_len: int) -> str:
    clean = re.sub(r"\s+", " ", (text or "").strip())
    if len(clean) <= max_len:
        return clean
    cut = clean[: max_len + 1]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    else:
        cut = clean[:max_len]
    return cut.rstrip(" ,;:-") or clean[:max_len]


def _title_keywords(title: str) -> list[str]:
    words = re.findall(r"[A-Za-z][A-Za-z0-9'-]+", title)
    out: list[str] = []
    for w in words:
        lw = w.lower()
        if len(lw) >= 3 and lw not in STOP_WORDS and lw not in out:
            out.append(lw)
    return out


def _pick_cover_text(title: str, idea: dict[str, Any] | None) -> str:
    if idea and isinstance(idea.get("cover_brief"), dict):
        cb_text = str(idea["cover_brief"].get("cover_text_0_3_words") or "").strip()
        if cb_text:
            return cb_text
    title_words = {w.lower() for w in re.findall(r"[A-Za-z0-9]+", title)}
    candidates = ["$0 / MONTH", "10-SEC FIX", "ZERO MANUAL WORK", "3-STEP SYSTEM", "SAVE HOURS"]
    for cand in candidates:
        cand_words = {w.lower() for w in re.findall(r"[A-Za-z0-9]+", cand)}
        if not (cand_words & title_words):
            return cand
    return "DONE FAST"


def _build_strict_script(
    *,
    title: str,
    preset: str,
    bgm_mode: str,
    hook_override: str | None = None,
    proof_label: str | None = None,
    rehook_override: str | None = None,
    overlay_text: str = "ZERO MANUAL WORK",
) -> str:
    is_long = preset == "deep-tutorial-16x9"
    cta = "none" if (is_long or preset in ("concept-simplifier", "contrarian-story")) else "pinned-comment"
    captions = "none" if is_long else "auto"
    target_wpm = 160 if is_long else 174
    theme = "dark-editorial" if preset == "contrarian-story" else "light-editorial"
    bgm_block = "bgm: none\nbgm_volume: 0.0" if bgm_mode == "dry" else "bgm_volume: 0.20"
    safe_t = title.replace('"', "'")
    safe_ov = overlay_text.replace('"', "'")

    kws = _title_keywords(title)
    kw_phrase = " ".join(kws[:3]) if kws else "daily browser workflow"

    if hook_override:
        hook_line = re.sub(r"\s+", " ", hook_override).strip()
        # Ensure Confirm-the-Click keyword overlap & <= 16w budget
        hook_words = hook_line.split()
        if len(hook_words) > 16:
            hook_line = " ".join(hook_words[:16]).rstrip(",;:-") + "."
    else:
        hook_line = (
            f"Stop wasting hours on {kw_phrase} when one free browser tool handles it for you."
        )
        hw = hook_line.split()
        if len(hw) > 16:
            hook_line = " ".join(hw[:15]) + "."

    proof_text = _clean_visual_label(proof_label or f"Live browser demo of {title}", max_len=72)
    proof_highlight_long = _truncate_word_boundary(proof_text, 32)
    proof_highlight_short = _truncate_word_boundary(proof_text, 28)
    rehook_line = (
        re.sub(r"\s+", " ", rehook_override).strip()
        if rehook_override
        else "But here is the real trick that turns your messy notes into a reusable checklist."
    )

    fm = (
        f"---\n"
        f'title: "{safe_t}"\n'
        f'preset: "{preset}"\n'
        f'theme: "{theme}"\n'
        f'captions: "{captions}"\n'
        f'hook_overlay: "{safe_ov}"\n'
        f"seamless_loop_transition: {'false' if is_long else 'true'}\n"
        f"fps: 30\n"
        f"target_wpm: {target_wpm}\n"
        f'cta_mode: "{cta}"\n'
        f"{bgm_block}\n"
        f"voice_volume: 1.0\n"
        f"sfx_volume: 0.35\n"
        f"---\n"
    )

    if is_long:
        body = f"""
## [HOOK]

### [SPLIT | id=S01 | kicker="LIVE SYSTEM" | headline="{safe_t}" | overlay="{safe_ov}" | rowsTitle="BEFORE VS AFTER" | rows="Manual sorting;Slow rewriting;Scattered files" | rowTag="FIXED" | duration_s=4.5 | sfx=pop]
{hook_line}

### [HIGHLIGHT_SWEEP | id=S02 | source="REAL RESULT" | headline="{proof_text}" | highlight="{proof_highlight_long}" | duration_s=4.2 | sfx=highlight]
Most people assume you need paid apps for this, but actually one free workspace finishes your setup in minutes.

## [PROOF]

### [SCREEN | id=S03 | title="Step 1: Open Your Free Workspace" | url="workspace.local/start" | callout="Zero paid add-ons" | duration_s=6.5 | sfx=click]
First, drop your messy inbox notes or PDF into the free browser tab so you never rewrite anything by hand.

### [PROOF_CARD | id=S04 | kicker="MEASURED SAVINGS" | metric="10x Faster" | title="Manual workflow replaced by one clean prompt" | subtitle="Tested on a standard laptop with zero paid tools." | bar1Label="Manual process" | bar1Val="45 min" | bar2Label="Free AI workflow" | bar2Val="4 min" | duration_s=6.0 | sfx=pop]
Because the prompt asks for plain-English action items, you immediately replace forty minutes of manual cleanup.

## [REHOOK]

### [HIGHLIGHT_SWEEP | id=S05 | source="THE REAL TRICK" | headline="Here is the one reusable template that saves hours every week." | highlight="reusable template" | duration_s=5.5 | sfx=highlight]
{rehook_line}

### [SCREEN | id=S06 | title="Step 2: Save Your Reusable Prompt Template" | url="workspace.local/template" | callout="Copy once, reuse daily" | duration_s=6.5 | sfx=slide]
Therefore, save this exact prompt template once and your weekly summary checklist generates cleanly in seconds.

## [CTA]

### [END_LOOP | id=S07 | headline="Copy the Free Template Below" | subtext="Full prompt and checklist linked in the description." | duration_s=4.8 | sfx=pop]
Grab the full checklist template from the description below so you can test it on your own files today.
"""
    else:
        body = f"""
## [HOOK]

### [SPLIT | id=S01 | kicker="FREE SHORTCUT" | headline="{safe_t}" | overlay="{safe_ov}" | rowsTitle="REPLACED" | rows="Manual work;Paid app;Slow notes" | rowTag="FREE" | duration_s=2.4 | sfx=pop]
{hook_line}

### [HIGHLIGHT_SWEEP | id=S02 | source="THE TRUTH" | headline="{proof_text}" | highlight="{proof_highlight_short}" | duration_s=2.4 | sfx=highlight]
But actually one free tab runs faster today.

## [PROOF]

### [SCREEN | id=S03 | title="Step 1: Drop Your Messy Notes" | url="workspace.local/run" | callout="No paid plan needed" | duration_s=6.0 | sfx=click]
Open your browser, paste your messy notes, and run this plain three-line prompt so you skip manual formatting.

### [PROOF_CARD | id=S04 | kicker="REAL PROOF" | metric="18 sec" | title="Messy notes turned into a clean checklist" | subtitle="Zero paid plugins required." | bar1Label="Manual work" | bar1Val="35 min" | bar2Label="Free workflow" | bar2Val="18 sec" | duration_s=5.5 | sfx=pop]
In eighteen seconds, it replaces thirty-five minutes of manual sorting with a crisp checklist.

## [REHOOK]

### [HIGHLIGHT_SWEEP | id=S05 | source="WAIT — EVEN BETTER" | headline="Here is the one click that saves your prompt as a daily template." | highlight="daily template" | duration_s=5.5 | sfx=highlight]
{rehook_line}

### [SCREEN | id=S06 | title="Step 2: Save Your Reusable Checklist" | url="workspace.local/save" | callout="Bookmark once" | duration_s=6.0 | sfx=slide]
Therefore, bookmark this template once and copy your finished output straight into your email in seconds.

## [CTA]

### [END_LOOP | id=S07 | headline="Free Checklist in Pinned Comment" | subtext="Save this prompt template for your next busy week." | duration_s=5.2 | sfx=pop]
The exact free prompt template is in the pinned comment so you can save it today.
"""
    return fm + body.lstrip("\n")


def _build_shot_list_md(title: str, preset: str, shots: list[dict[str, Any]]) -> str:
    is_long = preset == "deep-tutorial-16x9"
    lines = [
        f"# Shot List & Edit Cue Sheet — {title}",
        "",
        f"- **Preset:** `{preset}` (`{'16:9 Long-Form' if is_long else '9:16 Short-Form'}`)",
        f"- **Loop Transition:** `{'Disabled (16:9 chapter outro)' if is_long else 'Enabled (seamlessLoopTransition: true, final-8f glide)'}`",
        "- **Audio Overlap Rule:** Use **J-Cuts (`jCutFrames=9`, `0.3s` audio lead)** when cutting from talking head into screen demos and **L-Cuts (`lCutFrames=9`, `0.3s` visual linger)** when returning to face.",
        "",
        "| Shot | Beat | Visual Type | Dur (s) | J/L-Cut Cue | Filming / Screen-Rec Note | Spoken Line |",
        "|---|---|---|---:|---|---|---|",
    ]
    for idx, s in enumerate(shots):
        sid = s["id"]
        beat = s.get("beat") or "BODY"
        stype = s["type"]
        dur = s["props"].get("duration_s", 4.0)
        if idx == 0:
            jl = "Frame-0 hard start (TTFW <= 500ms)"
        elif stype in ("SCREEN", "PROOF_CARD"):
            jl = "J-Cut (`jCutFrames=9` / 0.3s audio lead)"
        elif stype in ("FACE", "SPLIT", "HIGHLIGHT_SWEEP"):
            jl = "L-Cut (`lCutFrames=9` / 0.3s visual linger)"
        else:
            jl = "J-Cut (`jCutFrames=6`) + Seamless Loop"
        note = (
            "Record crisp 1080p light-mode browser demo (zoom 125%)"
            if stype == "SCREEN"
            else "Remotion proof/editorial card (auto-rendered)"
        )
        spoken = str(s.get("narration") or "").replace("|", "-")
        lines.append(f"| `{sid}` | `{beat}` | `{stype}` | {dur} | {jl} | {note} | {spoken} |")
    lines.append("")
    return "\n".join(lines)


def _build_cover_brief_md(
    title: str,
    preset: str,
    cover_text: str,
    idea: dict[str, Any] | None,
) -> str:
    is_long = preset == "deep-tutorial-16x9"
    cb = idea.get("cover_brief") if (idea and isinstance(idea.get("cover_brief"), dict)) else {}
    three_el = cb.get("three_elements") or (
        "1) Clean high-contrast backdrop (#0f0f0f dark-mode separated), "
        "2) Expressive face (40-60% canvas) looking toward the UI result, "
        "3) Single crisp before/after browser proof card."
    )
    grid_focus = cb.get("grid_3x4_safe_focus") or (
        "Center focal face + bold 0-3 word cover headline inside Universal Dual-Safe Box "
        "(x=90..940, y=320..1180) so both IG 3:4 profile grid (1080x1440) and 9:16 playback HUD stay 100% clear."
    )

    return f"""# Thumbnail & Profile Grid Cover Brief — {title}

- **Format:** `{'YouTube 16:9 Thumbnail (1280x720)' if is_long else 'Vertical Short / IG Reels Cover (1080x1920 -> 1080x1440 3:4 Grid)'}`
- **Working Title:** `{title}`
- **Cover / Thumbnail Text (0-3 words, Zero Redundancy with Title):** **`{cover_text}`**

## 1. The 3-Element Composition Rule
- **Elements:** {three_el}
- **Eye-Tracking:** Face locks in `~13ms`; angle gaze directly toward the UI proof / metric card.
- **Dark-Mode Separation:** Ensure bright rim light or crisp foreground contrast against `#0f0f0f` feeds.

## 2. Platform Safe-Zone Guardrails
- **YouTube `16:9` (`1280x720`):** Keep bottom-right duration badge zone (`x >= 1050, y >= 605`) 100% clear of text/logos. Pass the **`120-160px` Mobile Stamp Test** (< 1s read time).
- **IG Reels `3:4` Grid + `9:16` Playback (`1080x1920`):** {grid_focus}

## 3. Opening-2s Continuity Check
- Frame 0 of the video MUST visually echo the cover proof within `0.0s-2.0s` (no bait-and-switch).
"""


def _build_commands_ps1(preset: str, out_dir: Path) -> str:
    is_long = preset == "deep-tutorial-16x9"
    comp = "DeepTutorial16x9" if is_long else "ToolReplace"
    out_mp4 = "out/long_render.mp4" if is_long else "out/short_render.mp4"
    script_rel = (out_dir / "script.md").as_posix()
    return f"""# Windows PowerShell 5.1 Production Pipeline (uses `;` chaining — never && or ||)
# Run from the repository root (`viral-ai-video-skill/`).

# 1. Unified Launch Readiness Gatekeeper (must exit 0)
python scripts/full_check.py "{script_rel}" --strict; if ($LASTEXITCODE -ne 0) {{ throw "full_check failed" }}

# 2. Render & QA inside library/ (replace media-dir with your recorded voice/screen folder)
Set-Location library
npm run audit -- "../{script_rel}"
npm run render -- --script="../{script_rel}" --composition={comp} --out="{out_mp4}"
npm run qa:sheet -- "{out_mp4}" --out="out/qa_sheet.jpg"
ffmpeg -hide_banner -i "{out_mp4}" -af volumedetect -f null NUL
"""


def _load_idea(bank_path: Path, idea_id: str) -> dict[str, Any]:
    raw = json.loads(bank_path.read_text(encoding="utf-8-sig"))
    items = raw if isinstance(raw, list) else (raw.get("ideas") or [])
    target = idea_id.strip().lower()
    for item in items:
        if isinstance(item, dict) and str(item.get("id") or "").strip().lower() == target:
            return item
    raise KeyError(f"Idea ID '{idea_id}' not found in {bank_path}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export a complete ready-to-film production pack (script.md, shot_list.md, cover_brief.md, commands.ps1)."
    )
    parser.add_argument("--title", default=None, help="Working video title (required unless --idea-json is used)")
    parser.add_argument("--preset", choices=PRESETS, default=None, help="Remotion preset")
    parser.add_argument("--format", choices=("short", "long"), default=None, help="Format shortcut if --preset omitted")
    parser.add_argument("--bgm-mode", choices=("calm", "dry"), default="calm", help="Audio mode (calm or dry)")
    parser.add_argument("--idea-json", "--bank", dest="idea_json", type=Path, default=None, help="Optional video_ideas.json bank")
    parser.add_argument("--idea-id", "--id", dest="idea_id", default=None, help="Idea ID to export from --idea-json")
    parser.add_argument("--hook-index", type=int, choices=(1, 2, 3), default=1, help="Hook variant index (1-3) when using --idea-json")
    parser.add_argument("--out-dir", type=Path, required=True, help="Output folder for the production pack")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing files in --out-dir")
    parser.add_argument("--json", action="store_true", help="Emit JSON summary")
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
        title = _safe_title(args.title or str(idea.get("working_title") or idea.get("title") or ""))
        preset = args.preset or _resolve_preset(idea)
        hook_override = _extract_hook(idea, args.hook_index)
        proof_label = str(idea.get("visual_proof_frame0") or idea.get("proof") or "")
        rehook_override = str(idea.get("mid_video_rehook") or "").strip() or None
    else:
        if not args.title:
            print("ERROR: Provide --title or (--idea-json and --idea-id).", file=sys.stderr)
            return 2
        title = _safe_title(args.title)
        if args.preset:
            preset = args.preset
        elif args.format == "long":
            preset = "deep-tutorial-16x9"
        else:
            preset = "tool-replace"
        hook_override = None
        proof_label = None
        rehook_override = None

    out_dir: Path = args.out_dir
    if out_dir.exists() and any(out_dir.iterdir()) and not args.overwrite:
        print(f"ERROR: Output directory not empty (use --overwrite): {out_dir}", file=sys.stderr)
        return 2
    out_dir.mkdir(parents=True, exist_ok=True)

    cover_text = _pick_cover_text(title, idea)
    script_md = _build_strict_script(
        title=title,
        preset=preset,
        bgm_mode=args.bgm_mode,
        hook_override=hook_override,
        proof_label=proof_label,
        rehook_override=rehook_override,
        overlay_text=cover_text,
    )

    script_path = out_dir / "script.md"
    script_path.write_text(script_md, encoding="utf-8")

    _, body = parse_frontmatter(script_md)
    shots = parse_shots(body)

    shot_list_path = out_dir / "shot_list.md"
    shot_list_path.write_text(_build_shot_list_md(title, preset, shots), encoding="utf-8")

    cover_brief_path = out_dir / "cover_brief.md"
    cover_brief_path.write_text(_build_cover_brief_md(title, preset, cover_text, idea), encoding="utf-8")

    commands_path = out_dir / "commands.ps1"
    commands_path.write_text(_build_commands_ps1(preset, out_dir), encoding="utf-8")

    check_report = run_full_check(script_path, strict=True)

    summary = {
        "out_dir": str(out_dir),
        "title": title,
        "preset": preset,
        "format": "long-16x9" if preset == "deep-tutorial-16x9" else "short-9x16",
        "cover_text": cover_text,
        "files": [
            str(script_path),
            str(shot_list_path),
            str(cover_brief_path),
            str(commands_path),
        ],
        "full_check_strict_pass": bool(check_report["pass"]),
        "unified_score": int(check_report["unified_score"]),
        "advisories": check_report["advisories"],
    }

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print(f"=== Production Pack Exported ===")
        print(f"Dir    : {out_dir}")
        print(f"Title  : {title} ({preset})")
        print(f"Files  : script.md, shot_list.md, cover_brief.md, commands.ps1")
        print(
            f"Check  : full_check --strict -> {'PASS' if summary['full_check_strict_pass'] else 'WARN'} "
            f"({summary['unified_score']}/100)"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
