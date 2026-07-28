# scdenney/open-science-skills analysis

## Source

[`scdenney/open-science-skills`](https://github.com/scdenney/open-science-skills) — "a library of Agentic Skills for Claude Code and LLM agents, codified from social science standards and methodological texts." Political science / experimental social science, not economics.

**Upstream pinned at HEAD `4ecff19` (reviewed 2026-07-27).**

The distinguishing feature is `SOURCES.md`: a full bibliography, organised by topic area, of the methodological texts each skill is codified from (Druckman, Mutz, Sniderman, Stantcheva, Lakens, Gerber & Green, Lundberg–Johnson–Stewart, Christensen–Freese–Miguel, …). This is the only upstream we track that treats *a literature on how to do research* as the source material for skills — which is exactly the ambition behind our own doctrine corpus.

## Relationship to the other upstreams

Closest to `pedrohcgs` in intent (an academic's full working stack) but the content is disjoint: no LaTeX/Beamer machinery, no replication pipeline, no estimation code. The overlap with *our* surface is at `/interview-me`, `/research-ideation`, and `references/design-checklists/`.

## Scale

- 40 skills under `plugin/skills/<name>/SKILL.md`, each mirrored under `codex/<name>/` with an `agents/openai.yaml` — so the on-disk file count roughly doubles the real inventory
- Several skills carry a `reference/example*.md` worked example
- Marketplace-packaged (`.claude-plugin/marketplace.json`)

### Skills inventory (by cluster)

| Cluster | Skills |
|---|---|
| Design & theory | `hypothesis-building`, `narrative-building`, `pre-registration-writing`, `survey-design`, `cross-national-design`, `conjoint-design`, `list-experiment` |
| Analysis | `conjoint-cleaning`, `conjoint-diagnostics`, `text-classification`, `topic-modeling`, `llm-calibration-logprobs`, `tables`, `figures` |
| Manuscript QA | `citation-check`, `fact-check`, `figure-table-audit`, `journal-review`, `paper-review-lite`, `presubmit`, `methods-reporting` |
| Open science | `replication-package`, `research-repo`, `fair-check` |
| Orchestration | `model-committee` (+ `-sol`, `-fable` variants), `model-council-voting`, `opus-orchestrate`, `fable-orchestrate`, `advisor`, `diverge` |
| OCR / pipeline | `vlm-ocr-pipeline`, `vlm-ocr-evaluation`, `post-ocr-cleanup`, `paper-tex` |

## Most useful patterns

- **`hypothesis-building` — the estimand ladder.** Its operative move is *theoretical estimand → empirical estimand → estimation strategy, each argued separately* (Lundberg, Johnson & Stewart 2021), plus **three-level specification**: every hypothesis stated at the conceptual, operationalised, and statistical level. That is the discipline our `/interview-me` Phase 4 gestures at without enforcing.
- **"Beat credible competitors."** *"The point of the experiment is explication, not demonstration"* (Sniderman 2018) — a hypothesis test's job is not to reject the null but to adjudicate between rival explanations. This is the sharpest version of "is the question interesting" we found anywhere in the repo corpus, and it is a checkable criterion (name the competing account the predicted result would undermine).
- **Gate-check — is the theory ready?** Before committing to confirmatory hypotheses: if the predictions require arbitrary choices, the study is exploratory, not confirmatory. A cheap, load-bearing gate.
- **`narrative-building` Step 1 — frame the motivation as a stake in the world, not a gap in the literature.** With the "carve the analytical joints" instruction (find where existing theory is *silent or conflicted*, not merely absent). This is the political-science cousin of Niehaus's *conversation in your field* leg, and it is the antidote to gap-hunting that produces uninteresting questions.
- **`narrative-building` Step 5 — coherence check.** Tag every introduction paragraph with the thesis claim it supports; cut any paragraph that supports none. A mechanical re-anchor to the central claim.
- **`diverge` — brainstorm-then-select with labelled creativity dimensions.** 3–5 approaches differing *in mechanism, not vocabulary*, at least one `[Surprising]` and one `[Novel]`, then **hold** without implementing. Grounded in Creative Preference Optimization (Ismayilzada et al. 2025): RLHF optimises for the most expected output, so divergence has to be forced structurally rather than requested politely.

## What to skip

- **The conjoint / list-experiment / survey-design cluster.** Survey-experimental political science. Over-specific to someone else's research programme — the same criterion that ruled out pedrohcgs's DiD stack.
- **The `model-committee` / `model-council-voting` / `*-orchestrate` family.** Shell scripts that fan work out to Codex and back. Overlaps `/council`; introduces a mechanism rather than fixing one.
- **The VLM-OCR pipeline** and `paper-tex` — wrong toolchain.
- **The `codex/` mirror** — every skill duplicated with an `openai.yaml`. Packaging we do not need.
- **The Popper/DAG/SUTVA/FPCI scaffolding in `hypothesis-building` §1.** Standard practice, restated. Under "write the departures, not the craft" this is exactly the material the July pass cut from our own files.

## Adoption candidates

| Pattern | Serves | Would land in |
|---|---|---|
| Estimand ladder (theoretical → empirical → estimation, argued separately) | R5 | `candidates/model-build.md` step "map to data" |
| "Beat credible competitors" — name the rival account the result would undermine | R3 | `candidates/idea-validate.md` interest gate |
| Gate-check: is the theory ready for confirmatory predictions? | R4 | `candidates/model-build.md` exit gate |
| "Stake in the world, not a gap in the literature" + carve the analytical joints | R3 | `candidates/idea-validate.md` |
| Paragraph-to-claim tagging as a re-anchor pass | R1 | `candidates/model-build.md` re-anchor step |
| `diverge`'s forced-divergence-then-hold, with mechanism-level distinctness | — | Noted; overlaps `/research-ideation --perspectives`. Not proposed. |

## What to watch for on the next review

- Whether `SOURCES.md` grows an economics section. Right now the corpus is political-science and psychology methods; the estimand and severity material travels, the conjoint material does not.
- `paper-review-lite`'s "decorrelate the argument-level cross-checker" (HEAD commit) — the same concern our `/council` cross-critique step addresses. Worth comparing implementations next pass.
