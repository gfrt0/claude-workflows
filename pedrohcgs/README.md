# Sant'Anna workflow import

## Source

Pedro Sant'Anna's [`claude-code-my-workflow`](https://github.com/pedrohcgs/claude-code-my-workflow) — a full academic workflow template for Claude Code.

## Scale

- 10 agent definitions
- 22 skills (slash commands)
- 18 rules
- Covers LaTeX, Python, R, CI/CD, project management, paper writing

## Our approach

Cherry-pick ideas that slot into our lighter setup. We don't fork or adopt wholesale — our stack is different (Julia not Python/R, simpler project structure, no CI/CD pipeline) and we prefer fewer, well-understood pieces over a large framework.

## Master adoption table

### Agents

| Agent | Status | Notes |
|-------|--------|-------|
| proofreader | Adopted (modified) | Beamer only, stripped Quarto. See [slides.md](slides.md) |
| slide-auditor | Adopted (modified) | Beamer only, stripped RevealJS/Quarto. See [slides.md](slides.md) |
| pedagogy-reviewer | Adopted (modified) | Beamer focus, overlays instead of fragment reveals. See [slides.md](slides.md) |
| tikz-reviewer | Adopted (modified) | Removed reference to tikz-visual-quality.md rule. See [slides.md](slides.md) |
| verifier | Adopted (modified) | pdflatex not XeLaTeX, no R/.qmd. See [slides.md](slides.md) |
| domain-reviewer | Adopted (modified) | Adapted to economics (identification, econometrics). See [slides.md](slides.md) |
| r-reviewer | Skipped | We use Julia, not R |
| beamer-translator | Skipped | Quarto-specific (translates Beamer to RevealJS) |
| quarto-critic | Skipped | Quarto-specific |
| quarto-fixer | Skipped | Quarto-specific |

### Skills (slash commands)

| Skill | Status | Notes |
|-------|--------|-------|
| commit | Adopted (modified) | Replaces our review-commit. Branch-PR-merge flow. See [commit.md](commit.md) |
| compile-latex | Adopted (modified) | pdflatex, our subfiles layout. See [slides.md](slides.md) |
| create-lecture | Adopted (modified) | Beamer only, our preamble, Zotero bib. See [slides.md](slides.md) |
| proofread | Adopted (modified) | Thin wrapper to proofreader agent, Beamer only. See [slides.md](slides.md) |
| visual-audit | Adopted (modified) | Thin wrapper to slide-auditor agent, Beamer only. See [slides.md](slides.md) |
| pedagogy-review | Adopted (modified) | Thin wrapper to pedagogy-reviewer agent. See [slides.md](slides.md) |
| devils-advocate | Adopted (modified) | 7 challenge dimensions, Beamer focus, economics lens. See [slides.md](slides.md) |
| slide-excellence | Adopted (modified) | 5-agent orchestrator (dropped Quarto content-parity agent). See [slides.md](slides.md) |
| validate-bib | Adopted (modified) | Zotero-symlinked bib, apacite, .tex only. See [infra.md](infra.md) |
| interview-me | Adopted (modified) | Tuned to economics/applied micro. See [research.md](research.md) |
| research-ideation | Adopted (modified) | Emphasises causal identification strategies. See [research.md](research.md) |
| lit-review | Adopted (modified) | Uses Zotero MCP, prioritises econ journals. See [research.md](research.md) |
| context-status | Adopted (modified) | Adapted to our hook paths. See [infra.md](infra.md) |
| learn | Adopted (modified) | Outputs to commands/ (our format). See [infra.md](infra.md) |
| deep-audit | Adopted (modified) | 4-agent audit of our repo structure. See [infra.md](infra.md) |
| review-paper | Adopted (modified) | See [review-paper.md](review-paper.md) |
| data-analysis | Skipped | Our data workflows are Julia-based and project-specific |
| deploy | Skipped | No deployment pipeline |
| extract-tikz | Skipped | We keep TikZ in Beamer source directly |
| qa-quarto | Skipped | Quarto-specific |
| review-r | Skipped | We use Julia, not R |
| translate-to-quarto | Skipped | Quarto-specific |

### Rules

| Rule | Status | Notes |
|------|--------|-------|
| LaTeX rules (multiple) | Adopted (modified) | See [latex-rules.md](latex-rules.md) |
| beamer-quarto-sync | Skipped | Quarto-specific |
| r-code-conventions | Skipped | We use Julia |
| exploration-fast-track | Skipped | Project management overhead |
| exploration-folder-protocol | Skipped | Project management overhead |
| knowledge-base-template | Skipped | Too heavyweight for our setup |
| meta-governance | Skipped | Self-referential governance, unnecessary |
| no-pause-beamer | Skipped | We allow pauses/overlays in Beamer |
| orchestrator-protocol | Skipped | Embedded in our command/agent design instead |
| orchestrator-research | Skipped | Embedded in our command design instead |
| pdf-processing | Skipped | Not relevant |
| plan-first-workflow | Skipped | We use Claude Code's built-in plan mode |
| proofreading-protocol | Skipped | Embedded in proofreader agent instead |
| quality-gates | Skipped | Embedded in individual commands instead |
| replication-protocol | Skipped | R-specific |
| session-logging | Adopted (modified) | Lightweight `/session-log` command instead of always-on rule. See [infra.md](infra.md) |
| single-source-of-truth | Skipped | Good principle but too generic to be a rule |
| tikz-visual-quality | Skipped | Embedded in tikz-reviewer agent instead |
| verification-protocol | Skipped | Embedded in verifier agent instead |

### Hooks

| Hook | Status | Notes |
|------|--------|-------|
| pre-compact / post-compact-restore | Adopted (modified) | See [compact-hooks.md](compact-hooks.md) |
| context-monitor | Skipped | Python-based, replaced by our shell statusline |
| log-reminder | Skipped | Session logging not adopted |
| notify | Skipped | We have our own notification system |
| protect-files | Skipped | Not needed |
| verify-reminder | Skipped | Verification is manual |

---

## 2026-04-23 Update (pedrohcgs `3840e81..d6ce66b`, ~50 commits)

### Adopted

| Pattern | How | Notes |
|---------|-----|-------|
| Summary-parity rule (v1.7.0) | New `~/.claude/rules/summary-parity.md` | Anti-whack-a-mole: when editing a summary paragraph, don't apply surgical word-level fixes -- rewrite the whole paragraph against the body. Abstract > specific in summaries ("On-disk inventory unchanged" beats "30 commands / 11 agents / 5 rules"). Motivating incident (upstream): three consecutive review-bot findings on the v1.6.1 CHANGELOG opening, each surgical fix introducing a new drift. Adapted paths for our setup: added `**/*.tex` and `**/README.md` (papers + per-project READMEs); kept the protocol intact. Added explicit guidance for papers (abstract / intro's "this paper does" / conclusion) and lectures (overview + section-opening slides). |

### Skipped / Deferred

| Pattern | Decision | Reason |
|---------|----------|--------|
| `check-surface-sync.py` + `.sh` | Skipped | Catches cross-doc count drift (README claims N, CHANGELOG says N-1) across 6 monitored surfaces. Upstream has 6 surfaces to keep in sync; we have 2-3 (top-level README + CHANGELOG + per-dir READMEs). The summary-parity *rule* alone covers the same discipline at the document-editing level. If we ever outgrow that, this script can be added as a pre-commit hook. |
| `check-skill-integrity.py` | Skipped | Catches frontmatter `allowed-tools` ↔ body tool-invocation drift, `argument-hint` ↔ flag parity, broken markdown anchors. Useful but requires setup (PreToolUse hook or `/commit` integration) to actually run. Our `/deep-audit` already covers these checks with a slower agent-based review. Revisit if `/deep-audit` misses one we wish it had caught. |
| Post-Flight Verification (v1.7.0 `/verify-claims` + `claim-verifier` agent) | Skipped | Chain-of-Verification (Dhuliawala et al. 2023) runs after a draft to check factual claims in a forked context. Heavyweight -- adds a verification pass to `/lit-review`, `/research-ideation`, `/respond-to-referees`, `/review-paper --peer` outputs. Our current hallucination discipline (Zotero MCP for citations, `[VERIFY]` tags) handles the common cases; the CoVe pattern is interesting but adds latency to every lit-review call. |
| Audit pet-peeves catalogue | Skipped | Upstream's meta-fix for "audit agents keep missing this class of bug." Valuable in-principle but requires a PR-review cadence to grow -- our claude-workflows repo is solo-authored with no external reviewers, so the input stream for catalogue entries is thin. |
| PreCompact blocking (opt-in via env var) | Skipped | Upstream's PreCompact hook can now block compaction during a DRAFT plan so user can approve before losing mid-plan context. We already have `pre-compact.sh` + `post-compact-restore.sh` from their earlier adoption; upgrading to the blocking variant is possible but would need careful hook rewiring to avoid lock-out loops. Small win for the disruption cost; defer unless we hit the specific bug. |
| `/permission-check` skill + `/less-permission-prompts` pointer | Skipped | We already use `fewer-permission-prompts` (built-in Claude Code skill) for the remediation side. The diagnostic side (`/permission-check`) is a nice-to-have but not worth another command slot. |
| Honest-framing cleanup (v1.6.1) | Skipped as content, **adopted as a lens** | Upstream rewrote their docs where claims didn't match reality ("orchestrator is a daemon" when it was a pattern). For us, this is a *lens* to apply during our own README / CHANGELOG writing -- already covered by the new summary-parity rule. |
| New skills: `audit-reproducibility`, `seven-pass-review`, `new-diagram`, `respond-to-referees`, `extract-tikz` expansion | Skipped | Heavier review modes (`seven-pass-review`), R-specific reproducibility (`audit-reproducibility`), Quarto-adjacent TikZ work (`new-diagram`, `extract-tikz`), and a manuscript-revision skill that overlaps with our `/revise-paper` (`respond-to-referees`). None are priority for our simpler setup. |
| New rules: `tikz-measurement.md`, `tikz-prevention.md` | Skipped | TikZ quality-control rules (measurement-based diagnostics + prevention of common TikZ anti-patterns). Our `tikz-reviewer` agent covers the review side; the prevention rules are Quarto-adjacent. |
| New R scripts, TikZ snippet templates, Preambles/header.tex, Bibliography_base.bib | Skipped | Template / scaffolding content for people starting fresh from the pedrohcgs template. Not relevant to our existing setup. |


---

## v2.0 + v2.1 review pass (2026-07-27, `e07d935..be53c12`)

47 commits, the largest jump of any tracked repo: the skill count went from ~30 to 51. Headline upstream work is a flagship `/did-event-study` with Pedro's own methodological sign-off, a `/simulation-study` + `sim-reviewer` pair, `/power-analysis`, an AEA DCAS `/replication-package` builder, and a v2.1 currency pass (Fable 5 refresh, CITATION.cff, model-version checking).

Scope agreed with the user: **`/grant-proposal` plus anything serving slides or papers.** Everything method-specific declined.

### Adopted

| Upstream | Landed as |
|---|---|
| `/grant-proposal` | New `/grant-proposal` — funder profiles reworked to ERC / UKRI-ESRC / NSF / foundation for a UCL-based PI; upstream's `/data-management-plan` and `/capture-environment` delegates folded into sections since we don't have those skills |
| `/humanize` + `humanize-auditor` | New `/humanize` + agent, with econ-specific carve-outs added |
| `/teach-from-paper` | New `/teach-from-paper`, feeding our `/create-lecture` |
| `/syllabus` | New `/syllabus`, same hand-off |
| `/review-paper --variance N` | New mode on our `/review-paper`, reusing our existing 6-way disposition taxonomy |
| `summary-parity` two-strikes generalisation | Our `summary-parity.md` rule |

Two of these are worth calling out as ideas rather than files:

**`--variance` replaces a point estimate with a distribution.** The grounding is AgentReview ([arXiv:2406.12708](https://arxiv.org/abs/2406.12708)): roughly 37% of simulated decisions flip on reviewer-disposition sampling alone. Running two referees once and reporting their verdict hides that entirely. The useful artifact is not the decision spread but the **concern-frequency table** — a concern raised by four of five referees is robust criticism; one raised by one of five may be a taste question you can answer in a cover letter.

**`/humanize` ships no `--rewrite` mode on purpose,** and the reasoning generalises: auto-stripping AI tells substitutes the rewriter's own tells and costs the author's voice. Detection is the expensive half; removal is a one-line cut. We kept that stance and added the econ carve-outs upstream lacks — "robust standard errors" is not a tell, "robust framework" is; and a hedging stack inside an identification passage is usually a substance finding wearing a voice costume.

### Skipped — the method stack

Declined wholesale as too specific to Pedro's own research programme: **`/did-event-study`** + `did-conventions` rule, **`/simulation-study`** + `sim-reviewer` + `simulation-conventions`, **`/power-analysis`**, **`/replication-package`**, **`/stata-replication`** + `stata-code-conventions`, **`/audit-reproducibility`**, **`/capture-environment`**, **`/data-management-plan`**, **`/r-package-check`** + `r-package-conventions`, **`/disclosure-check`**, **`/preregister`** updates.

This is a serious body of work — the DiD skill alone carries a validation log against `mpdta` and Card–Krueger and a real bug found by running it — but it encodes a workflow (openICPSR deposits, `csdid`, MCSE tables, R-package gates) we do not run and will not adopt. `/diagnose` was the borderline call: nominally generic root-cause debugging, but shaped around R/Stata merge-and-factor pathologies.

Also skipped: `/compress-session`, `/promote-memory`, `/new-skill` (overlaps `/create-skill`, whose craft section now comes from mattpocock instead), `/triage-inbox`, `/coauthor-brief`, `/respond-to-eval`, `/scaffold-exercises`, `/submission-disclosures`, the output-styles mechanism, and `git-guardrails.py` / `claim-reconcile.py` hooks.

### Noted, not ported

All six agents we share with upstream (`proofreader`, `slide-auditor`, `pedagogy-reviewer`, `tikz-reviewer`, `domain-reviewer`, `verifier`) changed by exactly three lines each: `model: inherit` → `model: sonnet` plus `effort: high`. Upstream now pins tier and effort per agent rather than inheriting. That is a mechanism decision for our whole fleet, not a per-file port — worth deciding deliberately, and currently undecided.

### What to watch for on the next review

- Whether the **model-routing rule** and per-agent pinning settle into something worth copying wholesale.
- `/review-paper` continues to be the most actively developed skill we share; check it every pass.
- The v2.1 **doc-currency tooling** (`check-model-versions.sh`, surface-sync) is the kind of thing we keep declining on scale grounds. Re-evaluate if our surface count grows.
