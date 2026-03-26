# Changelog

## 2026-03-26 — Update tracked workflows, adopt hsantanna88 v3.0-3.1 peer review system

Pulled all 3 clones forward: pedrohcgs (guide update + template cleanup), mattpocock (grill-me tweak), hsantanna88 (v2.0.3 → v3.1.1, 14 commits).

### hsantanna88 v3.0-3.1 — journal-calibrated peer review

**New agents:**
- `editor.md` — journal editor: desk review with WebSearch novelty verification, referee disposition/pet-peeve selection, FATAL/ADDRESSABLE/TASTE classification, R&R multi-round support
- `methods-referee.md` — econometric methods specialist: identification strategy audit, sanity checks (sign/magnitude/dynamics/consistency), 5-dimension scoring, journal calibration

**New rules:**
- `journal-profiles.md` — 30+ economics journal calibration profiles (AER, ECMA, JPE, QJE, REStud, AEJ:Applied, AEJ:Policy, JHR, JHE, RAND, etc.) with referee pool disposition weights

**Updated agents:**
- `paper-referee.md` — added journal calibration, "what would change my mind" requirement on major comments, R&R mode, blind review notation

**Updated commands:**
- `review-paper.md` — rewritten with 7 modes: default (unchanged), `--peer [journal]` (3-phase editor-orchestrated), `--peer --r2` (R&R), `--stress [journal]` (adversarial), `--methods` (causal audit with early stopping), `--proofread`, `--referee`
- `interview-me.md` — grill mode now provides recommended answers for each question (from mattpocock)

### Skipped
- Pre-analysis plan (`/strategize pap`), dual-language replication, `results_summary.md` handoff, full orchestrator — deferred to separate effort

## 2026-03-18 — Adopt Thariq's skills best practices

Source: [Thariq Shaukat](https://www.thariq.io/) article on how Anthropic uses skills internally.

### create-skill.md rewrite
- Added folder-based skill pattern (SKILL.md hub + companion spoke files)
- Gotchas section now a standard template section for all new skills
- Descriptions reframed as triggers ("Trigger on 'X', 'Y'") not summaries
- Added "don't state the obvious" and "describe goals, not tool calls" principles
- Added guidance on companion scripts, skill composition, on-demand hooks, and skill memory

### All 25 commands — trigger-oriented descriptions
- Every description rewritten from summary style ("Compile a Beamer LaTeX slide deck with pdflatex") to trigger style ("Compile LaTeX slides. Trigger on 'compile', 'build the pdf', 'run pdflatex'.")

### Gotchas sections
- Substantive gotchas added to: compile-latex (5), commit (4), create-lecture (4), review-paper (4)
- Empty `## Gotchas` placeholder added to all other commands for future accumulation

### De-railroading
- commit.md condensed from 7 prescriptive steps with bash code blocks to 5 goal-oriented steps

## 2026-03-16 — Adopt mattpocock patterns

Source: [mattpocock/](mattpocock/) analysis. Adopted 7 patterns into commands.

## 2026-03-15 — Adopt chrisblattman/claudeblattman

Source: [chrisblattman/](chrisblattman/) analysis. Adopted /review-plan.

## 2026-03-14 — Adopt writer-critic and paper-referee agents, rebuild /review-paper

## 2026-03-14 — Adopt hsantanna88 humanizer as always-on rule for .tex files

## 2026-03-13 — Dropbox migration

Moved all Claude Code config to Dropbox with symlinks. See README.md for details.

## 2026-03-12 — Initial baseline

First snapshot of commands, agents, rules, and hooks. See [baseline.md](baseline.md).
