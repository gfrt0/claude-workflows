# HaipingXu/social-science-claude-scholar analysis

## Source

[`HaipingXu/social-science-claude-scholar`](https://github.com/HaipingXu/social-science-claude-scholar) — advertised as "Claude Code configuration for social science research (Economics & Political Science) — 42 skills, quality gates, adversarial QA, causal inference workflows."

**Upstream pinned at HEAD `955c66d` (reviewed 2026-07-27).** Note the HEAD commit is dated 2026-03-14 — the repo has not moved in four months.

## Verdict up front

**The description does not survive contact with the files.** This is a [SuperClaude](https://github.com/SuperClaude-Org/SuperClaude_Framework) fork: 32 of the ~70 command files are the stock `commands/sc/*` pack (`build`, `implement`, `troubleshoot`, `spawn`, `select-tool`, `business-panel`, …), and the agent roster is software-engineering personas — `architect`, `bug-analyzer`, `build-error-resolver`, `code-reviewer`, `dev-planner`, `refactor-cleaner`, `tdd-guide`, `ui-sketcher`, `kaggle-miner`. The `story-generator` agent, which the name suggests might do research narrative, is a **product analyst writing user stories with Given-When-Then acceptance criteria**.

The genuinely research-facing surface is five files: `agents/literature-reviewer.md`, `agents/paper-miner.md`, `agents/rebuttal-writer.md`, `commands/research-init.md`, and the `commands/zotero-*.md` pair. None of them touches either capability gap this pass was scoped around — `research-init` is a Zotero-integrated literature survey (overlapping `/lit-review` and `/new-research-project`), and the worked examples are ML topics ("transformer interpretability", "few-shot learning", "neural architecture search"), not economics.

Tracked, and pinned, so a future sweep does not re-litigate this from the README blurb.

## Scale

- 359 files; 13 agents, ~70 commands (32 of them the vendored `sc/` pack), 9 hooks (JS + Python)
- Bilingual (`CLAUDE.md` + `CLAUDE.zh-CN.md`)

## Most useful patterns

One, and it is infrastructural rather than research-facing:

- **`hooks/skill-forced-eval.js`** — a hook that forces an explicit skill-selection evaluation rather than trusting the model to notice a skill applies. This is the same family as the deferred "context-load audit + router skill" item in our own open-decisions note. Worth a look when that decision comes up; it is not adopted here because it introduces a mechanism rather than fixing an observed failure.

## What to skip

Everything else, on three standing criteria:

- **Wrong toolchain / wrong discipline** — the `sc/` pack, all nine software-engineering agents, `build-fix`, `code-review`, `refactor-clean`, `update-github`, `setup-pm`, `poster`, `presentation`.
- **Overlap with an existing skill** — `research-init`, `zotero-notes`, `zotero-review` (`/lit-review`, `/validate-bib`); `rebuttal-writer` (`/revise-paper`, `templates/response-letter.tex`); `literature-reviewer`, `paper-miner` (`/lit-review --deep`).
- **Packaging / vendored third-party framework** — SuperClaude itself.

## Adoption candidates

None.

## What to watch for on the next review

- Whether the repo moves at all. Four months static; if the next sweep finds it unchanged again, drop it from the tracked list rather than re-reading it.
- Whether `skill-forced-eval.js` gets documented well enough to evaluate on its own terms.
