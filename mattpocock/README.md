# mattpocock/skills analysis

## Source

Matt Pocock's [`skills`](https://github.com/mattpocock/skills) -- 17 Claude Code skills for software development workflows. Pocock is a TypeScript educator and content creator. The skills are general-purpose software engineering (TDD, architecture, PRDs, issue triage), not domain-specific. No agents, no hooks, no rules -- just skill files.

## Relationship to pedrohcgs / hsantanna88 / chrisblattman

No relationship. Completely independent project from a different domain (TypeScript/web development vs economics research). The overlap is purely at the meta level: patterns for structuring Claude Code skills, interviewing users, and organising multi-agent workflows. No MCP dependencies. GitHub-heavy (many skills output to `gh` issues).

## Scale

- 17 skills (slash commands)
- 0 agent definitions
- 0 rules files
- 0 hooks
- Median skill: ~90 lines; largest: TDD (395 lines across 6 files); smallest: grill-me (9 lines)
- 7 supporting reference files (REFERENCE.md, guides for TDD)

### Skills inventory

| Skill | Domain | Key technique |
|-------|--------|---------------|
| design-an-interface | Architecture | Parallel sub-agents with different constraints ("Design It Twice") |
| edit-article | Writing | DAG-based section ordering, 240-char paragraph constraint |
| git-guardrails-claude-code | Git safety | PreToolUse hook interception via bash/jq |
| grill-me | Interviewing | Adversarial decision-tree exploration (9 lines) |
| improve-codebase-architecture | Refactoring | Organic friction-driven exploration, deep module theory, 4 dependency categories |
| migrate-to-shoehorn | TypeScript | Test assertion migration (TS-specific) |
| obsidian-vault | Note management | Flat organisation, wikilinks, index notes (Obsidian-specific) |
| prd-to-issues | Project management | Vertical slices, HITL vs AFK classification, gh issue creation |
| prd-to-plan | Planning | Tracer-bullet vertical slices, durable architectural decisions |
| request-refactor-plan | Refactoring | Interview → scope → tiny-commit plan, Martin Fowler incremental style |
| scaffold-exercises | Education | Numeric directory prefixing, variant folders (problem/solution/explainer) |
| setup-pre-commit | Tooling | Package manager detection, Husky v9, lint-staged |
| tdd | Testing | Red-green-refactor, integration-style tests, deep modules, 6 reference files |
| triage-issue | Bug investigation | Organic exploration → durable RCA → TDD fix plan |
| ubiquitous-language | Documentation | DDD glossary extraction, ambiguity flagging, alias management |
| write-a-prd | Product specs | Interview → exploration → deep module sketching → user stories |
| write-a-skill | Meta | Skill creation conventions: front-loaded description, progressive file splitting |

## Most useful patterns

### 1. Parallel Sub-Agents with Different Constraints ("Design It Twice")

From `design-an-interface`. Spawn multiple agents with deliberately different constraints to generate genuine diversity, not variations on the same idea. Each agent gets a constraint that forces a fundamentally different approach (e.g., "optimise for simplicity" vs "optimise for generality" vs "optimise for performance"). Outputs are compared on a shared rubric.

Transferable to any design decision. We adapted this for `/research-ideation --perspectives` (3 agents: empiricist/structural/policy) and `/refactor-estimation` (minimal-change/clean-slate/performance agents for interface design).

Source: `design-an-interface/SKILL.md`

### 2. Adversarial Decision-Tree Interview

From `grill-me`. Only 9 lines, but the core insight is powerful: every time the user picks a path, immediately force exploration of the unchosen branch. "You said A -- what would B give you? What would you lose?" Systematically explores the decision space rather than accepting the first reasonable answer.

Adapted into `/interview-me --grill`. The adversarial stance produces more stress-tested specifications.

Source: `grill-me/SKILL.md`

### 3. Deep Module Architecture Philosophy

From `improve-codebase-architecture` and `tdd`. A deep module has a small interface and large implementation -- `solve(model, params)` is deep; `solve(model, params, grid, tol, maxiter, method, cache)` is shallow. Four dependency categories (in-process, local-substitutable, ports & adapters, true external) guide where to draw module boundaries. "Replace, don't layer" -- adding a wrapper around bad code creates two problems.

Adapted into `/refactor-estimation` as the target architecture for structural estimation code.

Source: `improve-codebase-architecture/SKILL.md`, `improve-codebase-architecture/REFERENCE.md`

### 4. TDD as Test-First Specification

From `tdd`. The red-green-refactor loop works best when tests describe behavior at the public interface, not implementation details. Integration-style tests (test the contract, not the wiring) survive refactoring. Vertical slices: one test → one implementation → next test, not "write all tests first."

Adapted into `/test-estimation` with four domain-specific test types: known-solution tests (analytical special cases), Monte Carlo recovery, gradient verification, regression snapshots.

Source: `tdd/SKILL.md` + 5 reference files

### 5. Skill Creation Conventions

From `write-a-skill`. Key insights for maintaining a skill collection:
- Description is the only thing the dispatching agent sees -- must be specific enough to trigger correctly, ≤1024 chars
- Front-load the description: "Use when [trigger]" format
- Progressive file splitting: start with SKILL.md, split to REFERENCE.md/EXAMPLES.md only when >300 lines
- Utility scripts for deterministic operations (don't make Claude rewrite bash each time)

Adapted into `/create-skill` as our meta-skill for building new commands and agents consistently.

Source: `write-a-skill/SKILL.md`

### 6. Article Editing Workflow

From `edit-article`. Minimal (15 lines) but the key technique is DAG-based information ordering: map dependency relationships between concepts, then restructure sections so no concept appears before its dependencies are introduced. Combined with a 240-character paragraph constraint that forces tight prose.

Adapted into `/revise-paper` -- the dependency-aware restructuring principle carries over to manuscript revision, though we replaced the paragraph length constraint with LaTeX-aware editing rules.

Source: `edit-article/SKILL.md`

### 7. Ubiquitous Language Glossary

From `ubiquitous-language`. DDD-inspired glossary extraction: scan for terms, flag ambiguities (same word used differently in different contexts), propose canonical terms, track aliases. Supports re-running to update incrementally.

Adapted into `/notation-glossary` -- same idea applied to mathematical notation instead of code terminology. Scan `\newcommand`, `\DeclareMathOperator`, and in-text definitions; flag same-symbol-different-meaning conflicts.

Source: `ubiquitous-language/SKILL.md`

## What to skip

| Skill | Reason |
|-------|--------|
| write-a-prd | Covered by `/interview-me` |
| prd-to-plan | `/interview-me` + `/review-plan` cover the spec→plan flow |
| prd-to-issues | Academic workflow doesn't use GitHub Issues for project management |
| triage-issue | Bug investigation -- not a recurring academic need |
| request-refactor-plan | Subsumed by `/refactor-estimation` for code, `/review-plan` for plans |
| git-guardrails-claude-code | System prompt + existing hooks already cover git safety |
| setup-pre-commit | JS/TS tooling (Husky, Prettier, lint-staged), not relevant |
| scaffold-exercises | Domain-specific to coding courses |
| obsidian-vault | Tool-specific (Obsidian) |
| migrate-to-shoehorn | TypeScript-specific |

## Adopted

| Pattern | How | Notes |
|---------|-----|-------|
| Adversarial interview (grill-me) | `--grill` flag on `/interview-me` | Forces exploration of unchosen decision branches, harder push on identification, interdependency check before output. Same output format (Research Spec + Requirements Spec). |
| Parallel perspectives (design-an-interface) | `--perspectives` flag on `/research-ideation` | 3 sub-agents: reduced-form empiricist, structural modeler, policy advisor. Proposals synthesised into ranked list. Default mode (single-agent) preserved for speed. |
| Deep module architecture (improve-codebase-architecture) | New command `/refactor-estimation` | Target architecture: `solve(model, params) → eq`, `simulate(model, eq, N) → data`, `loglikelihood(model, data, params) → scalar`. Checklist of estimation-specific anti-patterns. Parallel sub-agents for interface design proposals. |
| TDD test-first (tdd) | New command `/test-estimation` | Four test types for structural estimators: known-solution, Monte Carlo recovery, gradient verification, regression snapshots. Test-code loop preserved. |
| Article editing (edit-article) | New command `/revise-paper` | Reads review reports, maps action items to `.tex` subfiles, executes LaTeX-aware edits, verifies with writer-critic agent. |
| Ubiquitous language (ubiquitous-language) | New command `/notation-glossary` | Scans `.tex` for symbol definitions, flags ambiguities (same symbol different meanings), produces structured glossary with optional code↔paper mappings. |
| Skill creation (write-a-skill) | New command `/create-skill` | Meta-skill for designing new commands/agents: gather requirements, check overlap, draft following conventions, review, save. |
| Zoom-out navigation (zoom-out, 2026-04 update) | New command `/zoom-out` | Three-line skill preserved almost verbatim: "go up a layer of abstraction, give me a map of modules/callers with file paths, not explanations." Useful when returning to a Julia estimator pipeline after a gap. |
| Anti-glazing (caveman, 2026-04 update) | New "Response style" section in global `~/.claude/CLAUDE.md` | Extracted the less-filler spirit of caveman without the full compression: drop pleasantries ("Sure!", "Certainly!"), drop preamble ("I'll now..."), drop filler adverbs (just/really/basically), drop hedging. Articles and normal grammar preserved. Load-bearing warnings on irreversible actions stay full-voice. |

## v1.1 review pass (2026-07-27, `e74f006..ed37663`)

236 commits. Upstream restructured heavily: planning skills unified (`to-prd`/`to-issues`/`to-plan` → `/to-spec` + `/to-tickets`), `wayfinder` graduated to engineering, `improve-codebase-architecture` split into `codebase-design` + a YAGNI-scoped scan, `write-a-skill` superseded by `writing-great-skills`, and every skill gained Codex `agents/openai.yaml` metadata.

Scope agreed with the user: adopt only where the overhaul touches skills we had already taken, and **follow upstream's retirement decisions as well as its adoptions**.

### Adopted

| Upstream | Landed in |
|---|---|
| `writing-great-skills` + GLOSSARY | `/create-skill` — new **Skill craft** section |
| `tdd` drops the refactor stage (`80e9dcc`) | `/tdd` — loop is red → green; step 4 hands off to review |
| `batch-grill-me` frontier rounds | `/interview-me --batch` |
| `codebase-design` vocabulary + YAGNI scan scoping | `/refactor-estimation` — Step 0.5 and a Vocabulary section |

The single most load-bearing idea is the **two loads**: a model-invoked skill's description sits in context every turn (context load); a user-invoked one costs nothing but makes the user the index (cognitive load). With ~40 skills we had been paying the first across the board without ever choosing to. Upstream's cure for the second is a **router skill**.

### Retired (following upstream)

Both were our own adoptions from the 2026-04/05 rounds. Moved to `Settings/_retired/` with a README recording the reasoning and the restore command.

| Skill | Upstream deletion | Reading |
|---|---|---|
| `/caveman` | `7d3ada9`, 2026-05-31 | Steers by **negation** (`Drop: …`, the `Not:`/`Yes:` pair) — the failure mode `writing-great-skills` explicitly names — and its "ACTIVE EVERY RESPONSE, no revert" persistence clause is unenforceable, so it decays. Our substitute already exists: the **Response style** section of global `CLAUDE.md`, extracted in the 2026-04 pass. |
| `/zoom-out` | `e112a6b`, 2026-06-17 | A one-sentence skill ("go up a layer, map the modules and callers") is a **no-op** — the model does this on request by default — so it bought no determinism and only spent cognitive load. Deleted the same day `writing-great-skills` landed. |

**Caveat on the reasoning:** neither deletion commit states a rationale (`"refine: Remove caveman skill documentation to streamline productivity skills"`, `"Remove zoom-out skill and all references"`). Both readings are circumstantial — timing plus the doctrine shipped alongside — not upstream's stated position.

### Not retirements

| Removed upstream | Actually |
|---|---|
| `write-a-skill` | superseded by `writing-great-skills` + GLOSSARY |
| `to-issues`, `to-plan` | unified into `/to-spec` + `/to-tickets` |
| `in-progress/review` | renamed `code-review`, promoted to engineering |
| `tdd/deep-modules.md`, `interface-design.md` | moved into `codebase-design` |

### Skipped

Out of the agreed scope — none touches a skill we already run: `/wayfinder`, `/to-spec`, `/to-tickets`, `/implement`, `/code-review`, `/domain-modeling`, `/research`, `/teach`, `/prototype`, `/resolving-merge-conflicts`, `setup-ts-deep-modules`, `to-questionnaire`, `wizard`. Also skipped: per-skill `agents/openai.yaml` (Codex cross-compat; we run Claude Code only) and native plugin packaging (our set is Dropbox-symlinked).

### What to watch for on the next review

- **`/research`** — dispatches a background agent restricted to primary sources, writing findings to a repo Markdown file. Closest thing upstream has to our `/lit-review`, and the background-agent shape is new to us.
- **`/teach`** — stateful multi-session learning workspace (MISSION.md, learning records, HTML lessons). Overlaps nothing we have; possibly useful for course prep.
- Whether the **router skill** idea matures — with ~40 model-invoked skills we are the intended patient.
- `in-progress/` churns fast; `loop-me` and `to-questionnaire` may or may not survive.

## Adoption candidates

None remaining from the original 17 -- all transferable patterns have been adopted. The 2026-04 upstream update added `caveman`, `domain-model`, and `zoom-out`; of these, `zoom-out` was adopted as-is and anti-glazing rules from `caveman` were extracted into CLAUDE.md. `domain-model`'s CONTEXT.md glossary is already covered by `/notation-glossary`, and its ADR format overlaps with hsantanna v4.1.0 decision records -- skipped.
