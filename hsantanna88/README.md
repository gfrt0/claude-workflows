# hsantanna88/clo-author analysis

## Source

Hugo Sant'Anna's [`clo-author`](https://github.com/hsantanna88/clo-author) — a fork of [pedrohcgs/claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow) reoriented from lecture production to applied econometrics research. Currently at v2.0.3 (2026-03-07).

## Relationship to pedrohcgs

Direct fork. v0.1.0 was a straight fork; by v2.0.0 the codebase diverged substantially: 66 files unique to hsantanna88, 57 unique to pedrohcgs, 14 modified in common. The fork replaced pedrohcgs's 10 agents + 22 skills with a 16-agent worker-critic architecture and 10 consolidated skills.

## Scale

- 16 agent definitions (7 worker-critic pairs + 2 blind referees + orchestrator + verifier)
- 10 skills (consolidated from 20+)
- 7 rules (consolidated from 18)
- 4 hooks
- Full project folder structure (Paper/, Talks/, Data/, Replication/, etc.)

## Most useful patterns

### 1. Worker-Critic Separation of Powers

7 creator-critic pairs where critics never edit files and creators can't self-score. Prevents incentive misalignment — a critic who fixes their own findings has incentive to find only fixable issues.

| Worker | Critic | Reviews |
|--------|--------|---------|
| librarian | librarian-critic | Literature coverage, gaps |
| explorer | explorer-critic | Data feasibility, quality |
| data-engineer | coder-critic | Pipeline quality, reproducibility |
| strategist | strategist-critic | Identification validity, assumptions |
| coder | coder-critic | Code quality, reproducibility |
| writer | writer-critic | Manuscript polish, LaTeX quality |
| storyteller | storyteller-critic | Talk structure, audience calibration |

Source: `.claude/rules/agents.md`

### 2. Pre/Post-Compact Hooks for Session Persistence

`pre-compact.py` captures active plan path + status, current task, and recent decisions from session logs, saves to `~/.claude/sessions/<hash>/pre-compact-state.json`. `post-compact-restore.py` reads this state after compaction and prints it into the transcript so Claude picks up where it left off.

More sophisticated than pedrohcgs's version: extracts decisions via regex patterns ("Decision:", "Decided:", "Chose:", etc.), appends compaction note to session log, displays a context survival checklist.

Source: `.claude/hooks/pre-compact.py`, `.claude/hooks/post-compact-restore.py`

### 3. Three-Strikes Escalation Protocol

Worker-critic pairs get max 3 rounds to converge, then escalate per routing table. Prevents infinite loops. Escalation targets vary: coder deadlocks go to strategist-critic (is the strategy implementable?), writer deadlocks go to orchestrator (structural rewrite), strategy deadlocks go to user (fundamental design question).

Source: `.claude/rules/agents.md` (Section 3)

### 4. Humanizer Pass (24-pattern AI artifact detector)

Strips AI writing patterns across 4 categories:
- **Content:** significance inflation ("pivotal moment"), promotional language ("groundbreaking"), vague attributions
- **Language:** AI vocabulary (additionally, delve, foster, garner, interplay, tapestry, underscore, landscape), copula avoidance ("serves as" instead of "is")
- **Style:** em dash overuse, rule of three everywhere, uniform sentence length
- **Communication:** filler phrases ("It's important to note that...")

Runs automatically as final step of the Writer agent. Academic adaptation preserves formal register and technical precision.

Source: `.claude/agents/writer.md`, `.claude/skills/write/SKILL.md`

### 5. Weighted Quality Scoring with Component Floors

7 components weighted (Identification 25%, Paper 25%, Code 15%, Literature 10%, Data 10%, Polish 10%, Replication 5%). Gate thresholds: 80 (commit), 90 (PR), 95 (submission). Submission gate requires overall >= 95 AND every component >= 80. Missing components excluded and weights renormalized.

Source: `.claude/rules/quality.md`

### 6. Spec-Then-Plan with MUST/SHOULD/MAY

For ambiguous tasks: clarifying questions (max 3-5) -> requirements with MUST/SHOULD/MAY priority -> clarity status (CLEAR/ASSUMED/BLOCKED) per aspect -> user approval before planning. Claims to reduce mid-plan pivots by 30-50%.

Source: `.claude/rules/workflow.md` (Section 1)

### 7. Dependency-Driven Orchestration

Phases activate when inputs are satisfied, not sequentially. Can enter mid-pipeline (skip Discovery if you already have data). Targeted re-entry: referee says "control for X" -> routes back to coder only, not through full pipeline. Independent phases run in parallel.

Source: `.claude/rules/workflow.md` (Section 3)

### 8. Protected Files Hook

`protect-files.sh` blocks accidental edits to bibliography, settings, strategy memos, referee reports, and quality score files. Pattern-based on basename. Clean design — easy to customize.

Source: `.claude/hooks/protect-files.sh`

### 9. Journal-Calibrated Peer Review

Profiles for 15 economics journals (Top-5 + top field + strong field) adjusting both domain referee and methods referee priorities. Each profile specifies focus, bar, typical concerns, and how each referee type should adjust. 3-tier fallback: pre-populated profile -> unknown journal + domain profile -> generic.

Source: `.claude/rules/journal-profiles.md`

### 10. Blind Peer Review with Synthesized Decision

Two independent referees (domain-referee and methods-referee), dispatched blind by the orchestrator. Orchestrator synthesizes editorial decision: Accept / Minor Revisions / Major Revisions / Reject.

Source: `.claude/rules/agents.md` (Peer Review section)

## What to skip (too heavyweight / not relevant)

| Pattern | Reason |
|---------|--------|
| Full 16-agent system | We use 6 agents; the worker-critic architecture is interesting as a pattern but too heavy to adopt wholesale |
| `quality_reports/` directory structure | Plans, specs, session logs, research journal — project management overhead |
| Research journal append-only logging | Every agent invocation logged; too much ceremony for our workflow |
| Session report (dual-file sync) | `SESSION_REPORT.md` mirrored to `.claude/SESSION_REPORT.md` — unnecessary |
| Meta-governance amendment protocol | Self-referential governance for template repos |
| Exploration folder protocol | Sandbox with graduation checklist — project management overhead |
| Working paper format rule | Very prescriptive LaTeX formatting (12pt article, titling package, etc.) |
| Content standards (tables/figures) | R-specific (modelsummary, fixest, ggplot conventions) |
| Domain profile template | Fill-in-the-blank for field conventions — interesting but we'd need to populate it |
| Severity gradient by phase | Critics calibrate harshness by project phase — clever but needs the full agent system |

## Adopted

| Pattern | How | Notes |
|---------|-----|-------|
| Spec-then-plan (MUST/SHOULD/MAY) | Merged into `/interview-me` as default final output | The requirements spec is now the landing zone after the interview converges. BLOCKED items surface before planning begins. See [pedrohcgs/research.md](../pedrohcgs/research.md). |
| Humanizer (24-pattern AI detector) | Added to `latex-general.md` rule scoped to `**/*.tex` | Always-on prevention rather than after-the-fact cleanup. Covers lexical, structural, rhetorical, and style tells with academic adaptation. |
| Writer-critic | New agent `agents/writer-critic.md` | Manuscript polish critic: claims-evidence alignment, notation, writing quality, grammar, LaTeX. Adapted to our subfiles layout and pdflatex. |
| Domain-referee → paper-referee | New agent `agents/paper-referee.md` | Blind domain-expert referee: contribution, literature, substance, external validity, journal fit. Made field-agnostic (works for IO/structural, not just applied micro). |
| Blind peer review design | Rebuilt `/review-paper` command | Two independent reviewers (paper-referee + writer-critic) in parallel, then synthesis. Replaces old critic/fixer two-phase design. See [pedrohcgs/review-paper.md](../pedrohcgs/review-paper.md). |

## Adoption candidates

Patterns worth considering for future import (not adopted yet):

1. **Protected files hook** — useful when ready to move to dangerous-permissions mode; blocks Edit/Write but not Bash
2. **Three-strikes escalation** — useful ceiling on agent loops, even without the full worker-critic system
3. **Structural-methods-critic** — would need to be written from scratch using hsantanna88's architecture (4-phase sequential review, early stopping, sanity checks) but with IO/structural content instead of reduced-form causal inference checklists
