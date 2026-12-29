# James-Traina/compound-science

## Source

[`compound-science`](https://github.com/James-Traina/compound-science) by James Traina, MIT, v0.8.0. Reviewed at `1ddb81f` on 2026-12-29. Last upstream commit 2026-03-29. A Claude Code plugin for quantitative social science: 10 agents, 20 skills, 5 hooks.

Read: README, `CLAUDE.md` (part), `numerical-auditor`, `identification-critic` (most), `structural-modeling`, `workflows-ideate`, `workflows-compound` (part), and the opening of each hook prompt. The rest was searched by keyword, not read.

## Relationship to compound-engineering

The README credits [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin), a web-development plugin, for the plan → work → review → compound loop and the ambient hooks. Share of six-word runs in the first version (`f766bb8`) that also appear in the closest upstream file of the same date (`9196ed8`):

| Part | Overlap |
|---|---|
| `git-worktree`, `orchestrating-swarms` skills | 100%, 77% (since trimmed) |
| `work`, `plan`, `compound` commands | 16-25%; 14-23% in the current version |
| Economics agents and domain skills | about 0-2% |

The process is adapted; the economics content is its own.

## Adopted

| Idea | Landed in |
|---|---|
| A separate read-only agent that audits numerical code | [`../candidates/agents/numerical-auditor.md`](../candidates/agents/numerical-auditor.md). Installed 2026-12-29. Written around our own rules, not copied |

## Skipped

- **The plugin as a whole.** Its hooks make a model call at every session start, prompt, stop, compaction and subagent end.
- **Two pieces of numerical advice that contradict our rules.** Clipping probabilities at `1e-300` before a log, and seeding parallel streams with `base_seed + i`.
- **`workflows:ideate`.** Generates 15-20 ideas, scores each 0-100 on feasibility, contribution and identification, and sends the top 10 to a critic. No step checks that the data exist.
- **`identification-critic`, `journal-referee`, `mathematical-prover`.** Overlap `methods-referee`, `paper-referee` and `theorist-critic`.
- **Causal inference and causal ML skills.** Outside the field.
- **`workflows:compound`.** A searchable folder of solved problems per project. Session logs, commits and memories already do this.

## Worth knowing

- **Structural code** for BLP, Rust, Hotz-Miller and GPV auctions is in `skills/structural-modeling/references/estimation-methods.md`. Not checked for correctness.
- **Dynamic games are thin.** Pointers to Ericson-Pakes, Pakes-McGuire and Bajari-Benkard-Levin; no estimation code found.
- **Agent teams** are listed under "Deferred" in its `CLAUDE.md`.
