# claude-workflows

This repo documents imports from other people's Claude Code workflow configurations into our own setup. Each time we inspect someone's workflow and cherry-pick ideas, we record what we took, what we skipped, and how we adapted it — creating a living reference as we inspect more academic workflows.

See [baseline.md](baseline.md) for a snapshot of our current setup.

## Imports

| Source | GH Username | Date | Directory | Summary |
|--------|-------------|------|-----------|---------|
| Pedro Sant'Anna | pedrohcgs | 2026-03 | [pedrohcgs/](pedrohcgs/) | 6 agents, 20 commands, 3 rules, compact hooks |
| Hugo Sant'Anna | hsantanna88 | 2026-03 | [hsantanna88/](hsantanna88/) | Worker-critic separation, session persistence hooks, humanizer, quality gates |
| Chris Blattman | chrisblattman | 2026-03 | [chrisblattman/](chrisblattman/) | Admin/productivity workflow: 22 skills, email triage, daily brief, voice pack, review-plan |

## Own

Changes we made ourselves (not imported from others):

| Topic | Date | File | Summary |
|-------|------|------|---------|
| Dropbox migration | 2026-03 | [own/dropbox-migration.md](own/dropbox-migration.md) | Consolidated all config into Dropbox with symlinks |
