# Baseline setup

Current setup inventory, re-verified against the live tree on **2026-07-28**. All config lives in `Dropbox (Personal)/Claude/Settings/` and is symlinked into `~/.claude/`.

Counts are deliberately left out of this line — see the tables below, which are the source of truth. Earlier versions of this file carried a headline count that drifted out of step with its own tables (the Agents table listed 5 of 11 for three months).

## Global CLAUDE.md

Covers three domains:
- **Claude management** — Dropbox sync layout, project memory symlink conventions, new-machine setup script
- **Overleaf** — git auth (username `git`, token from account settings)
- **UCL Myriad cluster** — SSH config (ProxyJump through gateway), SGE scheduler tips, job naming, email notifications, login-node restrictions, pip binary-only installs, CRLF line-ending fixes

## Agents

All in `Settings/agents/`, symlinked to `~/.claude/agents/`.

**Slides and prose**

| Agent | What it does |
|-------|-------------|
| `proofreader` | Grammar, typos, overflow, consistency, academic quality checks for Beamer slides |
| `slide-auditor` | **Merged (2026-07-27).** Slide checker across three lenses: layout (overflow, box fatigue, spacing), TikZ (label overlap, geometric accuracy, visual semantics), and verification (compiles, citations resolve, TikZ standalones fresh). Absorbs the former `tikz-reviewer` and `verifier` |
| `pedagogy-reviewer` | 13 pedagogical patterns + deck-level analysis (narrative, pacing, notation) |
| `domain-reviewer` | Economics substance review: identification, derivations, citation fidelity, code-theory alignment |
| `humanize-auditor` | **New (pedrohcgs, 2026-07).** Detects AI-voice tells in academic prose across 10 categories; report-only. Dispatched on request or by `writer-critic` when tells are dense (the `/humanize` wrapper was retired 2026-07-27) |

**Manuscript review** — dispatched by `/review-paper`, `/revise-paper`, and `/council --type paper`'s successor. Calibrated by `rules/journal-profiles.md`.

| Agent | What it does |
|-------|-------------|
| `writer-critic` | Manuscript polish critic, paper-type aware (reduced-form / structural / theory+empirics / descriptive). Argument structure, claims-evidence alignment, identification fidelity, results narration, LaTeX. Never edits |
| `paper-referee` | Blind peer referee on domain expertise: contribution, literature positioning, substantive argument, external validity, journal fit. Field-agnostic |
| `methods-referee` | Blind peer referee on empirical methods. Paper-type aware — reduced-form identification, structural estimation, theory+empirics, descriptive measurement |
| `editor` | Journal editor: desk-reviews, then synthesizes referee reports into an independent decision. Selects referee dispositions by journal culture; exercises judgment rather than averaging scores |

**Formal theory** — worker/critic pair, dispatched by `/model-build`'s output and `/review-paper --theory`.

| Agent | What it does |
|-------|-------------|
| `theorist` | Theoretical econometrician / mathematical statistician. Drafts assumptions, definitions, lemmas, theorems, proofs — identification, asymptotics, influence functions, semiparametric efficiency, double/debiased ML, bootstrap validity, regularity conditions |
| `theorist-critic` | Paired critic: logical validity, minimality of conditions, measurability/integrability care, notation consistency, correct citation of antecedent results, linkage to the paper's empirical claims |

**Code**

| Agent | What it does |
|-------|-------------|
| `numerical-auditor` | **New (2026-12-29).** Read-only audit of estimation, simulation and solver code for errors that give a plausible wrong number; compares quoted numbers with saved output. Called directly |

## Workflows

In `Settings/workflows/`, symlinked to `~/.claude/workflows/`.

| Workflow | What it does |
|-------|-------------|
| `prior-art` | **New (2026-12-29).** Prior-art search claim by claim, each answer checked by a second agent. Run by `/idea-validate` leg 3 |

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

All in `Settings/commands/`, symlinked to `~/.claude/commands/`. Sixteen commands with no recorded use were moved to `Settings/_retired/` on 2026-12-21; see CHANGELOG.

`done` is a symlink to `session-log`, so the file count is one higher than the number of distinct commands.

| Command | What it does |
|---------|-------------|
| `catchup` | Repo-activity briefing over the last week, including Myriad and Condenser jobs where the machine can reach them |
| `commit` | Full branch-PR-merge cycle: review, commit, push, PR, merge. **Absorbed `/review-commit` (2026-07-27)** |
| `compile-latex` | 3-pass pdflatex + bibtex compilation for subfiles layout |
| `find-setting` | **New (2026-12-21).** Mechanism or model → real markets that fit it: screens, source-family sweep, design traces, a data sheet and an evidence-then-model sketch (Mahoney 2022) for each top setting, 200 MB download limit per idea |
| `idea-validate` | **New (2026-12-21).** Tries to kill one idea: importance (with a best-case conclusion), data, prior art claim by claim (with who is ahead), finishability; six verdicts. `--midway` (2026-12-28) checks a project already under way |
| `interview-me` | One-question-at-a-time structured interview. **`--batch` (mattpocock v1.1, 2026-07):** ask the whole frontier of the decision tree each round instead. Default mode formalises a vague research idea into a Research Spec + Requirements Spec. **`--plan` mode (folds in mattpocock's `grill-me`):** walk an existing plan's decision tree to reach shared understanding. **`--grill` flag:** adversarial tone in either mode. **Updated (QuantumBFS):** reads profile + prior specs at startup, append-only session log (interruption-safe), Phase 6 verifies the gap via `/lit-review` instead of asserting novelty from memory |
| `lit-review` | Structured literature search with Zotero MCP, gap identification, BibTeX extraction. **Updated (QuantumBFS):** `--deep` flag runs parallel multi-strategy search (landscape/adjacent/cross-vocabulary/cross-method/historical), dedupe-merged; callable as a grounding subroutine by ideation/interview. **Updated (claudeblattman, 2026-07):** hollow-arm gate — `--deep` workers report a search log + a verifiable identifier per paper; zero-search/zero-identifier workers are labelled `synthesis-only`, excluded from the dedupe merge, and reported as unverified leads |
| `model-build` | **New (2026-07-27).** Research idea → economic model: Varian's four questions (hard stop if "what adjusts" is unanswerable), contribution paragraph, then an **intuition ledger** — adjacent variations of a worked instance, answered by the user and classified firm / vague / dismissed / prior. Then the simplest model that resolves the vague rows, derived comparative statics, re-anchor, and the moment/data mapping. Writes a Model Memo to the Obsidian vault beside its idea note; produces `theorist`'s input |
| `obsidian-vault` | **New (mattpocock, adapted).** Search/create/link notes in the zettelkasten vault at `/mnt/d/dropbox (personal)/zettelkasten/`. Uses the `obsidian` MCP server (mcp-vault) over raw grep/find. Conventions: title case, mostly flat, wikilinks-only organisation, index notes |
| `research-ideation` | **Rewritten 2026-12-21.** Setting, dataset or puzzle → question: establishes the surprising facts, the user picks the odd one, at most three questions, the best tested with `/idea-validate` before it is shown. Since 2026-12-28 it also lists linkable outside records first, tests its own numbers against a placebo, and counts the cases behind each question |
| `setup-myriad-ssh` | Repairs SSH access to the UCL Myriad cluster — stale ControlMaster sockets, agent state, "too many auth failures" |
| `setup-overleaf-sync` | Configures GitHub Actions workflow for bidirectional GitHub-Overleaf sync |
| `session-log` (alias `done`) | On-demand session log: what was done, key decisions, open questions. One file, two names — `done.md` is a symlink |
| `start` | **New (2026-12-21).** Opens a session: sync, outstanding jobs, outcome, stopping rule and a pre-approved queue. Forward-looking; `/catchup` looks back |

**Retired (2026-07-27), deleted outright — no `_retired/` copy, recoverable only from Dropbox history:** the thin agent wrappers `proofread`, `visual-audit`, `pedagogy-review`, `humanize`; the merged-away `review-commit`, `learn`, `review-plan`; and the narrow one-shots `aspirational-abstract`, `notation-glossary`, `devils-advocate`, `context-status`. Agents `tikz-reviewer` and `verifier` folded into `slide-auditor`.

**Retired earlier (2026-07-27), in `Settings/_retired/`:** `caveman` and `zoom-out`, following upstream's own retirements — see [mattpocock/README.md](mattpocock/README.md). `caveman`'s durable replacement is the **Response style** section of the global `CLAUDE.md`.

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
| `design-checklists/` | Identification checklists for DiD, IV, RDD, event-study, structural, descriptive designs. Lifted from hsantanna88/clo-author 26.05.x (2026-05-15). Consulted by `paper-referee`, `methods-referee`, `/review-paper`, `/research-ideation`, `/interview-me`. |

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
