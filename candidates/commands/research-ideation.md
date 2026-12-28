---
allowed-tools: Read, Grep, Glob, Write, Agent, WebSearch, WebFetch, Bash(curl:*), Bash(pdftotext:*), Bash(head:*), Bash(python3:*), Bash(~/.claude/show.sh:*), mcp__zotero__search_library, mcp__zotero__get_item_details, mcp__zotero__get_recent, mcp__obsidian__search_notes, mcp__obsidian__read_note
description: "Find the research question in a setting, dataset or puzzle you already have. Trigger on 'what could I study with this data', 'is there a paper in this', 'research questions about', 'brainstorm questions about'."
---

# Research Ideation

From a place to its question. The user has a setting, a dataset, or something that does not make sense.

**Input:** `$ARGUMENTS` — a setting, dataset, article or puzzle. If it is a mechanism or model looking for a market, use `/find-setting`.

## Steps

1. **Read before proposing.** Read `~/.claude/references/ideation-filters.md`, existing notes on the topic (vault, `quality_reports/`), and the actual source: the codebook, the article, the institution's own rules.

   **List what else could be linked to it.** Which outcomes does the main dataset miss (what a unit became, what it sold for, who moved where), and which outside records would show them: registers, certificates, permits, transactions, company filings? For each, give the join key, the years and the access route. Do this before settling on facts or questions, since the best question may sit in the link.

2. **Establish the facts that could surprise.** Four to six, each with a link: who decides what, what they are paid for, what the rules forbid, how much money moves, what changed and when. Then ask the user, in one message, **which of these strikes them as odd, and what they already believe is going on**. Their answer is the seed; wait for it. If they would rather not choose, pick the fact hardest to square with a standard model and say why.

   **Test your own numbers before reporting them.** Any figure you compute that a question rests on gets a placebo or benchmark first: the same calculation where the effect should be absent (random pairs, a date with no change, ordinary units). Check whether identifiers, codes or definitions changed over the period. Report the figure next to its placebo, or mark it "untested".

3. **Develop at most three questions** from the seed. For each:
   - the question, in one sentence a non-economist follows
   - who chooses, what trade-off they face, and **what adjusts in equilibrium**
   - the counterfactual someone outside economics wants to see
   - the primitive that has to be estimated, and the variation or design trace that identifies it
   - **how many cases there are**: the units, events or pounds the mechanism acts on, counted in the data and given next to the total. State this straight after the question. If there are too few to estimate the choice, say so there, and say what would add more (other places, years or sources)
   - why the simpler paper (a regression, a static model) would not answer it, or an admission that it would

   A static, single-agent or reduced-form answer is fine when it is the right one. Do not add dynamics for their own sake.

4. **Put the best one through `/idea-validate`** before presenting any. If it dies, say what killed it and test the next.

5. **Present the survivor first**, then what died and why. Save to `quality_reports/research_ideation_<topic>_<YYYY-MM-DD>.md`. If the user wants to pursue it, the next step is `/setup-research-project`: data work and estimation belong in the project's own repository.

Cite only papers opened in this session or found in Zotero.
