# Commit workflow

## Replaces

`/review-commit` — our original commit command (a simple review-then-commit flow).

## What changed

Sant'Anna's `/commit` skill implements a full branch-PR-merge cycle: create a branch, commit, push, create a PR via `gh`, merge, and clean up. Our old `/review-commit` only did review + commit on the current branch.

We adopted Sant'Anna's full flow because:
- It enforces branch-based development (never commit directly to main)
- PR creation provides a review checkpoint even for solo work
- The `gh pr merge --merge --delete-branch` cleanup is convenient
- The user can still stop after commit (Step 4) if they don't want a PR

## Adaptation

- **Kept** the review step from our original `/review-commit`: read all changed files in full, check for stale comments, debug prints, dead code, inconsistencies. Fix small issues automatically, stop on larger ones.
- **Added** branch creation (Step 4), push + PR creation (Step 5), merge + cleanup (Step 6)
- **Added** escape hatch: "If the user only wants a commit (not a PR), stop after Step 4"
- **Added** `$ARGUMENTS` support: if provided, use as commit message directly
- **Changed** `allowed-tools`: added `Bash(gh *)` for PR operations
- **Changed** co-author tag to `Claude <noreply@anthropic.com>` (same as before)
- **Removed** Sant'Anna's separate staging step (we stage as part of commit, same as before)

## File change

- Deleted: `commands/review-commit.md`
- Created: `commands/commit.md`
