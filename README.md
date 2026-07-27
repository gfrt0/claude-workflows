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
| Jin-Guo Liu | QuantumBFS | 2026-05 | [QuantumBFS/](QuantumBFS/) | sci-brain research-brainstorming plugin (11 skills); borrowed persistence, literature grounding, multi-strategy search into lit-review/research-ideation/interview-me |

## Upstream tracking

Last-reviewed upstream HEAD for each tracked repo. When checking for new upstream work, run `git -C _clones/<repo> fetch && git log <sha>..origin/HEAD` against the SHA below, then bump the SHA here after the review pass.

| Repo | Upstream | Last-reviewed SHA | Reviewed on |
|---|---|---|---|
| pedrohcgs/claude-code-my-workflow | [link](https://github.com/pedrohcgs/claude-code-my-workflow) | `be53c12` | 2026-07-27 |
| hsantanna88/clo-author | [link](https://github.com/hsantanna88/clo-author) | `d36c408` | 2026-07-27 (no upstream change) |
| mattpocock/skills | [link](https://github.com/mattpocock/skills) | `ed37663` | 2026-07-27 |
| chrisblattman/claudeblattman | [link](https://github.com/chrisblattman/claudeblattman) | `12e14d4` | 2026-07-27 |
| QuantumBFS/sci-brain | [link](https://github.com/QuantumBFS/sci-brain) | `df5a384` | 2026-07-27 |

## Own changes

**Dropbox migration (2026-03):** Moved all Claude Code config (`settings.json`, `commands/`, `rules/`, hooks, `.mcp.json`) from `~/.claude/` to `Dropbox (Personal)/Claude/Settings/` with symlinks back. Project memories go to `Dropbox (Personal)/Claude/Memories/<project>/`. New machines get the full setup with one copy-paste script (see `CLAUDE.md`). `settings.local.json` stays machine-local.

**Session-capture + auto-catchup closed loop (2026-04):** Rewrote `/session-log` (with `/done` as a symlink alias) to absorb chrisblattman's `done` v1.3 patterns — working-artifacts persistence to `session_logs/working-notes/`, approaches-rejected field, SESSLOG cross-references, handoff.md generation — while keeping per-project logs and Myriad job tracking. Added a new `auto-catchup` mod in [claude-mods](https://github.com/gfrt0/claude-mods) (sibling of `notify` and `spending-tracker`) that registers a `SessionStart matcher:"startup"` hook instructing Claude to run `/catchup` before responding to the first user message. `/catchup` now also reads `~/.claude/handoff.md` for a session-start TL;DR. Together: `/session-log` captures at session end → `handoff.md` + session log persist → next session's `auto-catchup` triggers `/catchup` → `/catchup` reads both and briefs the user automatically.
