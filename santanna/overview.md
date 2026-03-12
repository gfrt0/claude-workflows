# Sant'Anna workflow import

## Source

Pedro Sant'Anna's [`claude-code-my-workflow`](https://github.com/pedrohcgs/claude-code-my-workflow) — a full academic workflow template for Claude Code.

## Scale

- 10 agent definitions
- 22 skills (slash commands)
- 18 rules
- Covers LaTeX, Python, R, CI/CD, project management, paper writing

## Our approach

Cherry-pick ideas that slot into our lighter setup. We don't fork or adopt wholesale — our stack is different (Julia not Python/R, simpler project structure, no CI/CD pipeline) and we prefer fewer, well-understood pieces over a large framework.

## What we took

Three ideas, each adapted to fit our setup:

1. **[LaTeX rules](latex-rules.md)** — built `rules/latex-general.md` from Sant'Anna's LaTeX-related rules
2. **[Adversarial paper review](review-paper.md)** — built `/review-paper` command from Sant'Anna's review skill + adversarial loop
3. **[Compact hooks](compact-hooks.md)** — built `pre-compact.sh` + `post-compact-restore.sh` from Sant'Anna's context-preservation patterns

One infra change was prompted by the import process itself:

4. **[Dropbox migration](dropbox-migration.md)** — consolidated all config into Dropbox before adding new pieces

## What we skipped

| Category | Why skipped |
|----------|------------|
| Agent definitions (10 agents) | We use ad-hoc Agent tool calls, not predefined agent configs. The overhead of maintaining agent definitions isn't justified for our usage patterns. |
| Python/R rules and skills | We use Julia. Language-specific rules for Python/R don't apply. |
| CI/CD skills (GitHub Actions, testing) | We don't have automated pipelines for our research projects. Overleaf sync is our only GitHub Actions workflow. |
| Project management skills (timeline, milestones) | Overkill for solo/small-team academic work. We track this outside Claude. |
| Data analysis skills | Our data workflows are Julia-based and project-specific, not generic enough to template. |
| Presentation/beamer skills | We don't use beamer; presentations are done separately. |
