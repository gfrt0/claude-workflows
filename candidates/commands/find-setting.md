---
allowed-tools: Read, Grep, Glob, Write, Agent, WebSearch, WebFetch, Bash(curl:*), Bash(pdftotext:*), Bash(head:*), Bash(mkdir:*), Bash(python3:*), Bash(~/.claude/show.sh:*), mcp__zotero__search_library, mcp__zotero__get_item_details, mcp__obsidian__search_notes, mcp__obsidian__read_note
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

Chain: **`/find-setting`** → `/idea-validate` (one survivor) → `/setup-research-project` → `/model-build`.
Starting from a setting, dataset or puzzle instead: `/research-ideation`.

**Check the direction first.** If the request already fixes the market, or brings its own dataset, there is nothing to search for, even when it also names a model. Say so in one line, read `~/.claude/commands/research-ideation.md` and follow that instead.

## Steps

**1. Turn the mechanism into screens.** Read the template paper or model first; screens come from it, not from memory of it. (If WebFetch cannot read a PDF, download it with `curl` and use `pdftotext`.) Read `~/.claude/references/ideation-filters.md` and add the filters that bind here. Write 5-8 screens, each a yes/no question a public document can answer, marked **hard** (failing kills) or **soft** (failing lowers the tier). These four are always present:

- **Stakes** (hard): who outside economics argues about this, and over how much money?
- **Value is recoverable** (hard): which observed outcome reveals what the allocation or action is worth? A bound counts (the holder took it, or left it, at a known price); say that it is one. "Quotas or places whose holders choose how much to use" is a good family to search.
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

**4. Kill cheaply, in this order:** stakes, access, value, nearest paper. For the nearest paper, search the setting plus the mechanism and open the closest hit. Two things kill here: "same question, another country", unless the new setting identifies something the old one could not; and three or more active structural papers on the same market, counting other countries unless the institution differs in a way the paper would use. A kill from memory does not count. Run one search, or mark it "not checked".

**An unknown on a hard screen keeps a setting out of Tier 1.** One unknown means Tier 2, with that unknown as its blocker. Two or more means "not examined", which is a separate list and not a verdict. One failed hard screen means dead, whatever else is unknown.

**5. Open the data and look for the pattern.** This is what turns a setting into a possible paper. Fill in both blocks for every Tier 1 candidate; one that cannot be filled in drops to Tier 2, with the empty line as its blocker.

**Get an idea of the data; do not fetch the whole dataset.** Start with the landing page, the codebook, sizes from headers (`curl -sI`) and the first rows (`curl -s --max-time 20 -r 0-200000 <url> | head`). Download more only when it would show the opening pattern, such as one or two years or one region. Limits: **200 MB per idea in total**, Tier 1 candidates only, one transfer at a time across all workers. Check the size before each download and keep a running total. If settling something needs more, name the files, their size and what they would show, and leave it to the user.

*Data sheet.*

- **Source:** who publishes it, the link to the file or codebook itself, cost, and how to get it. One entry per dataset, with the key that joins them.
- **Shape:** what one row is, how many rows, units and markets, which years, how often.
- **Real rows:** two or three, trimmed to the columns that matter. From a codebook, the variable names and definitions, labelled as such.
- **Map to the model:** a table of model object (choice, price or its substitute, cost shifter, state, market, outcome) → column → observed / constructed / **missing**.
- **What is missing**, and what the paper would have to assume or obtain instead.

*The ideal paper.* Describe the paper this setting could become, using the five principles in [Mahoney (2022) — Principles for Combining Descriptive and Model-Based Analysis](https://doi.org/10.1257/jep.36.3.211). It opens with descriptive evidence of a mechanism and then uses a structural model to quantify it. The evidence has to keep a reader interested; it does not have to settle the question or be a clean causal design. State the mechanism in two sentences (who chooses what, and the behaviour the model must capture), then:

| Principle | What to write | Strong when |
|---|---|---|
| 1. Show the variation | The variation that identifies the model's key primitive: where it comes from, how much there is, why it is not just noise or sorting. Use the design trace if there is one. Large movements in something the agents choose themselves are the pattern to explain and belong in row 2 | It is large, visible in the raw data, has an institutional reason, and comes from many units |
| 2. Preliminary evidence | The one or two figures that open the paper: axes, columns, comparison, expected pattern. **If it can be drawn within the download limit, draw a rough version, look at it, and report what it shows** (open it for the user with `~/.claude/show.sh`); otherwise describe it and name the download it needs. Name the main rival explanation and any cheap cut that speaks to it | The pattern can be seen without a model |
| 3. What to model, and what not | What the pattern says to include (dynamics, strategic interaction, heterogeneity) and what it lets you leave out. Put the fact next to each choice, or write "assumed" | Each modelling choice points to a fact |
| 4. What the model adds | The magnitude, welfare number or allocation the evidence cannot give. If the evidence already answers the question, say so | A reader would accept the assumptions to get it |
| 5. Counterfactual tied to the variation | The alternative allocation, the number it yields, and how far it is from anything seen in the data | A reader could guess its direction from the figure, and someone outside economics wants it |

Rate each row **strong / plausible / weak / unknown**, with the reason. The ratings order Tier 1. They are a description of the target, so gaps are expected; a single weak row does not kill a setting. The behaviour check below is separate, and does decide the tier.

**When the evidence contradicts the mechanism, keep the setting and question the mechanism.** First check that the figure is right. Then say which mechanism the pattern does fit, whether that one passes the stakes and value screens, and restate the question around it. The better the data and variation, the harder to try. Mark the entry **redirected**, and give the original question next to the new one, with one line on how far it has moved: same mechanism, neighbouring mechanism, or a different paper. Within a tier, settings that still answer the original question come first. Drop it only when no mechanism worth a paper fits, or when there is no variation to speak of.

**At most two redirects per setting**, counting those made in follow-up work after the report. Number them. If the second restated question fails too, park the setting with one line on what would reopen it, and go back to the list. Only the user can ask for a third.

**Three checks before a setting is a finalist.** Each is cheap, and any can sink an idea that looks good on paper:

- **See the behaviour.** Name the one behaviour the model is built around (rivals react to each other, the choice responds to its incentive, neighbours affect each other) and test for it in the data, within the download limit. Say beforehand what result would count against it. Then count the units that identify it: cluster at the level where the variation arises, and see whether the result survives dropping the few units that move most. A pattern in the outcome does not pass this check, because simpler models produce patterns too. If the behaviour is absent, use the redirect rule.
- **Count the cases.** How many units, events or pounds does the mechanism act on? Take the number from the data, within the download limit, and give it next to the total ("29 of 635 closures"). If the mechanism bites on a small corner of the market, the stakes screen fails, whatever the size of the market.
- **Read the rule.** Open the regulation, guidance or application form behind the design trace. Check that it does not dictate the response the paper would measure (a grant that requires expansion shows compliance, not demand), and that it is applied in practice (look for the jump or the date in the data). A trace that fails either is graded `none`, with the reason.

If one cannot be done, the setting goes to Tier 2 with that check as its blocker.

If the cheapest kill check can be run within the download limit or on published figures, run it and report the number. Otherwise describe it, with the size of the download it needs. A candidate can lose Tier 1 at this step, but a surprising result goes through the redirect rule first.

**6. Report.** Write `quality_reports/settings_<template>_<YYYY-MM-DD>.md`:

1. Screens, with the scarce one marked.
2. Settings × screens table: pass / fail / unknown, plus the trace grade. `Unknown` stays visible. Mark rows that rest on the first sweep alone as "sweep only".
3. **Tier 1**, at most 3: the question in one sentence a non-economist follows; the mechanism and stakes; the data sheet; the ideal paper, rated on the five principles; the original question if it was redirected; the nearest paper and how this differs; the weakest link; the cheapest check that could kill it, with its result if it was run.
4. **Tier 2:** real, with one named blocker and who could clear it.
5. **Dead**, one line each with the screen that killed it. Include near misses, since this list stops them coming back. Then the "not examined" list.

In the conversation, open each Tier 1 entry with five plain lines, readable by an economist who has not seen the search and with no terms from it (screens, tiers, traces, workers):

1. **Question:** one sentence.
2. **Why anyone cares:** who argues about it, and how much money or how many people.
3. **Data:** good, patchy or poor, then the source, what a row is, years, size and what is missing.
4. **Opening evidence:** the figure, what a rough version shows, and the result of the behaviour check.
5. **What the model is for:** the number or comparison the evidence cannot give.

Then any redirect, the weakest link, the blockers and any pattern in the deaths ("most fail on X"). Use the same five lines whenever the question changes in follow-up work. A Tier 1 entry reported without its data and evidence is unfinished. If nothing clears the hard screens, say so and say which screen to relax.

Close by asking which entry, if any, to put through `/idea-validate`. One that survives gets its own repository with `/setup-research-project`; follow-up work on it happens there.

## Rules

- In Tiers 1 and 2, every paper and dataset carries a link that was opened. Anything else is labelled "not opened".
- Report "not found within this search", with the sources searched, never "nobody has done this".
- Put the filters up front. If the user kills a survivor for a reason that would have applied to others, add that reason as a screen, re-screen the whole table, and offer to append it to the filters file. Do the same when an idea dies in follow-up work after the report.
