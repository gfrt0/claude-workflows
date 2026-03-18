# Changelog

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
