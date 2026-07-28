# Adoption candidate — `/idea-validate`

**Status:** sketch. Not installed. Nothing under `Settings/` was changed by the 2026-07-27 scoping pass.

**Gap it closes:** `/lit-review` identifies gaps and `/research-ideation` generates questions, but novelty checking exists only as a one-line reflex in `interview-me.md:102`, and nothing checks that a candidate is *an economics question*, *interesting enough*, or *answerable in finite time*. Everything else matching "novelty" in the live setup is ex-post review calibration on written papers.

**The three questions it answers**, for one candidate question:
1. Has this exact question already been answered satisfactorily?
2. Is it an economics question?
3. Is it interesting enough, and can it be answered in finite time?

---

## Placement in the chain

```
/research-ideation  →  /idea-validate  →  /interview-me  →  /model-build
    (generate)          (kill or keep)        (spec)          (the model)
```

Also a standalone entry point: the user arrives with one idea and wants it stress-tested before committing weeks to it.

## Trigger phrases

"has this been done", "is this idea any good", "check this idea", "am I getting scooped", "is this novel", "validate this research question".

## Modes

| Flag | Default | Purpose |
|---|---|---|
| *(none)* | ✓ | Full gate: prior art → economics → interest → feasibility → verdict |
| `--socratic` | — | Same rubric turned into guiding questions; the user derives the verdict. Candidates and verdicts **withheld** until the user cannot converge after 5+ rounds. |
| `--prior-art` | — | Step 1 only — the "has it been answered?" search, no scoring |
| `--route varian\|literature` | `ask` | Declares the idea's provenance and therefore *when* the search runs (see below) |
| `--claimed-precedent "<paper or claim>"` | — | Someone says they already did this. Adjudicate that specific claim (Step 1b) rather than run an open search. |
| `--audience own\|field` | `field` | Whose interest the Step 4 test applies. See fork 3. |
| `help` | — | — |

### The route flag is load-bearing

The doctrine corpus contains a genuine fork on literature timing ([`../research-doctrine/`](../research-doctrine/), Decisions 1 and 4) and it must not be silently resolved:

- `--route varian` — the idea came from observing the world, and the user has already worked on it. The prior-art search runs, but its result is interpreted by **Varian's three-branch tree** (below), not as a pass/fail.
- `--route literature` — the idea came from a gap in a known conversation. The search runs first and drives everything.

A skill that always searches first has silently picked `literature`. Default is to **ask**, once.

## Steps

**Step 1 — Prior art, grounded.** Build queries from the candidate's *claim*, not its topic. Search OpenAlex (keyless), Crossref, arXiv (HTTPS), and Zotero MCP — **not** Semantic Scholar, which 429s without a key ([`../ai-research-tooling/`](../ai-research-tooling/) has the tested availability table).

Return a **fixed-column comparison table**, so the "has it been answered?" verdict is comparable across papers rather than N incomparable summaries:

| Paper | Question asked | Population / setting | Identification or model | Answer reached | What it leaves open |
|---|---|---|---|---|---|

Rides the existing `/lit-review` hollow-arm contract: every row carries a verifiable identifier (DOI / arXiv ID / OpenAlex ID) and the search that produced it. Rows without one are reported separately as unverified leads, never merged in.
*Provenance:* schema-first fan-out from [`../Weizhena/`](../Weizhena/); grounding contract from the existing `/lit-review`; contribution-level comparison from OpenNovelty ([`../ai-research-tooling/`](../ai-research-tooling/)). Serves R2.

**Step 1b — Adjudicate a claimed precedent** (`--claimed-precedent`). A named person says they thought of it, or mentioned it in a footnote years ago. This is a *hypothesis about a specific paper*, and it is checked against that paper — not accepted on authority and not dismissed. Two directions, both run:
- **They may be right.** *"I'm sure you Googled all the relevant keywords several times and read dozens of related papers but it might be that you missed the one paper that you really had to read."* Find the actual paper; if it exists, it goes in the Step 1 table like any other row.
- **They may be misremembering.** *"It is likely that this economist had so many ideas during his career that he is now a bit confused."* If the cited paper cannot be located, or is located and does not contain the claim, **say so with the identifier** rather than deferring.

Verdict is `ANSWERED` only if a retrievable paper actually contains the claim. A precedent that cannot be produced is not a precedent.
*Provenance:* Rubinstein, 10 Q&A Q5 (`../research-doctrine/`, Decision 4). Serves R2.

**Step 2 — Decompose before comparing.** Split the candidate into its separable claims and assess each against the table. A question can be 90% covered and still novel in the one claim that carries it; it can look novel in aggregate and be scooped on its only real claim.
*Provenance:* OpenNovelty phase 3. Serves R2.

**Step 3 — Is it economics?** Two instruments, both cheap:
- **Varian's four questions** (agents / constraints / interaction / **what adjusts**). Q4 is the discriminating one: a correlation question has no answer to it.
- **The OpenAlex field ratio** — rerun the Step 1 query with and without `filter=primary_topic.field.id:fields/20` (Economics, Econometrics and Finance). A candidate whose literature sits overwhelmingly outside `fields/20` is either interdisciplinary — fine, but say so and name the home discipline — or not an economics question. Verified working keylessly; see [`../ai-research-tooling/`](../ai-research-tooling/).

Also declare which of Pischke's three categories the contribution would be: *real theory* / *applied theory* / *empirical work*.
*Provenance:* Varian §1.4; Pischke; OpenAlex field filter (first-hand test). Serves R3.

**Step 4 — Is it interesting?** In this order, because the corpus is emphatic that it is the right order:
- **Phrase it so a non-economist understands it.** If that cannot be done, stop.
- **Interesting before correct.** *"If it isn't interesting, no one will care whether it is correct or not."* Ask what follows if the answer is yes — lots of implications, or a dead end?
- **Name the credible competitor.** Which rival account would the answer undermine? Beating the null is not a contribution; adjudicating is. A candidate with no named competitor is weak on this leg regardless of how novel it is.
- **Both failure directions.** Report over-optimism *and* over-pessimism explicitly ("if it were a good idea, wouldn't somebody have done it already?"). A gate that only ever kills is as broken as one that only ever approves.

**Interesting to whom —** the `--audience` flag, and the third fork in the corpus. Default `field` applies Pischke's standard (*"a topic should be interesting to others in the profession and not just to you"*). Under `--audience own`, apply Dixit's instead: *"Good work on an apparently unimportant problem will have more long-run value than mediocre work on one of greater intrinsic importance. And one's judgment of importance can always be wrong."* Under `own` the operative question becomes his diagnostic — is the work *fun*? — and a low field-interest score is **reported, not penalised**.

Do not average the two. A validation gate that scores field-interest unconditionally has silently ruled Dixit out, and his own evidence is that his deliberately relevant work is *"mostly and justly forgotten."*
*Provenance:* Varian §1.2; Sniderman via [`../scdenney/`](../scdenney/); Pischke; Dixit (`../research-doctrine/`, fork 3). Serves R3.

**Step 5 — Will it finish?** Pischke's triage, run as four questions with written answers:
1. Best case for this project?
2. **Worst case — would it still be a publishable paper?**
3. Costs: data acquisition, programming, theorem-proving?
4. **How much insight from two weeks of work?** — name the specific cheapest test: which dataset, which two-panel figure, which toy model.

Plus the ARS operational test: **the question must imply a methodology.** If no method comes to mind, it is too vague — that is a finding, not a failure.

Two scope checks on top of the triage:
- **The magnum opus test.** Levine: *"Write a paper, not a dissertation"* — is this the *smallest useful chunk*, or the Big Project wearing a question mark? If the latter, name the chunk and validate that instead.
- **Distance.** Dixit: *"Discover your best 'distance.'"* A three-year structural project and a two-month reduced-form note are both legitimate and are not interchangeable. Say which this is; a feasibility verdict that ignores the researcher's natural distance will mis-scope.
*Provenance:* Pischke triage checklist; FINER via [`../imbad0202/`](../imbad0202/); Levine; Dixit. Serves R4.

**Step 6 — Verdict, with bounded vocabulary.** Never "novel" or "verified" unqualified. The verdict set:

| Verdict | Meaning |
|---|---|
| `ANSWERED` | A named paper asks this question of this population with a credible design and reaches an answer. Cite it. |
| `PARTIALLY ANSWERED` | Answered in a different setting / population / at a different margin. Name the specific gap that remains. |
| `OPEN WITHIN SEARCH` | Not found, **bounded by** the indexes queried, the query strings, and the date. Never "globally novel". |
| `INCONCLUSIVE — VERIFY THE CLAIM` | Nothing found *and* the claim is surprisingly clean. Per Varian: *"the next possibility is that you are wrong."* Route to `/model-build` Step 5 or `theorist` to check the derivation before treating absence as novelty. |
| `NOT AN ECONOMICS QUESTION (yet)` | Step 3 Q4 unanswered. Say what would make it one. |
| `NOT FINISHABLE AS SCOPED` | Step 5 fails. Propose the narrower version that would pass. |

Every verdict carries its search strategy and `last_searched_at`. Every unresolved prior-art lead carries a **dossier** — best-known bibliographic line, provenance, searches already tried with dates, and a concrete search hint — so the user can finish the search rather than restart it.

State the working-paper caveat explicitly on every `OPEN WITHIN SEARCH`: in economics the frontier is NBER / CEPR / IZA / SSRN, coverage of which is uneven in OpenAlex and near-absent in arXiv. Silence there is not absence.
*Provenance:* search-bounded novelty from [`../imbad0202/`](../imbad0202/); the `INCONCLUSIVE` branch from Varian §1.7 — implemented by none of the AI systems reviewed; `[UNVERIFIED]` dossier from [`../flonat/`](../flonat/). Serves R2, R4.

## Output shape

```
Candidate (one sentence, non-economist-legible)
Claims decomposed
Prior art table                       ← fixed columns, every row with an identifier
Search strategy + last_searched_at    ← travels with the verdict, always
Is it economics?                      ← four questions + field ratio + category
Is it interesting?                    ← implications, named competitor, both bias directions
Will it finish?                       ← four triage answers + the two-week test
VERDICT                               ← from the bounded set above
Unresolved leads                      ← each with a full dossier
```

Written to `quality_reports/idea-validation_<sanitized_topic>_<YYYY-MM-DD>.md`.

## Open design questions

- **Does `--prior-art` belong here or as a `/lit-review` mode?** `/lit-review` already has the search infrastructure and the grounding gate. Argument for here: the comparison columns are validation-specific and the verdict vocabulary has to travel with them. Argument for there: two skills querying the same indexes with different contracts will drift. *Recommendation: build it here first, and if the query layer duplicates more than the table schema, push the shared part into `/lit-review` and call it.*
- **Should FINER be scored numerically?** ARS scores 1–5 with a ≥3.0 threshold. Tempting, and rejected in this sketch: a number invites optimisation and hides which leg failed. Steps 3–5 return *findings per leg*; the verdict is categorical. Revisit if the categorical version proves too coarse in use.
- **Batch mode.** `/research-ideation` returns 3–5 questions; validating them one at a time is the obvious loop. Deliberately not specified here — do it manually first and see whether the batch shape is worth building.
- **How often does `INCONCLUSIVE` actually fire?** It is the most distinctive branch and also the easiest to under-trigger. Worth measuring on real candidates before trusting it — [`../imbad0202/`](../imbad0202/)'s practice of measuring the current model's baseline before shipping the mitigation applies.

## `create-skill` checklist self-assessment

| Test | Status |
|---|---|
| No restatement of standard practice | No exposition of what a literature search is. The departures are the bounded verdict set, the `INCONCLUSIVE` branch, the field-ratio test, and the two-week question. |
| Checkable completion criteria | Every prior-art row has an identifier; Q4 answered or not; a competitor named or not; four triage answers written; verdict drawn from a closed set; `last_searched_at` present |
| Positive phrasing | Verdicts state what is known and how far the search reached, rather than prohibiting claims |
| No unargued overlap | vs `/lit-review` — argued above, flagged as the main risk. vs `/research-ideation` — that generates, this kills. vs `/interview-me` Phase 6 — this replaces that one-line reflex with the actual procedure; the line should become a call to this skill. |
| Failure modes avoided | **No-op:** the verdict vocabulary and the `INCONCLUSIVE` branch have no default-behaviour equivalent. **Negation:** no "do not claim novelty" instruction — a bounded vocabulary makes the unbounded claim unsayable instead. **Duplication:** search infrastructure reused, not restated. |
