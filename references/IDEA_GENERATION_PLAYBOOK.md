# Idea Generation Playbook

> **Scorer Tool:** Validate any candidate idea or batch JSON with `python scripts/idea_scorer.py` before investing time in scripting or filming.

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

## 2. Topic-Cluster Multipliers (Verified Empirical Rubric)

| Cluster Key (`--cluster`) | Empirical Median Tier | Recommended Preset | Strategy & Risk Profile |
|---|---:|---|---|
| `tool_tip_build` | **`4.54x`** *(Highest Median)* | `tool-replace` / `workflow-walkthrough` / `rapid-tips` | Best risk-adjusted ROI. Fast `< 5 s` hook (`>= 2` cuts), live browser proof, `pinned-comment` or `comment-keyword` CTA. |
| `human_story_scifi` | **`3.80x+`** *(Highest Ceiling)* | `contrarian-story` | Massive upside when grounded in relatable human stakes. Immediate `0:00` split + `none` CTA. |
| `tech_drama_warning` | **`2.88x`** *(Highest Floor — `0` Duds)* | `contrarian-story` | Reliable baseline protection. Bold contrarian claim + primary receipt + `none` CTA. |
| `model_news_breakthrough` | **`0.92x`** *(High Dud Risk)* | `concept-simplifier` | Fails `7/8` times if presented as dry release notes. **Must** rescue with a `6–7 s` plain-English everyday analogy + `none` CTA. |
| `promo_event` | **`0.51x`** *(Reject / Reframe)* | Reframe to `tool-replace` | Raw product announcements flop (`#19–#20` of `20` in chronological control). Reframe around a free, immediately usable viewer benefit or discard. |

---

## 3. Hook Engineering Rules (`<= 16` Words, `< 5 s`, Zero Greeting)

In the **`N=182`** corpus, **`100%` (`64/64`)** of viral General-AI Shorts across `22/22` creators begin speaking `<= 500 ms` (median `120 ms`), **`>= 2` hook cuts in `0–5 s`** lifts Short hit rate by **`+22.8 pp`** (`48.4%` vs `25.6%`) and Long-Form hit rate by **`+17.0 pp`** (`42.9%` vs `25.9%`), and **`13`-creator paired Long-Form baselines** show single-thesis outcome framing beats grab-bag weekly news recaps. Never start with *"Hey guys"*, *"Welcome back"*, or *"In this video I will..."*.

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

### Long-Form (`16:9`) Framing Add-On (`N=52` Verified Longs)
When pitching a `16:9` tutorial (`--format long`), pair the single-thesis outcome hook with:
- **`12–21 min` complete depth** (`13.8 m` viral med; `+2.3 m` deeper within paired creators) with **`43%–73%` live screen-demo share**,
- **`1.2–2.5 cuts/10s`** overall visual movement (`6.61 s` viral avg shot vs `8.89 s` baseline) + **`6–10` clear chapters** and a **mid-video macro re-hook at `45%–60%`**, and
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
