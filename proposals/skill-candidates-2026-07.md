# Candidate academic workflow skills — July 2026

**Scope:** idea finding, literature/knowledge management, empirical craft and replication.
**Deliberately out of scope:** paper writing, drafting, revision, refereeing, journal targeting, teaching and slides — already covered by `/review-paper`, `/revise-paper`, `/create-lecture`, `/slide-excellence`, `/teach-from-paper`, `/syllabus` and the `editor` / `paper-referee` / `methods-referee` / `writer-critic` agents.

This is a **proposal document**. No skill files were created. Each candidate is a spec to accept, reject, or merge.

---

## 1. What I did and what I found

**Searched:** the economics advice literature on finding research questions (Varian, Davis, Pischke, Niehaus, Dahis, Shapiro, Cochrane, Hamming) and the imported screening frameworks (FINER, the Heilmeier catechism, Klein's pre-mortem); Hamermesh's replication taxonomy and the Institute for Replication; the AEA Data and Code Availability Policy and the AEA Data Editor's guidance site; the Social Science Data Editors template README; the `AEADataEditor/replication-template` toolkit; Project TIER 4.0; the AEA RCT Registry and OSF preregistration; the specification-curve / multiverse literature; the 2026 *Nature* reproducibility-and-robustness study; Zettelkasten primary and critical sources; Keshav's three-pass reading method; the Zotero Web API's actual annotation capabilities; RePEc NEP and NBER alerting; Anthropic's skill-authoring, subagent, and context-engineering documentation.

**Evidence provenance.** Throughout, I flag which kind of claim is which. **(a) Documented external standard** — AEA policy, the template README's section list, the AEA RCT registration mandate, the Zotero API's capabilities. **(b) Widely-reported practitioner habit** — reading protocols, idea screening, staying-current routines; these have published *advocates* but no enforcement and often no primary account. **(c) My own design judgment** — everything about how a skill should be structured, and the ranking. Two findings deserve emphasis because they cut against over-claiming: there is **no published economist-authored account of maintaining and triaging a research-idea backlog**, and **no published "how I scan for policy variation" protocol**. Skills in those areas formalize folklore. That is a legitimate thing to build — it is not a legitimate thing to cite.

**Inspected:** the whole existing skill library (`~/.claude/commands/`, `agents/`, `rules/`); the `vulnerable-analysis` repo — 96 `.do` files, of which 31 sit at the top level of `code/`, with 5 per-subfolder `00_Master.do` scripts, `set seed` in 8 of them, `code/profile.do` carrying per-author absolute paths, and `exhibits/` mirrored to Overleaf; and the Obsidian vault — 210 notes, 93 `999 References/@CiteKey.md` literature notes, and an `200 Ideas/` folder holding 18 `Research Idea - *.md` notes behind a `Research Ideas Index` with dated scan sections and Active / Paused / Dropped statuses.

**The single most useful finding is in the vault, not on the web.** The idea inventory, the 13-question idea template, the dated "JEP-sourced ideas (May 2026 scan)" habit, and the Paused-because-scooped entries are all *already there, maintained by hand*. Several proposals below automate a habit the user demonstrably already performs rather than introducing a new practice — which, per Anthropic's own anti-shelfware heuristic ("notice what you repeatedly provide"; write skills against demonstrated failures, not anticipated ones), is the best available predictor that they will actually fire.

### Highest conviction, up front

1. **`repro-pack`** — build and audit an AEA-compliant replication package. The standard is external, precise, and checkable; the current repo would fail it today (two hard-coded machine branches in `profile.do`, no repo-level master script, no program-to-output map). The AEA verifies *before acceptance*, and historically about half of papers needed more than one verification round. This is days of work per paper, and it is exactly the boring-procedure-with-a-verification-step shape that agentic skills are best at.
2. **`read-paper`** — three-pass read of one paper into an `@CiteKey` reference note, a claim-shaped permanent note, and a cross-check against the idea inventory. Highest firing frequency of anything proposed. The vault holds 93 reference notes and far fewer permanent notes: the capture step works, the compounding step doesn't.
3. **`idea-triage`** — periodic scoop-check and re-screen of the idea inventory in `200 Ideas/`. The failure mode it prevents is documented in the user's own index: *"Paused 2026-05-20 — scooped by Smull et al. 2023 + Acharya et al. 2024."* Finding that out at a seminar instead of in a quarterly sweep is the expensive version.

Ranked list: `repro-pack` › `read-paper` › `idea-triage` › `robustness-map` › `source-scan` › `stata-craft` (rules file, not a skill) › `field-watch` (close call).

**Seven, not eight.** I had an eighth — `replicate-and-extend` — and folded it into `repro-pack` as a flag rather than pad the list; the reasoning is in §3. Two of the seven are flagged: `field-watch` on shelfware risk, `source-scan` on whether it should just be a mode of `idea-triage`. One of the seven is not a skill at all.

---

## 2. Candidates

### 1. `repro-pack`

> Build, audit, and verify an AEA-standard replication package. Trigger on 'replication package', 'repro pack', 'data availability statement', 'prepare for the data editor', 'openICPSR deposit', 'will this replicate'.

**The problem it solves.** At acceptance the AEA requires a deposit in a trusted repository *before* the paper is accepted, containing a Data Availability Statement, a README documenting software and hardware, expected running time, step-by-step run instructions, an explicit **program-to-output mapping** (which script produces which table and figure), and formal data citations. Restricted data does not exempt you — code is published regardless and provenance must be documented. ([policy](https://www.aeaweb.org/journals/data/data-code-policy), [FAQ](https://www.aeaweb.org/journals/data/faq), [verification workflow](https://aeadataeditor.github.io/aea-de-guidance/reproducibility-checks))

The concrete state of this repo makes the gap vivid. `code/profile.do` branches on `strpos(c(pwd), "DROPBOX (PERSONAL)")` and hard-codes `D:/Dropbox (Personal)/...` for one author and an iCloud path for another; data lives in two sibling repos and a Dropbox tree; 5 of the 96 do-files are `00_Master.do` scripts and there is no master above them; `set seed` appears in 8 of the 96; nothing maps `exhibits/figures/*.pdf` back to the script that produced it. Every one of those is a named, documented cause of verification failure — absolute paths, no single entry point, undocumented versions, missing seeds, hidden manual steps. ([preparing for deposit](https://aeadataeditor.github.io/aea-de-guidance/preparing-for-data-deposit), [Project TIER 4.0 portability and "soup-to-nuts" criteria](https://www.projecttier.org/tier-protocol/protocol-4-0/))

Invoked: whenever a paper approaches submission, and — in audit mode — any time you want to know how far from compliant the project currently is.

**How it differs from the closest existing skill.** `/new-research-project` scaffolds a LaTeX-and-directories skeleton at project *birth* and has no reproducibility semantics at all — no master script, no README template, no data-provenance concept. `/commit` handles git hygiene. `/deep-audit` audits Claude configuration, not research code. Nothing in the library knows what a Data Availability Statement is. There is no overlap; there is a missing stage in the project lifecycle.

**Sketch.**

Two modes, and the audit mode is what keeps it alive:

- `--audit` (default, report-only). Build the dependency graph by grepping every `.do` for outputs (`graph export`, `esttab`/`estout`/`outreg2` writing to `$fig` / `$tab`) and inputs (`use`, `import`, `merge using`), then cross-reference `\includegraphics` / `\input` in `tex/` to find (a) exhibits in the paper with no producing script, (b) scripts producing nothing the paper uses, (c) orphaned exhibits. Flag absolute paths outside `profile.do`, missing `version`, stochastic commands (`bootstrap`, `bsample`, `simulate`, `ri`, `sample`, `runiform`) without a preceding `set seed`, and `ssc install` / user-written commands with no pinned version. Report a compliance table against the template README's section list. Save to `quality_reports/repro_audit_[date].md`.
- `--build`. Emit `replication/run_all.do` in topological order from the graph; fill the Social Science Data Editors template README v1.1 — Overview, Data Availability and Provenance (per source: rights statement, availability summary, access details), Computational Requirements (software, **Controlled Randomness**, memory/runtime/storage), Description of programs, Instructions to Replicators including the **List of tables and programs**, References; draft one data citation per source (SIPP, IPUMS-CPS, O\*NET, HRS/RAND — the redistribution terms differ and matter); and record measured runtime plus machine spec. **GATE** before writing anything into `replication/`.

Structure: a **folder skill**, because the template README and a `run_all.do` header template are genuine companion files and belong behind a pointer rather than inline (progressive disclosure — bundled files cost nothing until read). A command, not a subagent: it writes files and needs the conversation.

Low degrees of freedom by design. Package assembly is a narrow bridge with cliffs, not an open field — the skill should say "emit exactly these sections in this order", not "write a good README".

**Cost/benefit.** `--build` fires perhaps twice a year; `--audit` should fire monthly and at every co-author handoff, and audit mode is what stops the skill going stale between papers. Payoff per `--build` fire is measured in days. Risk: the dependency graph will be imperfect on a codebase this heterogeneous — mitigate by making the audit report explicitly list "could not attribute" exhibits rather than guessing. Second risk: writing a README that *looks* compliant but contains fabricated data-provenance claims. The data-citation step must read the actual source terms, not recall them.

**Sources.** [AEA Data and Code Availability Policy](https://www.aeaweb.org/journals/data/data-code-policy) · [AEA data FAQ](https://www.aeaweb.org/journals/data/faq) · [AEA Data Editor guidance](https://aeadataeditor.github.io/) and [reproducibility checks](https://aeadataeditor.github.io/aea-de-guidance/reproducibility-checks) · [template README v1.1](https://social-science-data-editors.github.io/template_README/template-README.html) and [endorsers](https://social-science-data-editors.github.io/template_README/Endorsers.html) (AEA, ReStud, EJ, CJE) · [AEADataEditor/replication-template](https://github.com/AEADataEditor/replication-template) (the `run_all` convention, `code-check.xlsx`, Stata PII scanning, linting) · [Project TIER Protocol 4.0](https://www.projecttier.org/tier-protocol/protocol-4-0/) · [Vilhuber, "Reproducibility from Day 1"](https://larsvilhuber.github.io/day1-tutorial/) · [AEA Data Editor annual report 2025](https://www.aeaweb.org/articles?id=10.1257/pandp.115.944) · [Econometric Society package rules](https://www.econometricsociety.org/publications/es-data-editor-website/package).

---

### 2. `read-paper`

> Read one paper in three passes and land it in the vault as a reference note, a claim note, and an idea cross-check. Trigger on 'read this paper', 'take notes on', 'add this to the vault', 'what does this paper actually claim'.

**The problem it solves.** The vault has 93 `@CiteKey` reference notes in `999 References/` but only a minority have a companion permanent note in `101 Methods/` or `102 Applications/` (`@Bassi2025` → `[[Formateur's Advantage (Bassi 2025)]]` is the pattern when it works). Capture is solved — the Zotero Integration template pulls metadata and highlights automatically. What dies is the step after: turning the highlights into a *claim* you can later disagree with, and connecting it to what you already believe. That step is skipped because it is effortful and unstructured, and its absence is exactly what makes a Zettelkasten degenerate into a citation dump. The standing critique of the method is not that it doesn't work but that link-tending becomes the hobby and nothing gets produced — the diagnostic being that Luhmann used the box to publish.

Invoked: during a reading session, once per paper worth more than a pass-1 skim.

**How it differs from the closest existing skill.** `/lit-review` is breadth-first discovery — many papers, a synthesis report in `quality_reports/`, and it never touches the vault. `/obsidian-vault` is CRUD mechanics — it knows wikilinks and frontmatter but has no reading protocol, no Zotero awareness, and no opinion about what a note should contain. `read-paper` is depth on one paper plus the Zotero→vault handoff, and it owns one step neither has: the cross-check against `200 Ideas/`.

**Sketch.**

1. Resolve the input (PDF path, DOI, title, or Zotero key) against Zotero via MCP; get metadata and the Better BibTeX cite key. If a `999 References/@Key.md` already exists, this is an update, not a create.
2. **Pass 1** (Keshav): title, abstract, section headings, conclusions, references. Output one paragraph: what it claims, and a keep/drop verdict. Stop here on a drop — this is the common case and must be cheap.
3. **Pass 2**: figures, tables, identification strategy, sample, and the claim–evidence map. For empirical work the fields worth forcing are the synthesis-matrix columns: data and sample, identification strategy, outcome definition, effect size, and what would break it.
4. **Pass 3**, only on `--deep`: reconstruct the argument, surface the assumptions the authors did not state, and list what you would have to believe.
5. Write or patch `999 References/@Key.md` in the existing house shape (timestamp, `Status: #reference`, full citation line, a three-to-four-sentence distillation, link to the permanent note).
6. Create the permanent note in `101 Methods/` or `102 Applications/`, titled as a *claim*, not a summary, with the existing `<Short Title> (<Author> <Year>)` convention; link it into the relevant index/MOC so it is not an orphan.
7. **Cross-check `200 Ideas/`.** Does this paper support, threaten, or scoop a live idea? If so, patch that idea note. This is the compounding step and the reason the skill exists.

Command, not subagent — it writes to the vault and the user wants to see and steer the claim before it is committed. Passes 2 and 3 could be delegated to a read-only subagent for a long paper, since exploration output (page-by-page reading) is exactly what you want isolated from the main window.

**One design constraint worth writing into the skill.** The Zotero *Web* API exposes annotations as library-level items (`?itemType=annotation`, incremental via `?since=` and `Last-Modified-Version`) — you cannot fetch children of an attachment, image/area annotations return position data only, and there is no endpoint to *create* annotations. So highlight retrieval should prefer what the Obsidian Zotero Integration plugin has already written into the vault, and treat the Web API as metadata-and-fallback. Getting this wrong is a guaranteed first-run failure.

**Cost/benefit.** The highest-frequency candidate here — potentially several times a week. That is also its risk: if a routine read costs several minutes of agent time it will be bypassed. Default must be pass 1 + pass 2 only, with pass 3 opt-in, and pass 1 must be able to terminate the whole thing in one turn. Second risk: it writes a bland summary rather than a claim. The completion criterion for step 6 should be checkable — *the note title is a sentence you could be wrong about* — not "write a good note".

**Sources.** [Keshav, "How to Read a Paper", SIGCOMM CCR 37(3), 2007](http://ccr.sigcomm.org/online/files/p83-keshavA.pdf) · [Ahrens's fleeting/literature/permanent taxonomy, as read by zettelkasten.de](https://zettelkasten.de/posts/concepts-sohnke-ahrens-explained/) (the user's library already holds `@ahrensHowTakeSmart`) · [Doto, "Tensions Between Zettelkasten & the Productivity Scene"](https://writing.bobdoto.computer/tensions-between-zettelkasten-and-the-productivity-scene/) and [the forum's own apostasy thread](https://forum.zettelkasten.de/discussion/1069/zettelkasten-as-a-coping-mechanism-or-why-i-abdicate-the-zettelkasten-method) for why the output test matters · [Newport's research-bible forcing function](https://calnewport.com/monday-master-class-the-most-important-paper-research-advice-youve-never-heard/) · [synthesis matrix](https://libguides.williams.edu/literature-review/synthesis-matrix) · [Zotero annotations are in the database](https://www.zotero.org/support/kb/annotations_in_database) and [what the Web API can actually return](https://forums.zotero.org/discussion/105207/access-pdf-annotations-via-zotero-web-api) · [obsidian-zotero-integration](https://github.com/mgmeyers/obsidian-zotero-integration).

---

### 3. `idea-triage`

> Re-screen the research-idea inventory: scoop-check every live idea, apply kill criteria, update statuses. Trigger on 'triage my ideas', 'has anyone done this yet', 'scoop check', 'review the idea list', 'which ideas are still alive'.

**The problem it solves.** `200 Ideas/` holds 18 idea notes and an index that already distinguishes Active, Paused, and Dropped, with dated reasons — *"Paused 2026-05-20 — scooped by Smull et al. 2023 + Acharya et al. 2024"*, *"Dropped — too cookie-cutter (no policy/welfare urgency beyond model application)"*. The inventory is real and maintained. Its decay mode is silent: an idea you have been carrying for eighteen months gets published by someone else, or the data access you assumed evaporates, and you find out at a seminar. Re-searching every one of them by hand against new literature is precisely the tedious, parallelisable, high-fan-out work that a fresh-context subagent fleet does well and a human does once and then never again.

Invoked: quarterly, before a job-market or grant push, or after a long stretch away from the pipeline.

**How it differs from the closest existing skill.** `/research-ideation` *generates* questions from a topic you supply, one-shot, into `quality_reports/`; it has no memory of the inventory and its output is new ideas. `idea-triage` operates on existing state, its primary output is **kills and status changes**, and it writes back into the vault. `/lit-review` searches one topic at a time; here the unit is the portfolio. The one thing it should borrow wholesale from `/research-ideation` is the "too clean" prior-art reflex, and from `/lit-review` the hollow-arm gate.

**Sketch.**

1. Read `Research Ideas Index` and every `#researchidea` note; extract each idea's question (i), contribution claim (iii), and data plan (viii) from the existing 13-question template.
2. For each **Active** idea, dispatch a subagent whose task is a grounded literature sweep since the idea note's timestamp, returning: papers found, with verifiable identifiers, and a verdict in {scooped, partially scooped, still open, needs reframing}. Fan-out is the point — this is orchestrator-workers, where the win is more total context, not cleverer prompting. Hard-wire `/lit-review`'s grounded-vs-hollow classification: a worker that ran no searches and returned no DOIs has not established that an idea is safe *or* dead.
3. Apply explicit, **named** kill criteria to survivors and say which one bites. Use the published screens rather than inventing a rubric: Dahis's **impossible triad** (interesting, new, feasible — most ideas satisfy at most two, and *which* two tells you why it is still sitting in the inventory); the Heilmeier catechism's Q4, "who cares — if successful, what difference will it make"; FINER's feasibility and novelty limbs; Cochrane's one-central-contribution test; and Shapiro's **aspirational introduction** — if the intro you *aspire* to write is not exciting, the idea is dead now rather than in two years. Niehaus's ordering rule makes these bite: test the fatal weakness first, so that a project that is going to fail fails fast.
4. Flag ideas whose (viii) data or (xiii) challenges sections are empty — those were never really screened, whatever their status says.
5. Propose status changes and a dated scan section for the index in the existing format. **GATE** — report-only by default; write to the vault only on explicit confirmation.

Command driving subagents. Report-only default is non-negotiable: a false "scooped" verdict that silently pauses a good idea is the worst outcome this skill can produce, and it is the outcome a confidently-hallucinating literature sweep generates.

**Cost/benefit.** Fires maybe four times a year, so it must justify itself on per-fire value rather than frequency. It does: one caught scoop, or one idea killed six months earlier than it otherwise would have been, pays for the whole thing. Multi-agent fan-out is expensive in tokens — roughly an order of magnitude over a chat turn — which is another reason for a quarterly cadence rather than a weekly one. Honest risk: if the sweeps are mediocre the verdicts are noise, and noisy verdicts get ignored, and then it is shelfware. The mitigation is that every verdict must carry its evidence, so a bad one is visibly bad.

**The strongest argument against building this** is worth stating plainly, because it comes from the best generation-focused source in the genre. Niehaus does *not* advocate an idea list at all: his prescription is fast advisor feedback and fast failure, on the view that roughly one in five serious ideas warrants completion and the binding constraint is throughput, not storage. On that view a curated inventory is a way of not-killing things. The counter — and the reason I still rank this third — is that the inventory already exists and is already being maintained by hand; the choice is not between inventory and flow but between a triaged inventory and an untriaged one. Note also that this is a **(b)/(c)** proposal: no economist has published an account of how to triage a research backlog, so the workflow is a formalization of folklore, not an implementation of a standard.

**Sources.** The practice is the user's own, documented in `200 Ideas/Research Ideas Index.md`. Screening frameworks: [Dahis, "Advice for Academic Research" (2021)](https://www.ricardodahis.com/papers/Dahis_Advice_Research.pdf) — the impossible triad and "kill it as quickly as possible" · [Heilmeier Catechism (DARPA)](https://www.darpa.mil/about/heilmeier-catechism) · [FINER criteria, via Farrugia et al., *Can J Surg* 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC3140151/) (origin: Hulley et al., *Designing Clinical Research*) · [Shapiro, "Four Steps to an Applied Micro Paper"](https://scholar.harvard.edu/files/shapiro/files/foursteps.pdf) — the aspirational introduction · [Cochrane, "Writing Tips for PhD Students"](https://economics.rice.edu/sites/g/files/bxs4046/files/inline-files/Cochrane%202005%20Writing%20Tips.pdf) · [Niehaus, "Doing research"](https://medium.com/@paul.niehaus/doing-research-18cb310529e0) — buffers, one-in-five, fail fast, and the case against inventories · [Klein, "Performing a Project Premortem", *HBR* 2007](https://hbr.org/2007/09/performing-a-project-premortem) · [Pischke, "How to get started on research in economics?"](https://econ.lse.ac.uk/staff/spischke/phds/How%20to%20start.pdf) and [Davis, "Ph.D. Thesis Research: Where Do I Start?"](http://www.columbia.edu/~drd28/Thesis%20Research.pdf). Mechanics: [Anthropic on orchestrator-workers and when multi-agent pays](https://www.anthropic.com/engineering/multi-agent-research-system) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents).

---

### 4. `robustness-map`

> Enumerate the researcher degrees of freedom in an estimation script, then run and plot the specification curve. Trigger on 'robustness', 'specification curve', 'how sensitive is this', 'what if I change the sample', 'multiverse'.

**The problem it solves.** Robustness in practice means picking a handful of alternative specifications *after* seeing the main result — which is both the weakest form of the exercise and the one a referee will probe. The defensible choice set in this project is large and mostly implicit in the `.do` files: which disability definition, which sample window, whether to use `occ1990dd_18` or a raw code, weighting, clustering level, control sets, functional form. Nobody has enumerated it, so "why this sample?" gets answered by reconstruction. The literature on this is unambiguous that the choice set matters: the p-value distribution in top economics journals is two-humped around conventional thresholds, and DID and IV are the worst offenders.

Invoked: before circulating a draft, and when a referee asks for robustness.

**How it differs from the closest existing skill.** `methods-referee` critiques a manuscript read-only and cannot touch code. `/refactor-estimation` improves the code's structure and says nothing about the specification space. `/tdd --estimator` validates that an estimator recovers known parameters — a correctness question, not a sensitivity one. `robustness-map` is the only one that *generates and runs* a grid and produces an exhibit from it.

**Sketch.**

1. Read the target `.do` and extract every choice point — `if` sample conditions, control lists, `[aw=]`/`[pw=]`, `vce(cluster ...)`, time windows, variable-definition branches — and present them as a decision table with the current default marked.
2. **GATE.** The user marks each alternative as *defensible*, *wrong*, or *the preferred spec*. This is the judgement step and must not be automated; a specification curve over indefensible specs is noise dressed as rigour. Refuse to proceed if the grid exceeds a few hundred cells without narrowing.
3. Generate a loop-over-specifications `.do` that writes estimate, SE, N, and the full choice vector to a long file — with `set seed` and `version`, since this output is going into the replication package.
4. Plot the curve sorted by point estimate, preferred specification highlighted, with the choice vector shown underneath in the conventional layout.
5. Report the share of defensible specs sharing the main sign and significance, and — the part that is actually informative — **which single choice moves the estimate most**.

Command with a companion `.do` template. High degrees of freedom in step 1 (reading arbitrary Stata is an open field), very low in steps 3–5 (emit exactly this loop, this file format, this plot).

**Cost/benefit.** Fires a few times per paper. The honest risk is that it encourages specification-curve theatre: running 500 specs is not a substitute for defending one. The gate in step 2 and the "which choice moves it most" output are what keep it diagnostic rather than decorative. Secondary benefit worth noting: the enumerated decision table is itself a good pre-specification artefact, and it feeds `repro-pack`.

**Sources.** [Simonsohn, Simmons & Nelson, "Specification curve analysis", *Nature Human Behaviour* 4, 2020](https://www.nature.com/articles/s41562-020-0912-z) · Steegen, Tuerlinckx, Gelman & Vanpaemel, "Increasing Transparency Through a Multiverse Analysis", *PPS* 11(5), 2016 · [Young & Holsteen, "Model Uncertainty and Robustness", *SMR* 46(1), 2017](https://journals.sagepub.com/doi/10.1177/0049124115610347) · [Brodeur et al., "Star Wars: The Empirics Strike Back", *AEJ:Applied* 8(1), 2016](https://www.aeaweb.org/articles?id=10.1257/app.20150044) and [Brodeur, Cook & Heyes, "Methods Matter", *AER* 110(11), 2020](https://www.aeaweb.org/articles?id=10.1257/aer.20190687) · [Brodeur, Mikola, Cook et al., *Nature* 652, 2026](https://www.nature.com/articles/s41586-026-10251-x) — 72% of significant estimates survive robustness reanalysis, so the base rate is neither reassuring nor catastrophic · Stata tooling to wrap rather than reinvent: [`speccurve`](https://github.com/martin-andresen/speccurve), [`specurve`](https://github.com/hhsievertsen/speccurve).

---

### 5. `source-scan`

> Mine one designated source — a journal issue, handbook, policy document, or data release — for research ideas, deduped against the existing inventory. Trigger on 'scan this issue for ideas', 'mine this for research questions', 'what's in here worth working on'.

**The problem it solves.** A third of the current idea inventory came from exactly this move, done by hand: the index carries a *"JEP-Sourced Ideas (May 2026 scan)"* heading and a *"Structural-IO Dynamic Games / Enshittification (May 2026 scan)"* heading. Generating ideas *from a supplied corpus* is a different task from generating them from a topic: the binding constraint is exhaustive coverage of the source and honest deduplication against what you already have, not creativity. Survey articles are unusually productive here because their job is to state open questions, and because authors routinely name the data they wish existed.

Invoked: when a JEP or *Journal of Economic Literature* issue lands, when a handbook or major review appears in your field, when a new administrative dataset or linked file is released.

**How it differs from the closest existing skill.** `/research-ideation` takes a *topic* and outputs *questions in a report*. `source-scan` takes a *document or feed* and outputs *populated idea notes in the vault*, using the existing 13-question template, deduped against the notes already there. Different input type, different output artefact, different success criterion (coverage rather than novelty). It is a sibling of `/research-ideation`, and it should call it for the generation step rather than reimplementing it.

**Sketch.**

1. Ingest the source — WebFetch a table of contents, read a PDF, pull a data-release announcement.
2. For each item extract three things: the open question the authors explicitly flag, the data they used, and the data they say they wished they had. The third is the highest-yield field and the one a human skim misses.
3. Score against **revealed** preferences, not stated ones: read the existing idea notes to infer what actually gets written up (dynamic games, IO, energy and telecoms, administrative panels, LLM-assisted data construction) and rank fit. This is the step that stops the output being a generic list.
4. Dedupe against `200 Ideas/` — and against the Dropped entries too, since re-proposing something already killed is worse than proposing nothing.
5. Draft notes for survivors against the 13-question template, leaving (viii) data and (xiii) challenges explicitly blank-with-questions rather than confabulated. **GATE** before writing.

Command; the per-item extraction fans out to subagents when the source is a whole issue.

**Cost/benefit.** Fires a handful of times a year — but it is the documented origin of a large fraction of the current pipeline, which is unusually strong evidence for a candidate. **This is a close call against merging into `idea-triage`**: both operate on `200 Ideas/`, both dedupe, both gate before writing. I keep them separate because the leading verb differs — scan a source versus prune a portfolio — and because merging them would produce one skill with two jobs, which is the split criterion in `/create-skill`'s own craft notes. If you would rather carry one skill than two, merge them and take `--scan <source>` as a flag.

There is a real tension in the design worth naming. Varian's rule is *look for ideas in the world, not in the journals*, and read the literature later rather than sooner so you are neither discouraged nor anchored. A journal-issue scanner is the opposite move by construction. The defence is that step 2's third field — the data the authors wished they had — is a pointer at the world rather than at the conversation, and that survey articles are the one genre whose explicit job is to state what is unresolved. Worth keeping the non-journal sources (data releases, regulatory documents, trade press) as first-class inputs rather than an afterthought, precisely to keep Varian's objection answered.

**Sources.** The practice is the user's own (`Research Ideas Index.md`, May 2026 scan headings) — a **(b)/(c)** proposal, since no published protocol for source-scanning exists. Supporting: [Varian, "How to Build an Economic Model in Your Spare Time"](https://people.ischool.berkeley.edu/~hal/Papers/how.pdf) · [Niehaus on maintaining a "research opportunities" buffer — datasets, natural experiments, collaborators — as a deliberate habit](https://medium.com/@paul.niehaus/doing-research-18cb310529e0) · [Keshav's pass-1-driven literature survey routine](http://ccr.sigcomm.org/online/files/p83-keshavA.pdf) (start from a survey, pass-1 the references, follow shared citations) · [RePEc NEP as a curated source feed](https://nep.repec.org/).

---

### 6. `stata-craft` — a rules file, not a skill

> Ambient Stata conventions for this project family. Not invoked; always loaded.

**The problem it solves.** `~/.claude/rules/` holds `julia-general`, `julia-performance`, `python-performance`, `latex-general`, `journal-profiles`, `summary-parity` — and nothing for Stata, which is the language essentially all of this project's analysis is written in. The conventions get re-derived every session from `CLAUDE.md` prose, and they are the kind that must hold on *every* edit rather than at an invocation point: source `code/profile.do` first, never hard-code a path, save exhibits once to `$fig`/`$tab` because the GitHub Action mirrors them to Overleaf, use `occ1990dd_18`, no causal language without justification.

**Why a rules file beats a skill or a command.** These are constraints, not a workflow. A skill has to be triggered and can be forgotten; a rules file is ambient and applies to an edit the user never announced. The cost model is explicit in Anthropic's guidance: memory-style content is injected every turn, so it must be unconditionally relevant — which these are, for any Stata edit in this project family. Conversely nothing here has a natural trigger phrase, so packaging it as a skill would mean paying description context load for something that would rarely fire deliberately.

**Sketch of contents.** Path discipline and the `profile.do` global table. `version 18` at the top; `set seed` before anything stochastic — currently 8 of the 96 do-files have one, and the AEA template README has a dedicated *Controlled Randomness* section for exactly this. Pinning user-written commands. `esttab`/`estout` table conventions matching what is already in `exhibits/tables`. Variable labelling and figure-note conventions (with a pointer to the existing "no opinions in figures" memory). The WSL gotcha already encoded in `profile.do` — Stata launched from WSL lowercases `c(pwd)` — stated once so it stops being rediscovered. Roughly 40–60 lines; anything longer belongs in a skill.

**Cost/benefit.** The cheapest item on this list and the one with the lowest shelfware risk, because it cannot be forgotten. Also the smallest upside per fire — it prevents a class of small recurring errors rather than saving days. Include it because it is a conspicuous hole, and because `repro-pack --audit` will keep flagging seed and path violations forever unless something upstream stops creating them.

**Sources.** [Anthropic on CLAUDE.md / memory versus skills versus subagents](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) · [Skills in Claude Code](https://code.claude.com/docs/en/skills) · the AEA template README's [Controlled Randomness section](https://social-science-data-editors.github.io/template_README/template-README.html) · the repo's own `CLAUDE.md` and `code/profile.do`.

---

### 7. `field-watch` — close call

> Sweep new working papers and score them against your live projects and idea inventory. Trigger on 'what's new in the field', 'anything I should know about', 'field watch'.

**The problem it solves.** Staying current is either a firehose you stop reading or nothing at all. The filter that matters is personal and is the one no feed can apply: does this paper change what I am doing? RePEc NEP already solves the *curation* half — 90+ subject reports, each edited by a human who selects from the 500–1,000 new papers added per week — and NBER's weekly list can be filtered by program. What neither does is tell you that a new paper threatens the identification in your third project or scoops idea #17.

Invoked weekly, or driven by `/loop`.

**How it differs from the closest existing skill.** `/lit-review` is on-demand, topic-specified, and backward-looking — you already know what you are looking for. `/catchup` reports repo activity. `field-watch` is forward surveillance with a standing personal profile, and its output unit is not a paper summary but *what this changes for you*.

**Sketch.**

1. Build a standing interest profile from the active project set (repo `CLAUDE.md` files, the `200 Ideas/` actives) and cache it in a companion file; refresh on demand rather than every run.
2. Pull the last N days from two or three NEP subject reports, NBER new working papers filtered by program, and optionally OpenAlex by concept (open, no key, scriptable — the right substrate for a scheduled pull).
3. Score against the profile; keep ~10.
4. For each keeper, state *which* project or idea it touches and what it changes: cite it, it threatens identification, or steal the method. A keeper with no such statement gets dropped rather than reported.
5. Append to a running `Field Watch YYYY-MM` note in the vault.

Subagent for the fetch-and-score fan-out; a thin command as driver.

**Cost/benefit.** **This is the flagged close call and the highest shelfware risk on the list.** It fires weekly if it is good and never again if it is not, and the difference is entirely step 4 — an RSS reader already does steps 1–3, so if the "what this changes for you" judgement is weak the skill has no reason to exist. Two things argue for building it anyway: NEP's human curation means the input is already filtered by a person, which sharply reduces the hallucination surface; and it is the only proposal here that compounds passively rather than requiring the user to remember it. Two things argue against: `/loop` plus a plain prompt gets you most of the way, and a weekly cadence that produces one useful hit a month will get muted. **Build it last, and only after `read-paper` has proved the vault-writing plumbing.**

**Sources.** [RePEc NEP](https://nep.repec.org/) and its [subject report list](https://ideas.repec.org/n/) · [RePEc on following new literature](https://blog.repec.org/2016/10/17/how-to-follow-new-economics-literature-with-repec/) · [an evaluation of NEP as a human-mediated current-awareness service](https://arxiv.org/pdf/1503.01082) · [NBER subscriptions by program](https://www.nber.org/subscribe) · [OpenAlex API](https://docs.openalex.org/) · [Aaron Tay on citation-chasing tools](http://musingsaboutlibrarianship.blogspot.com/2024/06/all-about-citation-chasing-and-tools.html).

---

## 3. What I deliberately did not propose, and why

**`kill-my-idea` / an idea pre-mortem skill.** The obvious next idea-finding candidate, and it is already covered twice over: `/council --type decision` dispatches skeptic, pre-mortem, and budget-hawk critics with fresh-context synthesis, and `/interview-me` walks a plan's decision tree one question at a time. Adding a third entry point to the same activity would cost description context load and split the user's habit across three commands. If the idea-screening prompt needs sharpening, sharpen `/council`'s decision panel.

**`pre-analysis-plan`.** I looked hard at this and rejected it. The AEA mandate covers **field experiments only** — "all work involving field experiments must be registered prior to submission" — and lab experiments are explicitly exempt. No major economics journal requires pre-registration for observational work, Registered Reports have thin economics uptake (essentially *JDE* and *Experimental Economics*), and OSF itself concedes that standards for preregistering analyses of existing data do not yet exist. For SIPP/HRS/CPS work a PAP would be ceremony, and Olken's own *JEP* treatment is candid about the costs. The genuinely useful residue — writing down the specification space *before* looking — is better delivered as step 1 of `robustness-map`, where it costs nothing extra.
([AEA RCT registry policy](https://www.aeaweb.org/journals/policies/rct-registry) · [registry](https://www.socialscienceregistry.org/) · [OSF prereg](https://www.cos.io/initiatives/prereg) · [Olken, *JEP* 29(3), 2015](https://www.aeaweb.org/articles?id=10.1257/jep.29.3.61) · [Christensen & Miguel, *JEL* 56(3), 2018](https://pubs.aeaweb.org/doi/10.1257/jel.20171350))

**`vault-gardening`** — orphan detection, near-duplicate merging, latent-link discovery. Tempting, and it is the classic Zettelkasten maintenance chore. Rejected at current scale: 210 notes is small enough that the payoff is aesthetic, and the critique literature is direct that link-tending becomes a substitute for writing. Revisit past ~1000 notes. The one piece worth keeping is the no-orphan check, which I folded into `read-paper` step 6.

**`zotero-hygiene`.** There is a real mess — `999 References/` contains `My Library (LAPTOP-565I4EBP's conflicted copy 2025-01-13).bib` and a second conflicted copy from April, alongside the live `My Library.bib`, plus a stray second `References/` folder. That is a genuine problem and it should be fixed. It is not a *skill*: it is a one-off cleanup, and `/validate-bib` already covers the recurring citation-integrity half. Building a skill for a task you will do once is the definition of shelfware.

**`natural-experiment-scan` as a standalone.** I considered a skill that sweeps policy changes, court rulings, and statutory variation looking for identification opportunities. The useful half is folded into `source-scan` (data releases and survey-flagged open questions). Standalone policy-shock scanning is rejected on a specific failure mode: without an authoritative legislative or regulatory feed to query, it is the single easiest place for a model to produce fluent, plausible, entirely fictional policy changes with dates. A research idea built on a hallucinated reform is worse than no idea.

Note also what the search turned up — or rather didn't. Rosenzweig & Wolpin's *JEL* survey gives a citable **typology** of the variation people hunt for, and Angrist & Krueger's "search for identification" gives the framing, but no economist appears to have published their actual scanning routine: no watchlist of policy trackers, court dockets, statistical-agency release calendars, or FOIA pipelines. Everyone does it; nobody writes it down. That is genuinely an argument *for* building something here eventually — but it means any such skill is pure design judgment with no standard to implement, and it should wait until a structured feed is identified to anchor it. Revisit then.
([Rosenzweig & Wolpin, *JEL* 38(4), 2000](https://www.aeaweb.org/articles?id=10.1257/jel.38.4.827) · Angrist & Krueger, "Instrumental Variables and the Search for Identification", *JEP* 15(4), 2001)

**`data-provenance` / codebook generation.** Useful, but it belongs in the sibling repos where cleaning actually lives (`vulnerable-employment-data`, `vulnerable`), and the parts that matter for this repo are already `repro-pack`'s Data Availability and Provenance step. Proposing both would duplicate meaning across two skills, which is the maintenance failure mode.

**A `replicate-and-extend` skill.** This was the strongest candidate I rejected, and it is the one most likely to be worth reversing. The practice is well documented: Hamermesh's *CJE* taxonomy separates **pure replication** (same data, checking the arithmetic) from **scientific replication** (same question, different population, period, or data) — and it is scientific replication that turns into a paper. He also documents how rare it is, which is exactly what makes it an under-exploited idea supply. The Institute for Replication has run ~40 Replication Games since 2023 across 250+ papers, so frontier papers plus their packages are now easy to come by, and the mass-reproducibility study found coding errors in ~25% of studies examined — each of which is a potential comment or follow-up.

I left it out as a *separate* proposal for a structural reason, not a substantive one: it is two-thirds `repro-pack` machinery pointed at someone else's code, plus one-third `idea-triage` judgement about whether the discrepancy you found is publishable. Building it standalone would triplicate the dependency-graph logic across three skills, which is the duplication failure mode. **Recommendation: add it as `repro-pack --replicate <package>` once `repro-pack` exists** — download the deposit, run it, diff against the published exhibits, and hand any discrepancy to the idea-screening criteria. That is one flag, not an eighth skill.
([Hamermesh, "Viewpoint: Replication in economics", *CJE* 40(3), 2007](https://www.nber.org/papers/w13026) · [Institute for Replication](https://www.i4replication.org/) · [Brodeur, Mikola, Cook et al., IZA DP 16912 / *Nature* 652, 2026](https://www.iza.org/publications/dp/16912/))

**Anything in writing, revision, refereeing, journal targeting, or teaching** — excluded by instruction, and the existing coverage there is genuinely deep.

---

## 4. Build order

`stata-craft` (an hour, ambient, stops the bleeding) → `repro-pack --audit` (the audit half alone is worth the build) → `read-paper` → `idea-triage` → `robustness-map` → `repro-pack --build` → `source-scan` → `field-watch`, and only build `field-watch` if the ones before it stick.

Anthropic's own anti-shelfware prescription applies to every one of these: before writing the skill, run the task **without** it, write down the specific failures, and build three eval scenarios from them. A skill written against an anticipated need rather than an observed failure is a prediction, and most predictions are wrong.
