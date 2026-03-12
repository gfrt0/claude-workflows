# Slide-related agents and commands

## Agents

All 6 adopted agents live in `Settings/agents/`. They are read-only reviewers (except verifier which runs compilation) — none edit source files.

### proofreader

Checks grammar, typos, overflow potential, citation consistency, and academic writing quality. Produces a report saved to `quality_reports/`.

**Adaptation:** Stripped all Quarto-specific checks (`.qmd` overflow detection, `font-size` CSS overrides, `@key` citation format). Kept only LaTeX/Beamer checks: overfull hbox detection, `\citet`/`\citep` consistency, `\resizebox` suggestions.

### slide-auditor

Visual layout auditor checking overflow, font consistency, box fatigue, and spacing.

**Adaptation:**
- Removed all RevealJS/Quarto sections: CSS class checks, `.smaller` class, `fig-align`, Plotly chart quality, environment parity (Beamer-to-Quarto comparison), tabset suggestions, speaker notes suggestions
- Removed "Format-Specific Intelligence" bifurcation — now Beamer-only throughout
- Added overfull hbox detection section specific to LaTeX
- Kept the spacing-first fix principle but adapted priorities for LaTeX (`\vspace` instead of CSS margins, splitting slides instead of columns)

### pedagogy-reviewer

Holistic review validating 13 pedagogical patterns and performing deck-level analysis.

**Adaptation:**
- Pattern 5 "Fragment reveals": Changed from Quarto's `. . .` syntax to Beamer overlays (`\only`, `\onslide`, `\pause`)
- Pattern 13 "Two-column comparisons": Changed from `:::: {.columns}` to `\begin{columns}`
- Removed Quarto-specific suggestions throughout (tabsets, speaker notes CSS)
- Deck-level checks: removed references to `.claude/rules/` knowledge base (we don't maintain a notation registry file — consistency is checked against earlier lectures directly)

### tikz-reviewer

Merciless visual critic for TikZ diagram quality. Iterative — keeps reviewing until APPROVED.

**Adaptation:** Minor. Removed the reference to `.claude/rules/tikz-visual-quality.md` (Sant'Anna maintains a dedicated rule file with standard coordinates, colour palettes, and label conventions; we don't). The review criteria themselves are self-contained and needed no changes.

### verifier

End-to-end verification: compilation, warnings, TikZ freshness, citation resolution.

**Adaptation:**
- Changed from XeLaTeX to pdflatex
- Changed directory structure from `Slides/` + `Preambles/` to `tex/slides/` + `tex/preamble/`
- Removed all `.qmd` verification (Quarto rendering, HTML output, Plotly checks, environment parity, CSS class checks)
- Removed all `.R` verification (R script execution, RDS output)
- Removed SVG verification and deployment checks (`docs/` directory)
- Kept: LaTeX compilation, overfull hbox counting, undefined citation detection, PDF verification, TikZ freshness check, bibliography cross-reference

### domain-reviewer

Substantive correctness reviewer — the "Econometrica referee" agent.

**Adaptation:** This was a template agent in Sant'Anna's repo (with placeholder comments like "Customize for your field"). We filled in the template for economics:

- **Lens 1** (Assumption Stress Test → Identification & Causal Inference): Added checks for DiD (staggered adoption, parallel trends), IV (first stage, monotonicity, exclusion restriction), RDD (bandwidth, manipulation), ATT/ATE/LATE/CATE parameter identification, selection-on-observables vs unobservables
- **Lens 4** (Code-Theory Alignment): Added economics-specific pitfalls — packages silently dropping observations, clustering level mismatches, pre-period definition mismatches in event studies
- **Lens 2** (Derivation Verification): Added probability limits, convergence rates, asymptotic distribution checks, variance formula consistency
- **Lens 3** (Citation Fidelity): Added attribution checks for seminal contributions (Heckman vs Imbens vs Angrist etc.)
- Removed references to Sant'Anna's `master_supporting_docs/` and `.claude/rules/` knowledge base paths

## Commands

### compile-latex

3-pass pdflatex + bibtex compilation for our subfiles layout.

**Adaptation:**
- Changed from XeLaTeX to pdflatex
- Changed directory paths: `Slides/` → `tex/slides/`, `Preambles/` → `tex/preamble/`
- Changed BIBINPUTS to point to `tex/` parent (where Zotero bib symlink lives)
- Removed `open`/`xdg-open` step (not useful in WSL)
- Removed `latexmk` alternative (we use explicit 3-pass)

### create-lecture

6-phase gated workflow for building a new lecture deck from papers and materials.

**Adaptation:**
- Changed from `Slides/` to `tex/slides/`
- Changed preamble references to `tex/preamble/`
- Removed all Quarto references (no `.qmd` output, no CSS classes, no tabsets)
- Removed R figure generation — changed to Julia scripts if needed
- Removed knowledge base / notation registry references (check earlier lectures directly)
- Removed `\pause` prohibition (Sant'Anna has a `no-pause-beamer.md` rule; we allow overlays)
- Changed `context: fork` to standard command (we don't use context forking)
- Added constraint: use our subfiles layout (`\documentclass[../main.tex]{subfiles}`)

### proofread, visual-audit, pedagogy-review

Thin wrappers that launch the corresponding agent on a specified file or `tex/slides/`.

**Adaptation:** Changed file paths from `Slides/` and `Quarto/` to `tex/slides/`. Removed `.qmd` file handling. Each command simply identifies the target file and delegates to its agent.

### devils-advocate

5-7 pedagogical challenges across 7 categories.

**Adaptation:**
- Changed category 7 from "Book Vision Challenges" to "Identification Strategy Challenges" — more relevant for economics lectures
- Changed file resolution to `tex/slides/`
- Added "Think like a referee: Where would an economist push back?" to principles
- Removed knowledge base references

### slide-excellence

Multi-agent orchestrator that fans out to 5 specialist agents in parallel, then synthesises.

**Adaptation:**
- Removed Agent 5 "Content Parity" (Quarto-only: compared `.qmd` against `.tex` for frame count, environment mapping, content drift)
- Changed Agent 6 "Substance Review" from optional to standard (Agent 5 in our version)
- Changed file resolution to `tex/slides/`
- Removed `context: fork` (not used in our setup)
- Quality rubric kept as-is
