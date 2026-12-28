# frasalvi/claude-plugins-frasalvi: research-companion

## Source

[`plugins/research-companion`](https://github.com/frasalvi/claude-plugins-frasalvi/tree/main/plugins/research-companion) by Francesco Salvi, MIT, version 1.3.0. Reviewed at `933a8bf` on 2026-12-28. Adapted from [andrehuang/research-companion](https://github.com/andrehuang/research-companion) (`733e9e8`), which has three of its eight agents. The other plugins in the repo were not read.

Both rest on [Carlini (2026) — How to win a best paper award](https://nicholas.carlini.com/writing/2026/how-to-win-a-best-paper-award.html), read in full. The author is a computer scientist and describes his process "for my field! yours may differ."

## What it does

One command runs seed → diverge → deepen → compare → evaluate → finalise, using seven agents, with an eighth (`research-strategist`) on request. Each idea gets a folder with a pitch, papers, landscape, evaluation and proposal. Eight principles drawn from the essay guide the agents.

## Adopted

| Idea | Landed in |
|---|---|
| Write the best-case conclusion before doing the work | `/idea-validate` leg 1 |
| Who is ahead, and what is your advantage | `/idea-validate` leg 3 |
| Continue / pivot / kill for a running project | `/idea-validate --midway`, rewritten for economics; design record in [`../candidates/idea-midway.md`](../candidates/idea-midway.md) |

## Skipped

- **The plugin as a whole.** Its trigger overlaps `/research-ideation` and `/idea-validate`. A three-idea session runs about 16 agents, nearly all on Opus.
- **Critic, reviser and proposal agents.** They add opinion on a pitch. No step opens a dataset, and data tests are what have moved our verdicts. Nothing asks what adjusts in equilibrium, what identifies the primitive, or whether the data can be had; the proposal template wants benchmarks, baselines and metrics.
- **Brainstormer.** Its cross-field prompts invite "apply this method to a new industry". Its question about unexamined assumptions is close to `/research-ideation` Step 2.
- **Paper crawler.** Searches DBLP, a computer science index, and OpenAlex with no field filter. The economics filter is in [`../ai-research-tooling/`](../ai-research-tooling/).
- **"How many months until someone else does it" as the novelty test.** Kept only as information. The essay itself says scooping is "generally not worth worrying about".

## Overlap with the economics corpus

One sentence for the idea, testing the riskiest part first and dropping weak projects early are already in [`../research-doctrine/`](../research-doctrine/) (Cochrane, Pischke, Niehaus). On when to read, the essay argues both sides: read everything, then ignore it.
