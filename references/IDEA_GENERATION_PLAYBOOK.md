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

## 2. Suite 5 Organic Topic-Cluster Multipliers (`N=249` Corpus, `n=223` Organic General-AI Videos, Paid-Ad Outliers Excluded)

| Cluster Key (`--cluster`) | `N` (`Creators`) | Organic Median | Viral Hit Rate | Recommended Preset | Strategy & Risk Profile |
|---|---:|---:|---:|---|---|
| `ai_comparison` | `26` (`16`) | **`3.73x`** | **`76.9%`** (`20/26`) | `tool-replace` | Highest viral hit rate (`76.9%`). Run a real head-to-head task test between two mainstream tools. |
| `free_tool_hack` *(legacy: `tool_tip_build`)* | `26` (`14`) | **`3.63x`** | **`73.1%`** (`19/26`) | `tool-replace` | Top-tier organic utility median (`3.63x`). Fast `< 5 s` hook (`>= 2` cuts), live browser proof, `pinned-comment` / `comment-keyword`. |
| `prompt_trick` | `16` (`13`) | **`3.61x`** | **`62.5%`** (`10/16`) | `rapid-tips` | Concrete before/after prompt upgrades with visible side-by-side output. |
| `plain_english_ai_news` *(legacy: `model_news_breakthrough`)* | `65` (`24`) | **`3.03x`** | **`50.8%`** (`33/65`) | `concept-simplifier` | High-upside plain-English news tier. Rescue with an everyday analogy on a clean white canvas. |
| `human_story_contrarian` *(legacy: `tech_drama_warning` / `human_story_scifi`)* | `7` (`2`) | **`2.88x`** | `42.9%` (`3/7`) | `contrarian-story` | High ceiling (`39.3x`) when grounded in relatable stakes; split opener + `none` CTA. |
| `non_coder_workflow` | `43` (`19`) | `1.10x` | `46.5%` (`20/43`) | `workflow-walkthrough` | Execution-sensitive (`51.2x` max). Show finished output at `0:00` and keep steps crystal clear. |
| `everyday_productivity` | `36` (`14`) | `1.00x` | `47.2%` (`17/36`) | `workflow-walkthrough` | Quantify exact time/effort saved at Frame 0 with concrete screen proof. |
| `promo_event` | `4` (`2`) | **`0.69x`** | **`0.0%`** (`0/4`) | Reframe to `free_tool_hack` | Reject/reframe tier (`0.0%` viral). Convert announcements into a concrete free user workflow. |

---

## 3. Hook Engineering Rules (`<= 16` Words, `< 5 s`, Zero Greeting)

In the **`N=249` (`v2.3`)** corpus (`35` Short creators & `22` Long creators), **`100.0%` (`88/88`)** of viral General-AI Shorts begin speaking `<= 500 ms` (median `130.0 ms`), **`>= 2` hook cuts in `0–5 s`** lifts Short hit rate by **`+19.7 pp`** (`44.3%` vs `24.6%`) and Long-Form hit rate by **`+11.7 pp`** (`33.3%` vs `21.6%`), and **`21/21` paired Long-Form creators** confirm sustained cut cadence (`1.45` vs `0.82/10s`, `6.865 s` vs `11.97 s` avg shot) and single-system depth beat static slogs and weekly news recaps. See [HOOK_FORMULAS_AND_TEMPLATES.md](./HOOK_FORMULAS_AND_TEMPLATES.md) for 36 ready-to-use fill-in-the-blank templates. Never start with *"Hey guys"*, *"Welcome back"*, or *"In this video I will..."*.

### High-Converting Hybrid Hook Formulas
1. **Cost Pain + Free Replacement:** *"Stop paying $60 a month for three separate apps when one free browser tool does it."* (`16` words)
2. **Time Contrast + Tangible Output:** *"Drop a 30-minute meeting recording here and get every deadline sorted in 18 seconds."* (`14` words)
3. **Contrarian Myth + Everyday Proof:** *"Most people prompt AI like a search engine—changing these four words doubles the quality."* (`15` words)
4. **Hidden Warning + Immediate Stakes:** *"One default setting in your AI chat app is saving your private work drafts."* (`14` words)
5. **Analogy Rescue (for AI News):** *"Imagine an assistant that reads every manual on your shelf before answering—that just became free."* (`16` words)

### Frame-0 Visual Proof Receipt
Every idea MUST specify what appears on screen at **`0:00–0:03`** (and `0–10 s` for Longs — avoid static/silent `> 5 s` slides, grab-bag *"weekly roundup"* disclaimers, or first-minute sponsor reads over weak hooks):
- Good: *"Live side-by-side browser split: raw voice memo on left, formatted action-item table on right."*
- Bad: *"Me talking to camera about productivity."* (Fails `Gate V03` and `idea_scorer.py` proof check.)

### Long-Form (`16:9`) Framing Add-On (`N=73` GA Longs, `21/21` Paired Creators)
When pitching a `16:9` tutorial (`--format long`), pair the single-thesis outcome hook with:
- **`12–21 min` complete depth** (`12.7 min` viral med; `+33.8 s` paired depth edge) with **`43%–73%` live screen-demo share**,
- **Sustained visual cadence across Intro AND Body:** `overall >= 1.45 cuts/10s` (`avg_shot <= 6.9 s`), `0–60 s >= 1.67/10s`, **`> 60 s >= 1.20/10s`** + `6–10` clear chapters and a **mid-video macro re-hook at `45%–60%`**, and
- **1 copyable free description artifact** (prompt doc, checklist, or template).

---

## 4. Plain-English Translation Filter (Zero Dev Jargon)

Translate technical terms before they ever enter a title or hook (`idea_scorer.py` automatically penalizes unexplained jargon):

| Avoid (Dev Jargon) | Use Instead (Plain English) |
|---|---|
| `RAG` / `vector db` / `embeddings` | *"AI that searches your own notes and PDFs"* |
| `MCP` / `API key` / `webhook` | *"Connects your calendar and email automatically"* |
| `Fine-tuning` / `LoRA` / `quantization` | *"Teaches AI your personal writing style"* |
| `Prompt engineering` / `JSON schema` | *"A 3-line instruction template you can copy"* |
| `Local LLM` / `VRAM` / `GGUF` | *"Runs privately on your laptop with Wi-Fi off"* |

---

## 5. Idea Scoring Rubric (`scripts/idea_scorer.py`)

`scripts/idea_scorer.py` scores ideas out of `100`:
- **Topic Cluster Tier:** up to `32 pts`
- **Hook Length (`5–16` words) & Zero Greeting:** up to `28 pts`
- **Concrete Frame-0 Visual Proof Receipt:** up to `22 pts`
- **Plain-English Accessibility (zero jargon hits):** up to `18 pts`

**Verdicts:** `>= 75` = `GREENLIGHT` · `55–74` = `REVISE` · `< 55` = `REJECT_OR_REFRAME` (exits `1`).
