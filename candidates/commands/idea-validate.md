---
allowed-tools: Read, Grep, Glob, Write, Agent, WebSearch, WebFetch, mcp__zotero__search_library, mcp__zotero__get_item_details, mcp__obsidian__search_notes, mcp__obsidian__read_note
description: "Try to kill one research idea: is it important, can the data be had, has it been done, will it finish? Trigger on 'is this idea any good', 'has this been done', 'am I getting scooped', 'validate this idea', 'pre-mortem this'."
---

# Idea Validate

One candidate, tested in order of cost. Stop at the first fatal leg and say so.

**Input:** `$ARGUMENTS` — one idea, a path to a note, or a Tier 1 entry from a `/find-setting` report.

| Flag | Purpose |
|---|---|
| `--prior-art` | Leg 3 only |
| `--claimed-precedent "<paper>"` | Someone says it exists already. Find that paper and check whether it contains the claim |
| `--all-legs` | Run every leg even after a fatal one |
| `help` | Print this table and stop |

Read `~/.claude/references/ideation-filters.md` first.

## Legs

**0. State it.** One sentence a non-economist follows, then the 2-4 separable claims that would make it a paper. If the sentence cannot be written, stop: the idea is not ready to test.

**1. Is it important?** What does someone do differently if the answer is yes, and if it is no? Which rival account loses? How much money or how many people? What adjusts in equilibrium: if nothing does, it is not yet an economics question. A demonstration of a method on a new industry fails here.

Then write the **best-case conclusion**: assume everything works, and give the two or three sentences a reader would remember. If they only restate estimates or describe the method, the leg fails.

**2. Can the data be had?** For each variable the claims need: the source, the unit and years, a link that was opened, and the user's route to it. Look at a codebook or sample rather than a landing page. Record the design trace, if any, and which primitive it identifies.

**3. Has it been done?** Search **claim by claim**, not for the idea as a whole. Give each search to a fresh agent with the claim and nothing about whether anyone hopes it is new. Search Zotero, NBER, CEPR, SSRN, OpenAlex and job-market pages.

| Claim | Closest paper | Read: full / abstract | What it shows | What is left |
|---|---|---|---|---|

An abstract is enough to flag a paper, not to conclude that it answers the claim or to criticise its method.

Novelty can sit in one claim out of four. Say which one carries the paper.

**Who is ahead, and why you?** Name the teams best placed to write the carrying claim, what data or model they already hold, and what this user has that they lack. Cite a page for each, or mark it a guess. If they are ahead on both data and model, say so in the verdict. This informs the verdict; it does not kill an idea by itself.

**4. Will it finish?** Best case; worst case, and whether that is still a paper; the main cost; and the **two-week test**: one named dataset and one figure or toy model that would most change the odds.

## Verdict

| Verdict | When |
|---|---|
| **PURSUE** | All legs pass; run the two-week test |
| **BLOCKED** | One named obstacle, and who or what clears it |
| **NARROW** | Works only as a smaller question; state it |
| **ANSWERED** | A named paper makes the carrying claim |
| **CHECK THE CLAIM** | Nothing found and the result looks too clean; go to `/model-build` before trusting it |
| **DROP** | Fails leg 1, or leg 2 with no route |

Give the single most likely cause of death even under PURSUE, and one line on whether the test was too harsh: what would have to be true for this to be good after all? For "not found", list where the search looked and the date.

Save to `quality_reports/idea-validation_<topic>_<YYYY-MM-DD>.md`. On DROP or ANSWERED, offer to add the idea to the dead list in the filters file.
