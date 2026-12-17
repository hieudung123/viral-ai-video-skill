# Idea Generation Playbook

> **Scorer Tool:** Validate any candidate idea or batch JSON with `python scripts/idea_scorer.py` before investing time in scripting or filming, then compile greenlit ideas straight to `script.md` via `python scripts/idea_to_script.py`.

---

## 1. The 6 General-Audience AI Content Pillars

Focus exclusively on everyday, non-technical English-speaking AI users (knowledge workers, students, solopreneurs, parents, managers):

1. **Everyday Productivity Hacks:** Turn 2-hour weekly chores (meeting notes, inbox triage, travel plans, meal prep, reading backlogs) into 2-minute browser workflows.
2. **Free Tool Replacements:** Replace `$20–$60/mo` paid subscriptions with a single free browser-based AI tool or built-in feature.
3. **Prompting Secrets:** Concrete before/after prompt upgrades that visibly transform mediocre AI output into ready-to-send work.
4. **Non-Coder AI Workflows:** Zero-code multi-step setups using everyday tools (spreadsheets, docs, calendars, voice memos, PDFs).
5. **AI News Simplified:** Translate major AI announcements into one vivid everyday analogy—never raw benchmark tables.
6. **Contrarian Myths & Warnings:** Bust common AI misconceptions, privacy traps, or wasted-money habits with primary proof.

---

## 2. Suite 5 Organic Topic-Cluster Multipliers (`N=349` Corpus, `n=322` Organic General-AI Videos [`237`S + `85`L], `0` Paid Ads; `59`-Creator Corpus)

Excluding paid-amplification outliers, organic topic selection drives a **`5.3×` median multiplier spread**:

| Cluster Key (`--cluster`) | Organic `n` (`Creators`) | Organic Median | Viral Hit Rate | Recommended Preset | Strategy & Risk Profile |
|---|---:|---:|---:|---|---|
| `free_tool_hack` *(legacy: `tool_tip_build`)* | `37` (`22`) | **`4.29x`** | **`78.4%`** (`29/37`) | `tool-replace` | **Tier 1 #1 Multiplier & Win Rate (`> 4x`!, `78.4%`).** Fast `< 5 s` hook (`>= 2` cuts), live browser proof, `pinned-comment` / `comment-keyword`. |
| `ai_comparison` | `38` (`25`) | **`3.73x`** | **`68.4%`** (`26/38`) | `tool-replace` | **Tier 1 High-Certainty (`3.73x`, `68.4%`).** Run a real head-to-head live task test between two mainstream tools. |
| `prompt_trick` | `27` (`22`) | **`3.49x`** | **`63.0%`** (`17/27`) | `rapid-tips` | **Tier 1 Evergreen (`3.49x`).** Concrete before/after prompt rule viewers can copy in 10 seconds. |
| `human_story_contrarian` *(legacy: `tech_drama_warning` / `human_story_scifi`)* | **`32` (`16`)** | **`3.24x`** | **`56.2%`** (`18/32`) | `contrarian-story` | **Tier 1 Validated (`n=32` across `16` Creators).** Real human stakes or contrarian myth-busting; split opener + `none` CTA. |
| `plain_english_ai_news` *(legacy: `model_news_breakthrough`)* | `79` (`35`) | **`3.21x`** | `55.7%` (`44/79`) | `concept-simplifier` | High ceiling / execution-gated (`55.7%`). Wins with visual metaphor or clear consumer stakes on a clean white canvas. |
| `non_coder_workflow` | `56` (`28`) | `1.06x` | `46.4%` (`26/56`) | `workflow-walkthrough` | Execution-sensitive. Show tangible Frame-0 finished artifact + brisk `0–60 s` intro to avoid `<= 1x`. |
| `everyday_productivity` | `47` (`21`) | `0.96x` | `44.7%` (`21/47`) | `workflow-walkthrough` | Generic tips flop (`0.7–1.0x`); pair with a free tool or live comparison and quantify exact time saved at Frame 0 `[guess]`. |
| `promo_event` | `6` (`3`) | **`0.81x`** | **`0.0%`** (`0/6`) | Reframe to `free_tool_hack` | **Fatal Flop Trap (`0/6 = 0.0%` viral).** Never disguise a workshop/event/product pitch as organic content! |

---

## 3. Hook Engineering Rules (`<= 16` Words, `< 5 s`, Zero Greeting)

In the **`N=349`** corpus across **`59` distinct verified creators** (`51` paired Short creators [`50` non-primary] & `27` paired General-AI Long creators), **`97.87%` (`138/141`)** of viral General-AI Shorts begin speaking `<= 500 ms` (`97.07%` overall GA), **`>= 2` hook cuts in `0–5 s`** is the **#1 probabilistic Short differentiator (`+11.6 pp`, `36.9%` vs `25.3%`, `r=+0.164`)** (and lifts Long-Form by **`+14.8 pp`**, `35.7%` vs `20.9%`), and **`27` paired Long-Form creators** confirm front-loaded `0–60 s` intro momentum (**`1.67` vs `1.00 cuts/10s`**, **`19/27 = 70.4%` paired**, **`1.48×` intro-to-body ratio**) plus brisk overall cadence (**`1.40` vs `0.78/10s`**, **`18/27 = 66.7%` paired**, `7.04 s` vs `12.56 s` avg shot) beat static `< 0.7/10s` slogs and generic tool-lists. See [HOOK_FORMULAS_AND_TEMPLATES.md](./HOOK_FORMULAS_AND_TEMPLATES.md) for 54 ready-to-use fill-in-the-blank templates. Never start with *"Hey guys"*, *"Welcome back"*, or *"In this video I will..."*.

### High-Converting Hybrid Hook Formulas
1. **Cost Pain + Free Replacement:** *"Stop paying $60 a month for three separate apps when one free browser tool does it."* (`16` words)
2. **Time Contrast + Tangible Output:** *"Drop a 30-minute meeting recording here and get every deadline sorted in 18 seconds."* (`14` words)
3. **Contrarian Myth + Everyday Proof:** *"Most people prompt AI like a search engine—changing these four words doubles the quality."* (`15` words)
4. **Hidden Warning + Immediate Stakes:** *"One default setting in your AI chat app is saving your private work drafts."* (`14` words)
5. **Analogy Rescue (for AI News):** *"Imagine an assistant that reads every manual on your shelf before answering—that just became free."* (`16` words)

### Frame-0 Visual Proof Receipt
Every idea MUST specify what appears on screen at **`0:00–0:03`** (and `0–10 s` for Longs — avoid static/silent `> 5 s` slides, generic tool-list dumps, or first-minute sponsor reads over weak hooks):
- Good: *"Live side-by-side browser split: raw voice memo on left, formatted action-item table on right."*
- Bad: *"Me talking to camera about productivity."* (Fails `Gate V03` and `idea_scorer.py` proof check.)

### Long-Form (`16:9`) Framing Add-On (`N=85` GA Longs, `27` Paired Creators)
When pitching a `16:9` tutorial (`--format long`), pair the single-thesis outcome hook with:
- **`10–22 min` single-system A-to-Z masterclass depth** with **`43%–73%` live screen-demo share**,
- **Bimodal visual cadence:** `0–60 s` intro at **`1.7–4.5 cuts/10s`** (**`1.48×` intro-to-body ratio**, `19/27 = 70.4%` paired!) transitioning into calm **`1.1–2.0 cuts/10s`** body walkthroughs (`overall >= 1.40/10s`, `avg_shot <= 7.1 s`; NEVER `< 0.7/10s` static slogs) + a **macro re-hook at `35%–70%`**, and
- **1 copyable free description artifact** (prompt doc, checklist, or template) with a `< 15 s` `watch-next` / `link-in-bio` / `comment-keyword` outro.

---

## 4. Plain-English Translation Filter (Zero Dev Jargon)

Translate technical terms before they ever enter a title or hook (`idea_scorer.py` automatically penalizes unexplained jargon):

| Avoid (Dev Jargon) | Use Instead (Plain English) |
|---|---|
| `RAG` / `vector db` / `embeddings` | *"AI that searches your own notes and PDFs"* |
| `MCP` / `API key` / `webhook` | *"Connects your calendar and email automatically"* |
| `Fine-tuning` / `LoRA` / `quantization` | *"Teaches AI your personal writing style"* |
| `Prompt-chaining` / `JSON schema` | *"A 3-line instruction template you can copy"* |
| `Local LLM` / `VRAM` / `GGUF` | *"Runs privately on your laptop with Wi-Fi off"* |

---

## 5. Idea Scoring Rubric (`scripts/idea_scorer.py`)

`scripts/idea_scorer.py` scores ideas out of `100`:
- **Topic Cluster Tier:** up to `32 pts`
- **Hook Length (`5–16` words) & Zero Greeting:** up to `28 pts`
- **Concrete Frame-0 Visual Proof Receipt:** up to `22 pts`
- **Plain-English Accessibility (zero jargon hits):** up to `18 pts`

**Verdicts:** `>= 75` = `GREENLIGHT` · `55–74` = `REVISE` · `< 55` = `REJECT_OR_REFRAME` (exits `1`).
