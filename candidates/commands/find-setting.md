---
allowed-tools: Read, Grep, Glob, Write, Agent, WebSearch, WebFetch, Bash(curl:*), Bash(pdftotext:*), Bash(head:*), Bash(mkdir:*), Bash(python3:*), mcp__zotero__search_library, mcp__zotero__get_item_details, mcp__obsidian__search_notes, mcp__obsidian__read_note
description: "Find real markets that fit a mechanism, model or template you already have in mind. Trigger on 'what settings fit', 'where could I apply this model', 'in the spirit of X's paper, what other markets', 'find me an application for'."
---

# Find Setting

From a mechanism to the markets that fit it. The user has the economics and lacks the place.

**Input:** `$ARGUMENTS` — a mechanism, a model (path to a `.tex` or memo), or a template paper ("in the spirit of ...").

| Flag | Purpose |
|---|---|
| `--go` | Skip the Step 1 confirmation and use the drafted screens |
| `--extend <report>` | Reuse the screens and the dead list of an earlier report; search new source families only |
| `help` | Print this table and stop |

Chain: **`/find-setting`** → `/idea-validate` (one survivor) → `/model-build`.
Starting from a setting, dataset or puzzle instead: `/research-ideation`.

## Steps

**1. Turn the mechanism into screens.** Read the template paper or model first; screens come from it, not from memory of it. (If WebFetch cannot read a PDF, download it with `curl` and use `pdftotext`.) Read `~/.claude/references/ideation-filters.md` and add the filters that bind here. Write 5-8 screens, each a yes/no question a public document can answer, marked **hard** (failing kills) or **soft** (failing lowers the tier). These four are always present:

- **Stakes** (hard): who outside economics argues about this, and over how much money?
- **Value is recoverable** (hard): which observed outcome reveals what the allocation or action is worth?
- **Access** (hard): can this user get the data? Free, purchasable, or through a named contact they have. A restricted file with no route fails.
- **Design trace** (soft, see Step 3).

Then name the **scarce screen**: the one fewest markets pass. The search starts there.

Show the screens and the scarce one in a single message and wait for corrections, unless `--go`.

**2. Search wide, cheaply.** Aim for 20-30 settings on one line each before examining any. Run 3-5 workers in parallel, each confined to a different source family, so that they do not converge on the same famous examples:

| Family | Examples |
|---|---|
| Auditors and evaluators | GAO, NAO, European Court of Auditors, national audit offices |
| Regulators and registers | consultations, impact assessments, state-aid and licence registers |
| Neighbouring fields | law, engineering, computer science, health services, agricultural and transport economics |
| Public argument | trade press, litigation, parliamentary inquiries |
| Economics itself | handbook chapters' open questions, recent job-market papers, Zotero |

One worker covers online and digital markets only. Each returns up to 8 settings: the mechanism as it operates, a first reading of the scarce screen, the likely data source, any design trace, and the link it came from. Settings with no link are listed separately as unverified leads.

Drop those that clearly fail the scarce screen. Take the best 6-8 into Steps 3 and 4.

**3. Grade the design traces.** A trace is something in the setting's history that would do identifying or validating work:

- a rule change with a date, especially a switch between market and non-market allocation
- a threshold, cap, quota or eligibility cutoff
- staggered adoption, or rules that differ across regions at the same time
- a lottery, tie-break or oversubscription rule
- a court ruling or suspension that moved the rule for outside reasons

For each, state **what it moves** and **which primitive it identifies, or which counterfactual it lets you check out of sample**. A trace that moves nothing in the model scores zero, however famous the reform.

| Grade | Meaning |
|---|---|
| A | Moves the allocation rule or a named primitive, and can be separated from what else changed |
| B | Moves one, but bundled with other changes or thinly documented |
| none | Looked for, nothing found; the paper would rest on the model alone |
| ? | Not looked for |

A grade never rescues a failed hard screen and its absence never kills. It orders settings within a tier.

**4. Kill cheaply, in this order:** stakes, access, value, nearest paper. For the nearest paper, search the setting plus the mechanism and open the closest hit. Two things kill here: "same question, another country", unless the new setting identifies something the old one could not; and three or more active structural papers on the same market. A kill from memory does not count. Run one search, or mark it "not checked".

**An unknown on a hard screen keeps a setting out of Tier 1.** One unknown means Tier 2, with that unknown as its blocker. Two or more means "not examined", which is a separate list and not a verdict.

**5. Open the data and sketch the design.** This is what turns a setting into a possible paper. Fill in both blocks for every Tier 1 candidate; one that cannot be filled in drops to Tier 2, with the empty line as its blocker.

*Data sheet.* Download a sample, or open the codebook when the data are not free.

- **Source:** who publishes it, the link to the file or codebook itself, cost, and how to get it. One entry per dataset, with the key that joins them.
- **Shape:** what one row is, how many rows, units and markets, which years, how often.
- **Real rows:** two or three, trimmed to the columns that matter. From a codebook, the variable names and definitions, labelled as such.
- **Map to the model:** a table of model object (choice, price or its substitute, cost shifter, state, market, outcome) → column → observed / constructed / **missing**.
- **What is missing**, and what the paper would have to assume or obtain instead.

*Research design.* Half a page in words, no estimator jargon without a gloss.

- **Model:** who chooses what, when, knowing what, and what adjusts in equilibrium. Static or dynamic, single- or multi-agent, and why nothing simpler will do.
- **Identification:** a table of primitive → the variation in these data that pins it down → what would break it. Name the variation ("rates differ across contracts for historical reasons"), never only the method ("BLP instruments").
- **Estimation:** the steps in order, and what each produces.
- **Counterfactual:** the alternative allocation, what is held fixed, and the number it yields.
- **Check:** where the design trace or a held-out outcome tests the model.
- **First table:** the descriptive table or figure that would show within a week whether the variation exists. 

If the cheapest kill check can be run on the downloaded file in a few minutes, run it and report the number. Otherwise describe it. A candidate can lose Tier 1 at this step.

**6. Report.** Write `quality_reports/settings_<template>_<YYYY-MM-DD>.md`:

1. Screens, with the scarce one marked.
2. Settings × screens table: pass / fail / unknown, plus the trace grade. `Unknown` stays visible.
3. **Tier 1**, at most 3: the question in one sentence a non-economist follows; the mechanism and stakes; the data sheet; the research design; the trace and what it identifies; the nearest paper and how this differs; the weakest link; the cheapest check that could kill it, with its result if it was run.
4. **Tier 2:** real, with one named blocker and who could clear it.
5. **Dead**, one line each with the screen that killed it. Include near misses, since this list stops them coming back. Then the "not examined" list.

In the conversation give each Tier 1 entry with its data (source, what a row is, years, size, what is missing) and its research design (model, identifying variation, counterfactual), then the blockers and any pattern in the deaths ("most fail on X"). A Tier 1 entry reported without its data and design is unfinished. If nothing clears the hard screens, say so and say which screen to relax.

## Rules

- In Tiers 1 and 2, every paper and dataset carries a link that was opened. Anything else is labelled "not opened".
- Report "not found within this search", with the sources searched, never "nobody has done this".
- Put the filters up front. If the user kills a survivor for a reason that would have applied to others, add that reason as a screen, re-screen the whole table, and offer to append it to the filters file.
