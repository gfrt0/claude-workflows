# Adoption candidates

Skills designed but **not installed**. Nothing under `Dropbox (Personal)/Claude/Settings/` was changed by the pass that produced these; they exist so the design can be read and edited before anything lands.

| Candidate | Gap | Sketch | Status |
|---|---|---|---|
| `/model-build` | Research idea → economic model: primitives, agents, timing, information, equilibrium concept, comparative statics, moment/data mapping | [model-build.md](model-build.md) | **Built 2026-07-27** — `Settings/commands/model-build.md`, 179 lines. Sketch retained as the design record. |
| `/idea-validate` | Has this exact question been answered? Is it an economics question? Is it interesting enough and answerable in finite time? | [idea-validate.md](idea-validate.md) | Sketch only |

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
