# meleantonio/awesome-econ-ai-stuff

## Source

[`awesome-econ-ai-stuff`](https://github.com/meleantonio/awesome-econ-ai-stuff) by Antonio Mele and contributors, CC0. Reviewed at `dd890d5` on 2027-01-02. A website and catalogue of 17 general-purpose skills for economists. Last change to a skill: 2026-03-22; commits since are the site and dependency bumps.

Read in full: `academic-paper-writer`, `lit-review-assistant`, `research-ideation`, `latex-econ-model`, `general-equilibrium-model-builder`, `latex-tables`, `econ-visualization`, `techdebt`, `code-simplifier`, `sdd`, `commit-push-pr`. Part: `beamer-presentation`, `api-data-fetcher`. Not read: `stata-data-cleaning`, `stata-regression`, `r-econometrics`, `python-panel-data`.

## Adopted

No text. Two ideas in `lit-review-assistant` prompted a rebuild of `/lit-review`, done our own way: [`../candidates/commands/lit-review.md`](../candidates/commands/lit-review.md).

| Idea | Our version |
|---|---|
| Trace citations both ways from seminal papers | Back from the reference lists in the PDFs; forward through the Zotero library and OpenCitations |
| Record the search strategy | A search record in the report, with what failed and what was left out |

## Compared and skipped

- **`lit-review-assistant`**, apart from the two ideas above. No Zotero, no check that a paper exists, no record of full text against abstract. `/lit-review` has all three.
- **`academic-paper-writer`.** Fill-in-the-blank introduction, results and conclusion for a reduced-form paper: OLS, then controls, then fixed effects. It asks whether the paper is theoretical but gives a structure only for empirical ones, with nothing on a model, estimation, fit or counterfactuals. Its introduction opens "[TOPIC] is a fundamental question in economics", against its own advice on first sentences. We have no drafting skill, so the gap is real, but this does not fill it. `writer-critic` covers the review side.
- **`research-ideation`.** Generic prompts and a High/Medium/Low matrix. Ours establishes facts in the data first.
- **`latex-econ-model`, `general-equilibrium-model-builder`.** Textbook notation, and Cobb-Douglas exchange economies. `/model-build` and `theorist` go further.
- **`latex-tables`, `econ-visualization`, `beamer-presentation`.** Basic templates.
- **Engineering skills.** Overlap `/commit` and the built-in `/simplify`; `sdd` is for software features.
