# Baseline setup

Current setup inventory as of 2026-03-17, post-mattpocock import. All config lives in `Dropbox (Personal)/Claude/Settings/` and is symlinked into `~/.claude/`.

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
| `commit` | Full branch-PR-merge cycle: review, commit, push, PR, merge |
| `compile-latex` | 3-pass pdflatex + bibtex compilation for subfiles layout |
| `context-status` | Session health: context usage, preservation hooks, cost tracking |
| `create-lecture` | 6-phase gated workflow for building Beamer lectures from papers |
| `create-skill` | **New (mattpocock).** Meta-skill for designing new commands/agents consistently |
| `deep-audit` | 4-agent parallel audit of agents, commands, rules, hooks consistency |
| `devils-advocate` | 5-7 pedagogical challenges across 7 categories |
| `interview-me` | Conversational interview to formalise research ideas into specifications. **Updated (mattpocock):** `--grill` flag for adversarial mode |
| `learn` | Extract reusable knowledge into a new command file |
| `lit-review` | Structured literature search with Zotero MCP, gap identification, BibTeX extraction |
| `new-research-project` | Scaffolds LaTeX project: directories, preamble, Zotero bib symlink, main doc with subfiles, README, .gitignore |
| `notation-glossary` | **New (mattpocock).** Scan `.tex` for notation definitions, flag ambiguities, produce structured glossary |
| `pedagogy-review` | Wrapper to pedagogy-reviewer agent |
| `proofread` | Wrapper to proofreader agent |
| `refactor-estimation` | **New (mattpocock).** Diagnose and fix architectural problems in estimation code (deep modules, separation of concerns) |
| `research-ideation` | Generate research questions with identification strategies. **Updated (mattpocock):** `--perspectives` flag for 3-agent parallel ideation |
| `review-paper` | Multi-agent manuscript review: paper-referee + writer-critic in parallel, then synthesis |
| `review-plan` | Stress-test a plan with structured expert critique and optional web research |
| `revise-paper` | **New (mattpocock).** Execute manuscript revisions from a review report, with LaTeX-aware editing |
| `session-log` | On-demand session log: what was done, key decisions, open questions |
| `setup-overleaf-sync` | Configures GitHub Actions workflow for bidirectional GitHub-Overleaf sync |
| `slide-excellence` | Multi-agent review: visual + pedagogy + proofreading + TikZ + substance |
| `test-estimation` | **New (mattpocock).** TDD for structural estimators: known-solution, Monte Carlo recovery, gradient checks, snapshots |
| `validate-bib` | Cross-reference citations against Zotero bibliography |
| `visual-audit` | Wrapper to slide-auditor agent |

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
