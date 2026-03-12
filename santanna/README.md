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

## Master adoption table

### Agents

| Agent | Status | Notes |
|-------|--------|-------|
| proofreader | Adopted (modified) | Beamer only, stripped Quarto. See [slides.md](slides.md) |
| slide-auditor | Adopted (modified) | Beamer only, stripped RevealJS/Quarto. See [slides.md](slides.md) |
| pedagogy-reviewer | Adopted (modified) | Beamer focus, overlays instead of fragment reveals. See [slides.md](slides.md) |
| tikz-reviewer | Adopted (modified) | Removed reference to tikz-visual-quality.md rule. See [slides.md](slides.md) |
| verifier | Adopted (modified) | pdflatex not XeLaTeX, no R/.qmd. See [slides.md](slides.md) |
| domain-reviewer | Adopted (modified) | Adapted to economics (identification, econometrics). See [slides.md](slides.md) |
| r-reviewer | Skipped | We use Julia, not R |
| beamer-translator | Skipped | Quarto-specific (translates Beamer to RevealJS) |
| quarto-critic | Skipped | Quarto-specific |
| quarto-fixer | Skipped | Quarto-specific |

### Skills (slash commands)

| Skill | Status | Notes |
|-------|--------|-------|
| commit | Adopted (modified) | Replaces our review-commit. Branch-PR-merge flow. See [commit.md](commit.md) |
| compile-latex | Adopted (modified) | pdflatex, our subfiles layout. See [slides.md](slides.md) |
| create-lecture | Adopted (modified) | Beamer only, our preamble, Zotero bib. See [slides.md](slides.md) |
| proofread | Adopted (modified) | Thin wrapper to proofreader agent, Beamer only. See [slides.md](slides.md) |
| visual-audit | Adopted (modified) | Thin wrapper to slide-auditor agent, Beamer only. See [slides.md](slides.md) |
| pedagogy-review | Adopted (modified) | Thin wrapper to pedagogy-reviewer agent. See [slides.md](slides.md) |
| devils-advocate | Adopted (modified) | 7 challenge dimensions, Beamer focus, economics lens. See [slides.md](slides.md) |
| slide-excellence | Adopted (modified) | 5-agent orchestrator (dropped Quarto content-parity agent). See [slides.md](slides.md) |
| validate-bib | Adopted (modified) | Zotero-symlinked bib, apacite, .tex only. See [infra.md](infra.md) |
| interview-me | Adopted (modified) | Tuned to economics/applied micro. See [research.md](research.md) |
| research-ideation | Adopted (modified) | Emphasises causal identification strategies. See [research.md](research.md) |
| lit-review | Adopted (modified) | Uses Zotero MCP, prioritises econ journals. See [research.md](research.md) |
| context-status | Adopted (modified) | Adapted to our hook paths. See [infra.md](infra.md) |
| learn | Adopted (modified) | Outputs to commands/ (our format). See [infra.md](infra.md) |
| deep-audit | Adopted (modified) | 4-agent audit of our repo structure. See [infra.md](infra.md) |
| review-paper | Adopted (modified) | Round 1 import. See [review-paper.md](review-paper.md) |
| data-analysis | Skipped | Our data workflows are Julia-based and project-specific |
| deploy | Skipped | No deployment pipeline |
| extract-tikz | Skipped | We keep TikZ in Beamer source directly |
| qa-quarto | Skipped | Quarto-specific |
| review-r | Skipped | We use Julia, not R |
| translate-to-quarto | Skipped | Quarto-specific |

### Rules

| Rule | Status | Notes |
|------|--------|-------|
| LaTeX rules (multiple) | Adopted (modified) | Round 1 import. See [latex-rules.md](latex-rules.md) |
| beamer-quarto-sync | Skipped | Quarto-specific |
| r-code-conventions | Skipped | We use Julia |
| exploration-fast-track | Skipped | Project management overhead |
| exploration-folder-protocol | Skipped | Project management overhead |
| knowledge-base-template | Skipped | Too heavyweight for our setup |
| meta-governance | Skipped | Self-referential governance, unnecessary |
| no-pause-beamer | Skipped | We allow pauses/overlays in Beamer |
| orchestrator-protocol | Skipped | Embedded in our command/agent design instead |
| orchestrator-research | Skipped | Embedded in our command design instead |
| pdf-processing | Skipped | Not relevant |
| plan-first-workflow | Skipped | We use Claude Code's built-in plan mode |
| proofreading-protocol | Skipped | Embedded in proofreader agent instead |
| quality-gates | Skipped | Embedded in individual commands instead |
| replication-protocol | Skipped | R-specific |
| session-logging | Adopted (modified) | Lightweight `/session-log` command instead of always-on rule. See [infra.md](infra.md) |
| single-source-of-truth | Skipped | Good principle but too generic to be a rule |
| tikz-visual-quality | Skipped | Embedded in tikz-reviewer agent instead |
| verification-protocol | Skipped | Embedded in verifier agent instead |

### Hooks

| Hook | Status | Notes |
|------|--------|-------|
| pre-compact / post-compact-restore | Adopted (modified) | Round 1 import. See [compact-hooks.md](compact-hooks.md) |
| context-monitor | Skipped | Python-based, replaced by our shell statusline |
| log-reminder | Skipped | Session logging not adopted |
| notify | Skipped | We have our own notification system |
| protect-files | Skipped | Not needed |
| verify-reminder | Skipped | Verification is manual |

## Import rounds

- **Round 1** (2026-03-10): LaTeX rules, adversarial paper review, compact hooks
- **Round 2** (2026-03-12): 6 agents, 14 commands (slides, research, infra), plus `/session-log` from session-logging rule
