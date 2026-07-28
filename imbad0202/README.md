# imbad0202/academic-research-skills analysis

## Source

[`imbad0202/academic-research-skills`](https://github.com/imbad0202/academic-research-skills) (ARS), Cheng-I Wu, CC BY-NC 4.0 — "research → write → review → revise → finalize." Field-agnostic academic pipeline, four skills, 39 agents, suite version 3.19.0.

**Upstream pinned at HEAD `c816334` (reviewed 2026-07-27).**

The most heavily engineered repo in our corpus and the only one with a real test suite, CI gates, JSON schemas, and an eval harness. It is also the only one that **measures its own failure rates** before shipping a mitigation.

## Relationship to the other upstreams

`scdenney` cites it as a source (`SOURCES.md` credits ARS for the `citation-check` / `fact-check` / `literature-review` / `figures` / `tables` patterns), so some of what we see in `scdenney` is ARS at one remove. Against our surface: `deep-research` ≈ `/lit-review` + `/research-ideation`; `academic-paper-reviewer` ≈ `/review-paper` + `editor`.

## Scale

- 1216 tracked files; 4 skills (`deep-research`, `academic-paper`, `academic-paper-reviewer`, `academic-pipeline`), 39 agents, 16 `/ars-*` commands
- 22 GitHub Actions workflows; ~967 tests; `evals/gold/` and `evals/heldout/` eval sets
- `docs/design/` — ~40 dated design specs, each tracing a mechanism to an external paper
- Five README translations; marketplace-packaged

## Most useful patterns

- **`research_question_agent` — FINER, scored.** Feasible / Interesting / Novel / Ethical / Relevant, each 1–5 with written justification, threshold **average ≥ 3.0 and no single criterion below 2**, and a rejected-candidates table showing why each alternative lost. Output includes explicit `IN SCOPE` / `OUT OF SCOPE` / `ASSUMPTIONS` blocks. This is the closest thing in the whole corpus to a runnable idea-validation gate. Its quality criteria are worth quoting: the RQ *"must imply a methodology (if no method comes to mind, the question is too vague)"*.
- **Socratic mode as a *branch*, not a separate skill.** Same FINER dimensions, but converted into 2–3 guiding questions per dimension and used to help the user derive the RQ rather than to score one. Candidate RQs are **withheld** until the user fails to converge after 5+ rounds. The mode emits a condensed *RQ Summary* that the full mode can consume, skipping its first two steps.
- **Search-bounded novelty claims (#548).** Absolute priority language ("first study to…") is **defaulted to a bounded form** filled from the recorded search strategy and a `last_searched_at` timestamp; the verification phase classifies a novelty claim as `SUPPORTED_WITHIN_SEARCH` or `UNRESOLVED`, **never "globally verified."** The bounding qualifier travels as a protected-hedge comment so downstream agents cannot strip it. This is the correct epistemics for a novelty check and we have nothing like it.
- **Claim-strength ladder + deterministic token conservation (#569/#570).** An ordered epistemic scale — *is consistent with < associated with < predicts < causes* — whose invariant is "no silent move, either direction, without an authorizing revision item", paired with a stdlib checker that verifies numeric, citation, and protected-term tokens survive a revision unchanged. Notably, rather than cite an older study, they **measured the current model's own baseline first**: 2/8 claim-strength drift under pressure.
- **Phase-boundary fences.** Each agent is told which phase it owns, forbidden from producing downstream deliverable types "even if you can see the end-goal", and told to return control with a recommendation instead. Enforcement is a prompt fence *plus* a deterministic PreToolUse write-scope guard — and the docs are explicit that the fence alone is not the control.
- **Advisory-first discipline.** Nearly every mechanism ships as advisory with an opt-in strict mode, and absence of the policy key means advisory. Defaults stay byte-equivalent to the prior release.

## What to skip

- **Essentially all of the machinery.** Schemas, migration scripts, `terminal_policies`, policy hashes, `sha256` content locks, 22 CI workflows, the Material Passport, the cross-model handoff envelope. This is a distributed public product with backwards-compatibility obligations; we are one user with no installed base. Adopting the mechanism would be the archetypal "introducing a mechanism vs fixing one."
- **The 39-agent, 5-reviewer panel architecture** — overlaps `/review-paper` + `editor` + `paper-referee` + `methods-referee` at far greater weight.
- **The pipeline orchestrator and its 6 stages with mandatory integrity checkpoints** — we deliberately keep skills standalone.
- **Model tiering, cross-model verification, calibration modes** — deferred items on our own list, but their implementation is inseparable from the env-var/policy layer.
- **`deep-research`'s 13-agent team** — overlaps `/lit-review --deep`.

## Adoption candidates

| Pattern | Serves | Would land in |
|---|---|---|
| FINER scored with a threshold + rejected-candidates table + scope block | R3, R4 | `candidates/idea-validate.md` — the core scoring step |
| "Must imply a methodology, else too vague" | R4 | `candidates/idea-validate.md` feasibility gate |
| Search-bounded novelty: `SUPPORTED_WITHIN_SEARCH` / `UNRESOLVED`, never "globally verified"; carry the search strategy and date into the claim | R2 | `candidates/idea-validate.md` novelty verdict vocabulary |
| Socratic branch: same rubric as guiding questions, candidates withheld until 5+ rounds; condensed summary consumable by the scoring mode | R1 | `candidates/idea-validate.md` `--socratic` |
| Claim-strength ladder as an ordered scale with a no-silent-move invariant | R2 | Noted for `writer-critic`; out of scope this pass |
| Measure the current model's baseline failure rate before writing a mitigation | — | Method note for `/create-skill`, recorded in the doctrine README |

## What to watch for on the next review

- Whether the `evals/heldout/` sets stay reproducible. Baseline-first design ("we measured 2/8 drift, then built the guard") is the practice worth stealing, independent of any specific guard.
- The `rq_framing_patterns` gold set (`evals/gold/`) — if it grows an economics slice it becomes directly reusable.
- Whether FINER's `N` leg ever gets wired to the search-bounded vocabulary. Right now the scored `Novel: X/5` and the `SUPPORTED_WITHIN_SEARCH` classification live in different skills and do not talk to each other; joining them is precisely what our idea-validation candidate proposes to do.
