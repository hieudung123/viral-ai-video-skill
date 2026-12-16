#!/usr/bin/env python3
"""
Zero-dependency Script Scaffolder for the Viral AI Video Skill.

Generates a clean, immediately 4-Gate-compliant (`preflight_audit.py` 100/100)
Remotion `script.md` skeleton for any of the 6 generalized presets:
  - tool-replace         (9:16 Short, pinned-comment CTA)
  - workflow-walkthrough (9:16 Short, comment-keyword CTA)
  - concept-simplifier   (9:16 Short, none CTA)
  - contrarian-story     (9:16 Short, none CTA)
  - rapid-tips           (9:16 Short, comment-keyword CTA)
  - deep-tutorial-16x9   (16:9 Long-Form, captions: none, none CTA)

Supports `--bgm-mode calm` (default, `bgm_volume: 0.22`) or `--bgm-mode dry`
(`bgm: none`, `bgm_volume: 0.0` pure dry voice).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PRESETS = (
    "tool-replace",
    "workflow-walkthrough",
    "concept-simplifier",
    "contrarian-story",
    "rapid-tips",
    "deep-tutorial-16x9",
)


def _frontmatter(
    title: str,
    preset: str,
    theme: str,
    captions: str,
    target_wpm: int,
    cta_mode: str,
    bgm_mode: str,
) -> str:
    safe_title = title.replace('"', '\\"')
    bgm_lines = (
        "bgm: none\nbgm_volume: 0.0"
        if bgm_mode == "dry"
        else "bgm_volume: 0.22"
    )
    return (
        f"---\n"
        f'title: "{safe_title}"\n'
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


def build_script(
    preset: str,
    title: str,
    bgm_mode: str = "calm",
    cta_override: str | None = None,
) -> str:
    if preset == "tool-replace":
        cta = cta_override or "pinned-comment"
        fm = _frontmatter(title, preset, "light-editorial", "auto", 176, cta, bgm_mode)
        body = f"""
## [HOOK]

### [SPLIT | id=S01 | kicker="FREE REPLACEMENT" | headline="{title}" | rowsTitle="PAID APPS REPLACED" | rows="Note Transcriber;Slide Formatter;Task Sorter" | rowTag="PAID" | duration_s=2.2 | sfx=pop]
Stop paying sixty dollars every month for three separate apps.

### [HIGHLIGHT_SWEEP | id=S02 | source="LIVE COMPARISON" | headline="One free browser workspace replaces all three tools in under two minutes." | highlight="replaces all three tools" | duration_s=2.3 | sfx=highlight]
One free browser workspace replaces all three right now.

## [PROOF]

### [SCREEN | id=S03 | title="Step 1: Drop Your Raw Notes" | url="workspace.local/start" | callout="Zero signup wall" | duration_s=4.5 | sfx=click]
Drop your voice memo or rough meeting notes straight into the free browser tab without creating a paid account.

### [PROOF_CARD | id=S04 | kicker="TIME SAVED" | metric="18 sec" | title="Raw meeting notes turned into clean action items" | subtitle="Tested on a regular laptop with zero paid plugins." | bar1Label="Manual sorting" | bar1Val="45 min" | bar2Label="Browser workflow" | bar2Val="18 sec" | duration_s=4.5 | sfx=pop]
In eighteen seconds, it extracts every decision, owner, and deadline cleanly.

## [REHOOK]

### [HIGHLIGHT_SWEEP | id=S05 | source="THE BEST PART" | headline="Now here is the one click that formats your weekly email update automatically." | highlight="formats your weekly email update" | duration_s=4.2 | sfx=highlight]
And here is the part that saves the most time every Friday afternoon.

### [SCREEN | id=S06 | title="Step 2: Export Clean Summary Card" | url="workspace.local/brief" | callout="Ready to send" | duration_s=4.8 | sfx=slide]
Click export summary card to generate a crisp one-page brief you can copy straight into your team email.

## [CTA]

### [END_LOOP | id=S07 | ctaMode="{cta}" | headline="Grab the free checklist in the pinned comment" | subtext="Test it on your next meeting before renewal day." | items="1. Open free workspace;2. Drop voice note;3. Export clean brief" | duration_s=4.5 | sfx=ding]
I linked the exact free checklist in the pinned comment so you can test it today.
"""
        return fm + body

    if preset == "workflow-walkthrough":
        cta = cta_override or "comment-keyword"
        fm = _frontmatter(title, preset, "light-editorial", "auto", 176, cta, bgm_mode)
        body = f"""
## [HOOK]

### [SPLIT | id=W01 | kicker="60-SECOND WORKFLOW" | headline="{title}" | rowsTitle="MANUAL STEPS SKIPPED" | rows="Skimming 40 pages;Copying quotes;Writing quiz cards" | rowTag="SKIPPED" | duration_s=2.1 | sfx=pop]
Stop spending an hour turning long documents into usable notes.

### [HIGHLIGHT_SWEEP | id=W02 | source="3-STEP SETUP" | headline="This free three-step browser workflow builds a study sheet in sixty seconds." | highlight="builds a study sheet in sixty seconds" | duration_s=2.3 | sfx=highlight]
This free three-step browser workflow does it in sixty seconds.

## [PROOF]

### [SCREEN | id=W03 | title="Step 1: Import Any PDF" | url="workspace.local/import" | callout="Plain English" | mockup="pdf-drop" | step=1 | duration_s=4.5 | sfx=click]
Step one: drop your long report or reading packet straight into the browser inbox.

### [SCREEN | id=W04 | title="Step 2: Extract Page-Cited Outline" | url="workspace.local/outline" | callout="Clickable page refs" | mockup="outline-extract" | step=2 | duration_s=4.5 | sfx=slide]
Step two: generate a five-bullet outline where every claim links back to its exact page number.

## [REHOOK]

### [HIGHLIGHT_SWEEP | id=W05 | source="WAIT FOR STEP 3" | headline="Step three turns that outline into printable review cards in one click." | highlight="printable review cards" | accent="#BAE6FD" | duration_s=4.0 | sfx=highlight]
Now watch step three turn that outline into ready-to-review study cards.

### [SCREEN | id=W06 | title="Step 3: Export Flashcards" | url="workspace.local/export" | callout="Zero formatting" | mockup="flashcard-export" | step=3 | duration_s=4.5 | sfx=click]
Click export flashcards and your clean study sheet is ready for desktop or phone.

### [PROOF_CARD | id=W07 | kicker="REAL SPEED" | metric="58 sec" | title="Full 40-page packet turned into 12 review cards" | subtitle="Zero paid subscriptions and zero technical setup." | duration_s=4.2 | sfx=pop]
Fifty-eight seconds total from raw document to finished study guide.

## [CTA]

### [END_LOOP | id=W08 | ctaMode="{cta}" | headline="Comment WORKFLOW for the free 3-step template" | subtext="Save this before your next big reading deadline." | items="1. Import document;2. Generate page-cited outline;3. Export clean study sheet" | duration_s=4.5 | sfx=ding]
Comment the word workflow and I will send the exact free three-step template.
"""
        return fm + body

    if preset == "concept-simplifier":
        cta = cta_override or "none"
        fm = _frontmatter(title, preset, "pure-white", "auto", 174, cta, bgm_mode)
        body = f"""
## [HOOK]

### [SPLIT | id=C01 | kicker="PLAIN ENGLISH" | headline="{title}" | rowsTitle="COMMON MYTHS" | rows="AI memorizes facts;Longer prompts win;Paid plans fix errors" | rowTag="MYTH" | duration_s=2.2 | sfx=pop]
Most people think AI reads your prompt like a human textbook.

### [HIGHLIGHT_SWEEP | id=C02 | source="EVERYDAY ANALOGY" | headline="Think of AI like a fast chef who only sees the ingredients on the counter." | highlight="only sees the ingredients on the counter" | duration_s=2.4 | sfx=highlight]
Think of it like a chef who only cooks with what sits on the counter.

## [PROOF]

### [CONCEPT_DIAGRAM | id=C03 | kicker="VISUAL MODEL" | metric="3 Inputs" | title="Context + Clear Goal + One Example = Reliable Output" | subtitle="Missing any single ingredient forces AI to guess." | duration_s=5.5 | sfx=pop]
When you leave out your goal or one short example, AI has to guess what you meant.

### [HIGHLIGHT_SWEEP | id=C04 | source="WHY IT MATTERS" | headline="That one missing detail explains why vague prompts produce robotic answers." | highlight="why vague prompts produce robotic answers" | duration_s=4.5 | sfx=highlight]
And that single gap is why vague prompts always sound generic and robotic.

## [REHOOK]

### [PROOF_CARD | id=C05 | kicker="THE 10-SECOND FIX" | metric="2x Clarity" | title="Add who reads it, the exact format, and one sample line" | subtitle="Works on every free AI chat tool immediately." | duration_s=5.2 | sfx=pop]
Give it the reader, the exact format, and one sample line—your output transforms on the first try.

## [CTA]

### [END_LOOP | id=C06 | ctaMode="{cta}" | headline="Put the right ingredients on the counter first" | subtext="Clear context beats complicated tricks every single time." | items="1. Name the reader;2. Pick the format;3. Paste one example" | duration_s=4.5 | sfx=ding]
Put the right three ingredients on the counter first and you stop fighting vague answers forever.
"""
        return fm + body

    if preset == "contrarian-story":
        cta = cta_override or "none"
        fm = _frontmatter(title, preset, "light-editorial", "auto", 178, cta, bgm_mode)
        body = f"""
## [HOOK]

### [CONTRARIAN_SPLIT | id=K01 | kicker="CONTRARIAN TRUTH" | headline="{title}" | rowsTitle="WHY MEGA PROMPTS FAIL" | rows="Too many rules;Conflicting tone;Zero real examples" | rowTag="FAILS" | duration_s=2.1 | sfx=whoosh]
Buying massive prompt packs actually makes your AI answers worse.

### [HIGHLIGHT_SWEEP | id=K02 | source="LIVE TEST" | headline="Overstuffed prompts confuse the model and trigger stiff robotic phrasing." | highlight="trigger stiff robotic phrasing" | duration_s=2.3 | sfx=highlight]
Overstuffed prompts confuse the tool and trigger stiff robotic phrasing.

## [PROOF]

### [PROOF_CARD | id=K03 | kicker="SIDE-BY-SIDE TEST" | metric="3 Lines" | title="A focused three-line brief beats a 250-word template" | subtitle="Tested across real client emails and summaries." | bar1Label="Mega prompt" | bar1Val="250 words" | bar2Label="Focused brief" | bar2Val="3 lines" | duration_s=4.8 | sfx=pop]
In live side-by-side tests, a clear three-line brief beat a two-hundred-word prompt pack every time.

## [REHOOK]

### [HIGHLIGHT_SWEEP | id=K04 | source="HERE IS THE TWIST" | headline="The secret is letting AI ask you two quick questions before writing." | highlight="ask you two quick questions" | duration_s=4.2 | sfx=highlight]
Here is the twist almost nobody uses: tell AI to ask two quick questions first.

### [PROOF_CARD | id=K05 | kicker="EDITING TIME" | metric="12 sec" | title="Two clarifying answers eliminate fifteen minutes of rewrites" | subtitle="Works in any free browser chat today." | bar1Label="Rewriting draft" | bar1Val="15 min" | bar2Label="Clarify first" | bar2Val="12 sec" | duration_s=4.8 | sfx=pop]
Twelve seconds of clarifying questions eliminates fifteen minutes of painful rewriting.

## [CTA]

### [END_LOOP | id=K06 | ctaMode="{cta}" | headline="Keep prompts short and let AI ask first" | subtext="Try the two-question rule on your very next draft." | items="1. State one clear goal;2. Share one sample;3. Ask for two questions" | duration_s=4.5 | sfx=ding]
Keep your instructions short, let the tool ask first, and stop paying for bloated templates.
"""
        return fm + body

    if preset == "rapid-tips":
        cta = cta_override or "comment-keyword"
        fm = _frontmatter(title, preset, "light-editorial", "auto", 176, cta, bgm_mode)
        body = f"""
## [HOOK]

### [SPLIT | id=R01 | kicker="3 WEEKLY HABITS" | headline="{title}" | rowsTitle="ZERO-COST UPGRADES" | rows="Voice brain dump;3-bullet triage;Friday recap card" | rowTag="FREE" | duration_s=2.1 | sfx=pop]
Three free AI habits save five hours every single week.

### [HIGHLIGHT_SWEEP | id=R02 | source="NO PAID TOOLS" | headline="Every habit runs in a free browser tab in under ninety seconds." | highlight="under ninety seconds" | duration_s=2.3 | sfx=highlight]
Every single one runs free in your browser in ninety seconds.

## [PROOF]

### [PROOF_CARD | id=R03 | kicker="HABIT #1" | metric="90 sec" | title="Turn messy voice memos into prioritized daily checklists" | subtitle="Speak naturally while walking instead of typing." | bar1Label="Manual typing" | bar1Val="15 min" | bar2Label="Voice checklist" | bar2Val="90 sec" | duration_s=4.8 | sfx=tick]
Habit one: speak your messy morning plan aloud and let AI sort it into top three priorities.

### [SCREEN | id=R04 | title="Habit #2: Three-Bullet Email Triage" | url="workspace.local/triage" | callout="Zero inbox dread" | duration_s=4.8 | sfx=click]
Habit two: paste long email threads and ask for decisions made, open questions, and a two-sentence reply.

## [REHOOK]

### [HIGHLIGHT_SWEEP | id=R05 | source="HABIT #3 SAVES THE MOST" | headline="Habit three turns your weekly notes into a clean Friday manager recap." | highlight="clean Friday manager recap" | accent="#A7F3D0" | duration_s=4.2 | sfx=highlight]
And habit three is the Friday trick that saves two hours before the weekend.

### [PROOF_CARD | id=R06 | kicker="WEEKLY PAYOFF" | metric="5 hrs" | title="Reclaim five hours every week with zero complex setup" | subtitle="Start with just habit one tomorrow morning." | bar1Label="Weekly admin" | bar1Val="6 hrs" | bar2Label="With 3 habits" | bar2Val="1 hr" | duration_s=4.5 | sfx=pop]
Stack all three habits and you quietly reclaim five full hours every single week.

## [CTA]

### [END_LOOP | id=R07 | ctaMode="{cta}" | headline="Comment HABITS for the free 1-page cheat sheet" | subtext="Copy all three prompts straight into your browser." | items="1. Morning voice checklist;2. Three-bullet email triage;3. Friday recap card" | duration_s=4.5 | sfx=ding]
Comment the word habits and I will share the free one-page cheat sheet.
"""
        return fm + body

    # deep-tutorial-16x9
    cta = cta_override or "none"
    fm = _frontmatter(title, preset, "pure-white", "none", 185, cta, bgm_mode)
    body = f"""
## [INTRO]

### [PIP_SCREENCAST | id=L01 | pip=true | title="Finished Workspace Preview" | artifact="Free Copyable Template Below" | duration_s=3.5 | sfx=whoosh]
If dozens of saved articles sit unread in your browser tabs, this calm ten-minute setup fixes it permanently.

### [RADIAL_ROADMAP | id=L02 | title="5-Step Personal AI Workspace" | steps="Capture Links;Auto-Summarize;Tag By Topic;Weekly Digest;Instant Search" | activeStep=0 | duration_s=5.5 | sfx=ding]
We will build a five-step reading and note workspace that turns long reports into searchable one-minute briefs automatically.

## [CHAPTER_1]

### [RADIAL_ROADMAP | id=L03 | title="Step 1: Build One Predictable Inbox" | steps="Capture Links;Auto-Summarize;Tag By Topic;Weekly Digest;Instant Search" | activeStep=1 | duration_s=5.0]
Step one creates a single inbox folder so every article, transcript, and PDF lands in one predictable place.

### [PIP_SCREENCAST | id=L04 | pip=true | title="Chapter 1 — Inbox & Summary Prompt" | artifact="Copyable Prompt #1: 3-Bullet Brief" | duration_s=6.5]
Notice how simple we keep the summary instruction: three key takeaways, one practical action, and the exact source link.

## [CHAPTER_2]

### [RADIAL_ROADMAP | id=L05 | title="Step 4: Automated Sunday Digest" | steps="Capture Links;Auto-Summarize;Tag By Topic;Weekly Digest;Instant Search" | activeStep=4 | duration_s=5.0]
Now here is the shift that turns scattered notes into a real system: step four compiles a calm five-minute Sunday digest.

### [PIP_SCREENCAST | id=L06 | pip=false | title="Full-Width Weekly Digest Table" | artifact="Zero Manual Copy-Paste" | duration_s=6.5]
Here is the finished weekly digest table running live—every row links straight back to the exact paragraph you saved.

## [OUTRO]

### [END_CREDITS | id=L07 | ctaMode="{cta}" | headline="Grab the free copyable template in the description" | subtext="Adapt this workspace to your own reading list in under five minutes." | duration_s=5.0]
Grab the free copyable template in the description below and adapt it to your own reading list today.
"""
    return fm + body


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a 4-Gate-compliant Remotion script.md for any of the 6 Viral AI Video Skill presets."
    )
    parser.add_argument("--preset", required=True, choices=PRESETS, help="Target Remotion preset")
    parser.add_argument("--title", required=True, help="Working video title (aim <= 60 chars)")
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output path for generated script.md (prints to stdout if omitted)",
    )
    parser.add_argument(
        "--bgm-mode",
        default="calm",
        choices=["calm", "dry"],
        help="Audio bed mode: 'calm' (bgm_volume: 0.22) or 'dry' (bgm: none, pure dry voice)",
    )
    parser.add_argument(
        "--cta",
        default=None,
        choices=["pinned-comment", "comment-keyword", "none"],
        help="Optional CTA mode override (defaults to preset best practice)",
    )
    parser.add_argument("--overwrite", action="store_true", help="Overwrite --out if it already exists")
    args = parser.parse_args()

    content = build_script(
        preset=args.preset,
        title=args.title.strip(),
        bgm_mode=args.bgm_mode,
        cta_override=args.cta,
    )

    if args.out is None:
        print(content, end="")
        return 0

    if args.out.exists() and not args.overwrite:
        print(f"Error: output file already exists: {args.out} (pass --overwrite to replace)", file=sys.stderr)
        return 2

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(content, encoding="utf-8")
    print(f"Scaffolded {args.preset} ({args.bgm_mode} BGM) -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
