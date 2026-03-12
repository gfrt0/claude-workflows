# chrisblattman/claudeblattman analysis

## Source

Chris Blattman's [`claudeblattman`](https://github.com/chrisblattman/claudeblattman) — a productivity-oriented Claude Code workflow for knowledge workers, bundled with a documentation site ([claudeblattman.com](https://claudeblattman.com)). Blattman is a political economist at UChicago Harris, self-described non-coder, who built this as a teaching resource for academics adopting Claude Code.

## Relationship to pedrohcgs / hsantanna88

No code relationship. Completely independent project with a different orientation: admin/productivity (email triage, calendar, meetings, project management, grant writing) rather than research production (slides, papers, estimation code). Minimal agent system (2 review agents) compared to pedrohcgs (10) or hsantanna88 (16). Heavy MCP dependency (Gmail, Google Calendar, Apple Reminders) where the prior two workflows are largely self-contained.

We have Gmail and Google Calendar MCPs configured, so the MCP-dependent patterns here are viable — not hypothetical.

## Scale

- 22 skills (slash commands)
- 2 agent definitions (review-methodology, review-writing)
- 7 configuration templates
- 0 rules files (voice/style guidance lives in templates, not rules)
- 0 hooks
- Documentation site (MkDocs Material) with setup guides, workflow walkthroughs, and a prompt engineering primer

### Skills inventory

| Skill | Domain | MCP dependency |
|-------|--------|----------------|
| morning-brief | Daily dashboard | Gmail, Calendar, (Reminders) |
| checkin | Interactive chief-of-staff session | Gmail, Calendar, (Reminders, Granola) |
| triage-inbox | 14-phase email classification | Gmail |
| schedule-query | Calendar queries | Calendar |
| announcement-digest | Institutional email digest | Gmail |
| todo-add | Add reminders | Reminders |
| todo-queue | View reminder queue | Reminders |
| todo-review | Review/prune reminders | Reminders |
| goals-review | OKR tracking with evidence gathering | Gmail, Calendar, (Reminders) |
| weekly-review | Week-in-review synthesis | Gmail, Calendar, (Granola) |
| done | Session-end capture | None |
| review-plan | Pre-mortem stress test of plans | None (web search optional) |
| prompt | Convert casual requests to structured prompts | None |
| prompt-only | Format-only variant of prompt | None |
| prompt-refine | Iterative prompt improvement | None |
| proposal-write | Grant proposal drafting | None |
| proposal-revise | Grant proposal revision | None |
| tax-guide | Tax workflow | None |
| setup-project-management | Project tracker scaffolding | None |
| tips-scout | Scan for Claude Code tips | Web search |
| tips-curate | Curate scouted tips | None |
| tips-integrate | Integrate curated tips into config | None |

### Agents

| Agent | Purpose |
|-------|---------|
| review-methodology | Empirical social science methodology critique (causal language, identification, statistics, robustness, data) |
| review-writing | Writing quality review |

### Templates

| Template | Purpose |
|----------|---------|
| claude-md-template.md | Starter CLAUDE.md with role, tools, preferences, projects |
| email-policy-template.md | VIP tiers, archival rules, label IDs |
| calendar-policy-template.md | Calendars, working hours, timezone |
| triage-config-template.md | Classification thresholds, vendor domains, overrides |
| email-voice-template.md | Email writing voice spec |
| voice-pack-template.md | Three-layer voice capture (macro-structure, rhetorical moves, micro-style) |
| goals-yaml-template.yaml | Quarterly OKRs with push levels |

## Most useful patterns

### 1. Voice Pack Template (three-layer voice capture)

The most transferable artifact in the repo. Structures voice capture at three levels:

- **Macro-structure:** canonical outlines per deliverable type (memo, proposal, summary)
- **Rhetorical moves:** repeated patterns (lead with claim, quantify, name risks, end with ask)
- **Micro-style:** sentence-level rules (short topic sentences, active voice, concrete verbs)

Includes a testing protocol (10-prompt test suite, 6-dimension rubric, A/B testing across versions) and a maintenance workflow (weekly failure patching, monthly pruning). The insight that examples beat rules for voice consistency is well-supported and worth internalising.

Source: `templates/voice-pack-template.md`

### 2. Review-Plan (pre-mortem stress test)

Six-dimension critique of any plan: pre-mortem ("it's 3 months later and this failed — why?"), completeness, feasibility, best-practice alignment, sequencing, specificity. Auto-detects domain to assign expert role. Red/Yellow/Green severity classification. Optionally launches a subagent for fresh-context review (avoids planner bias). Supports quick/standard/deep modes controlling web research intensity.

Complements our plan mode well — plan mode creates, this critiques.

Source: `skills/review-plan.md`

### 3. Email Triage (14-phase scoring system)

Sophisticated inbox classification: adaptive search windows from last-run timestamp, two-search strategy for expenses (unread + read-but-unlabeled), VIP protection preventing auto-triage of important contacts, 7-day deduplication history, filter-bypass recovery for forwarded mail. Categories: @ToRead, @Announcements, @School, Expenses (3 tiers), Auto-Archive, @Family, @FYI.

We have Gmail MCP, so this is technically viable. The defensive engineering is strong: graceful degradation, deduplication, VIP guardrails.

Source: `skills/triage-inbox.md`

### 4. Graceful Degradation Pattern

Skills check for MCP availability at startup and adapt rather than fail. Morning brief runs 7 phases; if Gmail MCP is missing, it skips email phases and still delivers calendar + reminders + goals. This pattern appears consistently across the MCP-dependent skills.

Worth adopting in our own MCP-dependent commands (Zotero, etc.).

### 5. Done / Session Capture

Structured session-end capture: decisions made, open questions, follow-ups with owners, artifacts created/modified. Writes two outputs: append to `~/Documents/session-log.md` (reverse chronological) and overwrite `~/.claude/handoff.md` (next-session context). Supports `quick` mode (decisions + follow-ups only) and project tagging.

More structured than our `/session-log`. The handoff file concept (condensed context for next session) is the novel piece.

Source: `skills/done.md`

### 6. Morning Brief (daily dashboard)

7-phase sequential execution: health check, config load, calendar query (with lookahead), reminders, Gmail scan (VIP unread, waiting-for detection), enrichment (auto-triage, meeting context, weather), and assembly with priority suggestions. Hard deadlines detected by keyword matching ("due", "deadline", "submit", "file", "renew", "pay"). Optional email delivery as HTML draft.

With our Gmail + Calendar MCPs, this is a viable daily workflow command.

Source: `skills/morning-brief.md`

### 7. Check-In (interactive chief-of-staff)

7-phase interactive session (10-15 min): data fetching, optional triage, status display, reminder management, meeting prep, email drafting, priority setting. Time-aware (morning/afternoon/evening framing). Enforces sequential phase execution — only explicit arguments (`no-email`, `no-reminders`) allow skipping. Interactive batching: collects all user decisions before executing MCP calls.

Source: `skills/checkin.md`

### 8. Goals/OKR Integration

`goals.yaml` defines quarterly objectives with weighted scoring and configurable push levels. Goals feed into morning brief (alignment suggestions), checkin (priority framing), and goals-review (biweekly assessment with evidence from email/calendar/meetings). The push level concept — controlling how aggressively other tools nudge about priorities — is a clean abstraction.

Source: `skills/goals-review.md`, `templates/goals-yaml-template.yaml`

### 9. Prompt Engineering Commands

`/prompt` converts casual requests into structured prompts with three depth modes (light/standard/deep), then executes immediately. `/prompt-refine` iterates on prompt quality. `/prompt-only` formats without executing. Useful meta-skill for non-technical users learning to work with Claude.

Source: `skills/prompt.md`, `skills/prompt-refine.md`, `skills/prompt-only.md`

### 10. Continuous Improvement Pipeline

Three-skill loop: `/tips-scout` scans web for new Claude Code patterns, `/tips-curate` filters and ranks discoveries, `/tips-integrate` merges curated tips into the user's config with scanning rules. Systematic approach to keeping a Claude Code setup current.

Source: `skills/tips-scout.md`, `skills/tips-curate.md`, `skills/tips-integrate.md`

## What to skip

| Pattern | Reason |
|---------|--------|
| Proposal writing skills | Grant-writing workflow, not relevant to our current work |
| Tax workflow | Personal finance, not relevant |
| Weekly review (transcript synthesis) | Requires Granola transcription we don't use |
| Apple Reminders integration (todo-*) | macOS-only; we're on WSL |
| MkDocs site infrastructure | Documentation hosting, not workflow |
| Setup-project-management | Generic project tracker scaffolding |
| Review agents (review-methodology, review-writing) | We already have paper-referee and writer-critic from hsantanna88; Blattman's are simpler |
| Tips scout/curate/integrate | Interesting meta-pattern but too much ceremony for our setup size |
| Prompt engineering commands | We don't need a meta-layer for prompt formatting |

## Adopted

| Pattern | How | Notes |
|---------|-----|-------|
| Review-plan | New command `commands/review-plan.md` | 6-dimension plan stress test with fresh-context subagent review. Added structural econometrics/IO domain signals. Adapted to use Agent tool instead of Task tool. |

## Adoption candidates

Patterns worth considering for future import, roughly ordered by expected value:

1. **Morning brief** — daily dashboard combining calendar + email + priorities. We have the MCPs; needs config files (email-policy, calendar-policy, goals.yaml) to be populated.
2. **Email triage** — 14-phase inbox classification. Viable with our Gmail MCP. Needs config (triage-config, email-policy) but would save real time.
3. **Check-in** — interactive chief-of-staff session. Depends on same config as morning brief + triage. Worth adopting together as a bundle.
4. **Structured session capture** — enhance our `/session-log` with explicit decisions/open-questions/handoff structure. The handoff file (`~/.claude/handoff.md`) as next-session context is a clean idea.
5. **Graceful degradation** — worth adopting as a pattern in our MCP-dependent commands (e.g., `/lit-review` with Zotero). Check availability, adapt, don't fail.
6. **Voice pack template** — if we start doing more prose writing (papers, memos), the three-layer capture + testing protocol is the best-structured approach we've seen for voice consistency.
7. **Goals/OKR tracking** — standalone it's just a YAML file, but it gains value when morning brief and checkin are adopted (goals feed into priority suggestions).
