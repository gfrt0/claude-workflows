---
allowed-tools: Read, Glob, Write, Bash(git fetch:*), Bash(git pull --ff-only:*), Bash(git status:*), Bash(git log:*), Bash(ls:*), Bash(mkdir -p ~/.claude/state/goals), Bash(timeout 20 ssh:*)
description: "Open a work session: sync, check outstanding jobs, set today's outcome and stopping rule. Trigger on 'start', 'let's start', 'open the session', 'set the goal'."
---

# Start

Point this session forward. `/catchup` looks back over a week; this reads one log and sets one goal.

**Input:** `$ARGUMENTS` — optionally the outcome in the user's words. `show` prints the current goal; `clear` removes it.

## Steps

**1. Sync.** `git pull --ff-only`. If it refuses, report why and carry on; never stash, merge or rebase here.

**2. Read the newest file in `session_logs/`.** Take only follow-ups, open questions and jobs. If it is more than 7 days old, suggest `/catchup`.

**3. Check jobs, only if that log lists any.** Probe each cluster the log mentions, in parallel:

- Myriad: `timeout 20 ssh -o BatchMode=yes myriad 'qstat'`
- Condenser: `timeout 20 ssh -o BatchMode=yes lars 'tsp'`

Some machines cannot reach one or both. A failed or timed-out ssh is reported as **"not checked: no access from this machine"** and says nothing about the job. A job missing from the queue has left the queue, which is not the same as finished: look for its output file or its `finished at` line. Condenser's `tsp` IDs restart, so match on the job's label or output path.

**4. Brief, in at most 8 lines:** sync result, job states, the two or three follow-ups that matter.

**5. Set the goal.** If the user gave an outcome, draft the rest and show it. Otherwise propose one from the follow-ups and ask once. Write `~/.claude/state/goals/$CLAUDE_CODE_SESSION_ID.md`:

```
OUTCOME: <what will exist or be known at the end>
SERVES: <the paper's question, in one line>
STOP WHEN: <observable condition, or a time>
MODE: focused | half-focused
QUEUE (already approved, in order):
1. <step> -- if <result>, then <next>
PARKED:
```

Keep it under 20 lines. The queue is worth most in half-focused mode, so fill it with branches ("if A, run B") while the user is paying attention.

## For the rest of the session

- **Take the next step from the queue.** In half-focused mode, run queued steps without asking again. The queue does not authorise anything that would normally need a go-ahead: sending, deleting, spending money, or large cluster batches not named in it.
- **Label any suggestion of your own:** `on goal` (say how it changes the outcome), `side question`, or `idle compute` (worth running only because the machine is free). Offer one, the best, not a menu.
- **"Goal met, stop here" is a complete answer.** Give it as soon as STOP WHEN holds, and say it before proposing anything else.
- **When the queue is empty,** say so. Do not refill it with your own ideas.
- **Third variation on the same step without the answer changing:** stop and say what has been learnt, and whether another try could change the conclusion. If two failed attempts share an assumption, write it down and test it before a third.
- New ideas go under PARKED, in one line, and the work continues.
- If the user changes direction, update the file. It is theirs to change.
