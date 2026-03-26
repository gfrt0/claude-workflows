# claude-workflows

This repo documents imports from other people's Claude Code workflow configurations into our own setup. Each time we inspect someone's workflow and cherry-pick ideas, we record what we took, what we skipped, and how we adapted it.

See [baseline.md](baseline.md) for a snapshot of our current setup.

## Imports

| Source | GH Username | Date | Directory | Summary |
|--------|-------------|------|-----------|---------|
| Pedro Sant'Anna | pedrohcgs | 2026-03 | [pedrohcgs/](pedrohcgs/) | 6 agents, 20 commands, 3 rules, compact hooks |
| Hugo Sant'Anna | hugosantanna (was hsantanna88) | 2026-03 | [hsantanna88/](hsantanna88/) | v2: worker-critic, humanizer, quality gates. v3: editor agent, journal profiles, methods-referee, peer review modes |
| Chris Blattman | chrisblattman | 2026-03 | [chrisblattman/](chrisblattman/) | Admin/productivity workflow: 22 skills, email triage, daily brief, voice pack, review-plan |
| Matt Pocock | mattpocock | 2026-03 | [mattpocock/](mattpocock/) | 17 dev skills: TDD, architecture, PRDs, issue triage; 7 patterns adopted |

## Own changes

**Dropbox migration (2026-03):** Moved all Claude Code config (`settings.json`, `commands/`, `rules/`, hooks, `.mcp.json`) from `~/.claude/` to `Dropbox (Personal)/Claude/Settings/` with symlinks back. Project memories go to `Dropbox (Personal)/Claude/Memories/<project>/`. New machines get the full setup with one copy-paste script (see `CLAUDE.md`). `settings.local.json` stays machine-local.
