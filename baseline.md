# Baseline setup

Current setup inventory as of 2026-03-12, post-Sant'Anna import. All config lives in `Dropbox (Personal)/Claude/Settings/` and is symlinked into `~/.claude/`.

## Global CLAUDE.md

Covers three domains:
- **Claude management** — Dropbox sync layout, project memory symlink conventions, new-machine setup script
- **Overleaf** — git auth (username `git`, token from account settings)
- **UCL Myriad cluster** — SSH config (ProxyJump through gateway), SGE scheduler tips, job naming, email notifications, login-node restrictions, pip binary-only installs, CRLF line-ending fixes

## Rules

All in `Settings/rules/`, symlinked to `~/.claude/rules/`.

| File | Scope | What it does |
|------|-------|-------------|
| `julia-general.md` | `**/*.jl` | Style conventions, mutation notation, testing practices, WSL environment notes |
| `julia-performance.md` | `**/*.jl` | Type stability, batched linear algebra, threading, profiling, allocation traps (lessons from BajariBenkardLevin.jl) |
| `latex-general.md` | `**/*.tex` | **New (Sant'Anna import).** Subfiles layout, cross-refs via xr-hyper, Zotero/apacite bibliography, macro/theorem conventions, table/figure patterns |

## Commands

All in `Settings/commands/`, symlinked to `~/.claude/commands/`.

| Command | What it does |
|---------|-------------|
| `new-research-project` | Scaffolds LaTeX project: directories, preamble, Zotero bib symlink, main doc with subfiles, README, .gitignore |
| `review-commit` | Staged code review → fix small issues → commit with co-authored footer |
| `review-paper` | **New (Sant'Anna import).** Two-phase adversarial manuscript review: Critic identifies issues across 6 dimensions, Fixer proposes edits. Output to `quality_reports/` |
| `setup-overleaf-sync` | Configures GitHub Actions workflow for bidirectional GitHub ↔ Overleaf sync |

## Hooks

All in `Settings/hooks/`, individual files symlinked into `~/.claude/`.

| Hook | Event | What it does |
|------|-------|-------------|
| `cc-notify-hook` (+ `cc-notify`, `notify.ps1`) | Notification, Stop, SubagentStop | WSL toast notifications via PowerShell/WPF overlay |
| `session-cost-logger.sh` | SessionEnd | Logs per-session cost and accumulates monthly total in `~/.claude/monthly-cost.json` |
| `statusline.sh` | Statusline | Displays session cost, monthly cost, model version, context usage bar |
| `pre-compact.sh` | PreCompact | **New (Sant'Anna import).** Snapshots git state + active plan + next task to JSON before compaction |
| `post-compact-restore.sh` | SessionStart (compact\|resume) | **New (Sant'Anna import).** Restores context from pre-compact snapshot, prints markdown summary |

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
- Project memories symlink to `Dropbox (Personal)/Claude/Memories/<project>/`
- `settings.local.json` stays machine-local (not synced)
