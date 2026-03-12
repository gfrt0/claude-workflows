# Baseline setup

Current setup inventory as of 2026-03-12, post-Sant'Anna import (rounds 1 + 2). All config lives in `Dropbox (Personal)/Claude/Settings/` and is symlinked into `~/.claude/`.

## Global CLAUDE.md

Covers three domains:
- **Claude management** — Dropbox sync layout, project memory symlink conventions, new-machine setup script
- **Overleaf** — git auth (username `git`, token from account settings)
- **UCL Myriad cluster** — SSH config (ProxyJump through gateway), SGE scheduler tips, job naming, email notifications, login-node restrictions, pip binary-only installs, CRLF line-ending fixes

## Agents

All in `Settings/agents/`, symlinked to `~/.claude/agents/`. **New in round 2.**

| Agent | What it does |
|-------|-------------|
| `proofreader` | Grammar, typos, overflow, consistency, academic quality checks for Beamer slides |
| `slide-auditor` | Visual layout audit: overflow, font consistency, box fatigue, spacing |
| `pedagogy-reviewer` | 13 pedagogical patterns + deck-level analysis (narrative, pacing, notation) |
| `tikz-reviewer` | Merciless TikZ diagram critic: label positioning, geometric accuracy, aesthetics |
| `verifier` | End-to-end compilation verification: pdflatex, warnings, TikZ freshness, citations |
| `domain-reviewer` | Economics substance review: identification, derivations, citation fidelity, code-theory alignment |

## Rules

All in `Settings/rules/`, symlinked to `~/.claude/rules/`.

| File | Scope | What it does |
|------|-------|-------------|
| `julia-general.md` | `**/*.jl` | Style conventions, mutation notation, testing practices, WSL environment notes |
| `julia-performance.md` | `**/*.jl` | Type stability, batched linear algebra, threading, profiling, allocation traps (lessons from BajariBenkardLevin.jl) |
| `latex-general.md` | `**/*.tex` | Subfiles layout, cross-refs via xr-hyper, Zotero/apacite bibliography, macro/theorem conventions, table/figure patterns |

## Commands

All in `Settings/commands/`, symlinked to `~/.claude/commands/`.

| Command | What it does |
|---------|-------------|
| `commit` | **New (round 2, replaces review-commit).** Full branch-PR-merge cycle: review, commit, push, PR, merge |
| `compile-latex` | **New (round 2).** 3-pass pdflatex + bibtex compilation for subfiles layout |
| `context-status` | **New (round 2).** Session health: context usage, preservation hooks, cost tracking |
| `create-lecture` | **New (round 2).** 6-phase gated workflow for building Beamer lectures from papers |
| `deep-audit` | **New (round 2).** 4-agent parallel audit of agents, commands, rules, hooks consistency |
| `devils-advocate` | **New (round 2).** 5-7 pedagogical challenges across 7 categories |
| `interview-me` | **New (round 2).** Conversational interview to formalise research ideas into specifications |
| `learn` | **New (round 2).** Extract reusable knowledge into a new command file |
| `lit-review` | **New (round 2).** Structured literature search with Zotero MCP, gap identification, BibTeX extraction |
| `new-research-project` | Scaffolds LaTeX project: directories, preamble, Zotero bib symlink, main doc with subfiles, README, .gitignore |
| `pedagogy-review` | **New (round 2).** Wrapper to pedagogy-reviewer agent |
| `proofread` | **New (round 2).** Wrapper to proofreader agent |
| `research-ideation` | **New (round 2).** Generate research questions with identification strategies from a topic |
| `review-paper` | Two-phase adversarial manuscript review: Critic identifies issues across 6 dimensions, Fixer proposes edits |
| `session-log` | **New (round 2).** On-demand session log: what was done, key decisions, open questions |
| `setup-overleaf-sync` | Configures GitHub Actions workflow for bidirectional GitHub-Overleaf sync |
| `slide-excellence` | **New (round 2).** Multi-agent review: visual + pedagogy + proofreading + TikZ + substance |
| `validate-bib` | **New (round 2).** Cross-reference citations against Zotero bibliography |
| `visual-audit` | **New (round 2).** Wrapper to slide-auditor agent |

## Hooks

All in `Settings/hooks/`, individual files symlinked into `~/.claude/`.

| Hook | Event | What it does |
|------|-------|-------------|
| `cc-notify-hook` (+ `cc-notify`, `notify.ps1`) | Notification, Stop, SubagentStop | WSL toast notifications via PowerShell/WPF overlay |
| `session-cost-logger.sh` | SessionEnd | Logs per-session cost and accumulates monthly total in `~/.claude/monthly-cost.json` |
| `statusline.sh` | Statusline | Displays session cost, monthly cost, model version, context usage bar |
| `pre-compact.sh` | PreCompact | Snapshots git state + active plan + next task to JSON before compaction |
| `post-compact-restore.sh` | SessionStart (compact\|resume) | Restores context from pre-compact snapshot, prints markdown summary |

## Settings

`settings.json` — symlinked from Dropbox:
- **Model default:** `opus`
- **MCP servers:** all project-specific servers enabled
- **Hooks:** wired up as described above (PreCompact 10s timeout, SessionStart 5s with compact|resume matcher)
- **Statusline:** command-driven via `statusline.sh`
- **Plugins:** `example-skills@anthropic-agent-skills`

## Infra

- Everything under `~/.claude/` (except `settings.local.json`) symlinked to `Dropbox (Personal)/Claude/Settings/`
- `~/.mcp.json` also symlinked to Dropbox
- `~/.claude/agents/` symlinked to `Settings/agents/` (new in round 2)
- Project memories symlink to `Dropbox (Personal)/Claude/Memories/<project>/`
- `settings.local.json` stays machine-local (not synced)
