# Adversarial paper review

## Inspired by

Sant'Anna's `review-paper` skill and his adversarial review loop pattern, where separate agents play different roles to improve manuscript quality.

## What we built

`/review-paper` slash command (in `commands/review-paper.md`).

## Adaptation

Sant'Anna uses a single-pass review with detailed rubrics. We restructured this into a two-phase adversarial approach with strict role separation:

### Design: Critic/Fixer separation

- **Critic subagent** — reads the full manuscript, identifies issues, but **cannot propose fixes**. This forces the critic to focus on diagnosis, not jump to solutions.
- **Fixer subagent** — receives the critic's report and proposes concrete edits with line references, but **cannot approve its own work**. This prevents the fixer from downplaying issues.

Each phase runs as a separate Agent tool call, so they have independent context and can't collude.

### Review dimensions

The critic evaluates across 6 dimensions tuned to economics papers:

1. **Argument structure** — logical flow, claim support
2. **Identification** — causal claims, selection, endogeneity
3. **Specification** — model assumptions, robustness
4. **Literature** — positioning, missing citations, strawmen
5. **Writing** — clarity, jargon, redundancy
6. **Presentation** — tables, figures, notation consistency

Each issue is rated as `[Major]`, `[Minor]`, or `[Suggestion]`.

### Referee objections

The critic also generates 3–5 likely referee objections — the kind of high-level concerns a reviewer might raise in a report. These are distinct from line-level issues.

### Output

Results are saved to `quality_reports/paper_review_<name>.md`, keeping the working directory clean.

## Key design choice

Using the Agent tool to spawn separate subagents (rather than a single-pass prompt) was the core insight from Sant'Anna's approach. It makes the review genuinely adversarial rather than a checklist exercise.
