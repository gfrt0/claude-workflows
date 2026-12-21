---
allowed-tools: Read, Glob, Grep, Bash(git log:*), Bash(git diff --stat:*), Bash(git shortlog:*), Bash(gh issue list:*), Bash(gh issue view:*), Bash(gh pr list:*), Bash(gh pr view:*), Bash(gh pr checks:*), Bash(gh repo view:*), Bash(ls:*), Bash(wc:*), Bash(test -f:*), Bash(timeout 20 ssh:*), Bash(tmux rename-session:*)
description: "Catch up on repo activity. Trigger on 'catch me up', 'what happened', 'what did I miss', 'repo status'."
---

# Catch Up

Synthesise recent repo activity into a 60-second briefing.

## Input

`$ARGUMENTS` — optional number of days to look back (default: 7).

## Steps

### 1. Set the time window

Parse `$ARGUMENTS` for a number. Default to 7 days. Compute the `--since` date.

### 2. Gather sources (parallel where possible)

**Git commits:**
```bash
git log --oneline --since="N days ago" --no-merges
git shortlog -sn --since="N days ago" --no-merges
```

**GitHub issues:**
```bash
gh issue list --limit 15 --state all
```

**GitHub PRs:**
```bash
gh pr list --limit 10 --state all
```

**Session logs:**
Glob for `session_logs/*.md`, read any from the time window. While reading, extract any jobs listed under `## Myriad jobs` or `## Condenser jobs` and any `## Pending postprocess` notes.

**Cluster job status** (only for clusters the logs mention):
```bash
timeout 20 ssh -o BatchMode=yes myriad 'qstat'
timeout 20 ssh -o BatchMode=yes lars 'tsp'
```
Some machines cannot reach one or both. Report a failed or timed-out ssh as "not checked: no access from this machine"; it is not evidence about the job. For a job no longer queued, look for the output or log path recorded in the session log before calling it finished. Condenser's `tsp` IDs restart, so match on the label or output path. Classify each job as running, finished (output or `finished at` line present), failed (error in its log), or unknown. Surface failures and pending postprocess steps in **Needs attention**.

**Project memories:**
Read `MEMORY.md` and any recent project-type memory files for ongoing context.

### 3. Synthesise

Group commits by theme (estimation, tests, docs, infra, etc.) — never dump raw log. Cross-reference with issues/PRs to build a coherent narrative.

### 4. Output the catch-up note

Print to conversation (do not save a file):

```
# Catch-up: [repo] — [start date] to [today]

## Commits ([count])
- [theme 1]: [what changed and why]
- [theme 2]: ...

## Issues ([open count] open)
- [recently updated or newly opened — one line each]

## Pull requests
- [open/merged PRs, status, failing checks]

## Session context
- [key decisions and open questions from session logs + memories]

## Needs attention
- [stale PRs, failing checks, blocked issues, anything urgent]
```

## Principles

- **Synthesise, don't list.** Group by theme, explain the *why* behind changes.
- **Flag what matters.** Stale PRs, failing checks, urgent labels — surface these prominently.
- **60-second rule.** If the note takes longer than a minute to read, it's too long.
- **Skip empty sections.** No PRs? Omit the section entirely.
- **Read-only.** This skill never modifies files or repo state.

## Gotchas

- **Never prefix commands with `cd`.** All git/gh commands run from the working directory automatically. Prefixing with `cd "/path/..." &&` breaks the allowed-tools patterns and triggers permission prompts.
- **`gh issue list` / `gh pr list` have no `--sort` flag.** Results come back in default order (updated desc). Don't add `--sort` — it errors out.
