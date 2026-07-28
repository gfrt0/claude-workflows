# Weizhena/Deep-Research-skills analysis

## Source

[`Weizhena/Deep-Research-skills`](https://github.com/Weizhena/Deep-Research-skills) — "structured deep research skill for Claude Code / Open Code / Codex with human-in-the-loop control." MIT.

**Upstream pinned at HEAD `e5479f8` (reviewed 2026-07-27).** Last moved 2026-05-08.

## Relationship to the other upstreams

The smallest repo we track and the most single-purpose: one workflow (`research` → `research-add-fields` / `research-add-items` → `research-deep` → `research-report`), shipped in four language/host variants. Where `sci-brain`'s `survey` fans out across *strategies*, this fans out across *items in a user-approved outline*, and the unit of output is a **structured JSON record per item against a declared field schema**, not prose.

## Scale

- 43 files, of which the real content is 5 skills × 4 variants (`research-en`, `research-zh`, `research-codex-en`, `research-codex-zh`) plus one `web-search-agent` with 5 pluggable search modules
- No tests beyond an installer smoke test

### Skills inventory

| Skill | What it does |
|---|---|
| `research` | Build `outline.yaml` (topic, items, execution config) + `fields.yaml` (the schema each item is researched *against*) |
| `research-add-items` / `research-add-fields` | Extend the outline or the schema after the fact, re-running only what is missing |
| `research-deep` | Fan out one background agent per batch of items; write one JSON per item |
| `research-report` | Render the JSON set into a report |

## Most useful patterns

- **Schema-first research.** `fields.yaml` declares what every item must be characterised on *before* any searching happens, so the fan-out returns a comparable matrix rather than N incomparable essays. This is a genuinely different shape from our `/lit-review --deep`, which merges heterogeneous prose.
- **Resume by artifact, not by state.** `research-deep` Step 2 checks which output JSONs already exist and skips those items. Interruption-safety with no state file — the outputs *are* the state.
- **Batch approval.** Batches execute with a user approval gate between them, so a fan-out that is going wrong is caught at batch 1 rather than batch 6.
- **Verbatim-prompt constraint.** *"The following prompt must be strictly reproduced, only replacing variables in {xxx}."* An explicit acknowledgement that a fan-out's comparability depends on the workers receiving identical instructions.
- **Pluggable search modules** (`academic-papers`, `general-web`, `github-debug`, `stackoverflow`, `chinese-tech`) loaded into one agent, rather than five separate agents.

## What to skip

- **The zh / codex variant quadruplication** — packaging.
- **`research-report`** — overlaps `/lit-review`'s report step.
- **The generic web-search modules** (`stackoverflow`, `github-debug`, `chinese-tech`) — not our use.
- **The skill family as a whole.** Its natural home in our setup would be `/lit-review --deep`, which already has multi-strategy fan-out, dedupe-merge, and the hollow-arm grounding gate. Replacing that with an outline-driven variant would be a lateral move.

## Adoption candidates

| Pattern | Serves | Would land in |
|---|---|---|
| Schema-first fan-out: declare the comparison fields before searching, so results form a matrix | R2 | `candidates/idea-validate.md` — the prior-art comparison table needs fixed columns (question asked / population / identification / answer reached / what it leaves open) or the "has this been answered?" verdict is not comparable across papers |
| Resume by checking which outputs exist, rather than by a state file | — | Noted. Our `/research-ideation` Step 0 persistence already covers the need. |
| Identical-prompt constraint across parallel workers | R2 | Reinforces the existing `--deep` worker contract; no change proposed |

## What to watch for on the next review

- Whether the schema-first idea gets applied to anything other than a flat item list. Applied to *papers* rather than *topics* it becomes a prior-art comparison matrix, which is the shape the idea-validation candidate needs.
- The repo has not moved since May. If the next sweep finds it static again, drop it.
