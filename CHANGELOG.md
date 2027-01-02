# Changelog

## 2027-01-02 — `/lit-review` rebuilt around the PDFs (not installed); awesome-econ-ai-stuff tracked

**`/lit-review`**, in [candidates/](candidates/commands/lit-review.md), reads the papers in Zotero instead of leaning on indexes. A helper, `zotpdf.py`, finds papers, extracts reference lists, ranks what several papers jointly cite, and finds library papers that cite a given one. OpenAlex is dropped. Citing papers outside the library come from OpenCitations, which misses many working papers; the report says so. The helper's reference lists were checked against Crossref on 11 papers. The command itself has not been run.

**[Antonio Mele's catalogue](meleantonio/)** of 17 skills for economists is now tracked. Its literature skill prompted the rebuild; none of its text was used.

## 2026-12-29 — `prior-art` workflow, `numerical-auditor`, compound-science tracked

**`/idea-validate` leg 3 runs a saved workflow.** Per claim, a blind searcher and then a checker that tries to overturn the answer. Tested on four claims from an earlier validation: all five benchmark papers came back, one of them only through the checker, along with two relevant papers the first run had missed. It used 1.16M tokens against 0.53M. Whether one longer search would do as well was not tested. Three changes since, not yet run:
- papers are read at least in introduction and conclusion whenever a copy can be had, with a reason recorded when not (user's request);
- the latest version is looked for (both stages had read a 2023 draft of a paper with a 2026 version);
- closest papers nobody could open are listed as to be read before trusting the verdict.

**Agent teams and msgboard reviewed, not adopted.** Prior-art searchers should not see each other's work, and no academic use of teams for finding or testing ideas was found.

**`numerical-auditor` installed.** Read-only check of estimation code, prompted by [James Traina's compound-science](James-Traina/), a structural-econometrics plugin now tracked here. In a blind test on one Bayesian estimator its five findings held up. A check of quoted against saved numbers was added after the test. The plugin is not installed: it calls a model on every prompt, and two of its numerical rules contradict ours.

## 2026-12-28 — `/setup-research-project`: an idea worth pursuing gets its own repository

The idea skills ended with a report in a shared folder, and nothing said when to leave it. New command, replacing `/new-research-project` (retired 2026-12-21), which built a LaTeX skeleton and neither a repository nor a handoff. It confirms a name and a file list, creates a private repository, brings the work over, and writes a handoff in two parts: `docs/idea.md` for what lasts, and a first session log that `/start` picks up. The LaTeX skeleton is dropped.

`/idea-validate` offers it on PURSUE and NARROW, and on BLOCKED if the user wants to go after the obstacle. `/find-setting` and `/research-ideation` point to it. Not yet run.

## 2026-12-28 — `/find-setting`: test the behaviour before Tier 1

From a review of its first real use: two invocations, three searches. Breadth, real data and quick kills worked. The ideal-paper table did not: a finalist rated strong on variation was parked the same day, because the rating described how much the outcome moved, not the variation that identifies the model. Checked against the article, [Mahoney (2022)](https://doi.org/10.1257/jep.36.3.211) means identifying variation, and wants a fact behind each modelling choice. Changes:

- **Behaviour check.** Name the one behaviour the model is built around, test for it in the data, and count the units that identify it. Not done means Tier 2.
- **Rows 1 and 3 of the table** reworded to match the article.
- **Two redirects per setting at most**, follow-up work included.
- **Five plain lines** open each finalist: question, why anyone cares, data, opening evidence, what the model is for.
- **Direction check.** A request with a fixed market or its own dataset goes to `/research-ideation`.
- **Lessons from later deaths** are offered to the filters file too.

The revised text has not been run. `/research-ideation` has not been run since its rewrite.

## 2026-12-28 — `/idea-validate`: best-case conclusion, who is ahead, and `--midway`

From a review of the research-companion plugin (see [frasalvi/](frasalvi/)), itself based on [Carlini (2026)](https://nicholas.carlini.com/writing/2026/how-to-win-a-best-paper-award.html). Additions:

- **Leg 1** asks for the conclusion as it would read if everything worked. If it only restates estimates or describes the method, the leg fails.
- **Leg 3** names the teams best placed to write the carrying claim and what the user has that they lack. The leg compared papers, not people.
- **`--midway`** checks a project already under way: continue, test first, pivot, park or stop. Revised once after a run on two stalled projects; the revision has not been run. Design record: [candidates/idea-midway.md](candidates/idea-midway.md).

The plugin is not installed: its trigger overlaps `/research-ideation` and `/idea-validate`, it never opens a dataset, and it has no place for equilibrium, identification or data access.

## 2026-12-22 — `/find-setting`: two checks before Tier 1

First real use of `/idea-validate`, on three Tier 1 settings from the `/find-setting` rerun: one pursue, one narrow, one drop. None is being pursued; the point was to test the chain. Two of the three were weakened by things `/find-setting` could have caught cheaply, so Step 5 now requires a count of the cases the mechanism acts on, and a reading of the rule behind the design trace (does it dictate the response, is it applied in practice).

## 2026-12-21 — Usage audit: 16 commands retired; `/find-setting` installed; upstream review

**Retired 16 of 30 commands** to `Settings/_retired/`: council, create-lecture, create-skill, deep-audit, figure-taste, flow, grant-proposal, new-research-project, refactor-estimation, review-paper, revise-paper, slide-excellence, syllabus, tdd, teach-from-paper, validate-bib. None was ever typed (prompt history on the main laptop, February-December 2026), called automatically in the last month of transcripts, or named in any project's session logs or reports. Together they were 2,071 of 3,854 command lines. The reviewer and theorist agents stay: logs show they are used often, called directly rather than through the wrapper commands. Live references to retired commands were reworded. **Standing rule from this audit: import only what the user can name a recent need for.**

**`/find-setting` installed** after two blind tests on the airport-slots prompt of 2026-12-18. Changes from the tests: breadth first (20-30 settings), no kills from memory, unknowns kept visible, a data sheet with real rows, and an evidence-then-model sketch rated on Mahoney's (2022) five principles. Evidence against the mechanism redirects the question instead of killing the setting, with the distance from the original question stated. Downloads are capped at 200 MB per idea, one at a time, after the second test slowed the machine.

**Upstream review** (8 repos, SHAs bumped; Weizhena and HaipingXu dropped as inactive). Adopted:
- the compaction hooks carry the `/start` goal and save state per session, not per project;
- `/lit-review` and `/idea-validate` record whether each paper was read in full or as an abstract, count independent support, and look for nulls;
- Monte Carlo seeding by replication index, and a statement of which assumptions a quoted simulation satisfies, in the Python and Julia rules;
- comparisons between implementations must be shown able to fail (working-style rule).

**New sources scouted** (pstack and economics repos; report in `session_logs/working-notes/`). Adopted: four recovery checks in the structural design checklist, from lancegui/causal-powers, and a line in `/start` on testing a shared assumption after two failed fixes, from pstack. Nothing else; nothing in economics beat the new idea skills.

## 2026-12-21 — Session opening and idea skills

Prompted by a review of the whole setup against the user's own session history. Two weak spots: sessions drift from their purpose, and idea generation rarely yields anything usable.

- **`/start` (new).** Sync, outstanding jobs, then one outcome with a stopping rule and a queue of approved steps. Distinct from `/catchup`, which looks back over a week. Suggestions during the session are labelled on goal / side question / idle compute.
- **`/idea-validate` (new).** Built from the July sketch with the order changed: importance and data come before prior art, because they kill more ideas and cost less to check.
- **`/research-ideation` (rewritten).** Starts from a setting, dataset or puzzle; the user picks the fact that looks odd. `--perspectives` and the descriptive-to-causal question ladder are gone.
- **`/catchup`, `/session-log`.** Check Condenser as well as Myriad. A machine that cannot reach a cluster reports "not checked" and draws no conclusion about the job. `/done` reports against the `/start` goal.
- **`show.sh`.** Opens a WSL file in its Windows application, since WSL sessions cannot display PDFs or images.
- **Settings.** Removed `CLAUDE_CODE_DISABLE_ADAPTIVE_THINKING` and the `[1m]` model suffix, both obsolete.

**Not installed:** `/find-setting` (mechanism → markets; still in testing) and the `session-goal.sh` hook. The new idea skills mention `/find-setting`, which does not resolve until it ships. Previous versions of the three replaced commands are in `Settings/_retired/`. `/start`, `/idea-validate` and `/research-ideation` have not yet been run on real work.

## 2026-10-26 — `humanize-auditor` repaired and refreshed

Prompted by seminar feedback that the Oct 2026 deck read as LLM-written. The agent had been unregistered since the July consolidation: its frontmatter had no `name:` field, so Claude Code never loaded it, and with `/humanize` deleted there was no route to the audit at all. The always-on list in `latex-general.md` did not stop the tells; prevention at write time needs a read-only audit after.

Rewritten against blader/humanizer v3.1.0 (2026-10-16, MIT; built on Wikipedia's "Signs of AI writing"). Kept: audit-only, the econ carve-outs, density-based severity. Changed: patterns ordered strongest first with structural tells (not-X-but-Y, one-line closers, deep-sounding sayings, staged run-ups, arguing with no one) ahead of vocabulary, since word lists date with each model release; *weak alone* marking for dashes, single hedges, hyphenation. Added: a Beamer section (bold-label bullets, effect titles and Title Case, arrows for verbs, takeaway lines restating bullets, fixed three-bullet frames), LaTeX dash carve-outs (ranges, joint names), and a rule that suggested rewrites may not add facts or swap one tell for another.

Recalibrated after the first run on the seminar deck: it ranked by frequency and led with bold labels, "Fact N:" titles and `$\to$` bullets, which the user judged ordinary Beamer conventions, not tells. Now: rank by how distinctively LLM a habit is; formatting (§18–§20) reported only in extreme cases, one summary line, capped LOW; slide layouts exempt from §6/§11. Added §8b colon-joined fragments ("Label: payoff" with the colon standing in for a verb), reported as a share of bullets — the deck had 70 of 186.

## 2026-07-27 — `/model-build` shipped

First `Settings/` change in this thread. The two scoping passes below designed it; this builds it. `Settings/commands/model-build.md`, 179 lines — within the house range and shaped to the Claude 5 doctrine (departures only; no exposition of what an equilibrium or a comparative static is).

**Chain position:** `/interview-me` (spec) → `/model-build` (the model) → `theorist` / `theorist-critic` → `/tdd --estimator`. It produces the Model Memo that `theorist` currently has to be hand-fed, which was the gap that motivated the whole sweep.

**Two decisions made at build time, both the user's:**

- **Step 3 probes via `AskUserQuestion`.** The concern raised against it was that a structured option UI forces intuitions into presets and loses the interesting "it depends" answers — which are the ones the whole ledger exists to capture. Resolved by making the option set *be* the ledger classification: two directional options, plus **"Depends / I don't know"** and **"Doesn't matter for the mechanism"** as first-class choices. The vague bucket no longer has to escape through "Other". Four variations per round, one `AskUserQuestion` call.
- **Output goes to the Obsidian vault**, `200 Ideas/Model Memo - <Short Title>.md`, beside its `Research Idea - <Short Title>.md`. Note shape follows the vault's convention (bare timestamp / `Status:` / `Tags:` wikilinks / rule / H1 matching filename) rather than the `quality_reports/` house convention, because the memo is a durable research artifact rather than a review output. The skill checks `list_all_tags` before inventing a status tag.
- **Memos are paired with vault idea notes, and a missing one blocks.** Step 0 searches for the `Research Idea` note; if absent, the skill stops, offers to draft one from Steps 1–2, and confirms the short title before writing. Silent proceeding was rejected — the pairing is what makes a memo findable months later. The paired note gets a backlink.

**Cross-reference added:** `/interview-me` Phase 2 now hands off to `/model-build` when the answers reveal the *mechanism* is the open question rather than the design around it, with the boundary stated ("this phase establishes motivation; it does not build the model"). That is the settled resolution of the overlap flagged in the sketch — separate skills, explicit handoff.

**Not done:** `baseline.md` is now one command staler and still carries the six missing agents from before. `/idea-validate` remains a sketch. Neither skill has been run on a real idea, so every completion criterion in `/model-build` — the ≥1-vague-row guard especially — is untested.

## 2026-07-27 — Doctrine corpus completed: five more sources, three forks, both candidates revised

Follow-on to the scoping pass below, which shipped the candidates on a corpus that was only partly read. Still scoping-only — **no `Settings/` changes.** More sources read, second-hand attributions checked where the candidates depend on them, and both sketches revised wherever the new material changed the design rather than merely confirming it. Counts and per-source read status live in `research-doctrine/README.md`; verification status is in the table there.

### Sources added

Rubinstein's **10 Q&A** (JEE 2013) and **Dilemmas of an Economic Theorist** (Econometrica 2006); **Dixit**, *My System of Work (Not!)* (1994); the **Athey interview** from Bowmaker's *The Art and Practice of Economics Research* (2012); and **Levine**'s *Cheap Advice*. All read in full rather than summarised.

### The corpus now disagrees with itself in three places, and that is the finding

Recorded as **forks**, not averaged, because each side has a coherent case and averaging produces advice no one gives:

1. **When to read** — Varian (work on it for weeks first) vs Pischke (read early, bounded). Already known; now anchored on both sides.
2. **Seminars** — Pischke (at least one real and one WIP seminar a week) vs **Rubinstein**: *"Do not attend too many seminars in your own field. Otherwise you may simply end up adding a comment to the existing literature, which is mostly made up of comments on previous comments which were themselves only marginal comments."*
3. **Whose interest counts** — Pischke (*"interesting to others in the profession and not just to you"*) and Niehaus's "conversation in your field" vs **Dixit**: *"Don't give too much weight to the social importance of the issue; instead, do what captures your intellectual interest and creative imagination."* Dixit backs it autobiographically — his deliberately relevant work is *"mostly and justly forgotten"*, while product diversity, entry deterrence and duality *"was not motivated by any sense of relevance."*

Dixit anticipates the whole problem: *"Ask any six economists and you will get six dozen recipes for success. Each of the six will flatly contradict one or more of the others. And all of them may be right — for some readers and at some times."* The forks are the corpus telling you it is a menu.

### What changed in the candidates

**`candidates/model-build.md`**
- **Decision recorded: separate skill, not a mode on `/interview-me`.** One elicits, one derives; `/interview-me` Phase 2 gets a pointer. The Steps 1–2 overlap risk is re-flagged rather than dismissed.
- **Step 5 gains theory-as-a-laboratory** (Holmström via Athey): change *one* assumption at a time and name the effect isolated by each. This is not pedantry — a step whose isolated effect cannot be named is precisely the drift the skill exists to catch, so it doubles as an R1 mechanism. Plus Dixit's target: *"specific results from the models (What cause has what effect?) rather than prove theorems (Does equilibrium exist, and is it unique?)."*
- **Two scope rules added.** A *verbal* conceptual framework can be the right answer (Athey — the framework earns its keep by fixing which methods are appropriate, their limitations, and generalizability, not by existing); and **no conclusion section** (Rubinstein — *"Our models are like fables and stand on their own"*, the demanded conclusion being *"a collection of senseless statements, spurious policy recommendations, and half-baked ideas"*).
- **Step 3 redesigned around an intuition ledger** (user's design contribution, same day). The problem the second reading pass exposed: incubation is load-bearing in the corpus but it is an *unobservable state*, so an agent optimising for visible per-turn progress will either skip it or perform it. The fix is to stop treating vagueness as a state to occupy and make it a thing to **measure**. Step 3 now generates adjacent variations along Varian's four axes (who chooses / constraints / interaction / what adjusts), asks the user to answer them, and classifies each answer **firm** (a fact the model must reproduce), **vague** (*this is the question*), or **dismissed** (the user's own irrelevance call).

  Three downstream consequences, each closing a weakness in the earlier sketch. Step 4's subtraction test stops being an agent-internal guess about its own necessity and anchors on the dismissed rows. Step 5 gains a pre-registered target — the model is done when it resolves the vague rows, not when it is elegant. And a model that contradicts a firm row becomes a *finding to investigate* rather than a bug to patch: either the intuition was wrong (the "Ah! So that explains it" case) or the model is, and the skill must say which rather than silently retuning to match.

  Per-turn progress is now counted in ledger rows resolved, which is not fakeable by producing text.

- **Open questions that replaced it:** whether the probes can be *too timid* (variations so close to the base case that every answer is "firm", yielding a false sense of a settled question — the ≥1-vague-row criterion is a blunt guard), and the tuning of rounds and batch size.

**`candidates/idea-validate.md`**
- **New Step 1b, `--claimed-precedent`** — the case where a named person says they already did it. Rubinstein handles it symmetrically: check whether they are right (*"it might be that you missed the one paper that you really had to read"*) **and** whether they are misremembering (*"it is likely that this economist had so many ideas during his career that he is now a bit confused"*). Rule: **a precedent that cannot be produced is not a precedent** — `ANSWERED` requires a retrievable paper that actually contains the claim. This is a fourth branch alongside Varian's three and, like the `INCONCLUSIVE` branch, no reviewed AI system implements it.
- **New `--audience own|field` flag** for fork 3. Under `own`, Dixit's standard replaces Pischke's and low field-interest is *reported, not penalised*. A gate that scores field-interest unconditionally has silently ruled Dixit out.
- **Step 5 gains two scope checks** — Levine's magnum opus test (*"Write a paper, not a dissertation"*; name the smallest useful chunk) and Dixit's *"Discover your best 'distance'"* (sprinter / middle-distance / marathoner; a feasibility verdict that ignores natural distance mis-scopes).

### Attributions verified

Three of the five second-hand claims the candidates rest on were checked against independent records and hold: **Lundberg, Johnson & Stewart (2021)** *"What Is Your Estimand?"*, ASR 86(3):532–565, three-step framework matches — though it is sociology, not economics; **Sniderman (2018)** *"Some Advances in the Design of Survey Experiments"*, Annu. Rev. Polit. Sci. 21:259–275, explication and the three modesties confirmed; **Druckman (2022)** ASK = assessing/socializing/kaput, confirmed from the book's own index. **Mutz (2011) and Lakens (2025) remain unverified** and are marked as such.

### Not done

- **Finkelstein's IAP talk is a `.ppt`** and could not be read as text. Still listed.
- **Rasul: searched, nothing found.** **Ely: searched, no methods piece surfaced.** **Heckman: not searched.** **Glennerster: located, but her methods writing is on external validity and policy communication** — adjacent to neither gap.
- **Gentzkow & Shapiro** deliberately deprioritised: workflow and reproducibility, not idea generation.
- **The richest unmined source found this pass is Bowmaker's interview volume** — only the Athey interview was read, and the series covers many leading economists on exactly these questions.

## 2026-07-27 — Social-science scoping pass: five new upstreams, the doctrine corpus, two candidate skills

A scoping pass, not an adoption pass. **No files under `Settings/` were created or edited.** The output is analysis plus two designed-but-uninstalled skills, aimed at two capability gaps that none of the five previously tracked upstreams covers: turning a research idea into an economic model, and validating that a candidate question is unanswered, economic, interesting, and finishable. The observed failure that prompted it — Claude fixating on local detail and losing the model's central mechanism — is the criterion (R1 below) most of the accept/decline calls turn on.

Three source categories were swept: GitHub configurations by social scientists, the economics "how to do research" essay corpus, and LLM novelty-assessment systems. Every source is scored against a five-part rubric recorded in [`candidates/README.md`](candidates/README.md): **R1** big picture held under pressure, **R2** grounded novelty, **R3** is it economics, **R4** finite time, **R5** structural fit.

### New tracked upstreams

Five, each with a directory and a pinned SHA in the README table.

- **[`scdenney/`](scdenney/)** (`4ecff19`) — the only upstream that treats *a literature on how to do research* as source material for skills, with a `SOURCES.md` bibliography behind every skill. Candidates: the estimand ladder (theoretical → empirical → estimation, argued separately, **R5**); Sniderman's "beat credible competitors — explication, not demonstration" as a checkable interest test (**R3**); the gate-check on whether a theory is ready for confirmatory predictions (**R4**); "stake in the world, not a gap in the literature" (**R3**); paragraph-to-claim tagging as a re-anchor (**R1**).
- **[`flonat/`](flonat/)** (`d36fe7d`) — one researcher's full stack, valuable as a record of accumulated failures rather than a template. Candidate: `mark-unverified` **extended to self-authored mathematics** — a comparative static is unverified until actually derived, and *"clean LaTeX compilation is not verification"* (**R2**), with **transient-vs-stationary conflation** named as a specific failure. Plus the `[UNVERIFIED]` dossier requirement (metadata + provenance + searches tried, dated + search hint), which came verbatim out of a user complaint.
- **[`imbad0202/`](imbad0202/)** (`c816334`) — the most heavily engineered repo in the corpus and the only one that measures its own failure rates before shipping a mitigation. Candidates: FINER scored with a threshold and a rejected-candidates table (**R3**, **R4**); "the question must imply a methodology, else it is too vague" (**R4**); and the one that matters most — **search-bounded novelty**: `SUPPORTED_WITHIN_SEARCH` / `UNRESOLVED`, *never "globally verified"*, with the search strategy and date travelling with the claim (**R2**).
- **[`Weizhena/`](Weizhena/)** (`e5479f8`) — one workflow, four host variants. Candidate: schema-first fan-out — declare the comparison columns before searching, so results form a matrix (**R2**). Applied to papers rather than topics this is the prior-art comparison table `/idea-validate` needs.
- **[`HaipingXu/`](HaipingXu/)** (`955c66d`) — advertised as "42 skills for Economics & Political Science"; it is a SuperClaude fork whose agent roster is `architect`, `bug-analyzer`, `code-reviewer`, `tdd-guide`, and a `story-generator` that writes Given-When-Then user stories. Nothing adopted. Tracked and pinned so a future sweep does not re-litigate this from the README blurb.

### New tracked-source corpora

- **[`research-doctrine/`](research-doctrine/)** — Varian (1997), Cochrane (2005), Pischke (2012), Niehaus (2019), Kudamatsu, synthesised by the six decisions a researcher actually faces rather than by author. The Varian, Cochrane and Pischke PDFs were read in full. Two findings drive the candidate designs:
  - **Varian's four questions** — *who chooses, under what constraints, how do they interact, and **what adjusts** if choices are inconsistent* — are simultaneously a model skeleton and the sharpest available test of whether something is an economics question. A candidate with no answer to the fourth is an empirical regularity in search of one.
  - **The big-picture mechanism is three parts, and the corpus supplies all three.** A stored one-paragraph contribution (Cochrane: *"Figure out the one central and novel contribution … it will cause some pain, because you will start to realize how much you're going to have to throw out"* — the pain is the mechanism), a scheduled interval (Pischke: *"set aside some time to think about the big picture once a week"*), and a subtraction verdict. None of them is "try harder to remember the goal."

  The **Varian/Pischke fork on literature timing is recorded as a fork, not averaged** — Varian defers the search deliberately, Pischke bounds it but acts early. The candidate exposes it as a mode flag, because a skill that always searches first has silently picked one side.

- **[`ai-research-tooling/`](ai-research-tooling/)** — OpenNovelty's four-phase pipeline (extract claims → retrieve → taxonomy + contribution-level comparison → cited report), the ARS bounded-verdict vocabulary, and Si et al. as calibration. Plus a **first-hand availability table**, executed from this machine: OpenAlex `200` keyless, Crossref `200`, arXiv `200` **over HTTPS only** (HTTP `301`s), Semantic Scholar **`429` keyless, twice**. OpenAlex's `filter=primary_topic.field.id:fields/20` (Economics) works without a key and was verified to narrow "minimum wage monopsony" from 4,014 to 589 on-topic hits — which makes the field-hit ratio a cheap grounded instrument for **R3**.

  Two consequences. First, **Semantic Scholar cannot be a required leg** of any skill here — worth re-checking the verification chain adopted from `sci-brain` into `/lit-review` in the 2026-05 pass, which lists S2 as a step. Second, **none of the four AI systems reviewed implements Varian's third branch**: they all read "no prior work found" as evidence of novelty, where Varian reads it as *either* novelty *or* "you are wrong". That branch became a first-class verdict in the candidate.

### Adoption candidates (designed, not installed)

- **[`candidates/model-build.md`](candidates/model-build.md)** — 8 steps, largely Varian's procedure made executable: answer the four questions (hard stop if Q4 is unanswerable) → write the contribution paragraph → **work three examples before writing any model** → write the simplest model then subtract element by element, each survivor carrying a named consequence-of-removal → derive comparative statics (never assert) → generalise into a canonical model → **re-anchor** → map to data under Cochrane's constraint that you *"work out only the specialized model that you actually take to data."* Produces a Model Memo shaped to be `theorist`'s input, which is what `theorist` currently lacks.
- **[`candidates/idea-validate.md`](candidates/idea-validate.md)** — prior art via a fixed-column comparison table on OpenAlex/Crossref/arXiv/Zotero, claims decomposed before comparison, the four questions plus the field-ratio test, Varian's interest tests, Pischke's triage including the two-week question, closing on a **closed verdict set**: `ANSWERED` / `PARTIALLY ANSWERED` / `OPEN WITHIN SEARCH` / `INCONCLUSIVE — VERIFY THE CLAIM` / `NOT AN ECONOMICS QUESTION (yet)` / `NOT FINISHABLE AS SCOPED`. Every verdict carries its search strategy and date; every `OPEN WITHIN SEARCH` carries the working-paper caveat, since NBER/CEPR/IZA/SSRN coverage is uneven in OpenAlex and near-absent in arXiv.

  The bounded vocabulary is doing the work a prohibition would otherwise do: rather than instructing the model not to claim novelty, the unbounded claim is simply not sayable.

### Skipped

- **The conjoint / list-experiment / survey-design cluster** (`scdenney`) — over-specific to someone else's research programme, the criterion that ruled out pedrohcgs's DiD stack.
- **The `model-committee` / `model-council-voting` / `*-orchestrate` family** (`scdenney`) and **`grill-me` / `devils-advocate` / `multi-perspective`** (`flonat`) — overlap `/council`.
- **Essentially all of ARS's machinery** (`imbad0202`) — schemas, migrations, `terminal_policies`, policy hashes, content locks, 22 CI workflows, the Material Passport, the 39-agent panel. A distributed public product with backwards-compatibility obligations; we are one user with no installed base. Adopting it would be the archetypal introducing-a-mechanism-vs-fixing-one.
- **The whole `Weizhena` skill family** — its natural home is `/lit-review --deep`, which already has multi-strategy fan-out, dedupe-merge, and the hollow-arm gate. Only the schema-first shape was taken.
- **Everything in `HaipingXu`** — wrong toolchain (the vendored SuperClaude `sc/` pack, nine software-engineering agents) or overlap (`research-init`, `zotero-*`, `rebuttal-writer`, `literature-reviewer`).
- **Vendored third-party skills** (`flonat`'s `xlsx`/`docx`/`pdf`/`webapp-testing`), **the `codex/` mirrors** (`scdenney`), **the zh/codex quadruplication** (`Weizhena`) — packaging.
- **`flonat`'s `ideas` skill** — despite the name, an inbox for Claude-infrastructure improvement ideas, not research ideas.
- **The Popper/DAG/SUTVA/FPCI scaffolding** in `scdenney`'s `hypothesis-building` §1 — standard practice restated, exactly what the July rightsizing pass cut from our own files.

### Noted, not ported

- **`skill-forced-eval.js`** (`HaipingXu`) — a hook forcing explicit skill-selection evaluation. Relevant to the deferred "context-load audit + router skill" decision, not to this pass.
- **`math-proof` → `symbolic-check` → `numerical-check`** (`flonat`) — our `theorist`/`theorist-critic` pair has no computational leg. Revisit once `/model-build` exists to feed it.
- **Claim-strength ladder** (`imbad0202`) — *is consistent with < associated < predicts < causes*, with a no-silent-move invariant. Belongs with `writer-critic`; out of scope here.
- **Baseline-first design** (`imbad0202`) — measure the current model's own failure rate before writing the mitigation. A method note for `/create-skill` rather than a skill.

### Housekeeping

- **All five pre-existing `_clones/` checkouts fast-forwarded to their recorded SHAs.** `sci-brain` had drifted to `3b5ad79` against a recorded `df5a384`; the checkout was blocked by 42 files of pure CRLF noise from Dropbox-on-Windows (5,827 insertions against 5,827 deletions), cleared with a forced checkout. The next sweep's `git log <sha>..origin/HEAD` is now meaningful for all ten tracked repos.
- **`baseline.md` is stale** and was left alone, since fixing it is a `Settings/`-adjacent edit and this pass was scoping-only. Its Agents table lists 5 of 11 — `editor`, `paper-referee`, `methods-referee`, `writer-critic`, `theorist`, `theorist-critic` are missing — and its Commands table omits `catchup` and `setup-myriad-ssh`.

### Not done

- **Neither candidate was built.** By design: read the sketches, decide which patterns survive, then build.
- **Six doctrine sources catalogued but unread** — Finkelstein, Rubinstein (×2), Levine, Dixit, Gentzkow & Shapiro — with URLs recorded in `research-doctrine/README.md` so the next pass resumes without re-searching. Hamermesh, Rasul, Ely, Athey/Imbens, Glennerster and Heckman were not searched at all.
- **Second-hand attributions flagged.** Druckman, Sniderman, Mutz, Lundberg–Johnson–Stewart and Lakens are quoted via `scdenney`'s codification, not read directly. Marked as such in the doctrine README, and to be checked against the originals before any becomes doctrine in an installed skill.
- **Two arXiv entries listed as leads, not read** — the SDP 2025 novelty paper and ResearchStudio-Idea. Flagged in `ai-research-tooling/README.md`.

## 2026-07-27 — Claude 5 rightsizing + consolidation pass

Prompted by the July Claude Code blog, chiefly [*The new rules of context engineering for Claude 5 generation models*](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models) (Anthropic cut >80% of Claude Code's own system prompt with no measured loss) and [*Steering Claude Code*](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more). Two changes: skills were rewritten to state only what departs from default behaviour, and the collection was cut down to what is actually reachable. See `baseline.md` for the resulting inventory.

### Rightsizing — write the departures, not the craft

The operative shift is **rules → judgment**: for Opus/Fable-class models, spelling out standard practice constrains exploration rather than guiding it. Applied file by file, keeping every domain-specific rubric — those are the "rich references" the same post says to keep.

- **`/tdd` 453 → 213 lines.** Cut good-vs-bad test examples in Python and R, dependency-injection and SDK-interface examples, deep-module diagrams, the testability walkthrough, and the generic refactor-candidates list. What survives are the two **deliberate departures** — vertical slicing, and red → green with refactoring deferred to review — now leading the file under a heading that says standard test-quality practice applies and needs no restating. The entire `--estimator` specialisation is untouched.
- **`methods-referee`** lost a 29-line enumeration of DiD, IV, RDD, BLP, Rust, BBL, and Oaxaca-Blinder. A no-op: the model knows what those are.
- **Trailing rule blocks deduped** across `editor`, `writer-critic`, `theorist-critic`, `methods-referee`, `council`, `refactor-estimation`. Each ended with an `Important Rules` list whose first item restated the **CRITIC, not a creator** line in its own header, plus items restating the mandatory sanity checks and the paper-type-first step. Judgment-bearing items kept, repeats cut.
- **`/create-skill`** was violating its own **duplication** failure mode — Step 5's checklist and the closing `Principles` both restated `Skill craft`. Now one source of truth.

Net effect on volume was modest (**−294 lines**, most of it `/tdd`) against a much larger initial estimate. The estimate was wrong because it triaged by file size; the large files turned out to be mostly domain rubric, which the new rules say to keep. Recording that here because the lesson generalises: **file length is a bad proxy for how much of a skill is no-op.**

### Consolidation — 38 commands → 27, 13 agents → 11

Driven by usage evidence rather than taste. `history.jsonl` covers five months and all 26 projects: of the custom commands, only `done`, `catchup`, `session-log`, `setup-myriad-ssh`, and `review-commit` were ever *typed*. Transcript-level evidence for model-invoked usage exists only back to 2026-07-07, so it cannot speak to the heavy paper and slide projects — the cuts below were chosen to be safe under that uncertainty.

**Deleted — thin wrappers whose whole body dispatched one agent.** `/proofread`, `/visual-audit`, `/pedagogy-review`, `/humanize`. Every corresponding agent (`proofreader`, `slide-auditor`, `pedagogy-reviewer`, `humanize-auditor`) is retained with its own description, so "proofread this deck" still routes correctly. Pure indirection removed; no behaviour lost.

**Merged — genuine duplicates.** `/review-commit` into `/commit`, which already performed the review as its Step 2 and already supported stopping before the PR; its trigger phrases moved across. `/learn` into `/create-skill` as an extraction mode — both were "turn this into a command". Plan stress-testing existed in three places; `/review-plan` went, leaving `/interview-me --plan` (interactive) and `/council --type plan` (parallel critics). `/council --type paper` was removed as overlapping `/review-paper` by its own admission.

**Deleted — narrow one-shots.** `/aspirational-abstract`, `/notation-glossary`, `/devils-advocate`, and `/context-status` (superseded by built-in `/status`, `/usage`, `/context`). The real cost here is *reach*: these behaviours now happen only when asked for explicitly, not on Claude's initiative.

**Agents merged.** `slide-auditor` + `tikz-reviewer` + `verifier` → one `slide-auditor` with three lenses (layout, TikZ, verification), carrying `Bash` over from `verifier` so it can still compile. They were three read-only checkers over one artifact, and none of them can see pixels — `/figure-taste` remains the only reviewer that renders and looks.

Every cross-reference to a removed skill was repaired (12 sites across commands, agents, and rules), and a reference sweep confirms nothing points at a file that no longer exists.

### Bugs found in passing

- **`/refactor-estimation` invoked `/test-estimation` in two places** — a command folded into `/tdd --estimator` some time ago. Both call sites would have failed.
- **`rules/journal-profiles.md` calibrated a `domain-referee`** that has never existed in this setup. Corrected to `paper-referee`.

### Not done

- **Teaching-cluster collapse** (`/create-lecture` + `/teach-from-paper` + `/syllabus` → one skill) — scoped, deferred as the most invasive.
- **Per-agent `model:` / effort overrides**, from [*Choosing a Claude model and effort level*](https://claude.com/blog/claude-model-and-effort-level-in-claude-code). Everything still runs at the global `opus[1m]` / `effortLevel: medium`; mechanical checkers should drop to Sonnet and the theory agents should rise. Cheapest remaining win.
- **Verification loops** ([blog](https://claude.com/blog/building-verification-loops-in-claude-code-with-skills)) — our checks are all standalone; the post's rule is that a check run after every change has earned an embedded or chained home.
- **Cross-file duplication** — journal-calibration boilerplate is restated in four agents, and the R&R block in three.

`Settings/` is still not under version control; pre-change tarballs live in the session scratchpad only.

## 2026-07-27 — chrisblattman June pass: hollow-arm grounding gate, council cross-critique; bump SHA to 12e14d4

Closes the last outstanding tracked repo. The nominal diff is 176 commits, but upstream rewrote history — commits dated Feb–Apr resurface against our old SHA despite predating it. Genuinely new work is **16 commits, 10–14 June**, and roughly 85% of it is the public **starter-kit plugin** (onboarding pages, cross-platform install, Codex/Gemini wrapper scripts, sanitization canary, and public trims of `/council`, `/done`, `/prompt`, `/review-plan` for distribution). None of that applies to us.

### Adopted

- **`/lit-review` — hollow-arm gate on `--deep` workers.** From `deep-research` v4, where the observed failure was a research arm returning fluent, well-organised, **zero-citation** prose that passed a naive exit-code check (~1-in-3 runs on a confirmed-capable install). Generalised: *verify grounding by counting sources, not by checking the arm returned something.* Each `--deep` worker now reports a search log and a verifiable identifier (DOI / arXiv ID / result URL) per paper. A worker with zero searches **and** zero identifiers is classified `synthesis-only`, held **out of the dedupe merge**, and reported separately as unverified leads rather than findings. The grounding-subroutine contract used by `/research-ideation` and `/interview-me` now requires the same signal to travel with the citations.

  **This closed a live hole, not a hypothetical one.** Our anti-fabrication discipline was three instructions to a subagent (`lit-review.md:122,126,129`) and no check — and an instruction to a subagent is exactly what this failure mode defeats. Worse, the dedupe step merged on DOI-or-title similarity and kept "the richer description", which is precisely the operation that launders a fabricated title into a real paper's record.

- **`/council` — the cross-critique step.** From the new `council-synthesis.md` reference. Every synthesis branch now closes by answering **"what did all N critics miss?"**, one or two sentences per top item, to catch **convergent blind spots** — the priors a panel drawn from one field shares and therefore none of its members interrogates. It is the deliberate complement to the concern-frequency table adopted from pedrohcgs the same day: that measures what many critics said, this asks what none of them did. Added the corresponding principle: unanimity is data about the panel, not independent confirmation.

### Skipped

- **The entire starter-kit plugin** — public onboarding packaging for beginners; we run the private skills it distributes.
- **Codex / Gemini engine wrappers, `engines-contract.md`, the quota tripwire and promo-expiry warning** — operational hardening for a multi-engine CLI setup we do not run.
- **`prompting-guide.md`** — generic Anthropic best-practice material.
- **Preview-by-default changes to `triage-inbox` / `announcement-digest`** — public-template safety for skills we do not run.
- **Composite scoring (`mean − 0.1 × blockers`, additive, unclamped) + top-K-with-deferred-detail.** Reviewed and set aside: sound reasoning ("a council RANKS, it does not DISMISS"; multiplicative penalties kill adventurous items), but our `/council` has no scoring at all, so adopting it means introducing scoring rather than fixing it. Revisit if we ever want ranked council output.
- **Surface-and-ask over silent `mkdir`** (a missing parent directory usually means a stale route, not a new project) — noted for `/new-research-project`, not applied this pass.

## 2026-07-27 — pedrohcgs v2.1 + sci-brain 0.3.1: writing/teaching skills, review variance, figure taste, CDCL solver

Same review round as the mattpocock entry below. Scope agreed with the user: from pedrohcgs, `/grant-proposal` plus anything serving slides or papers — **all method-specific material declined**; from sci-brain, everything new except `slide-writer`, narrowed after review (see Skipped).

### Adopted from pedrohcgs (`e07d935..be53c12`)

- **`/grant-proposal`** (new) — ERC / UKRI-ESRC / NSF / foundation profiles, scaffolds sections from an `/interview-me` Research Spec, and ends in the **coherence pass** that is the actual value-add: objectives ↔ methods ↔ budget ↔ timeline ↔ data management, each direction checked. Refuses to run without a spec (it will not invent identification) and writes `[CLARIFY:]` rather than fabricating. Dropped upstream's delegates we don't have (`/data-management-plan`, `/capture-environment`); the DMP is a section here, and confidential-data sources are never promised as open.
- **`/humanize`** (new) + **`humanize-auditor`** agent — read-only AI-voice audit across ten categories (boilerplate transitions, cliché lexicon, punctuation signature, symmetric paragraph shapes, tricolon abuse, hedging stacks, "not only X but also Y", formulaic openers, hyphenation excess, sycophantic framing). Deliberately **no `--rewrite` mode**: auto-stripping tells substitutes the rewriter's own and costs authorial voice. Added econ-specific carve-outs — "robust standard errors" is not a tell, "robust framework" is; a hedging stack inside an identification passage is a substance finding wearing a voice costume.
- **`/teach-from-paper`** (new) — one paper → lecture outline, the 3–5 results worth presenting with intuition and failure mode, a slide skeleton shaped for `/create-lecture`, discussion questions, exercise brief. Gates on a confirmed audience level, which governs notation depth and which proofs survive.
- **`/syllabus`** (new) — sequence by dependency rather than by the reading list's order, measurable objectives with observable verbs, assessment scheme where every objective is assessed and every deliverable serves one, and a week → lecture work-list that hands to `/create-lecture` a row at a time. Ends on a gap summary, stated even when empty.
- **`/review-paper --peer --variance N`** — samples N dispositions with replacement from the existing 6-way taxonomy (stratified so N ≥ 3 always draws a SKEPTIC), runs N blind referees off one shared desk review, and reports a **decision distribution plus a concern-frequency table** instead of a point verdict. Grounded in AgentReview ([arXiv:2406.12708](https://arxiv.org/abs/2406.12708)): ~37% of decisions flip on disposition sampling alone. The concern-frequency table is the payload — 4-of-5 is robust criticism, 1-of-5 may be taste. N ≤ 5; mutually exclusive with `--stress` and `--r2`/`--r3`.
- **`summary-parity` rule** — the two-strikes pattern generalised beyond summaries: a concern flagged in rounds N and N+2 means the artifact is the wrong shape, so escalate to the human for a decision instead of patching a third time. Applied to `/review-paper`, `/slide-excellence`, `/pedagogy-review`, `/revise-paper`.

### Adopted from sci-brain (`3b5ad79..df5a384`)

- **`/figure-taste`** (new) — the one reviewer that **looks at pixels**. Renders the figure (`pdftoppm` for PDF and Beamer frames, compile-then-render for TikZ standalone, run-or-read for R/Python/Julia), reads it as an image, then reads the source so every fix names a line or parameter. 11 general + 7 scientific-plot rules, scored ✓/⚠/✗ with severity. Gates first on **display context** — text size and resolution are meaningless without knowing whether the target is a 16:9 slide or a journal column. Report-only. This closes a real hole: `slide-auditor` and `tikz-reviewer` are `Read, Grep, Glob` agents that have never seen a compiled frame.
- **`/flow`** (new) — CDCL/DPLL-style autonomous solver for one stuck target: what-if (decide) → simulate (propagate) → analyze/note/backjump on conflict → pivot after three trials without progress, notes surviving the restart. Preflight gate refuses a goal with no success test. Terminates SOLVED / PIVOTED-SOLVED / EXHAUSTED, and an EXHAUSTED run still delivers the dead-end map. Journals every trial to `quality_reports/`, so the run survives compaction. Nothing we had attacks a single hard problem; `/interview-me` elicits the user's decisions and `/research-ideation` opens the space.
- **`writer-critic` agent** — figure-integration checks lifted from sci-brain's `paper-reviewer`: orphan exhibits never referenced, salient features the text never addresses (a visible break the author ignores reads as concealment), caption sufficiency, and reference direction ("Figure 3 presents the results" is a wasted sentence).

### Skipped

- **All method-specific pedrohcgs material** — `/did-event-study` + `did-conventions`, `/simulation-study`, `/power-analysis`, `/replication-package`, `/stata-replication`, `/audit-reproducibility`, `/diagnose`. This is Pedro's own research stack (DCAS deposits, `csdid`, MCSE tables); we will never run it. `/diagnose` was the borderline call — generic "silent wrong number" debugging, but shaped around R/Stata merge-and-factor pathologies.
- **sci-brain's `autoresearch` family (5 skills)** — declined after review as the same over-specificity problem pointed at a different discipline. Its founding premise is that a *validator, not a human*, rules an attempt successful: it wants a sealed gitignored holdout, a Docker-canonical environment, a `validate` CLI with negative controls, and batches of ten attempts scored in git worktrees under a time limit. That fits decoder and contraction benchmarks; no empirical-economics result can be scored that way. We would never clear stage 3.
- **`survey-writer`, `paper-reviewer` (whole skill)** — both sit on the `.knowledge/` + `download-ref` KB pipeline we declined in the 2026-05 pass in favour of Zotero MCP + project `.bib`, and `paper-reviewer` overlaps `/review-paper`. Its figure checks were cherry-picked into `writer-critic` instead.
- **`slide-writer`** — Typst + Touying; we are on Beamer.
- **pedrohcgs per-agent model pinning** (`model: inherit` → `model: sonnet` + `effort: high` across his six agents we share). A mechanism worth a decision of its own, not a port.

## 2026-07-27 — mattpocock v1.1 pass: adopt the planning/skill-craft overhaul, follow two retirements; bump SHA to ed37663

Reviewed 236 upstream commits (`e74f006..ed37663`, May 13 – Jul 21). Scope agreed with the user: adopt the overhaul only where it touches skills we had already taken, and follow upstream's retirement decisions as well as its adoptions.

### Adopted

- **`/create-skill`** — new **Skill craft** section folding in `writing-great-skills` (which superseded `write-a-skill` upstream). The load-bearing idea is that every skill spends one of two budgets: a **model-invoked** skill's description sits in context every turn (**context load**), while a user-invoked one (`disable-model-invocation: true`) costs nothing but makes *you* the index (**cognitive load**). Plus the information hierarchy (step → in-skill reference → external reference behind a context pointer), the branch test for progressive disclosure, **leading words**, the two split rules, and six named failure modes (no-op, negation, premature completion, duplication, sediment, sprawl). Review checklist gained three items: the sentence-level no-op test, positive phrasing over prohibition, and checkable completion criteria.
- **`/tdd`** — the loop is now **red → green**, not red → green → refactor (upstream `80e9dcc`, the one deletion with a stated rationale). Step 4 became "Hand off to review": refactoring judged from one test's worth of context is a guess, and an in-loop refactor step invites premature completion. Hands off to `/review-commit` (general) or `/refactor-estimation` (estimation code); the *Refactor candidates* list is retitled as input to that stage rather than the loop.
- **`/interview-me`** — new `--batch` flag adopting `batch-grill-me`'s **frontier** rounds: ask every question whose prerequisites are settled in one numbered round with a recommended answer each, then recompute the frontier from the answers. Fact-finding is never delegated to the user, and a running lookup blocks only the questions downstream of it, not the round. Default one-at-a-time behaviour unchanged.
- **`/refactor-estimation`** — new Step 0.5 scoping the scan to **where the change is landing** (upstream's YAGNI fix: a repo-wide inventory produces findings nobody acts on), and a **Vocabulary** section from `codebase-design`: module, interface (invariants and ordering constraints, not just the signature), implementation vs adapter, **depth**, and **seam** (Feathers). Framed as the two levers — most estimation pain is a shallow module or a seam in the wrong place.

### Retired (following upstream)

Moved to `Dropbox (Personal)/Claude/Settings/_retired/` with a README recording why and how to restore. Neither retirement means our original adoption was wrong — one was a consolidation into a better artifact, the other a style rule that belongs in config, which is where ours already lives.

- **`/caveman`** — deleted upstream 2026-05-31. Under the `writing-great-skills` doctrine it fails two of its own named modes: it steers almost entirely by **negation** ("Drop: articles, filler, pleasantries", the `Not:`/`Yes:` pair), and its "ACTIVE EVERY RESPONSE, no revert" clause is unenforceable by the harness so it decays over a long session. The durable substitute is the **Response style** section of the global `CLAUDE.md`, which we extracted in the 2026-04 pass and which stays in force.
- **`/zoom-out`** — deleted upstream 2026-06-17, the same day `writing-great-skills` landed. A one-sentence skill asking the agent to go up a layer and map modules and callers is a **no-op** — behaviour the model already produces on request — so it bought no determinism and only spent the cognitive load of remembering it exists.

### Archaeology (why upstream dropped what it dropped)

No commit message states a rationale for either retirement; both readings above are circumstantial, resting on timing and on the doctrine shipped alongside. The remaining removals were not retirements at all: `write-a-skill` → superseded by `writing-great-skills`; `to-issues` + `to-plan` → unified into `/to-spec` + `/to-tickets`; `in-progress/review` → renamed `code-review` and promoted; `tdd/deep-modules.md` + `interface-design.md` → moved into `codebase-design`.

### Skipped (mattpocock)

- **`/wayfinder`, `/to-spec`, `/to-tickets`, `/implement`, `/code-review`, `/domain-modeling`, `/research`, `/teach`** — outside the agreed scope (none touches a skill we had already adopted). `/research` (background agent, primary sources only) and `/teach` (stateful multi-session learning workspace) are the two worth revisiting next pass.
- **`agents/openai.yaml` per skill** — Codex cross-compatibility metadata; we run Claude Code only.
- **Native plugin packaging** — our set is Dropbox-symlinked, not distributed.

## 2026-05-28 — Track QuantumBFS/sci-brain; borrow persistence, literature grounding, interaction craft

First review of Jin-Guo Liu's [`sci-brain`](https://github.com/QuantumBFS/sci-brain) (research-brainstorming plugin, physics domain). Pinned upstream at HEAD `3b5ad79`. New tracking dir [`QuantumBFS/`](QuantumBFS/README.md). Three patterns borrowed into existing skills (the skill files live in `~/.claude/commands/`, Dropbox-synced, not under git — this repo records what was taken and from which SHA).

### Adopted (into existing skills)

- **`/lit-review`** — `--deep` flag runs parallel multi-strategy search (landscape / adjacent subfield / cross-vocabulary / cross-method / historical lineage), deduped and merged. Trimmed from sci-brain's 7 strategies to 5 econ-relevant ones (dropped CS-flavored "negative results" / "benchmarks & datasets"). Added a "callable as a grounding subroutine" section so other skills reuse it with the anti-fabrication rule enforced. Default single-pass behavior unchanged.
- **`/research-ideation`** — Step 0 reads durable profile (CLAUDE.md/memory) + prior `quality_reports/` for cross-session continuity; Step 5 grounds every citation via `/lit-review` (never from memory) plus a "too clean → check prior art" reflex; Step 7 stages the presentation (lead with best-fit idea, gauge reaction, then `AskUserQuestion`) instead of dumping all questions. Frontmatter gained AskUserQuestion / WebSearch / WebFetch / Zotero tools.
- **`/interview-me`** — "Before You Start" section reads profile + prior specs and opens an append-only session log (written before each question, so an interrupted interview isn't lost); Phase 6 verifies the contribution gap via `/lit-review` rather than asserting novelty from memory. Frontmatter gained Grep / Glob / WebSearch / WebFetch / Zotero tools.

### Skipped (sci-brain)

- **Named-advisor personas + `incarnate` / `soul-extraction` pipeline** — overlaps our `/council` and `research-ideation --perspectives`; distilling a scientist's "soul" from chat logs is high-maintenance for marginal gain.
- **`edge-tts` advisor audio** — out of scope.
- **The 360-line `ideas` mega-skill** — we keep ideation (one-shot report) and interview (turn-by-turn) as separate skills rather than one conversational monolith.
- **`download-ref` / `researchstyle` on-disk knowledge-base machinery (`.knowledge/`, SciHub fallback)** — we already use Zotero MCP + project `.bib`.

## 2026-05-15 — Adopt mattpocock productivity skills + tdd; consolidate interview-me + tdd; bump SHA to e74f006

Amends the earlier "declined" verdict below — a real walk-through with the user surfaced four lift-worthy patterns, plus two consolidations of our own skills.

### Adopted (from mattpocock)

- **`~/.claude/commands/caveman.md`** (new) — ultra-compressed communication mode (~75% token reduction). Drops articles, filler, pleasantries; technical substance preserved verbatim. Persistent across turns once triggered. Auto-suspends for security warnings and irreversible actions. Tuned with our research-econ abbreviations (est, IV, DiD, RDD, SE, FE, MC, MLE/MoM/GMM, etc.).
- **`~/.claude/commands/obsidian-vault.md`** (new, adapted) — search, create, link, and organise notes in the user's zettelkasten at `/mnt/d/dropbox (personal)/zettelkasten/`. Adapted to prefer the `obsidian` MCP server tools (`mcp__obsidian__*`) over raw `find`/`grep` since the user has the MCP wired. Conventions: Title Case filenames, mostly flat (no folder hierarchies), wikilinks-only organisation, index notes for aggregation.
- **`~/.claude/commands/tdd.md`** (new) — general-purpose TDD with vertical-slice tracer bullets, integration-style tests, mock-at-boundaries discipline, Ousterhout deep-modules principle. Consolidates mattpocock's tdd + tests + mocking + deep-modules + interface-design + refactoring (5 sub-files) into a single flat command.

### Consolidations (our own restructure, prompted by the adoption)

- **`/grill-me` → folded into `/interview-me --plan` mode.** Mattpocock's `grill-me` is "walk an existing plan's decision tree until shared understanding is reached"; our `/interview-me` was "formalise a vague idea into a spec". Same conversational engine, different input. Now `/interview-me` has two modes: default (idea → spec) and `--plan` (walk existing plan tree); the `--grill` flag still adds adversarial tone in either mode.
- **`/test-estimation` → folded into `/tdd --estimator`.** Same RGR loop, but `--estimator` activates the structural-estimator specialisation: known-solution tests on degenerate cases, Monte Carlo parameter recovery, gradient verification against finite-differences, regression snapshots. Folding deduplicates the RGR principles and keeps the specialist-vs-general distinction visible via a flag rather than a separate file.

Net change to our commands surface: **+3 new, –2 removed** (grill-me never reached this state outside this session; test-estimation existed since the earlier mattpocock import). Net: +1 command (tdd general-purpose), +1 command (caveman), +1 command (obsidian-vault). Interview-me grows a mode; tdd absorbs test-estimation.

### Skipped (mattpocock, after walk-through)

Items reviewed in detail and explicitly declined:

- **`prototype`** — terminal-app / UI-variations for state-machine and design exploration; we don't build apps
- **`review` (in-progress, two-axis Standards/Spec)** — conceptually nice but assumes a PRD/issue as the spec source; research code rarely has one
- **`triage`, `to-prd`, `to-issues`** — issue-tracker workflows; we don't use one
- **`handoff`** — 13-line minimal version; our `/session-log` + `handoff.md` + auto-catchup loop is strictly more capable
- **`write-a-skill`** — 117 lines; our `/create-skill` (141 lines, command/agent-aware) is more capable
- **`grill-me` standalone** — consolidated into `/interview-me --plan` instead (see above)
- **`caveman` as a separate file** — kept as `/caveman` rather than rolling into another skill, since the persistence rule (active every response once triggered) makes it categorically different from a one-shot mode
- **`zoom-out`** — our existing version is close enough; only difference is `disable-model-invocation: true`, declined for our flat-file convention
- **`improve-codebase-architecture`** — tied to his glossary discipline (CONTEXT.md / LANGUAGE.md / ADRs) we don't have
- **`grill-with-docs`, `diagnose`, `setup-matt-pocock-skills`** — installer / teaching / glossary-bound
- **`caveman`'s, `grill-me`'s, `handoff`'s peers in productivity/** (i.e. nothing else novel there)
- **`writing-fragments`, `writing-beats`, `writing-shape`** — book-writing pipeline, irrelevant
- **`git-guardrails-claude-code`, `setup-pre-commit`, `migrate-to-shoehorn`, `scaffold-exercises`** — dev-team tooling
- **`edit-article`** — personal workflow

Advanced mattpocock last-reviewed SHA to `e74f006` in top-level `README.md`. **All four tracked upstreams now bumped to 2026-05-15.**

---

## 2026-05-15 — mattpocock review pass: premature decline (superseded)

**Superseded by the entry above.** The original "declined" verdict was premature — I jumped to it without walking through the items with the user. The walk-through surfaced four adoptions (caveman, obsidian-vault, tdd, plus the `/interview-me --plan` consolidation).

Seventh upstream review pass. 39 new commits since `fb3629d`. The repo was reorganized into `engineering/` / `productivity/` / `misc/` / `personal/` / `in-progress/` / `deprecated/` buckets, and the original skills we adopted earlier (`create-skill`, `notation-glossary`, `refactor-estimation`, `test-estimation`, `interview-me --grill`, `research-ideation --perspectives`, `revise-paper`) **no longer exist upstream** — Pocock has pivoted into developer-workflow primitives.

### What's there now

- **Engineering:** `prototype` (terminal apps + UI variations for state/UI design), `tdd` (general red-green-refactor with anti-horizontal-slice principle), `triage` + `to-prd` + `to-issues` (GitLab/GitHub issue workflow), `improve-codebase-architecture`, `grill-with-docs`, `diagnose`, `setup-matt-pocock-skills`, `zoom-out` (very close to ours)
- **Productivity:** `handoff` (13-line minimal), `write-a-skill` (generic, less detailed than our `/create-skill`), `caveman`, `grill-me`
- **In-progress:** `review` (two-axis Standards-vs-Spec parallel review), `writing-fragments`/`writing-beats`/`writing-shape` (book-writing pipeline)
- **Misc:** `git-guardrails-claude-code`, `setup-pre-commit`, `migrate-to-shoehorn`, `scaffold-exercises`
- **Personal:** `edit-article`, `obsidian-vault`
- **Deprecated:** `design-an-interface`, `qa`, `request-refactor-plan`, `ubiquitous-language`

### Skipped

All 39 commits are app-dev / dev-team / teaching-workflow content with no natural fit for research economics. Specific declines:

- **`prototype`** — designed for state-machine and UI exploration; we don't build apps
- **`tdd`** — general TDD; `/test-estimation` (which we already adopted) covers our structural-estimator use case more precisely
- **`review` (two-axis Standards / Spec)** — conceptually nice but assumes a PRD or issue as the spec source; research code rarely has one
- **`triage`, `to-prd`, `to-issues`** — issue-tracker workflows; we don't use one
- **`handoff`** — our `/session-log` + `handoff.md` + auto-catchup loop already covers this
- **`write-a-skill`** — our `/create-skill` (141 lines) is more detailed and tuned to our command/agent distinction (vs his 117-line generic version)
- **`caveman`, `grill-me`, `grill-with-docs`** — his teaching/grilling pedagogy
- **`zoom-out`** — close to ours; only difference is adding `disable-model-invocation: true`, which we discussed for pedrohcgs and declined
- **`setup-matt-pocock-skills`** — installer for his repo, not applicable
- **`git-guardrails-claude-code`, `setup-pre-commit`, `migrate-to-shoehorn`, `scaffold-exercises`** — dev-team tooling
- **`writing-fragments`/`writing-beats`/`writing-shape`** — book-writing pipeline (he's writing a book); irrelevant
- **`edit-article`, `obsidian-vault`** — personal workflow

### Observation

The earlier mattpocock import (2026-03) gave us four useful skills (`create-skill`, `notation-glossary`, `refactor-estimation`, `test-estimation`) plus two updates (`interview-me --grill`, `research-ideation --perspectives`). Those originals are now gone from upstream — they're effectively forked-and-preserved on our side. The current upstream has drifted toward Pocock's day-job (app dev, issue triage, book writing), so future review passes will likely also yield no adoptions. Worth keeping the tracker entry for completeness but the expected ROI is low.

Advanced mattpocock last-reviewed SHA to `e74f006` in top-level `README.md`. **All four tracked upstreams now bumped to 2026-05-15.**

---

## 2026-05-15 — Adopt hsantanna88 design-checklists + paragraph-moves + R&R response templates

Amends the earlier "declined wholesale" entry below — a real walk-through surfaced lift-worthy framework-agnostic content even though the MAS Evolution v2 pipeline frame stays out of scope.

### Adopted

- **`~/.claude/references/design-checklists/`** (new directory; 6 files + README) — identification checklists for DiD, IV, RDD, event-study, structural, descriptive designs. Pure content; no pipeline assumptions. Not auto-loaded — sentinel directory consulted on demand by `paper-referee`, `methods-referee`, and the `/review-paper`, `/research-ideation`, `/interview-me`, `/review-plan` skills. DiD checklist covers estimator selection (Callaway-Sant'Anna, Sun-Abraham, Borusyak-Jaravel-Spiess, dCDH, Gardner) + parallel-trends + anticipation + SUTVA + Bacon decomposition. IV covers first-stage F + effective F (Montiel Olea-Pflueger), exclusion/relevance/monotonicity, LATE characterization, Anderson-Rubin / CLR for weak instruments.
- **`~/.claude/rules/latex-general.md`** — added a "Paragraph moves" section folding hsantanna's 7-paragraph-type vocabulary (motivation / identification preview / result statement / literature positioning / mechanism / robustness narration / qualification) plus sentence-level reinforcements. Complements the existing "Writing style: avoid AI patterns" section.
- **`~/.claude/templates/`** (new directory; 3 files) — R&R scaffolds: `response-letter.tex` (colour-coded `\refereecomment{}` / `\response{}` macros), `response-tracker.md` (per-comment status table), `diplomatic-disagreement.md` (pushback phrasings).
- **`~/.claude/commands/revise-paper.md`** — added a pointer to the three R&R templates.
- **`~/.claude/agents/paper-referee.md`, `methods-referee.md`** — added one-line pointers to the design-checklists for on-demand consultation.

### Skipped after walk-through

Items reviewed in detail and explicitly declined as pipeline-bound or duplicating existing coverage:

- **`/careful` + `/freeze` skills + `session-guard.py` hook** — useful pattern but the skills only toggle JSON state; enforcement requires installing the PreToolUse hook. Self-contained trio, but the install cost outweighs benefit for our workflow — we don't routinely work on critical branches where the guard would pay off.
- **`/dashboard` + `html-dashboard.md` rule** — heavy HTML project dashboard tied to `quality_reports/` directory layout. User: "would require substantial buy-in."
- **`pap-templates/` (osf, egap, aea-rct)** — preregistration templates; deferred (overlaps with pedrohcgs's `/preregister` which we already deferred).
- **`strategy-memo.md`, `theory-memo.md`, `robustness-plan.md`, `pre-strategy-report.md`, `decision-record.md`** — bake in pipeline assumptions about phase artefacts.
- **`review/templates/*` (causal-audit-4-phases, code-review-16-categories, manuscript-review-8-categories, etc.)** — rubrics for their worker-critic dispatch system; not transferable as standalone references.
- **`submit/audit-10-checks.md`** — top-half useful (replication-package checks) but bottom half references `INV-*` invariants we don't have; partial-lift not worth the editorial effort.
- **`write/templates/*` (section-templates, claim-source-map, cleanup-patterns, drafting-gates, style-extraction-protocol)** — tied to writer + verifier specifics.
- **Modified worker-critic agents** — leaner rewrites (writer-critic 212→62 lines etc.) defer shared concerns to `content-invariants.md`; can't lift without the rule.
- **`html-dashboard.md`, `lifecycle.md`, `permissions.md` rules + modified `agents.md`, `content-invariants.md`, `logging.md`, `meta-governance.md`, `quality.md`, `workflow.md`** — all pipeline-bound.
- **`guide-writer` agent** — produces the marketing site for their template repo.

Advanced hsantanna88 last-reviewed SHA to `d36c408` in top-level `README.md`. All four tracked upstreams now bumped to 2026-05-15.

---

## 2026-05-15 — hsantanna88 v4.3 + 26.05.x review pass: premature decline (superseded)

**Superseded by the entry above.** The original "declined wholesale" verdict was premature — I jumped to it without walking through the items with the user. The walk-through surfaced lift-worthy content (design-checklists, paragraph-moves, R&R templates); see the corrected entry above.

Sixth upstream review pass. 27 new commits since `65176f7`, ~40k insertions across 190 files. After full triage: **no adoptions** (this was wrong).

### What changed upstream

- **v4.3.0** — HTML report pipeline (819-line `generate_dashboard.py`, 1823-line `generate_html_report.py`) + guide site overhaul (Quarto)
- **26.05.x (CalVer)** — MAS Evolution v2: full multi-agent system with `orchestrator`, `librarian`/`explorer`/`data-engineer`/`strategist`/`coder`/`writer`/`storyteller` worker agents each paired with a `*-critic`, plus `domain-referee` + `methods-referee` + `editor` for peer-review phase. New rules: `agents.md`, `content-invariants.md` (INV-1..22), `lifecycle.md`, `meta-governance.md`, `permissions.md`, `quality.md`, `revision.md`, `workflow.md`, `working-paper-format.md`, `html-dashboard.md`. New skills: `analyze`, `careful`, `checkpoint`, `dashboard`, `discover`, `freeze`, `new-project`, `revise`, `strategize`, `submit`, `talk`, `tools`, `write` — essentially every research lifecycle phase wrapped as a skill.
- **`guide-writer` agent** — produces the marketing/docs site for the template repo
- Skill rewrites — `writer-critic` shrank 212→62 lines, others similarly leaned out by deferring shared concerns to `content-invariants.md`

### Why declined wholesale

Every piece is load-bearing against the pipeline frame: the leaner agents reference `content-invariants.md`; the rules reference each other and `permissions.md`; the skills assume `quality_reports/` + `pipeline_state.json` directory layout; the dashboard assumes the project produced canonical outputs. There is no clean unit smaller than "adopt the whole template" — and adopting the whole template means restructuring our flatter agents-plus-commands setup into hsantanna's orchestrator-driven research-project template. That's not what this repo is. We use Claude Code per-project; hsantanna's clo-author *is* the project.

Specific items we considered and explicitly declined:

- **`/careful` skill (session-scoped destructive-command guard)** — looks small (65 lines) but requires a PreToolUse hook that reads `.claude/state/session-guards.json` and blocks Bash calls. Not standalone.
- **`/dashboard` skill + `html-dashboard.md` rule** — generates a 10-section HTML dashboard tied to `quality_reports/` artifacts (overview, identification, literature, code, quality scores, plans, paper). Heavy and project-template-specific.
- **`content-invariants.md` (INV-1..22)** — would create a third source of truth duplicating concerns already split across our agents + rules.
- **`working-paper-format.md` rule** — a self-contained LaTeX preamble standard, but it overlaps with our existing `latex-general.md`.
- **`guide-writer` agent** — writes the marketing site for their template; not applicable.
- **MAS Evolution v2 pipeline (orchestrator + worker-critic pairs + permissions registry + lifecycle validation + revision protocol)** — incompatible with our flatter model where commands invoke 1-3 named agents directly.
- **Leaner agent rewrites (writer-critic 212→62, others similar)** — leanness comes from deferring to `content-invariants.md`; can't lift without the rule.

### Skill-by-skill verdict

| hsantanna88 skill | Verdict |
|---|---|
| analyze, careful, checkpoint, dashboard, discover, freeze, new-project, revise, strategize, submit, talk, tools, write | Skip — pipeline-bound |
| review (heavily expanded with templates: causal-audit, code-review-16, data-review-6, disposition-pool, literature-review-6, manuscript-review-8, talk-review-6, theory-review-4) | Skip — assumes their worker-critic dispatch and `quality_reports/` layout |

Advanced hsantanna88 last-reviewed SHA to `d36c408` in top-level `README.md`. All four tracked upstreams now bumped to 2026-05-15.

---

## 2026-05-15 — Adopt claudeblattman `/done` UX lifts + new `/council` skill; bump pedrohcgs + claudeblattman SHAs

Fifth upstream review pass. Two adoptions from claudeblattman; nothing material from pedrohcgs v1.8.0 (reviewed and declined).

### Adopted

- **`~/.claude/commands/session-log.md`** — two lifts from claudeblattman's `/done` v2.4.2:
  - **Auto-quick for Brief sessions** (<10 exchanges) — skips the context summary and working-artifacts scan automatically when no `quick` flag was passed. Saves 3-6 tool calls per Brief invocation. Does not auto-fire for Medium or Extended sessions.
  - **Effort-steering preamble** — one-paragraph note that `/session-log` is a low-judgment, slot-filling skill; the model should extract facts and write outputs rather than re-analyse the session. Small token saver.
- **`~/.claude/commands/council.md`** — new skill. Parallel critics with **synthesis in a separate, fresh-context Task dispatch**. Hard cap 5, single round, no debate. Four modes:
  - `--chef-skill` — hardcoded 3-role panel (skill-engineer + UX-for-tools + non-expert-adoption) dispatched as `general-purpose` subagents with inline role-strings. No persona files needed. Use for reviewing our own commands/agents before merge.
  - `--type paper` — routes to existing `paper-referee` + `methods-referee` + `writer-critic` (+ `domain-reviewer` if `--n 4`). Lighter than `/review-paper --peer <journal>` (no editor desk-review, no cross-artifact walk).
  - `--type plan` — skeptic + pre-mortem + budget-hawk inline roles. Lighter parallel version of `/review-plan`.
  - `--type decision` — skeptic + pre-mortem + chief-of-staff inline roles. Decision support / pre-mortem.

  The load-bearing discipline is Phase 7 (separate synthesis dispatch): synthesis runs in a fresh-context Task call that reads raw critic outputs as input data, not as conversation tail. Inline-summarising would collapse the council back into hedged consensus.

### Skipped (claudeblattman)

- **`/done` v2.0+ CWD-precedence routing, divergence guard, atomic-write helper, OSC-0 terminal-title escapes, routing-audit CSV** — depend on `/start-task` + `active-subproject.json` infra and a multi-terminal admin workflow we don't have. Our per-project session logs sidestep the routing problem.
- **`/done` deterministic prune helper + tiered cutoffs** — our cleanup *reports* old files rather than auto-deleting, so the silent-skip failure mode doesn't apply.
- **`/pre-meeting-brief`, `/tips-bookmarks`, `/triage-inbox`** — admin/productivity workflow, not research.
- **`/deep-research` + `/dr-synthesize`** — depend on Codex CLI + Gemini CLI + paste-loop UX we don't have.
- **`proposal-critic-agent`** — Blattman-specific grant proposal voice.

### Skipped (pedrohcgs v1.8.0 — entire release)

Most of pedrohcgs's v1.8.0 is internal house-keeping plus political-science breadth for forkers starting fresh. After honest re-read:

- **`/checkpoint` skill** — duplicates `/session-log` + `handoff.md` + the auto-catchup loop. The structured-vs-narrative split is artificial; our log already captures decisions, follow-ups, file pointers, and open questions.
- **`/preregister` skill** — niche; revisit when next empirical paper hits the design-freeze stage.
- **`audit-pet-peeves.md`** — catalogue of *his* Copilot review false-positives on his template repo (enumerative table drift, diff-prefix vs content collision). Our `/deep-audit` does 4-agent parallel consistency checking; these pet-peeves wouldn't transfer.
- **`discipline-cards.md`** (econ + poli-sci) — only useful if we expand into poli-sci journals.
- **`disable-model-invocation: true` discipline** — flag prevents the model from auto-firing a skill; our load-bearing skills (`commit`, `session-log`) are invoked explicitly anyway. Auto-firing `/done` at session-end is arguably a feature.
- **Apr 2026 awareness additions** (/btw, /rewind, /clear, Monitor tool, /loop self-pacing, Computer Use) — awareness for his template's forkers; we already use these.

Advanced pedrohcgs last-reviewed SHA to `e07d935` and claudeblattman to `03e743c` in top-level `README.md`. hsantanna88 review still pending (next pass).

---

## 2026-05-15 — Opt `journal-profiles.md` out of CC rules auto-load

Diagnostic pass on "Claude refuses to follow rule files" and assorted prompt-injection flags surfaced after recent Claude Code updates. Inspection of a fresh session's system reminder showed CC honors the `paths:` YAML frontmatter we adopted from pedrohcgs/hsantanna88 to gate which rule files inject into context. Five of six rule files in `~/.claude/rules/` use `paths:` correctly and only fire when relevant file types are open. The sixth, `journal-profiles.md`, had no `paths:` field and was being injected as top-priority user instructions into every session — hundreds of lines of journal-review imperatives loaded regardless of task. Heavy unscoped injection of imperative content is the most plausible refusal trigger.

### Adopted

- **`~/.claude/rules/journal-profiles.md`** — prepended a never-matching `paths:` sentinel (`**/.journal-profiles-loadbearing-sentinel`) to opt the file out of global auto-load. Agents that need the profiles (`editor.md`, `methods-referee.md`, `paper-referee.md`, `theorist-critic.md`, `commands/deep-audit.md`) already `Read` the file by absolute path, so review pipelines work unchanged.
- **`baseline.md`** — refreshed the rules table to include rule files added since the 2026-03-17 snapshot and documented current CC's `paths:` auto-load behavior.

### Diagnosed but deferred

- **`auto-catchup.sh`** SessionStart hook still emits imperative output ("**Startup task:** run /catchup..."). The matcher is already set to `disabled-startup` (non-matching), so the hook is inert. Re-enabling would require rewriting the trailing heredocs to state-only ("**Pending Myriad jobs detected in recent session logs**") before flipping the matcher back to `startup`.
- **`julia-general.md`** could fold into `julia-performance.md`; both auto-load correctly on `**/*.jl`, no urgency.

### Verification

Fresh session in a non-paper directory should no longer show the `Contents of .../rules/journal-profiles.md` block in the system reminder. Scoped rules continue to fire when their `paths:` patterns match. Review pipelines untested in this pass — confirm next time `/review-paper --peer <journal>` is invoked that editor and methods-referee headers still read "Calibrated to: [Journal]".

---

## 2026-04-23 — Adopt pedrohcgs v1.7.0 summary-parity rule

Fourth pass today. Light adoption from pedrohcgs's ~50 new commits since the last review -- most upstream activity is template-level scaffolding for forkers starting fresh, which doesn't apply to our existing setup.

### Adopted

- **`~/.claude/rules/summary-parity.md`** -- anti-whack-a-mole rule preventing surgical word-level fixes on summary paragraphs. Core discipline: when editing a summary (CHANGELOG lede, README tagline, command `description:`, commit message, paper abstract, overview slide), don't patch the flagged phrase -- re-read the body, enumerate every claim, check each against the body, rewrite the whole paragraph. Prefer abstract over specific summaries ("On-disk inventory unchanged" beats "30 commands / 11 agents / 5 rules"). Two repeat flags on the same paragraph = rewrite structurally. Adapted upstream paths to cover our surfaces: added `**/*.tex` (papers) and `**/README.md` (per-project READMEs); added explicit paper-section guidance (abstract / intro / conclusion) and lecture-section guidance (overview / section-opening slides).

### Skipped (most of the rest)

- `check-surface-sync.py` / `check-skill-integrity.py` -- mechanical parity scripts. Our surfaces are small enough that the summary-parity rule alone covers it; scripts would need PreToolUse wiring for payoff.
- Post-Flight Verification (`/verify-claims` + `claim-verifier` agent, CoVe from Dhuliawala 2023) -- heavyweight; adds verification pass to every `/lit-review` / `/research-ideation` / `/respond-to-referees` / `/review-paper --peer`. Our Zotero-MCP + `[VERIFY]` tag approach handles the common cases.
- Audit pet-peeves catalogue -- requires PR-review cadence we don't have (solo repo).
- PreCompact blocking upgrade -- small win vs. rewiring cost.
- `/permission-check` skill -- built-in `fewer-permission-prompts` covers remediation; diagnostic duplicates.
- New skills: `audit-reproducibility`, `seven-pass-review`, `new-diagram`, `respond-to-referees`, TikZ template expansion. Heavier review modes, R-specific reproducibility, Quarto-adjacent TikZ work, overlap with `/revise-paper`.
- New rules: `tikz-measurement.md`, `tikz-prevention.md`. Our `tikz-reviewer` agent covers review; prevention rules are Quarto-adjacent.
- New R scripts, TikZ snippets, `Preambles/header.tex`, `Bibliography_base.bib` -- fresh-fork scaffolding, not relevant to existing setup.
- Honest-framing cleanup (v1.6.1) adopted as a *lens* rather than content -- folded into the summary-parity rule.

Full Adopted/Skipped table: `pedrohcgs/README.md`. Advanced pedrohcgs last-reviewed SHA to `d6ce66b` in top-level `README.md`.

### Pedrohcgs review pass complete

All four tracked upstreams now bumped to 2026-04-23. Remaining deferred items across the four:

- **hsantanna88:** `/tools lint` grep-based linter; personal style-guide extractor (`/write style-guide`) -- decision pending on whether the workflow is wanted.
- **pedrohcgs:** see Skipped list above -- most are priority-skip rather than queued.
- **mattpocock / claudeblattman:** no deferred items.

---

## 2026-04-23 — Expand Julia + Python performance rules (authoritative sources + hsantanna88 v4.0 numerical discipline)

Third pass on hsantanna88 v4.0-4.2. Folded the v4.0 coder / coder-critic numerical-discipline rules into our rule files, but sourced the bulk of the content from authoritative upstreams (Julia manual, NumPy user guide, SciPy lectures, Numba, pandas perf guide) rather than copying hsantanna's R-flavored list verbatim.

### Changed / added

- **`~/.claude/rules/julia-performance.md`** rewrote (45 → 221 lines). Structure: foundational principles first (each section cites the Julia manual section it's anchored in), project lessons preserved at the end.
  - **§1 Allocation reduction** (emphasized): pre-allocate with `similar` / `zeros` / `Vector{T}(undef, n)`; avoid `push!` in hot loops; `sizehint!`; in-place `!`-suffixed ops (`mul!` / `lmul!` / `ldiv!` / `axpy!` / `broadcast!`); broadcast fusion with `@.`; `@views` macro; `StaticArrays.jl` for stack-allocated small fixed-size arrays; closure boxing diagnosis; `collect(iterator)` trap.
  - **§2 Memory adjacency (column-major!)** (emphasized): iteration rule with `for j in axes(A,2), for i in axes(A,1)` worked example; lazy adjoint/transpose cost; `SparseMatrixCSC` column-major storage with `nzrange`; `@inbounds` + `@simd` discipline; pointer to `@turbo`.
  - **§3 Type stability**: `@code_warntype` diagnosis, struct field typing, parametric structs, avoid abstract container element types, single-return-type rule, `const` for globals.
  - **§4 Dispatch and kernels**: barrier-function pattern, `Val(x)` for compile-time specialization.
  - **§5 Numerical discipline** (from hsantanna v4.0, Julia-flavored): `isapprox` not `==` for floats; `clamp(p, eps(), 1 - eps())` for probabilities; `log1p` / `expm1` / `logsumexp` / `hypot` for stability; integer discipline; explicit `Xoshiro` / `StableRNG` with per-replicate streams; multi-start + convergence flags + Hessian check for optimization.
  - **§6 Threading**: `@threads :static` vs. `:dynamic` semantics, thread-local buffer caveat, CPU:wallclock ratio for utilization.
  - **§7 Profiling workflow**: full-pipeline-first rule; `@btime` over `@time`; `Profile.Allocs` for allocation profiling; ProfileCanvas / PProf / flamegraphs.
  - **§8 Project lessons**: preserved the existing BajariBenkardLevin.jl content (typed struct fields, batched linear algebra, Myriad cluster tuning).

- **`~/.claude/rules/python-performance.md`** new file (226 lines). Parallel structure for Python / NumPy / SciPy / pandas, scoped to `**/*.py`.
  - **§1 Allocation reduction**: pre-allocate NumPy arrays (`np.empty`, `np.zeros`, `np.empty_like`); Python `list.append` is actually cheap (convert at end); `out=` kwarg on ufuncs + `np.dot` / `np.matmul`; in-place operators; views vs. fancy-index copies; vectorize over Python loops; fallback to Numba `njit` / `njit(parallel=True) + prange` when vectorization isn't possible; `np.vectorize` is NOT a speedup.
  - **§2 Memory adjacency (row-major!)**: C-contiguous default, opposite of Julia; iteration rule with nested-loop example; `A.flags` / `A.strides` inspection; `np.ascontiguousarray` / `np.asfortranarray`; strided-access cost; pandas columnar storage implication for row-wise vs. column-wise ops.
  - **§3 Object dtype trap**: performance cliff on `dtype=object`; `pd.Categorical` for low-cardinality strings.
  - **§4 Numerical discipline**: `np.isclose` not `==`; `np.clip(p, 1e-12, 1 - 1e-12)`; `np.log1p` / `np.expm1` / `scipy.special.xlogy` / `scipy.special.logsumexp` / `scipy.special.softmax`; integer discipline with NumPy `int64`; new-API `rng = np.random.default_rng(seed)` with `rng.spawn(n)` for independent streams; multi-start / convergence flags on `scipy.optimize`.
  - **§5 pandas performance**: avoid `.iterrows()` / `.apply(axis=1)`; vectorized groupby over lambda groupby; `df.query` + `df.eval` via `numexpr`; categorical grouping keys; `df.memory_usage(deep=True)` reality check.
  - **§6 Profiling workflow**: `time.perf_counter()` for full pipeline; `cProfile` + `snakeviz`; `line_profiler` / `kernprof`; `memory_profiler`; `py-spy` for sampling.
  - **§7 Parallelism**: BLAS thread control via `OPENBLAS_NUM_THREADS` / `MKL_NUM_THREADS`; `multiprocessing` for CPU-bound, `ThreadPoolExecutor` for I/O-bound; `joblib.Parallel`; `numba.njit(parallel=True)`; Windows fork-vs-spawn trap.
  - **§8 Cluster tuning (UCL Myriad)**: `pip --only-binary=:all:`; `maxvmem` check; `SGE_TASK_ID` as seed; `multiprocessing.shared_memory` for large arrays across workers.

### Sourcing

Content was cross-checked against authoritative docs rather than copied from the upstream fork. Primary sources cited inline at the top of each file:
- Julia: manual "Performance Tips" and "Multi-dimensional Arrays" sections; BenchmarkTools.jl, ProfileCanvas.jl, PProf.jl, StaticArrays.jl, LoopVectorization.jl docs.
- Python: NumPy user guide (broadcasting, indexing, memory layout, random), SciPy lecture notes (Advanced NumPy), Numba 5-minute guide, pandas user guide (Enhancing performance), Python stdlib profilers.

### Remaining deferred (v4.0-4.2)

- `/tools lint` grep-based linter
- Personal style-guide extractor (`/write style-guide`) — prerequisite (paper-type-aware writer-critic) now met; decision pending on whether the workflow is wanted
- Various items from v4.1 / v4.1.1 that overlap with pedrohcgs or aren't applicable (see hsantanna88/README.md)

---

## 2026-04-23 — Adopt hsantanna88 v4.0.0 paper-type awareness (methods-referee + writer-critic)

Second pass on hsantanna88 v4.0-4.2. Merged the paper-type architecture into two of our four review agents; the other two were already at v4-equivalent coverage.

### Changed

- **`methods-referee.md`** — rewrote around four paper-type-specific evaluation tables (reduced-form / structural / theory+empirics / descriptive) instead of a single 5-dimension table. The structural table explicitly scores Model Specification (20%), Identification of Parameters (30%), Estimation & Computation (20%, including numerical discipline), Model Fit & Validation (15%, including in-sample fit on moments not used in estimation and reduced-form consistency), and Counterfactual Credibility (15%, including Lucas critique). Added paper-type-specific sanity checks beyond sign/magnitude/dynamics: parameter plausibility + model fit + counterfactual magnitude for structural; prediction sharpness + coherence for theory+empirics; face validity + magnitude for descriptive. Report header gained `Paper type` and `Design/Approach` fields. Preserved: journal calibration via `~/.claude/rules/journal-profiles.md`, R&R mode, "what would change my mind" requirement on every major comment.
- **`writer-critic.md`** — rewrote around 8 check categories instead of 6. Added: **Argument Structure** (one-job-per-paragraph, findings-lead-sentence, no-announcement), **Results Narration** (design-specific rubric: regression tables vs. event study figures vs. IV vs. RD vs. structural estimates vs. counterfactual simulations), and **Paper-Type Coherence** (introduction promise must match strategy-section delivery; structural papers must actually estimate + counterfactual, not just calibrate). Expanded **Identification Fidelity** with design-specific completeness tables for DiD / IV / RDD / event study, plus structural / theory+empirics / descriptive completeness checklists. Rewrote the deduction rubric into Critical / Major / Minor tiers, adding "paper type mismatch" (-20) and "missing design-specific element" (-10 each). Preserved user's AI-tells list (delve/landscape/multifaceted/crucial/moreover as openers) that upstream dropped; preserved user's `quality_reports/[NAME]_manuscript_review.md` file-naming convention.

### Unchanged (already at v4-equivalent coverage)

- **`paper-referee.md`** — our Substantive Arguments dimension already scores structural papers on "is the model motivated by data patterns or institutional features?", "why this model and not a simpler alternative?", and "how sensitive are counterfactuals to model assumptions?". Upstream v4's `domain-referee.md` actually *dropped* these structural-specific bullets and kept a generic 5-dim table. No merge needed.
- **`editor.md`** — line-for-line equivalent to upstream v4's `editor.md` except for the journal-profiles path. Editor synthesizes referee decisions rather than evaluating papers directly, so the paper-type awareness lives downstream in the referees (which we've now updated).

### Remaining deferred (v4.0-4.2)

- Numerical discipline rules (coder / coder-critic) → `julia-performance.md` additions
- `/tools lint` grep-based linter
- Personal style-guide extractor (`/write style-guide`)

---

## 2026-04-23 — Adopt hsantanna88 v4.2.0 theorist pair

### Adopted from hsantanna88 (`1ef0152..65176f7`)

- **`theorist` + `theorist-critic` agents** (new `~/.claude/agents/theorist.md`, `theorist-critic.md`). Formal-theory coauthor + paired critic for identification results, consistency, asymptotic normality, influence functions, DML, bootstrap validity, test properties, comparative statics. Calibrated to top methods journals (*Econometrica*, *JoE*, *QE*, *Annals of Stats*). Four-phase critic review with early stop: claim triage → proof validity → assumption/statement quality → citations/linkage/polish. Deduction rubric preserved.

  **Adaptations from upstream:**
  - Removed hard dependency on upstream scaffold files (`.claude/references/domain-profile.md`, `preambles/header.tex`, `Bibliography_base.bib`) — references are optional.
  - Dropped INV-7 content-invariant reference (we don't have the invariants system); reframed as generic notation-consistency language.
  - Added IO/structural foundational anchors to both the theorist (Step 4) and theorist-critic (Phase 4A) reference tables: Rust (1987); Hotz-Miller (1993); Bajari-Benkard-Levin (2007); Aguirregabiria-Mira (2007); Berry (1994); BLP (1995); Nevo (2001). These supplement the reduced-form causal-inference anchors so the agents have useful defaults for dynamic games / demand estimation work.
  - Added R&R mode to theorist-critic matching the pattern on our `paper-referee.md` (read previous review → classify prior issues Resolved/Partial/Not addressed → score the revision).
  - Added optional journal calibration via `~/.claude/rules/journal-profiles.md` (upstream theorist-critic uses a fixed top-methods-journal calibration; ours can match to ECMA vs. JoE vs. QE if specified).
  - Output path conventions match our existing agents: `quality_reports/theory/` for theorist creator outputs; `quality_reports/[FILENAME_WITHOUT_EXT]_theory_review.md` for critic reports.

- **`/review-paper --theory [journal]`** (edit to `~/.claude/commands/review-paper.md`). New standalone mode that dispatches theorist-critic on an existing manuscript's theory section, parallel to the existing `--methods` mode. Four-phase review with early stopping. Optional journal calibration. Skip for pure descriptive/measurement papers.

### Deferred from hsantanna88 v4.0-4.2

Queued for future passes, in priority order:

1. **Paper-type awareness diff into existing agents** (v4.0.0) — upstream rewrote writer-critic, paper-referee, methods-referee, editor, strategist, coder, coder-critic to be aware of reduced-form / structural / theory+empirics / descriptive. We've customized several of these, so this needs a careful per-file merge rather than a copy-in.
2. **Numerical discipline rules** (v4.0.0 coder/coder-critic) — float-comparison guards, CDF clamping, pre-allocation, integer literals, multi-start for MLE/GMM/SMM, bootstrap seed handling. Slot into `julia-performance.md` as structural-estimation-specific additions.
3. **`/tools lint` grep-based linter** (v4.1.0) — upstream has 3 Julia patterns; extend with type-stability, global-scope, `Any[]` anti-patterns. Requires a shell script + PostToolUse hook in `settings.json`.
4. **Personal style-guide extractor** (v4.2.0 `/write style-guide`) — mines user's prior `.tex` papers for voice patterns. Review after paper-type awareness lands so the writer-critic is v4-aware when it consumes the voice profile.

### Skipped from hsantanna88 v4.0-4.2

- **Content invariants** (v4.1 INV-1..21) — direct overlap with pedrohcgs's Pre-Flight / content-invariants line. Pick one upstream rather than merging both.
- **Pre-Flight Reports at discovery/strategy** (v4.1) — our `/interview-me` with MUST/SHOULD/MAY output covers the same ground.
- **ADR-style decision records** (v4.1) — overlaps with pedrohcgs Tier 1 decision records and mattpocock's minimal ADR. Not priority.
- **latexmk / tabularray / cleveref / microtype** (v4.1.1) — Beamer workflow works fine; article-writing wins exist but small. Revisit after the next paper-draft cycle.
- **GitHub Actions compile CI** (v4.1.1) — we use Overleaf, not GH Actions.
- **`/checkpoint` skill** (v4.2) — our `/session-log` + auto-catchup is more advanced than upstream's new skill.

Advanced hsantanna88 last-reviewed SHA to `65176f7` in `README.md`.

---

## 2026-04-23 — Upstream check pass (mattpocock partial adopt; claudeblattman/hsantanna/pedrohcgs deferred)

### Adopted from mattpocock (`651eab0..fb3629d`)

- **`/zoom-out`** (new `commands/zoom-out.md`). Three-line skill preserved almost verbatim from upstream: go up a layer of abstraction, map relevant modules/entry points/callers with file paths not explanations. Aimed at re-entering a Julia estimator pipeline after a gap.
- **Anti-glazing** (new "Response style" section in `~/.claude/CLAUDE.md`). Extracted the less-filler spirit of `caveman` without its full compression: drop pleasantries ("Sure!", "Certainly!"), drop preamble ("I'll now..."), drop filler adverbs (just/really/basically), drop hedging. Articles and normal grammar preserved. Load-bearing warnings on irreversible actions stay full-voice.

**Skipped from mattpocock upstream:**
- `caveman` as a full skill — only the anti-glazing rules were extracted; the article-dropping/fragment-all-the-time mode was not wanted.
- `domain-model` — the CONTEXT.md glossary is already covered by `/notation-glossary`; the minimal ADR format overlaps with hsantanna v4.1.0 decision records.
- Renames (`write-a-prd` → `to-prd`, `prd-to-issues` → `to-issues`, removal of `prd-to-plan`) — none of the PRD skills were adopted in the first place.
- `github-triage` AI-disclaimer and grilling trims — not a research-repo concern.

### Deferred (flagged for later)

- **hsantanna88** `1ef0152..HEAD` — v4.0.0 paper-type architecture (reduced-form/structural/theory+empirics/descriptive), v4.1.0 content invariants + grep-based `/tools lint` + decision records + PostToolUse lint hook, v4.1.1 modern LaTeX stack (latexmk/tabularray/cleveref/CI), v4.2.0 theorist+theorist-critic pair, personal style-guide extractor, `/checkpoint` skill. Highest expected value of the four upstreams given structural-estimation focus. Not touched yet.
- **pedrohcgs** `3840e81..HEAD` — ~50 commits: v1.8 Apr-2026 features (Routines + PreCompact blocking + `/less-permission-prompts`), v1.7.0 Post-Flight Verification (Chain-of-Verification), v1.6.x framing honesty + summary-parity + surface-sync gate, skill auto-invocation triggers, audit hardening, Pre-Flight Reports + Content Invariants + Numerical Discipline (Tier 2), referee polish + decision records (Tier 1). Not touched yet.
- **claudeblattman** `6fc7871..HEAD` — doc-only push so far: `/recall` (external FTS5 skill by arjunkmrm), dial-back discipline, session-management decision matrix, sub-project routing via `active-subproject.json` + double-anchor detection, weekly-review (Google Docs), prompting 101, meeting workflow. Assessed as low-value for our setup: `/recall` is a possible future add, dial-back discipline is a good idea but not a concrete import, the rest is either infrastructure we don't share (Google Docs) or philosophy we already apply.

Advanced mattpocock last-reviewed SHA to `fb3629d` in `README.md`. Other SHAs left at `2026-04-08` pending follow-up passes.

---

## 2026-04-08 — Upstream check pass + adopt chrisblattman `done` v1.3

### Adopted: session-capture rewrite + auto-catchup hook

Rewrote `commands/session-log.md` to absorb the valuable patterns from chrisblattman's `done` v1.3 while keeping our per-project structure and Myriad job tracking. Added `commands/done.md` as a symlink alias. Created a new `claude-mods/auto-catchup/` mod (sibling of `notify` and `spending-tracker`) that auto-runs `/catchup` on fresh session start.

**`/session-log` (and its `/done` alias) now does:**
- Per-project log to `session_logs/YYYY-MM-DD_brief.md` (kept from old version — NOT switched to a single global rolling file)
- Myriad jobs + pending postprocess sections (kept from old version — critical for cluster work)
- **NEW: working-artifacts persistence** to `session_logs/working-notes/`, capturing substantial unsaved content (long agent review outputs, refactor plans, draft text) with a skip-gate so trivial sessions don't get spam-persisted
- **NEW: approaches-rejected field** for capturing pivots so future sessions don't re-try dead ends
- **NEW: SESSLOG cross-reference tags** linking handoff ↔ session-log entries
- **NEW: handoff.md generation** — overwrites `~/.claude/handoff.md` (30-line cap, absolute paths, checkbox next-steps) for next-session pickup
- **NEW: project-level HANDOFF.md** with `project` arg (relative paths, committable)
- **NEW: pruning hygiene** — reports old logs (>90 days, >50 files) and old working-notes (>30 days) but never auto-deletes

**`auto-catchup` SessionStart hook (`matcher: "startup"`):**
- Reads cwd from hook JSON, exits silently on non-git directories
- Emits a markdown breadcrumb (repo, branch, last commit, dirty count, presence of `session_logs/`)
- Instructs Claude to run `/catchup` before responding to the user's first message
- No network calls (`/catchup` itself handles gh and ssh myriad)
- Coexists with the existing `compact|resume` SessionStart entry that runs `post-compact-restore.sh` — different matchers, no conflict
- Honors "skip catchup" / "no catchup" in the user's first message

**Why this combination instead of porting `done.md` verbatim:**
- `done.md` uses a single global `~/Documents/session-log.md`. Per-project files travel with the repo, can be grepped per-context, and don't accumulate cross-project noise. Our research repos benefit from per-project logs.
- `done.md` has no Myriad job tracking. We submit SGE jobs that outlive sessions, and `/catchup` already reads the `## Myriad jobs` and `## Pending postprocess` sections to check job state via `ssh myriad qstat`. Losing this would break the cluster workflow.
- `done.md` writes a `handoff.md` for a SessionStart hook to read. We use a different approach: `/catchup` is the read-side, and `auto-catchup` triggers it on startup. This reuses our existing battle-tested `/catchup` instead of adding a new handoff-loader script. The handoff.md still gets written (for the auto-catchup hook to surface as a breadcrumb), but `/catchup` is what does the real briefing.

### Upstream check pass — tracking and hygiene

Introduced the **Upstream tracking** table in `README.md` recording the last-reviewed SHA per tracked repo; next check runs `git fetch && git log <sha>..origin/HEAD` against these anchors. Added `session_logs/` and `various/` to `.gitignore` (session transcripts and stale downloads stay local). Cloned chrisblattman for the first time (`_clones/claudeblattman`).

**Reviewed, not adopted (no relevant content):**
- **pedrohcgs** `3840e81`: no new commits since last pass.
- **hsantanna88** 3 new commits (`fc66e78`, `2dd5854`, `5a033ab`): biblatex/xelatex tweaks to the `working-paper-format` LaTeX template — internal formatting, not workflow config.
- **mattpocock** 5 new commits: `qa/SKILL.md` (issue breakdown for parallelism) and `github-triage/AGENT-BRIEF.md`+`OUT-OF-SCOPE.md` are GitHub-issue-filing dev workflow — not relevant to our research/econ setup. `grill-me` and `ubiquitous-language` updates touch skills we didn't adopt.

**Reviewed, still on the deferred-candidate list:**
- **chrisblattman** 2 new commits. `6f49db2` is a substantive refresh of the exact skills we flagged as adoption candidates in `chrisblattman/README.md`:
  - **`done` v1.1 → v1.3** — working-notes persistence, `project` flag for a project-root `HANDOFF.md`, `SESSLOG:` cross-references between handoff and session log, session-log pruning (>1,500 lines archived), skip-gate audit
  - **`checkin` v1.3 → v1.4** — hardened Phase 0.5 triage with enforcement contract, explicit fabrication-prevention, `quick`/`tomorrow` skip flags
  - **`triage-inbox` v1.4 → v1.5** — new **Phase 10.5: Student Reply Detection** with batch-confirm (30-day dedup, institutional-domain routing), expanded travel routing with host/property messages
  - **`morning-brief` v1.5 → v1.5** — 4-line edge-case fix only
  - **NEW `post-meeting` v1.0** (248 lines) — meeting transcript → structured summary (decisions, action items by person, 3-5 page detailed notes appendix) → Gmail draft. Needs project `.claude/CLAUDE.md` with team roster + transcripts folder. Directly usable with our Gmail MCP.
  - `6fc7871` is an `apple-mcp` archived-warning doc note (informational only).

  Not yet adopted — these remain deferred pending the config-file work (email-policy, calendar-policy, goals.yaml, triage-config, project-level team rosters) that the whole EA/inbox bundle requires. The `chrisblattman/README.md` "Adoption candidates" section has been refreshed to reflect the current v1.3/v1.4/v1.5 feature sets and the new `post-meeting` skill.

## 2026-03-26 — Update tracked workflows, adopt hsantanna88 v3.0-3.1 peer review system

Pulled all 3 clones forward: pedrohcgs (guide update + template cleanup), mattpocock (grill-me tweak), hsantanna88 (v2.0.3 → v3.1.1, 14 commits).

### hsantanna88 v3.0-3.1 — journal-calibrated peer review

**New agents:**
- `editor.md` — journal editor: desk review with WebSearch novelty verification, referee disposition/pet-peeve selection, FATAL/ADDRESSABLE/TASTE classification, R&R multi-round support
- `methods-referee.md` — econometric methods specialist: identification strategy audit, sanity checks (sign/magnitude/dynamics/consistency), 5-dimension scoring, journal calibration

**New rules:**
- `journal-profiles.md` — 30+ economics journal calibration profiles (AER, ECMA, JPE, QJE, REStud, AEJ:Applied, AEJ:Policy, JHR, JHE, RAND, etc.) with referee pool disposition weights

**Updated agents:**
- `paper-referee.md` — added journal calibration, "what would change my mind" requirement on major comments, R&R mode, blind review notation

**Updated commands:**
- `review-paper.md` — rewritten with 7 modes: default (unchanged), `--peer [journal]` (3-phase editor-orchestrated), `--peer --r2` (R&R), `--stress [journal]` (adversarial), `--methods` (causal audit with early stopping), `--proofread`, `--referee`
- `interview-me.md` — grill mode now provides recommended answers for each question (from mattpocock)

### Skipped
- Pre-analysis plan (`/strategize pap`), dual-language replication, `results_summary.md` handoff, full orchestrator — deferred to separate effort

## 2026-03-18 — Adopt Thariq's skills best practices

Source: [Thariq Shaukat](https://www.thariq.io/) article on how Anthropic uses skills internally.

### create-skill.md rewrite
- Added folder-based skill pattern (SKILL.md hub + companion spoke files)
- Gotchas section now a standard template section for all new skills
- Descriptions reframed as triggers ("Trigger on 'X', 'Y'") not summaries
- Added "don't state the obvious" and "describe goals, not tool calls" principles
- Added guidance on companion scripts, skill composition, on-demand hooks, and skill memory

### All 25 commands — trigger-oriented descriptions
- Every description rewritten from summary style ("Compile a Beamer LaTeX slide deck with pdflatex") to trigger style ("Compile LaTeX slides. Trigger on 'compile', 'build the pdf', 'run pdflatex'.")

### Gotchas sections
- Substantive gotchas added to: compile-latex (5), commit (4), create-lecture (4), review-paper (4)
- Empty `## Gotchas` placeholder added to all other commands for future accumulation

### De-railroading
- commit.md condensed from 7 prescriptive steps with bash code blocks to 5 goal-oriented steps

## 2026-03-16 — Adopt mattpocock patterns

Source: [mattpocock/](mattpocock/) analysis. Adopted 7 patterns into commands.

## 2026-03-15 — Adopt chrisblattman/claudeblattman

Source: [chrisblattman/](chrisblattman/) analysis. Adopted /review-plan.

## 2026-03-14 — Adopt writer-critic and paper-referee agents, rebuild /review-paper

## 2026-03-14 — Adopt hsantanna88 humanizer as always-on rule for .tex files

## 2026-03-13 — Dropbox migration

Moved all Claude Code config to Dropbox with symlinks. See README.md for details.

## 2026-03-12 — Initial baseline

First snapshot of commands, agents, rules, and hooks. See [baseline.md](baseline.md).
