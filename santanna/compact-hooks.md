# Compact hooks

## Inspired by

Sant'Anna's context-preservation patterns for maintaining continuity across Claude Code's automatic context compaction.

## What we built

Two shell scripts registered as hooks:

- `pre-compact.sh` — runs on `PreCompact` event (10s timeout)
- `post-compact-restore.sh` — runs on `SessionStart` event, filtered to `compact|resume` session types (5s timeout)

## How it works

### PreCompact: save state

When Claude Code is about to compact the conversation history, `pre-compact.sh` snapshots:

- Timestamp and session ID
- Project directory path
- Current git branch
- `git status` output (uncommitted changes)
- Active plan name (if any)
- Next unchecked task line number (if any)

State is saved to `~/.claude/sessions/<project_hash>/pre-compact-state.json`, where `<project_hash>` is an MD5 of the project directory path. All git/plan collection is best-effort (errors silently ignored).

### SessionStart: restore state

When a session starts after compaction or resume, `post-compact-restore.sh`:

1. Reads the saved JSON state file
2. Prints a markdown summary for Claude: git branch, uncommitted changes, active plan, next task
3. Deletes the state file (one-time use)

This gives Claude enough context to continue where it left off without re-reading the entire conversation history.

## Adaptation from Sant'Anna

Sant'Anna's approach used Python-based agents for context preservation. We adapted this to:

- **Shell scripts** — no Python dependency, runs everywhere, simpler to debug
- **Lightweight JSON state** — just the essentials (git + plan), not a full conversation summary
- **Auto-cleanup** — state file is deleted after restore, no stale state accumulation
- **Hook-based** — uses Claude Code's native hook system rather than custom agent definitions
