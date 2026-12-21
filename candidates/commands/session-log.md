---
allowed-tools: Read, Write, Edit, Glob, Bash(ls:*), Bash(wc:*), Bash(date:*), Bash(mkdir:*), Bash(find:*), Bash(stat:*), Bash(test -f:*), Bash(rm:*)
description: "Capture a session: write per-project session log and persist working artifacts. Trigger on 'log this session', 'done', 'wrap up', 'what did we do'."
---

# Session Capture

Capture decisions, follow-ups, working artifacts, and Myriad job state from the current session. Writes a per-project session log and persists substantial unsaved working content.

Aliased as `/done`.

## Arguments

`$ARGUMENTS` can include:
- *(none)* — full capture (decisions + questions + follow-ups + artifacts + context)
- `quick` — abbreviated capture (decisions + follow-ups only, no context, no working-artifacts scan)

## Effort-steering preamble

This skill is structured and templated — extract facts from the conversation into slots and write outputs. Prioritise responding quickly over thinking deeply. Do not re-analyse the session. This is a low-judgment skill; high-effort reasoning is overkill and wastes tokens.

## Steps

### 1. Identify session scope

- **Topic:** 1-2 line summary of what was worked on
- **Project:** the current repo (from `$(pwd)`)
- **Duration:** Brief (<10 exchanges), Medium (10-30), Extended (30+)

**Auto-quick for Brief sessions:** If duration is Brief AND no `quick` flag was passed, apply `quick` mode semantics automatically. Saves 3-6 tool calls per Brief invocation by skipping the context summary and working-artifacts scan. Do NOT auto-apply quick for Medium or Extended sessions.

### 2. Extract content from the conversation

Scan the conversation for:

**Decisions made** — things confirmed or chosen:
- Configuration changes, code/skill edits, policy updates
- Approach selections ("we'll use method X instead of Y")
- Commitments ("will rerun the estimator with `--bootstrap=500`")

**Approaches rejected** *(optional — populate only if the session pivoted away from a tried approach, or a tool/method was attempted, produced a result, and was discarded; skip for micro-adjustments):*
- [Approach] — [why rejected]

**Open questions** — unresolved items needing future attention:
- Questions raised but not answered
- Items deferred to next session
- Blockers waiting on external input

**Follow-ups** — concrete next steps:
- Tasks to do next session
- Things to check, verify, or rerun
- People to contact, documents to review

**Myriad jobs** — record any `qsub` submissions:
- Job ID (from `qsub` stdout, e.g. `Your job 1234567 ("name") has been submitted`)
- One-line description: script, params, what it's testing
- Array jobs: record the parent job ID
- Omit the section entirely if no SGE jobs were submitted this session
- **Heading must be verbatim `## Myriad jobs`** — the SessionStart auto-catchup hook (`~/.claude/auto-catchup.sh`) greps recent session logs for this exact heading to decide whether to run a cluster status check on the next session. Do not rename to `## Currently running`, `## Jobs in flight`, etc.

**Condenser jobs** — record any `tsp` submissions under `## Condenser jobs`:
- The `tsp` label, the output or log path, and a one-line description. IDs restart with the server, so the path is what identifies the job later.
- Omit the section if none were submitted

**Goal** — if `~/.claude/state/goals/$CLAUDE_CODE_SESSION_ID.md` exists:
- Outcome, and whether it was met, partly met, or dropped
- What was done off goal, in one line, and whether it was worth it
- Move PARKED items to Follow-ups

**Pending postprocess** — downstream steps waiting on jobs above:
- What to run, exact command, which job(s) it consumes
- Omit the section entirely if nothing pending

**Artifacts created/modified** — files written, edited, or significantly inspected.

### 2.5 Working artifacts persistence

**Skip if** ALL of: (a) <10 exchanges, (b) no files created/modified, (c) no decisions logged, (d) no agents spawned. **Also skip in `quick` mode.** When skipped, append to the session log a one-liner: `*Working-artifacts scan: SKIPPED ([reason]).*` This is the audit trail — grep for it to detect over-firing.

Otherwise, scan the conversation for substantial working content **not already saved to a file**:
- Restructuring plans, refactor outlines
- Agent review outputs (slide-auditor, paper-referee, methods-referee, etc.) longer than ~30 lines
- Draft text, decision rationale, or analysis that the user might want to revisit

Do **NOT** save:
- Reproducible tool output (git diffs, search results, file listings)
- Content already written to a file in this session
- Trivial intermediate scratch

For each artifact: save to `session_logs/working-notes/YYYY-MM-DD_brief-description.md` with a header (title, source — "from agent X" or "drafted in conversation", and a usage hint — "consult before next refactor pass").

**Budget:** consolidate to 1-3 files maximum. Err toward saving — you can prune unwanted artifacts later.

### 3. Write the session log

Append to `session_logs/YYYY-MM-DD_brief-description.md` (per-project, in the project's `session_logs/` directory). Create the directory if it doesn't exist.

```markdown
# [Date] — [Brief title]

**Project:** [repo name]
**Duration:** [Brief/Medium/Extended]

**Goal:** [outcome] — [met / partly / dropped; off-goal work in one line] (omit if no goal was set)

## What was done
- [1-3 bullet points summarising the work]

## Key decisions
- [Decisions made and why — especially non-obvious ones that git history won't capture]

[If approaches were rejected:]
## Approaches rejected
- [Approach] — [why rejected]

## Myriad jobs
- `<job_id>` — [one-line description: script, params, what it's testing]
- (omit section entirely if no SGE jobs were submitted this session)

## Condenser jobs
- `<label>` -> `<output path>` — [one-line description]
- (omit section entirely if none)

## Pending postprocess
- [If any downstream step is waiting on the jobs above: what to run, how to run it (exact command), and which job(s) it consumes]
- (omit section if nothing pending)

## Open questions
- [Anything unresolved or flagged for later]

## Follow-ups
- [ ] [Action item 1]
- [ ] [Action item 2]

[If working artifacts were saved:]
## Working artifacts
- `session_logs/working-notes/[file.md]` — [what it contains]

[If not `quick`:]
## Context
[2-4 sentence summary of key context a future session would need to pick up where this left off. Include any non-obvious reasoning or constraints discussed.]
```

### 4. Cleanup

**Stray `*.tmp.*` files:** Models routinely leave temp files behind (e.g. `foo.tmp.json`, `draft.tmp.md`). Sweep them every time:

```bash
find . -type f -name '*.tmp.*' -not -path './.git/*' -not -path './node_modules/*' -print
```

If any are found, delete them with `find ... -delete` (same predicates) and report the count + paths in the summary. No confirmation needed — the `*.tmp.*` pattern is specific enough to be safe. Scope is the current project tree (`.`); do not sweep `$HOME` or absolute paths.

**Old session logs:** If `session_logs/` contains more than 50 files, list files older than 90 days (by mtime) — report them to the user but do NOT auto-delete. Lightweight hygiene; deletion is the user's call.

**Working-notes:** If `session_logs/working-notes/` exists, report any files older than 30 days. Same — do not auto-delete.

### 5. Summary

Display a brief confirmation:

```
--------------------
SESSION CAPTURED
--------------------
Topic: [summary]
Project: [repo name]
Decisions: [N] | Open: [N] | Follow-ups: [N] | Artifacts: [N]
[If Myriad jobs:] Myriad: [N] jobs logged ([N] with pending postprocess)
[If working artifacts saved:] Working artifacts: [N] files -> session_logs/working-notes/
[If tmp files swept:] Tmp swept: [N] *.tmp.* files removed
Logged to: session_logs/[file.md]

[If open questions exist:]
!! [N] open questions — pick these up next session

[If follow-ups exist:]
Next time: [most important follow-up item]
--------------------
```

## Principles

- **Per-project, not global.** Session logs live in the project's `session_logs/`, not a single global file. This way logs travel with the repo, can be grepped per-project, and don't accumulate cross-context noise. Add `session_logs/` to `.gitignore` in research repos where the logs shouldn't be committed.
- **Brief over thorough.** A few bullets per section. Focus on *why*, not *what* — the diff shows what changed, the log explains the reasoning. Skip sections that have nothing to say.
- **Only log what isn't obvious from code or commits.** Decisions yes; trivial bug fixes no.
- **Working artifacts persist what would otherwise die in compaction.** Long agent reviews, refactor plans, draft text — anything substantive that wasn't written to a normal file. Skip-gate prevents over-firing.

## Gotchas

- **Never auto-delete.** Pruning is reported, not executed — the user decides when to clean up.
- **Don't fabricate Myriad job IDs.** If you didn't see a `qsub` in the conversation, omit the Myriad section.
- **`session_logs/` may already be gitignored.** That's fine — the file is still readable by `/catchup`, which is what matters.
