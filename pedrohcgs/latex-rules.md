# LaTeX rules

## Inspired by

Sant'Anna's LaTeX-related rules covering document structure, bibliography management, and cross-referencing conventions.

## What we built

`rules/latex-general.md`, scoped to `**/*.tex`.

## Adaptation

Sant'Anna's rules assume a generic LaTeX setup. We tailored ours to match the specific conventions established by our `/new-research-project` command:

- **Subfiles layout:** Our projects use the `subfiles` document class with a centralized preamble (`preamble.tex`). Each section is a standalone-compilable `.tex` file that imports the shared preamble. The rule enforces this structure.
- **Cross-references:** We use `xr-hyper` for cross-referencing between subfiles, with `\externaldocument` declarations in the preamble. The rule documents this pattern.
- **Bibliography:** We symlink `bibliography.bib` to a Zotero-exported `.bib` file and use `apacite` style (standard in economics). Sant'Anna's setup was more generic; ours is specific about the Zotero integration and citation style.
- **Preamble conventions:** Macro definitions, theorem environments, and package loading all go in `preamble.tex`. The rule specifies where different types of definitions belong.
- **Encoding and line endings:** UTF-8, Unix line endings (important because Dropbox on Windows can introduce CRLF).

## Key content areas

The rule covers:
1. Document structure (subfiles hierarchy, preamble organization)
2. Cross-referencing (xr-hyper setup, label conventions)
3. Bibliography (Zotero symlink, apacite, natbib commands)
4. Macros and theorem environments (where to define, naming conventions)
5. Tables and figures (placement, caption conventions)
6. Common pitfalls (encoding, line endings, compilation order)
7. Writing style: AI pattern avoidance (adopted from [hsantanna88's humanizer](../hsantanna88/README.md#4-humanizer-pass-24-pattern-ai-artifact-detector) — 24 patterns across lexical, structural, rhetorical, and style categories)
