# hsantanna88/clo-author analysis

## Source

Hugo Sant'Anna's [`clo-author`](https://github.com/hugosantanna/clo-author) (formerly hsantanna88) — a fork of [pedrohcgs/claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow) reoriented from lecture production to applied econometrics research. Initially analyzed at v2.0.3 (2026-03-07), updated to v3.1.1 (2026-03-25).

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

## Adoption candidates (from v2.0.3)

Patterns worth considering for future import (not adopted yet):

1. **Protected files hook** — useful when ready to move to dangerous-permissions mode; blocks Edit/Write but not Bash
2. **Three-strikes escalation** — useful ceiling on agent loops, even without the full worker-critic system

---

## v3.0-3.1 Update (2026-03-25)

14 commits since last analysis. Major releases: v3.0.0 (empirical social science expansion + realistic peer review simulation), v3.1.0 (skill detail restoration), v3.1.1 (output organization + path fixes). Username changed from hsantanna88 to hugosantanna.

### Structural changes

- **Massive cleanup:** deleted 16 archived agents, 35 archived skills, 20 archived rules. Lean set remains.
- **Folder rename:** `Paper/` → `paper/` (lowercase, with subdirectories: figures/, preambles/, replication/, sections/, supplementary/, tables/, talks/)
- **New `references/` directory:** `domain-profile.md` moved from rules/ to references/; new `journal-profiles.md` and `journal-profiles.html`
- **GitHub Pages:** docs/ removed from main, served from gh-pages branch
- **Settings:** added `plansDirectory`, output organization setting (by-script default)

### New patterns

#### 1. Editor Agent (NEW)

Journal editor who manages the full review pipeline: desk review → referee selection → editorial synthesis. Not a third referee — synthesizes and decides.

- **Desk review with WebSearch:** Verifies novelty claims before sending to referees. Checks if the paper's contribution has already been published. Desk rejects for wrong fit, no clear contribution, fatal design flaws, or already-done work.
- **Referee disposition system:** 6 dispositions (STRUCTURAL, CREDIBILITY, MEASUREMENT, POLICY, THEORY, SKEPTIC) that shape each referee's intellectual prior. Editor draws from journal-specific referee pool weights — two referees always get different dispositions for productive tension.
- **Pet peeves:** Each referee gets 1 critical + 1 constructive pet peeve from pools of 27/24 options. Makes each review run unique and realistic.
- **FATAL/ADDRESSABLE/TASTE classification:** Editor classifies every referee concern. FATAL = reject driver, ADDRESSABLE = revision item, TASTE = author may push back.
- **R&R support:** Rounds 2-3 with same dispositions/peeves. Round 3 max — no more Major Revisions, only Accept/Minor/Reject.

Source: `.claude/agents/editor.md`

#### 2. Journal Profiles (NEW — expanded from v2.0.3 concept)

30+ economics journal profiles calibrating referee behavior. Each profile specifies:
- Focus, bar, and scope
- How domain and methods referees should adjust priorities
- Typical concerns ("Why should economists outside this field care?")
- Referee pool disposition weights

Covers: AER, Econometrica, JPE, QJE, REStud, AEJ:Applied, AEJ:Policy, JHR, JHE, RAND, JLE, JDE, ECMA, and more. Health econ profile explicitly covers moral hazard/adverse selection, Ashenfelter dip, selection into insurance.

Source: `.claude/references/journal-profiles.md`

#### 3. "What Would Change My Mind" Requirement

Every major comment from both referees MUST include a specific evidence/test that would resolve it. Not "improve this section" but "show pre-trends for years -4 to -1 to rule out differential trends."

Source: `.claude/agents/domain-referee.md`, `.claude/agents/methods-referee.md`

#### 4. Methods Referee Sanity Checks (NEW)

Mandatory pre-scoring checklist:
- **Sign:** Does effect direction make economic sense?
- **Magnitude:** Is effect size plausible?
- **Dynamics:** Do event study pre-trends look like noise?
- **Consistency:** Results stable across specifications?

Plus design-specific focus areas: DiD (parallel trends, event study, no anticipation), IV (first-stage F, exclusion, monotonicity), RDD, structural.

Source: `.claude/agents/methods-referee.md`

#### 5. Unified /review Skill with Mode Flags

Single entry point with auto-detection and explicit overrides:
- `--peer [journal]` → editor + 2 blind referees + editorial synthesis
- `--peer --r2` → R&R second round
- `--stress [journal]` → both referees adversarial (SKEPTIC), double pet peeves
- `--methods` → causal audit (methods-referee standalone, 4-phase, early stopping)
- `--code` → code review
- `--proofread` → writer-critic standalone
- `--replicate [language]` → cross-language replication with numerical comparison

Source: `.claude/skills/review/SKILL.md`

#### 6. Expanded /discover, /analyze, /strategize Skills

- **`/discover`:** 4 modes (interview, lit, data, ideate). Lit mode adds proximity scoring (1-5) and citation chain tracking. Data mode adds feasibility grades (A-D).
- **`/analyze`:** Mandatory `results_summary.md` handoff artifact. Dual-language mode (`--dual r,python`) for cross-validation.
- **`/strategize`:** New PAP mode (`/strategize pap interactive`) for pre-analysis plans with platform templates (AEA/OSF/EGAP).

### Adopted (v3.0-3.1)

| Pattern | How | Notes |
|---------|-----|-------|
| Editor agent | New agent `agents/editor.md` | Desk review + referee selection + editorial synthesis. Adapted to be field-agnostic. |
| Journal profiles | New rule `rules/journal-profiles.md` | Copied with minor adaptations. 30+ econ journal calibrations. |
| Methods referee | New agent `agents/methods-referee.md` | Identification/estimation specialist with sanity checks. Fills gap in our review pipeline. |
| "What would change my mind" | Added to paper-referee.md and methods-referee.md | Concrete resolution tests on every major comment. |
| Referee dispositions + pet peeves | Built into editor agent | 6 dispositions x journal-weighted pools = varied, realistic reviews. |
| R&R multi-round | Added to review-paper.md, paper-referee.md, methods-referee.md | Same referees, same dispositions, check prior concerns. |
| Stress test mode | Added to review-paper.md | Both referees adversarial pre-submission. |
| Causal audit mode | Added to review-paper.md | methods-referee standalone with early stopping. |
| Sanity check checklist | Built into methods-referee.md | Sign, magnitude, dynamics, consistency — mandatory before scoring. |

### Skipped (v3.0-3.1)

| Pattern | Reason |
|---------|--------|
| Pre-analysis plan (`/strategize pap`) | Useful but orthogonal; defer to separate effort |
| Dual-language replication (`--dual`) | Useful but orthogonal; defer to separate effort |
| Mandatory `results_summary.md` | Useful handoff protocol; defer |
| Full orchestrator rewrite | Too heavyweight for our agent count |
| Content standards (booktabs tables) | R-specific conventions; we already follow similar standards |
| Meta-governance "would another researcher benefit?" | Good principle but lightweight enough to just internalize |
| Output organization setting | Project management; not relevant to us |

---

## v4.0-4.2 Update (2026-04-23)

Upstream jumped from v3.1.1 to v4.2.0 in four minor/major releases (~30 commits). Partial adoption this pass -- took the theorist pair; the rest is queued or deferred.

### New in upstream

- **v4.0.0 -- Paper-type architecture.** All 7 worker/critic agents (writer, writer-critic, strategist, strategist-critic, coder, coder-critic, methods-referee) rewritten to be aware of reduced-form / **structural** / theory+empirics / descriptive. The structural path explicitly covers MLE/GMM/SMM/BLP, counterfactuals, convergence, multi-start. Numerical discipline rules added to coder + coder-critic (float guards, CDF clamping, pre-allocation, integer literals).
- **v4.1.0 -- Enforcement layer.** 21 numbered content invariants (INV-1..21). Pre-Flight Reports (strategist + coder must prove inputs read). Grep-based `/tools lint` for R/Python/Julia. PostToolUse lint hook. ADR-style decision records at discovery + strategy stages.
- **v4.1.1 -- Modern LaTeX.** `latexmk`, `tabularray`, `cleveref`, `microtype` required, GitHub Actions compile CI.
- **v4.2.0 -- Theorist pair + style extractor + checkpoint.** `theorist` + `theorist-critic` agents for formal theory sections. `/write style-guide` mines the user's prior papers for voice patterns. `/checkpoint` skill for compaction hygiene.

### Adopted (v4.0-4.2)

| Pattern | How | Notes |
|---------|-----|-------|
| Theorist agent | New `agents/theorist.md` | Formal-theory coauthor. Drafts assumptions, definitions, lemmas, theorems, and proofs. Paper-type aware. Adapted: removed hard dependency on upstream scaffold (`.claude/references/domain-profile.md`, `preambles/header.tex`, `Bibliography_base.bib`) -- references to these are optional now. Added BBL / Rust / BLP / Hotz-Miller anchors to the foundational references table for IO/structural work. |
| Theorist-critic agent | New `agents/theorist-critic.md` | Paired critic. 4-phase review with early-stop (claim triage → proof validity → assumption/statement quality → citations/linkage/polish). Deduction rubric preserved. Dropped INV-7 reference (we don't have content invariants); reframed as generic notation consistency. R&R mode added (matches our paper-referee convention). Optional journal calibration via `~/.claude/rules/journal-profiles.md`. |
| `--theory [journal]` mode on `/review-paper` | Added as a new standalone mode | Dispatches theorist-critic for audits of existing theory sections. Parallel to `--methods` (standalone methods-referee). Journal calibration optional. Early-stop on CRITICAL proof gaps. |
| Paper-type awareness in `methods-referee` | Rewrote `agents/methods-referee.md` | Four evaluation-dimension tables (reduced-form / structural / theory+empirics / descriptive) replace the single fixed dimension table. Structural dimensions explicitly cover MLE/GMM/SMM/BLP/CCP, convergence/multi-start diagnostics, numerical discipline, Lucas critique, and reduced-form-consistency checks on model fit. Paper-type-specific sanity checks (parameter plausibility, model fit on out-of-sample moments, counterfactual magnitude for structural; prediction sharpness for theory+empirics; face validity + magnitude for descriptive). Report header gained `Paper type` + `Design/Approach` fields. R&R mode, journal calibration path, and "what would change my mind" requirement preserved. |
| Paper-type awareness in `writer-critic` | Rewrote `agents/writer-critic.md` | Jumped from 6 to 8 check categories: added **Argument Structure** (paragraph purpose, findings-lead sentences, announcement sentences), **Results Narration** (design-specific narration rubric), and **Paper-Type Coherence** (intro promise must match strategy-section delivery). **Identification Fidelity** gained design-specific completeness tables (DiD/IV/RDD/event study) plus structural / theory+empirics / descriptive completeness checklists. Rewrote the deduction rubric into Critical / Major / Minor tiers with paper-type-specific items (missing design elements, paper-type mismatch). Dropped upstream's dependency on `.claude/rules/content-invariants.md` (we don't have the invariants system). Preserved user's AI-tells list (delve/landscape/multifaceted/moreover as openers) that upstream had dropped. Kept `quality_reports/[NAME]_manuscript_review.md` naming. |
| Paper-referee already paper-type aware | No change | User's `paper-referee.md` Substantive Arguments dimension already has structural-paper-specific bullets ("For structural papers: is the model motivated by data patterns or institutional features?", "why this model and not a simpler alternative?", "how sensitive are counterfactuals to model assumptions?"). Upstream v4's domain-referee is actually *less* paper-type-aware on this axis -- it kept the same 5 generic dimensions. No merge needed. |
| Editor already v4-equivalent | No change | User's `editor.md` and upstream `editor.md` are line-for-line equivalent except for the journal-profiles path. Editor doesn't evaluate papers directly -- it synthesizes referee reports, so paper-type-awareness lives downstream in the referees themselves. No merge needed. |
| Numerical discipline (v4.0 coder/coder-critic) | Rewrote `~/.claude/rules/julia-performance.md` and new `python-performance.md` | Upstream had only 3 Julia patterns and a longer R/Python list. Our adaptation: authoritative principles first (Julia manual + NumPy user guide + SciPy lectures + Numba + pandas perf guide, all cited inline), project lessons second. Two principles emphasized: **allocation reduction** (pre-allocate, in-place ops, views over copies, broadcast fusion) and **memory adjacency** (column-major iteration order for Julia; row-major for NumPy; `@views`/`@inbounds`/`@simd`; C-contiguous vs. F-contiguous inspection). Numerical-discipline block covers float comparison (`isapprox`/`np.isclose`), probability clamping with `eps()`, stability primitives (`log1p`/`expm1`/`logsumexp`/`hypot`), integer discipline, reproducible RNG (`Xoshiro`/`default_rng.spawn`), optimization hygiene (multi-start + convergence flags + Hessian check). Preserved the existing BajariBenkardLevin.jl project lessons section. Python file covers pandas-specific perf (avoid `iterrows`/`apply(axis=1)`, categorical groupby, `df.eval`/`df.query` via numexpr) and Myriad cluster tuning for Python. |

### Deferred (v4.0-4.2)

Queued for future passes:

| Pattern | Reason deferred |
|---------|-----------------|
| `/tools lint` grep-based linter (v4.1) | Upstream has 3 Julia patterns; we'd extend with type-stability, global-scope, `Any[]` anti-patterns. Requires a shell script + settings.json hook. |
| Personal style-guide extractor (v4.2 `/write style-guide`) | Useful, but needs a corpus of prior papers to mine. Paper-type awareness diff has landed (writer-critic is v4-aware), so the prerequisite is met; adoption just needs a decision about whether we want a voice-guide workflow at all. |
| Content invariants (v4.1 INV-1..21) | Overlaps with pedrohcgs's Pre-Flight / content-invariants line. Pick one upstream rather than merging both. |
| Pre-Flight Reports at discovery/strategy (v4.1) | Our `/interview-me` with MUST/SHOULD/MAY output covers the same ground. |
| ADR-style decision records (v4.1) | Overlaps with pedrohcgs Tier 1 decision records; also overlaps with mattpocock's minimal ADR. Pick one if any. |
| latexmk / tabularray / cleveref / microtype (v4.1.1) | Beamer workflow works fine; article-writing wins exist but small. Schedule after next paper-draft cycle so we see the friction first. |
| GitHub Actions compile CI (v4.1.1) | We use Overleaf, not GH Actions. |
| `/checkpoint` skill (v4.2) | Our `/session-log` + auto-catchup is more advanced than upstream's new skill. No import. |
