---
allowed-tools: Read, Grep, Glob, Write, Agent, WebSearch, WebFetch, mcp__zotero__search_library, mcp__zotero__get_item_details, mcp__zotero__get_recent, mcp__obsidian__search_notes, mcp__obsidian__read_note
description: "Find the research question in a setting, dataset or puzzle you already have. Trigger on 'what could I study with this data', 'is there a paper in this', 'research questions about', 'brainstorm questions about'."
---

# Research Ideation

From a place to its question. The user has a setting, a dataset, or something that does not make sense.

**Input:** `$ARGUMENTS` — a setting, dataset, article or puzzle. If it is a mechanism or model looking for a market, use `/find-setting`.

## Steps

1. **Read before proposing.** Read `~/.claude/references/ideation-filters.md`, existing notes on the topic (vault, `quality_reports/`), and the actual source: the codebook, the article, the institution's own rules.

2. **Establish the facts that could surprise.** Four to six, each with a link: who decides what, what they are paid for, what the rules forbid, how much money moves, what changed and when. Then ask the user, in one message, **which of these strikes them as odd, and what they already believe is going on**. Their answer is the seed; wait for it. If they would rather not choose, pick the fact hardest to square with a standard model and say why.

3. **Develop at most three questions** from the seed. For each:
   - the question, in one sentence a non-economist follows
   - who chooses, what trade-off they face, and **what adjusts in equilibrium**
   - the counterfactual someone outside economics wants to see
   - the primitive that has to be estimated, and the variation or design trace that identifies it
   - why the simpler paper (a regression, a static model) would not answer it, or an admission that it would

   A static, single-agent or reduced-form answer is fine when it is the right one. Do not add dynamics for their own sake.

4. **Put the best one through `/idea-validate`** before presenting any. If it dies, say what killed it and test the next.

5. **Present the survivor first**, then what died and why. Save to `quality_reports/research_ideation_<topic>_<YYYY-MM-DD>.md`. If the user wants to pursue it, the next step is `/setup-research-project`: data work and estimation belong in the project's own repository.

Cite only papers opened in this session or found in Zotero.
