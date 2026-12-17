#!/usr/bin/env python3
"""
Zero-Dependency Script-to-SRT/VTT Closed Caption Generator for the Viral AI Video Skill.

Converts any `script.md` (with optional `--timing <audio_timing.json|timeline.json>` or
`--wpm` fallback, default 185 WPM) into punchy `.srt` and/or `.vtt` closed captions
(`--max-words-per-cue 3`) ready for YouTube Shorts/Long-Form, Instagram Reels, and TikTok
silent-scroll accessibility.

Exit codes:
  0 = Captions generated cleanly
  2 = Missing file, invalid JSON, or invalid arguments
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from preflight_audit import estimate_timings, parse_frontmatter, parse_shots  # noqa: E402


def format_ts_srt(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000.0)))
    hours = ms_total // 3_600_000
    rem = ms_total % 3_600_000
    minutes = rem // 60_000
    rem %= 60_000
    secs = rem // 1000
    ms = rem % 1000
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def format_ts_vtt(seconds: float) -> str:
    return format_ts_srt(seconds).replace(",", ".")


def _chunk_words(words: list[str], max_words: int) -> list[list[str]]:
    chunks: list[list[str]] = []
    cur: list[str] = []
    for w in words:
        cur.append(w)
        ends_sentence = w.endswith((".", "!", "?", ";"))
        if len(cur) >= max_words or (ends_sentence and len(cur) >= 1):
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    return chunks


def _normalize_timing_data(raw: dict[str, Any]) -> dict[str, Any]:
    """Accept either audio_timing.json or Remotion timeline.json (frame-based)."""
    meta = raw.get("meta") or {}
    fps = float(meta.get("fps") or raw.get("fps") or 30.0)
    entries = raw.get("shots") or raw.get("scenes") or []
    norm_entries: list[dict[str, Any]] = []
    for idx, e in enumerate(entries):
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
    return {"shots": norm_entries, "words": raw.get("words") or []}


def build_cues(
    script_path: Path,
    *,
    timing_data: dict[str, Any] | None = None,
    wpm: float = 185.0,
    max_words_per_cue: int = 3,
) -> tuple[list[dict[str, Any]], float]:
    raw_md = script_path.read_text(encoding="utf-8")
    _, body = parse_frontmatter(raw_md)
    shots = parse_shots(body)

    norm_timing = _normalize_timing_data(timing_data) if timing_data else None
    shots, total_s, _ = estimate_timings(shots, wpm, norm_timing)

    # Check if word-level timings exist in timing_data
    word_items: list[dict[str, Any]] = []
    if norm_timing:
        if norm_timing.get("words"):
            word_items = [w for w in norm_timing["words"] if isinstance(w, dict)]
        else:
            for e in norm_timing.get("shots") or []:
                for w in e.get("words") or []:
                    if isinstance(w, dict):
                        word_items.append(w)

    cues: list[dict[str, Any]] = []
    if word_items:
        cur_words: list[str] = []
        cur_start: float | None = None
        cur_end: float = 0.0
        for w in word_items:
            token = str(w.get("word") or w.get("text") or "").strip()
            if not token:
                continue
            ws = float(w.get("start_s", w.get("start", cur_end)))
            we = float(w.get("end_s", w.get("end", ws + 0.2)))
            if cur_start is None:
                cur_start = ws
            cur_words.append(token)
            cur_end = max(cur_end, we)
            ends_sentence = token.endswith((".", "!", "?", ";"))
            if len(cur_words) >= max_words_per_cue or ends_sentence:
                cues.append(
                    {
                        "index": len(cues) + 1,
                        "start_s": round(cur_start, 3),
                        "end_s": round(max(cur_start + 0.1, cur_end), 3),
                        "text": " ".join(cur_words),
                        "word_count": len(cur_words),
                    }
                )
                cur_words = []
                cur_start = None
        if cur_words and cur_start is not None:
            cues.append(
                {
                    "index": len(cues) + 1,
                    "start_s": round(cur_start, 3),
                    "end_s": round(max(cur_start + 0.1, cur_end), 3),
                    "text": " ".join(cur_words),
                    "word_count": len(cur_words),
                }
            )
        final_dur = max(total_s, cues[-1]["end_s"] if cues else 0.0)
        return cues, round(final_dur, 2)

    # Shot-level proportional distribution
    prev_end = 0.0
    for s in shots:
        narration = str(s.get("narration") or "").strip()
        if not narration:
            continue
        words = narration.split()
        chunks = _chunk_words(words, max_words_per_cue)
        shot_start = max(prev_end, float(s["start_s"]))
        shot_end = max(shot_start + 0.2 * len(chunks), float(s["end_s"]))
        shot_dur = shot_end - shot_start
        total_chars = sum(max(1, sum(len(w) for w in ch)) for ch in chunks)

        cursor = shot_start
        for idx, ch in enumerate(chunks):
            weight = max(1, sum(len(w) for w in ch)) / total_chars
            if idx == len(chunks) - 1:
                end_t = shot_end
            else:
                end_t = min(shot_end, cursor + max(0.15, shot_dur * weight))
            cues.append(
                {
                    "index": len(cues) + 1,
                    "start_s": round(cursor, 3),
                    "end_s": round(max(cursor + 0.1, end_t), 3),
                    "text": " ".join(ch),
                    "word_count": len(ch),
                }
            )
            cursor = cues[-1]["end_s"]
        prev_end = cursor

    final_dur = max(total_s, cues[-1]["end_s"] if cues else 0.0)
    return cues, round(final_dur, 2)


def render_srt(cues: list[dict[str, Any]]) -> str:
    blocks: list[str] = []
    for c in cues:
        blocks.append(
            f"{c['index']}\n"
            f"{format_ts_srt(c['start_s'])} --> {format_ts_srt(c['end_s'])}\n"
            f"{c['text']}\n"
        )
    return "\n".join(blocks).rstrip() + "\n" if blocks else ""


def render_vtt(cues: list[dict[str, Any]]) -> str:
    blocks: list[str] = ["WEBVTT\n"]
    for c in cues:
        blocks.append(
            f"{format_ts_vtt(c['start_s'])} --> {format_ts_vtt(c['end_s'])}\n"
            f"{c['text']}\n"
        )
    return "\n".join(blocks).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert script.md (+ optional timing JSON) into punchy .srt and/or .vtt closed captions."
    )
    parser.add_argument("script", type=Path, help="Path to script.md")
    parser.add_argument("--timing", type=Path, default=None, help="Optional audio_timing.json or Remotion timeline.json")
    parser.add_argument("--wpm", type=float, default=185.0, help="Fallback WPM when --timing is omitted (default: 185)")
    parser.add_argument("--format", choices=("srt", "vtt", "both"), default="both", help="Caption format(s) to write (default: both)")
    parser.add_argument("--max-words-per-cue", type=int, default=3, help="Maximum words per caption cue (default: 3)")
    parser.add_argument("--out-dir", type=Path, default=Path("."), help="Output directory for .srt/.vtt files")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON summary")
    args = parser.parse_args()

    if not args.script.exists():
        print(f"ERROR: Script not found: {args.script}", file=sys.stderr)
        return 2
    if args.max_words_per_cue < 1:
        print("ERROR: --max-words-per-cue must be >= 1", file=sys.stderr)
        return 2
    if args.wpm <= 0:
        print("ERROR: --wpm must be > 0", file=sys.stderr)
        return 2

    timing_data = None
    if args.timing is not None:
        if not args.timing.exists():
            print(f"ERROR: Timing file not found: {args.timing}", file=sys.stderr)
            return 2
        try:
            timing_data = json.loads(args.timing.read_text(encoding="utf-8-sig"))
        except Exception as exc:
            print(f"ERROR: Failed to parse timing JSON: {exc}", file=sys.stderr)
            return 2

    cues, total_s = build_cues(
        args.script,
        timing_data=timing_data,
        wpm=args.wpm,
        max_words_per_cue=args.max_words_per_cue,
    )

    args.out_dir.mkdir(parents=True, exist_ok=True)
    stem = args.script.stem
    written: list[str] = []

    if args.format in ("srt", "both"):
        srt_path = args.out_dir / f"{stem}.srt"
        srt_path.write_text(render_srt(cues), encoding="utf-8")
        written.append(str(srt_path))

    if args.format in ("vtt", "both"):
        vtt_path = args.out_dir / f"{stem}.vtt"
        vtt_path.write_text(render_vtt(cues), encoding="utf-8")
        written.append(str(vtt_path))

    max_observed = max((c["word_count"] for c in cues), default=0)
    summary = {
        "script": str(args.script),
        "format": args.format,
        "cue_count": len(cues),
        "max_words_per_cue": args.max_words_per_cue,
        "max_observed_words": max_observed,
        "duration_s": total_s,
        "files": written,
    }

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print(f"=== Closed Captions Exported ===")
        print(f"Script : {args.script}")
        print(f"Cues   : {len(cues)} cues (max {max_observed}w/cue, {total_s}s)")
        print(f"Files  : {', '.join(written)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
