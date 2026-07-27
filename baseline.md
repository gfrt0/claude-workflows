# Baseline setup

Current setup inventory as of 2026-03-17, post-mattpocock import. All config lives in `Dropbox (Personal)/Claude/Settings/` and is symlinked into `~/.claude/`.

## Global CLAUDE.md

Covers three domains:
- **Claude management** — Dropbox sync layout, project memory symlink conventions, new-machine setup script
- **Overleaf** — git auth (username `git`, token from account settings)
- **UCL Myriad cluster** — SSH config (ProxyJump through gateway), SGE scheduler tips, job naming, email notifications, login-node restrictions, pip binary-only installs, CRLF line-ending fixes

## Agents

All in `Settings/agents/`, symlinked to `~/.claude/agents/`. **New in round 2.**

| Agent | What it does |
|-------|-------------|
| `proofreader` | Grammar, typos, overflow, consistency, academic quality checks for Beamer slides |
| `slide-auditor` | Visual layout audit: overflow, font consistency, box fatigue, spacing |
| `pedagogy-reviewer` | 13 pedagogical patterns + deck-level analysis (narrative, pacing, notation) |
| `tikz-reviewer` | Merciless TikZ diagram critic: label positioning, geometric accuracy, aesthetics |
| `verifier` | End-to-end compilation verification: pdflatex, warnings, TikZ freshness, citations |
| `domain-reviewer` | Economics substance review: identification, derivations, citation fidelity, code-theory alignment |
| `humanize-auditor` | **New (pedrohcgs, 2026-07).** Detects AI-voice tells in academic prose across 10 categories; report-only. Dispatched by `/humanize` |

## Rules

All in `Settings/rules/`, symlinked to `~/.claude/rules/`.

| File | Scope | What it does |
|------|-------|-------------|
| `julia-general.md` | `**/*.jl` | Style conventions, mutation notation, testing practices, WSL environment notes |
| `julia-performance.md` | `**/*.jl` | Type stability, batched linear algebra, threading, profiling, allocation traps (lessons from BajariBenkardLevin.jl) |
| `python-performance.md` | `**/*.py` | Allocation, memory layout, NumPy/SciPy/pandas idioms, numerical discipline, profiling, parallelism (added 2026-04-23) |
| `latex-general.md` | `**/*.tex` | Subfiles layout, cross-refs via xr-hyper, Zotero/apacite bibliography, macro/theorem conventions, table/figure patterns |
| `summary-parity.md` | `CHANGELOG.md`, `README.md`, `**/README.md` | Anti-whack-a-mole protocol for summary paragraphs (added 2026-04-23 from pedrohcgs v1.7.0) |
| `journal-profiles.md` | sentinel (opted out of auto-load) | Per-journal review-culture calibration for `/review-paper --peer <journal>`. Read on demand by editor / methods-referee / paper-referee / theorist-critic agents and `/deep-audit`. |

**Note on rules auto-load (verified 2026-05-15):** current Claude Code honors the `paths:` YAML frontmatter to decide which rule files to inject into a session's system reminder. Rules without `paths:` are loaded as global user instructions in every session. `journal-profiles.md` uses a never-matching sentinel path (`**/.journal-profiles-loadbearing-sentinel`) to opt out of global auto-injection while staying readable on demand — heavy unscoped injection was correlated with model refusals citing prompt-injection concerns.

## Commands

All in `Settings/commands/`, symlinked to `~/.claude/commands/`.

| Command | What it does |
|---------|-------------|
| `commit` | Full branch-PR-merge cycle: review, commit, push, PR, merge |
| `compile-latex` | 3-pass pdflatex + bibtex compilation for subfiles layout |
| `context-status` | Session health: context usage, preservation hooks, cost tracking |
| `council` | **New (claudeblattman).** Parallel critics + separate-context synthesis. Hard cap 5, single round, no debate. **Updated (2026-07):** every synthesis branch closes on the cross-critique — "what did all N critics miss?" — to catch convergent blind spots. Modes: `--chef-skill` (skill/tool review, no persona files), `--type paper\|plan\|decision` (routes to existing agents) |
| `create-lecture` | 6-phase gated workflow for building Beamer lectures from papers |
| `create-skill` | **New (mattpocock).** Meta-skill for designing new commands/agents consistently. **Updated (mattpocock v1.1, 2026-07):** *Skill craft* section — model-invoked (context load) vs user-invoked (cognitive load), information hierarchy + progressive disclosure, leading words, six failure modes (no-op, negation, premature completion, duplication, sediment, sprawl) |
| `deep-audit` | 4-agent parallel audit of agents, commands, rules, hooks consistency |
| `devils-advocate` | 5-7 pedagogical challenges across 7 categories |
| `interview-me` | One-question-at-a-time structured interview. **`--batch` (mattpocock v1.1, 2026-07):** ask the whole frontier of the decision tree each round instead. Default mode formalises a vague research idea into a Research Spec + Requirements Spec. **`--plan` mode (folds in mattpocock's `grill-me`):** walk an existing plan's decision tree to reach shared understanding. **`--grill` flag:** adversarial tone in either mode. **Updated (QuantumBFS):** reads profile + prior specs at startup, append-only session log (interruption-safe), Phase 6 verifies the gap via `/lit-review` instead of asserting novelty from memory |
| `learn` | Extract reusable knowledge into a new command file |
| `lit-review` | Structured literature search with Zotero MCP, gap identification, BibTeX extraction. **Updated (QuantumBFS):** `--deep` flag runs parallel multi-strategy search (landscape/adjacent/cross-vocabulary/cross-method/historical), dedupe-merged; callable as a grounding subroutine by ideation/interview. **Updated (claudeblattman, 2026-07):** hollow-arm gate — `--deep` workers report a search log + a verifiable identifier per paper; zero-search/zero-identifier workers are labelled `synthesis-only`, excluded from the dedupe merge, and reported as unverified leads |
| `new-research-project` | Scaffolds LaTeX project: directories, preamble, Zotero bib symlink, main doc with subfiles, README, .gitignore |
| `notation-glossary` | **New (mattpocock).** Scan `.tex` for notation definitions, flag ambiguities, produce structured glossary |
| `obsidian-vault` | **New (mattpocock, adapted).** Search/create/link notes in the zettelkasten vault at `/mnt/d/dropbox (personal)/zettelkasten/`. Uses the `obsidian` MCP server (mcp-vault) over raw grep/find. Conventions: title case, mostly flat, wikilinks-only organisation, index notes |
| `pedagogy-review` | Wrapper to pedagogy-reviewer agent |
| `proofread` | Wrapper to proofreader agent |
| `refactor-estimation` | **New (mattpocock).** Diagnose and fix architectural problems in estimation code (deep modules, separation of concerns). **Updated (mattpocock v1.1, 2026-07):** scan scoped to where the change is landing (YAGNI); `codebase-design` vocabulary — module / interface / depth / seam |
| `research-ideation` | Generate research questions with identification strategies. **Updated (mattpocock):** `--perspectives` flag for 3-agent parallel ideation. **Updated (QuantumBFS):** Step 0 reads profile + prior reports for continuity, grounds every citation via `/lit-review` (never from memory) with "too clean → check prior art" reflex, staged presentation (one idea → gauge → alternatives) instead of menu dump |
| `review-paper` | Multi-agent manuscript review: paper-referee + writer-critic in parallel, then synthesis. **`--peer --variance N` (pedrohcgs, 2026-07):** N independently dispositioned referees off one desk review → decision distribution + concern-frequency table instead of a point verdict |
| `review-plan` | Stress-test a plan with structured expert critique and optional web research |
| `revise-paper` | **New (mattpocock).** Execute manuscript revisions from a review report, with LaTeX-aware editing |
| `session-log` | On-demand session log: what was done, key decisions, open questions |
| `setup-overleaf-sync` | Configures GitHub Actions workflow for bidirectional GitHub-Overleaf sync |
| `slide-excellence` | Multi-agent review: visual + pedagogy + proofreading + TikZ + substance |
| `tdd` | **New (mattpocock) + folds in prior `test-estimation`.** General-purpose TDD with vertical-slice tracer bullets, integration-style tests, mock-at-boundaries, Ousterhout deep-modules. **`--estimator` flag** activates the structural-estimator specialisation (known-solution, Monte Carlo recovery, gradient verification, regression snapshots). **Updated (mattpocock v1.1, 2026-07):** loop is red → green; refactoring moved out of the loop into a review handoff |
| `figure-taste` | **New (QuantumBFS, adapted).** Renders a figure/plot/TikZ diagram to an image, looks at it, reads the source, scores 11 general + 7 scientific-plot rules with severity. Gates on display context (slide vs journal column). Report-only. The only reviewer that sees pixels |
| `flow` | **New (QuantumBFS).** CDCL-style autonomous solver for one stuck target: what-if → simulate → analyze/note/backjump → pivot after 3 no-progress trials, notes kept across restarts. Journals every trial; EXHAUSTED runs still deliver the dead-end map |
| `grant-proposal` | **New (pedrohcgs, adapted).** ERC/UKRI/NSF/foundation profiles; scaffolds from an `/interview-me` spec and runs the coherence pass (objectives ↔ methods ↔ budget ↔ timeline ↔ DMP). Refuses to run without a spec |
| `humanize` | **New (pedrohcgs).** Read-only AI-voice audit over 10 categories via the `humanize-auditor` agent. No `--rewrite` mode by design. Econ carve-outs: "robust SEs" is not a tell, "robust framework" is |
| `syllabus` | **New (pedrohcgs).** Sequence by dependency, measurable objectives, assessment scheme, and a week → lecture work-list for `/create-lecture`. Ends on a gap summary |
| `teach-from-paper` | **New (pedrohcgs).** One paper → lecture outline, 3-5 teachable results with intuition and failure mode, slide skeleton for `/create-lecture`, discussion questions, exercise brief. Gates on audience level |
| `validate-bib` | Cross-reference citations against Zotero bibliography |
| `visual-audit` | Wrapper to slide-auditor agent |

**Retired (2026-07-27), in `Settings/_retired/`:** `caveman` and `zoom-out`, following upstream's own retirements — see [mattpocock/README.md](mattpocock/README.md). `caveman`'s durable replacement is the **Response style** section of the global `CLAUDE.md`.

## Hooks

All in `Settings/hooks/`, individual files symlinked into `~/.claude/`.

| Hook | Event | What it does |
|------|-------|-------------|
| `cc-notify-hook` (+ `cc-notify`, `notify.ps1`) | Notification, Stop, SubagentStop | WSL toast notifications via PowerShell/WPF overlay |
| `session-cost-logger.sh` | SessionEnd | Logs per-session cost and accumulates monthly total in `~/.claude/monthly-cost.json` |
| `statusline.sh` | Statusline | Displays session cost, monthly cost, model version, context usage bar |
| `pre-compact.sh` | PreCompact | Snapshots git state + active plan + next task to JSON before compaction |
| `post-compact-restore.sh` | SessionStart (compact\|resume) | Restores context from pre-compact snapshot, prints markdown summary |

## References (on-demand)

`Settings/references/`, symlinked to `~/.claude/references/`. Not auto-loaded; consulted on demand by agents and skills.

| Directory | Contents |
|-----------|---------|
| `design-checklists/` | Identification checklists for DiD, IV, RDD, event-study, structural, descriptive designs. Lifted from hsantanna88/clo-author 26.05.x (2026-05-15). Consulted by `paper-referee`, `methods-referee`, `/review-paper`, `/research-ideation`, `/interview-me`, `/review-plan`. |

## Templates

`Settings/templates/`, symlinked to `~/.claude/templates/`. Scaffolds for `/revise-paper`.

| File | What it scaffolds |
|------|-------------------|
| `response-letter.tex` | LaTeX response-to-referees with colour-coded `\refereecomment{}` / `\response{}` macros |
| `response-tracker.md` | Markdown table tracking comment status (addressed/partial/disagree), revised-paper location, commit hash |
| `diplomatic-disagreement.md` | Phrasings for pushing back on referees |

## Settings

`settings.json` — symlinked from Dropbox:
- **Model default:** `opus`
- **MCP servers:** all project-specific servers enabled
- **Hooks:** wired up as described above (PreCompact 10s timeout, SessionStart 5s with compact|resume matcher)
- **Statusline:** command-driven via `statusline.sh`
- **Plugins:** `example-skills@anthropic-agent-skills`

## Infra

- Everything under `~/.claude/` (except `settings.local.json`) symlinked to `Dropbox (Personal)/Claude/Settings/`
- `~/.mcp.json` also symlinked to Dropbox
- `~/.claude/agents/` symlinked to `Settings/agents/` (new in round 2)
- Project memories symlink to `Dropbox (Personal)/Claude/Memories/<project>/`
- `settings.local.json` stays machine-local (not synced)
