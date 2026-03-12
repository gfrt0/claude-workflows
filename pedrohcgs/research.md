# Research commands

Three commands for the early stages of research: ideation, literature review, and structured interviews.

## interview-me

Interactive conversational interview that formalises a vague research idea into a structured specification with hypotheses and empirical strategy.

**Adaptation:**
- Phase 4 (Identification) tuned to economics: asks about natural experiments, exogenous variation, identifying assumptions, and testability
- Interview style updated: "Think like an applied micro economist. Push on identification, external validity, and policy relevance."
- Output now includes both a Research Specification and a Requirements Specification (MUST/SHOULD/MAY + clarity status). The requirements spec is adapted from hsantanna88/clo-author's spec-then-plan pattern — it bridges "we discussed an idea" to "here's what to build" by surfacing BLOCKED items before planning begins.
- Removed reference to saving in `quality_reports/` with Sant'Anna's naming (kept same convention but it's a natural fit)

## research-ideation

Generates 3-5 structured research questions from a topic or dataset, ordered from descriptive to causal.

**Adaptation:**
- Expanded identification strategy suggestions to emphasise credible quasi-experimental designs:
  - DiD (including staggered/heterogeneous treatment effects)
  - IV (with first stage and exclusion restriction discussion)
  - RDD (sharp or fuzzy, bandwidth sensitivity)
  - Bunching estimators
  - Synthetic control
  - Shift-share / Bartik instruments
- Added principle: "Emphasise credible identification. Prefer quasi-experimental variation over selection-on-observables arguments."
- Suggested specific datasets: FRED, Census, PSID, LEHD, administrative data
- Removed references to `master_supporting_docs/` and `.claude/rules/` paths

## lit-review

Structured literature search with synthesis, gap identification, and BibTeX extraction.

**Adaptation:**
- Added Zotero MCP tools to `allowed-tools` — searches the user's Zotero library first before falling back to WebSearch
- Added priority for economics journals: AER, Econometrica, QJE, JPE, ReStud, JoE, JBES
- Added priority for working paper series: NBER, CEPR, IZA
- Added "Use Zotero first" to Important section
- Removed references to `master_supporting_docs/` paths
- Output format unchanged — the literature review structure is universal
