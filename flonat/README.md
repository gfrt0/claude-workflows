# flonat/flonat-research analysis

## Source

[`flonat/flonat-research`](https://github.com/flonat/flonat-research) — "shareable Claude Code + Codex infrastructure for PhD researchers." A sanitised public export of a working researcher's full private setup (`Sync approved public framework` is the HEAD commit message).

**Upstream pinned at HEAD `d36fe7d` (reviewed 2026-07-27).**

## Relationship to the other upstreams

The nearest neighbour to `pedrohcgs`: one researcher's entire operating system, LaTeX-first, with agents, rules, hooks, and a task/vault layer. It is roughly 4× the size and further from economics — the worked examples are ML-fairness and TMLR submissions, not identification. Where `pedrohcgs` is a *template to fork*, this is a *record of accumulated failures*, and that is where its value is.

## Scale

- 776 tracked files; ~90 skills under `skills/<name>/SKILL.md`, 18 agents, 14 rules, a `docs/reference/failure-modes.md` register
- Includes Anthropic's stock `xlsx` / `docx` / `pdf` / `webapp-testing` skills verbatim (vendored, not authored)
- Client-neutral `AI.md` with a thin Claude adapter

### Skills inventory (research-relevant subset)

| Cluster | Skills |
|---|---|
| Ideation & framing | `ideas`, `interview-me`, `grill-me`, `multi-perspective`, `devils-advocate`, `weakness-scanner` |
| Design & method | `causal-design`, `experiment-design`, `method-audit`, `computational-experiments`, `synthetic-data` |
| Formal | `math-proof`, `symbolic-check`, `numerical-check`, `verify-math`, `proof-readability`, `lean-check` |
| Manuscript | `latex*` (9), `proofread`, `voice-analyzer`, `voice-editor`, `strategic-revision`, `retarget-journal`, `venue-fork`, `review-cluster`, `synthesise-reviews`, `pre-submission-report` |
| Reproducibility | `replication-audit`, `replication-package`, `pipeline-manifest`, `cross-language-check` |
| Session / meta | `session-log`, `handoff`, `checkpoint`, `update-focus`, `session-health`, `skill-creator`, `skill-extract`, `skill-preflight`, `postmortem`, `wiki-*` |

## Most useful patterns

- **`rules/mark-unverified.md` — extended to self-authored mathematics.** The rule most upstreams apply only to citations is here applied to *your own results*: a comparative static, monotonicity or limit claim, threshold-existence claim, or closed form is **unverified until actually derived** — solved, differentiated, evaluated — not asserted from intuition. *"Clean LaTeX compilation is not verification (it checks syntax, not truth), and neither is user approval of the prose."* Carries a named trigger incident (a paper shipped "$C(\lambda)$ decreasing in $\lambda$" when the stationary point was $\lambda$-independent) and a named generalisable failure mode: **transient-vs-stationary conflation** — an adjustment *rate* governs how fast a system reaches its fixed point, not where the fixed point is.
- **The `[UNVERIFIED]` dossier requirement.** A bare flag pushes the entire search cost onto the human. Every flag must carry best-known bibliographic line → provenance → searches already tried, dated → concrete search hint. Recorded verbatim from the user complaint that produced it: *"you never give out the full info you have currently so I could efficiently search for it."*
- **Self-produced measurements as claims.** *"A single run is an observation, not a measurement, and a recommendation built on one is a guess wearing a number."* Reproduce with a *different instrument*; name the instrument when reporting; **prefer the mechanism to the number** ("peak is inside `process()`" survives a bad measurement, "peak is 2,443 MB" does not); when a number will not reproduce, say so and **stop** rather than averaging disagreeing runs.
- **`rules/audit-before-fix.md`.** Report *all* audit findings before fixing *any*, because fixing one by one hides the structural problem that a single fix would have resolved.
- **`rules/plan-first.md` — the execution stall detector.** After a plan is confirmed, two consecutive messages with no file edited triggers "Stall detected — starting execution now"; approved plans are never re-audited. Backed by a count: 53 wrong-approach events across 232 sessions, planning loops the single biggest friction source.
- **`docs/reference/failure-modes.md` as a shared register.** Rules terminate in `F1`/`E3`/`S2` codes rather than prose, so the same failure can be cited from a rule, an agent, and a postmortem.

## What to skip

- **The vendored Anthropic skills** (`xlsx`, `docx`, `pdf`, `webapp-testing`) — not this author's work, and we do not need them.
- **The meetings cluster** (7 skills) and the Obsidian/wiki task-vault layer — we have `/obsidian-vault` and a different note practice.
- **The `init-project-*` family (4 variants)** and `docs-consistency` / `knowledge-lint` — scaffolding for a project layout we do not use.
- **`paperpile` / `refpile` citation tooling** — wrong toolchain; we are on Zotero MCP.
- **The Quarto / reveal-md / Typst deck skills** — we are on Beamer.
- **`ideas`** — despite the name, it is an *inbox for Claude-infrastructure improvement ideas*, not research ideas. No bearing on either gap.
- **`grill-me` / `devils-advocate` / `multi-perspective`** — overlap `/council` and `/interview-me --grill`.

## Adoption candidates

| Pattern | Serves | Would land in |
|---|---|---|
| `mark-unverified` extended to self-authored mathematics; transient-vs-stationary conflation as a named failure mode | R2 | `candidates/model-build.md` — the comparative-statics step must derive, not assert |
| `[UNVERIFIED]` dossier (metadata + provenance + searches tried, dated + search hint) | R2 | `candidates/idea-validate.md` output format for unresolved prior art |
| Audit-before-fix (report all, then triage) | — | Noted. Already our practice in `/deep-audit`; not proposed as a change. |
| Failure-mode register with stable codes | — | Attractive but it is a mechanism, not a fix. Deferred. |

## What to watch for on the next review

- Whether the failure-mode register accumulates entries that are *substantive* (like transient-vs-stationary) rather than procedural. The substantive ones are the transferable ones.
- `skills/math-proof` + `symbolic-check` + `numerical-check` as a trio: a proof drafted, then checked symbolically, then checked numerically. Our `theorist` / `theorist-critic` pair has no computational leg. Worth a closer look once the modelling skill exists to feed it.
