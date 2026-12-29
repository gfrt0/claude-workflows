---
allowed-tools: Read, Grep, Glob, Write, Agent, Workflow, WebSearch, WebFetch, mcp__zotero__search_library, mcp__zotero__get_item_details, mcp__obsidian__search_notes, mcp__obsidian__read_note
description: "Try to kill one research idea: is it important, can the data be had, has it been done, will it finish? With --midway, decide whether a project already under way should continue, run a make-or-break test first, pivot, park or stop. Trigger on 'is this idea any good', 'has this been done', 'am I getting scooped', 'validate this idea', 'pre-mortem this', 'should I keep going with this project', 'is this project worth finishing'."
---

# Idea Validate

One candidate, tested in order of cost. Stop at the first fatal leg and say so. For a project already under way, use `--midway`.

**Input:** `$ARGUMENTS` — one idea, a path to a note, or a Tier 1 entry from a `/find-setting` report. With `--midway`, a project folder (default: the current one).

| Flag | Purpose |
|---|---|
| `--prior-art` | Leg 3 only |
| `--claimed-precedent "<paper>"` | Someone says it exists already. Find that paper and check whether it contains the claim |
| `--all-legs` | Run every leg even after a fatal one |
| `--midway [project]` | A project already under way: run the Midway section below instead of the legs |
| `help` | Print this table and stop |

Read `~/.claude/references/ideation-filters.md` first.

## Legs

**0. State it.** One sentence a non-economist follows, then the 2-4 separable claims that would make it a paper. If the sentence cannot be written, stop: the idea is not ready to test.

**1. Is it important?** What does someone do differently if the answer is yes, and if it is no? Which rival account loses? How much money or how many people? What adjusts in equilibrium: if nothing does, it is not yet an economics question. A demonstration of a method on a new industry fails here.

Then write the **best-case conclusion**: assume everything works, and give the two or three sentences a reader would remember. If they only restate estimates or describe the method, the leg fails.

**2. Can the data be had?** For each variable the claims need: the source, the unit and years, a link that was opened, and the user's route to it. Look at a codebook or sample rather than a landing page. Record the design trace, if any, and which primitive it identifies.

**3. Has it been done?** Search **claim by claim**, not for the idea as a whole. Put the claim that carries the paper first.

Run the saved workflow `prior-art` (Workflow tool, `name: "prior-art"`), at most four claims a run:

`args: {dir: "<new scratch folder, absolute>", claims: [{key, fields, claim, scope}]}`

- `claim` is one checkable sentence, `fields` the literatures to search, `scope` what to include or treat as background. Say nothing in them about whether anyone hopes the claim is new, and do not name papers you expect to be found.
- Each claim gets a searcher, then a checker that opens the closest papers and tries to overturn the answer. Four claims took about 25 minutes and 1.2 million tokens on the first run, so use it on ideas that passed legs 1 and 2, or with `--prior-art`.
- If the workflow is not available, give each claim to a fresh agent, then each answer to a second one, under the same rules.

**Read more than the abstract.** Whenever a full copy can be had, every paper in the table is read at least in its introduction and conclusion, plus the section holding the result, in its latest version. An abstract is enough only when no copy could be opened; the table then says so.

Before writing the verdict:
- Open each paper in the workflow's `read_before_trusting` list yourself, or give the user the link and say the verdict waits on it.
- Check in the paper itself any passage the verdict rests on.
- Repeat or report as unverified any claim listed in `missing`.

| Claim | Closest paper, version | Read: full / intro and conclusion / abstract (why) | What it shows | What is left |
|---|---|---|---|---|

An abstract can flag a paper. It cannot show that the paper answers the claim, that it lacks something, or that its method is weak.

Novelty can sit in one claim out of four. Say which one carries the paper.

**Who is ahead, and why you?** Name the teams best placed to write the carrying claim, what data or model they already hold, and what this user has that they lack. Cite a page for each, or mark it a guess. If they are ahead on both data and model, say so in the verdict. This informs the verdict; it does not kill an idea by itself.

**4. Will it finish?** Best case; worst case, and whether that is still a paper; the main cost; and the **two-week test**: one named dataset and one figure or toy model that would most change the odds.

## Verdict

| Verdict | When |
|---|---|
| **PURSUE** | All legs pass; run the two-week test |
| **BLOCKED** | One named obstacle, and who or what clears it |
| **NARROW** | Works only as a smaller question; state it |
| **ANSWERED** | A named paper, read beyond its abstract, makes the carrying claim |
| **CHECK THE CLAIM** | Nothing found and the result looks too clean; go to `/model-build` before trusting it |
| **DROP** | Fails leg 1, or leg 2 with no route |

Give the single most likely cause of death even under PURSUE, and one line on whether the test was too harsh: what would have to be true for this to be good after all? For "not found", list where the search looked and the date.

Save to `quality_reports/idea-validation_<topic>_<YYYY-MM-DD>.md`. On DROP or ANSWERED, offer to add the idea to the dead list in the filters file.

**On PURSUE or NARROW, offer `/setup-research-project`**, so that the two-week test runs in the project's own repository and not in the workbench. On BLOCKED, offer it only if the user wants to go after the obstacle. Skip the offer if the idea already has a repository.

## Midway (`--midway`)

Read the design note, the result tables, the oldest and newest session logs, and those where the direction changed. Work from the record: do not run new analysis, name the check instead. Cite a file for every statement about the project, and open the passage around any line a verdict rests on.

1. **The question, then and now.** Each version, with its date and what forced the change. Was the old question answered, or replaced before it was tested? The same model or data looking for a new question is a warning.
2. **Does the current question matter?** Apply leg 1 to it, including the best-case conclusion.
3. **What the headline rests on.** List what must hold: the opening fact, the data, the model and its solution, the primitives and what identifies each. Mark each one:
   - **established**, with the evidence
   - **untested**
   - **failed with the data held**: tried properly without success, with no credible route left
   - **failed**: no data would fix it, because the argument does not go through

   Then name the **one input the headline depends on most**, whether the data held can identify it, and whether its plausible range still leaves an answer. Say what has been estimated on real data; simulated data and calibration do not count.
4. **Its own tests.** Which make-or-break checks did the project set itself? Were they run, and was the answer followed?
5. **Where the time went.** Of the last ten logs, how many moved something in step 3 (a failed test counts), and how many were supporting work? How long has the project been idle?
6. **Who is ahead, and why you?** As in leg 3, from searches on record. If there are none, say "not searched".
7. **What survives.** Data, code, facts or a smaller paper that stand without the headline. For a smaller paper, say whether it would pass legs 0 and 1.

| Verdict | When |
|---|---|
| **CONTINUE** | The input that matters most is established or has a credible route |
| **TEST FIRST** | It is untested. Name the cheapest check that could end the project, the result that would end it, and a date. Nothing else until it is run |
| **PIVOT** | It failed, and evidence already in hand supports another question that passes leg 1. State it in one sentence |
| **PARK** | It failed with the data held, and one named source or event would fix it. Say who can confirm that |
| **STOP** | It failed and nothing named would fix it, or the question fails leg 1 |

If two verdicts are close, give both and the fact that separates them. Time already spent is not a reason to continue, and a newer idea looking more exciting is not a reason to stop.

Save to `quality_reports/midway_<project>_<YYYY-MM-DD>.md` in the project. On STOP, offer to add it to the dead list in the filters file.
