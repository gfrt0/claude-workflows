# Adversarial paper review

## Inspired by

- pedrohcgs: adversarial review loop pattern with separate agents playing different roles
- hsantanna88: blind peer referee (domain-referee) and manuscript critic (writer-critic) as independent agents with weighted scoring

## What we built

`/review-paper` slash command (in `commands/review-paper.md`) plus two agents:
- `agents/paper-referee.md` — blind domain-expert referee (contribution, literature, substance)
- `agents/writer-critic.md` — manuscript polish critic (claims-evidence, notation, grammar, LaTeX)

## Design: Two independent reviewers + synthesis

The old design used a Critic/Fixer two-phase approach — the critic identified issues, then a fixer proposed solutions. The new design uses two reviewers with different lenses running in parallel, then synthesises:

- **Paper-referee** — focuses on substance: is the contribution real? Is the literature correctly positioned? Are the arguments convincing? Does not check notation, grammar, or compilation. Produces a scored report (0-100) with a recommendation (Accept / Minor / Major / Reject).
- **Writer-critic** — focuses on polish: do numbers in text match tables? Is notation consistent? Are there AI writing patterns? Does it compile? Produces a scored report (0-100) with a deduction table.

Both run as independent subagents (via Agent tool) so they can't see each other's reports.

The synthesis phase merges their issues into a deduplicated, severity-ordered action list with specific fixes for each item.

## Modes

- `/review-paper` — full review (both agents + synthesis)
- `/review-paper --referee` — paper-referee only (substance check)
- `/review-paper --proofread` — writer-critic only (polish check)

## Why this replaced the old design

The Critic/Fixer separation was a good idea (from pedrohcgs) but the two agents were doing the same kind of work — one identified, one fixed. The new design (from hsantanna88) separates by *what they look at*: substance vs polish. This catches more because the reviewers have genuinely different concerns.

The fixer role is now folded into the synthesis phase — the command proposes specific fixes for each merged issue, rather than spawning a third agent.
