# Adoption candidates

Skills designed here so they can be read and edited before anything lands in `Dropbox (Personal)/Claude/Settings/`. The Status column says which are live; the installed copy is then the source of truth and the file here is the design record.

| Candidate | Gap | Sketch | Status |
|---|---|---|---|
| `/model-build` | Research idea → economic model: primitives, agents, timing, information, equilibrium concept, comparative statics, moment/data mapping | [model-build.md](model-build.md) | **Built 2026-07-27** — `Settings/commands/model-build.md`, 179 lines. Sketch retained as the design record. |
| `/idea-validate` | Is one idea important, feasible, new and finishable? | [idea-validate.md](idea-validate.md) (design) | **Installed 2026-12-21**: [commands/idea-validate.md](commands/idea-validate.md) |
| `/find-setting` | Mechanism or model → the markets that fit it, graded on design traces | — | **Installed 2026-12-21** after two blind tests: [commands/find-setting.md](commands/find-setting.md) |
| `/idea-validate --midway` | Project already under way: continue, test first, pivot, park or stop | [idea-midway.md](idea-midway.md) | **Installed 2026-12-28**, revised after one test on two projects; the revision has not been run |
| `/research-ideation` | Setting, dataset or puzzle → question. Replaces the installed version | — | **Installed 2026-12-21**: [commands/research-ideation.md](commands/research-ideation.md) |
| `/setup-research-project` | Idea worth pursuing → private repository, files brought over, handoff for a new session | — | **Installed 2026-12-28**, not yet run: [commands/setup-research-project.md](commands/setup-research-project.md) |
| `/start` | Sync, job check, outcome, stopping rule, pre-approved queue | — | **Installed 2026-12-21**: [commands/start.md](commands/start.md) |
| `numerical-auditor` (agent) | Independent check of estimation code for errors that give a plausible wrong number. Idea from [compound-science](https://github.com/James-Traina/compound-science); text written around our own numerical rules | — | **Installed 2026-12-29** after one blind test on a Bayesian estimator (five findings, no false positives found); the check of quoted against saved numbers was added afterwards: [agents/numerical-auditor.md](agents/numerical-auditor.md) |
| `prior-art` (workflow) | Leg 3 of `/idea-validate`: per claim, a blind searcher, then a checker that tries to overturn the answer | — | **Installed 2026-12-29** after one test against an earlier search; the reading-depth and version rules were added afterwards and have not been run: [workflows/prior-art.js](workflows/prior-art.js) |
| `/lit-review` | Rebuilt around the PDFs in Zotero: references traced from the papers themselves, findings with page numbers, a search record. Uses [bin/zotpdf.py](bin/zotpdf.py) | — | **Built 2027-01-02, not installed.** Helper tested; the command has not been run: [commands/lit-review.md](commands/lit-review.md) |
| `/catchup`, `/session-log` | Condenser support; `/done` reports against the goal | — | **Installed 2026-12-21**: [commands/](commands/) |

Supporting files: `Settings/references/ideation-filters.md` (read by the three idea skills; personal, so kept out of this repo), [hooks/session-goal.sh](hooks/session-goal.sh) (**not installed**; repeats the `/start` goal with each prompt), [bin/show.sh](bin/show.sh) (**installed 2026-12-21**; opens a WSL file in its Windows application).

Each sketch carries per-step provenance (which upstream or which essay supplies the step), a `create-skill` checklist self-assessment, and an open-design-questions section. Sketch level means: purpose, triggers, mode table, step outline, output shape. Not installable files.

## Design rubric these were scored against

Recorded here because the accept/decline calls in the sibling upstream READMEs cite it by number.

- **R1 — Big picture held under pressure.** Does the source supply a mechanism that keeps the central question in view across a long working session? A source that only adds detail-level rigour scores zero.
- **R2 — Grounded novelty.** Prior-art claims rest on retrieved, identifiable papers, not recall. Rides the hollow-arm contract in `commands/lit-review.md`: *an instruction to a subagent is not a control.*
- **R3 — Is it economics?** Checkable criteria for economic relevance rather than mere empirical correlation.
- **R4 — Finite time.** Data, variation, estimability — a feasibility gate, not an aspiration.
- **R5 — Structural fit.** Feeds `/interview-me` → `/model-build` → `theorist`/`theorist-critic` → `/tdd --estimator`, and reuses `references/design-checklists/structural.md` rather than restating it.

Standing decline criteria (from `../CHANGELOG.md` and `../pedrohcgs/README.md`): over-specificity to someone else's research programme; overlap with an existing skill; wrong toolchain; packaging machinery; introducing a mechanism rather than fixing one; and *"write the departures, not the craft."*

## Before building

Read [`../research-doctrine/`](../research-doctrine/) first. Both sketches are largely assemblies of instructions from that corpus, and the per-step provenance links back into it.

Two things to settle before either is written:

1. **`/model-build` vs `/interview-me` at Steps 1–2** — the overlap is real and flagged in the sketch. If the elicitation half turns into another interview, merge instead of adding.
2. **`/idea-validate --prior-art` vs `/lit-review`** — two skills querying the same indexes will drift. Build here first, then push the shared query layer down if the duplication exceeds the table schema.
