# AI research tooling: novelty-assessment mechanisms and index availability

## What this is

Phase C of the 2026-07-27 social-science scoping pass. Read **for mechanism, not for adoption** — none of these systems is installable here. The question was: what does a defensible automated novelty check actually consist of, and which bibliographic indexes can this setup reach?

The second half — the availability check — is the load-bearing part. A novelty skill that assumes an unreachable API is a no-op.

---

## Part 1 — Mechanisms

### OpenNovelty (arXiv:2601.01576)

An LLM agentic system for "verifiable scholarly novelty assessment", deployed on 500+ ICLR 2026 submissions with public reports. Four phases:

1. **Extract** the paper's core task and its contribution *claims*, and turn them into retrieval queries.
2. **Retrieve** candidate prior work by semantic search.
3. **Analyse** — build a hierarchical taxonomy of core-task-related work, then do **contribution-level full-text comparison**: each extracted contribution against each relevant prior paper, one at a time.
4. **Synthesise** a structured novelty report with **explicit citations and evidence snippets**.

Three properties worth taking:

- **Decompose before comparing.** The unit of comparison is a *single contribution claim*, not "the paper." A paper can be 90% prior work and still novel in the one claim that matters; a paper can look novel in aggregate and be scooped on its only real claim. Aggregate novelty judgments hide both cases.
- **Taxonomy before verdict.** Organising retrieved work by core task before comparing is what surfaces *"closely related papers that authors may overlook"* — the near-miss in an adjacent vocabulary, which is the scooping case that actually bites.
- **Evidence snippets, not assertions.** Every judgment carries the retrieved text it rests on. This is the same contract as our `/lit-review` hollow-arm gate: *an instruction to a subagent is not a control.*

**Limitation, stated by omission.** The abstract claims the system "can identify" overlooked prior work — capability, not coverage. No recall guarantee. Which means the honest output vocabulary is bounded (see next).

### Search-bounded novelty claims (ARS #548, see [`../imbad0202/`](../imbad0202/))

The right epistemics, and cheaper than OpenNovelty. Absolute priority language ("first study to…") is defaulted to a **bounded** form filled from the recorded search strategy plus a `last_searched_at` timestamp, and the verification phase emits `SUPPORTED_WITHIN_SEARCH` or `UNRESOLVED` — **never "globally verified."** The bounding qualifier is carried as a protected hedge so downstream steps cannot silently strip it.

Any novelty verdict we produce should use this vocabulary. "Not found" is a statement about a search, and the search must travel with the claim.

### Literature-Grounded Novelty Assessment of Scientific Ideas (ACL SDP 2025)

Same family, the standard shape: **retrieve → rerank → judge → suggest**. Retrieve candidates, select the most relevant, evaluate novelty against those, propose more-novel variants. The rerank step is what keeps the judge's context small enough to do full-text comparison.

### Can LLMs Generate Novel Research Ideas? (Si, Yang & Hashimoto, arXiv:2409.04109)

The calibration anchor: a >100-researcher blind human study comparing LLM-generated to expert-generated NLP research ideas. Relevant here as a prior, not a mechanism — LLM ideation scores respectably on *judged novelty* while being weaker on *feasibility*, which is precisely the asymmetry the doctrine corpus warns about (Pischke's triage is entirely a feasibility instrument, and it is the leg an LLM will skip). Cited as design rationale for weighting the feasibility gate heavily in [`../candidates/idea-validate.md`](../candidates/idea-validate.md), not as evidence about economics.

### What none of them implement

**Varian's third branch.** All four systems treat "no prior work found" as evidence of novelty. Varian §1.7 treats it as *two* possibilities, and names the more likely one: *"Maybe what you've figured out is not already in the literature. The next possibility is that you are wrong."* A novelty checker that cannot return "either this is new or your analysis is off" is missing the branch a supervisor would actually take. This is the single most valuable thing the doctrine corpus contributes to the tooling side, and it is why [`../candidates/idea-validate.md`](../candidates/idea-validate.md) has an `INCONCLUSIVE — VERIFY THE CLAIM` verdict.

---

## Part 2 — Index availability from this setup

Tested 2026-07-27 by direct HTTP from the working machine, keyless, with a mailto-identified user agent.

| Index | Endpoint | Result | Usable? |
|---|---|---|---|
| **OpenAlex** | `api.openalex.org/works` | `200`, 25 KB, ~80 ms | **Yes** — no key, no rate-limit hit |
| **Crossref** | `api.crossref.org/works` | `200` | **Yes** — no key |
| **arXiv** | `export.arxiv.org/api/query` | `200` over **HTTPS** (HTTP returns `301` and the redirect is not followed) | **Yes** — must use `https://` |
| **Semantic Scholar** | `api.semanticscholar.org/graph/v1/paper/search` | `429 Too Many Requests`, twice, keyless | **No** — needs an API key |
| **Zotero** | MCP, already wired | Connected | **Yes** — personal library only |

### The economics filter works, and it is the R3 instrument

OpenAlex supports field-scoped search without a key:

```
https://api.openalex.org/works
  ?filter=primary_topic.field.id:fields/20,publication_year:>2020
  &search=<query>
  &per-page=25
  &select=id,title,publication_year,doi
```

`fields/20` is *Economics, Econometrics and Finance*. Verified: the unfiltered query `minimum wage monopsony` returns 4,014 works; field-filtered and year-bounded it returns 589, and the top hits are on-topic economics papers ("Minimum Wage Effects and Monopsony Explanations", "The Minimum Wage in a Roy Model with Monopsony", "Monopsony power, offshoring, and a European minimum wage").

This matters beyond convenience. The **ratio** of field-filtered to unfiltered hits is a cheap, grounded signal for "is this an economics question or is it being asked somewhere else" — the R3 criterion. A question whose literature is overwhelmingly outside `fields/20` is either interdisciplinary (fine, but say so) or not an economics question (Decision 2 in [`../research-doctrine/`](../research-doctrine/)).

### Consequences for skill design

1. **Build on OpenAlex + Crossref + arXiv + Zotero.** Do not write Semantic Scholar into a skill as a required leg — it 429s keylessly. If it is used at all it must be an optional enrichment with a documented fallback. (Note: this contradicts `sci-brain`'s verification chain, which we adopted into `/lit-review` in the 2026-05 pass with S2 as a step. Worth re-checking that chain's behaviour under a 429 next time `/lit-review` is touched.)
2. **Full-text comparison is out of reach.** OpenNovelty compares contributions against full texts; we have titles, abstracts, and whatever Zotero holds locally. The comparison unit has to be *abstract-level*, and the verdict vocabulary must reflect that — another argument for `SUPPORTED_WITHIN_SEARCH`.
3. **Working papers are the coverage hole.** In economics the frontier is NBER / CEPR / IZA / SSRN working papers, and OpenAlex coverage of these is uneven while arXiv barely carries economics. Any "has this been answered?" check that reports only journal hits will systematically miss the two-year-old working paper that scoops the idea. The candidate skill must say so in its output rather than let silence read as absence.
4. **Prefer the mechanism to the count** (borrowing [`../flonat/`](../flonat/)'s measurement discipline): "the closest prior work is X, which asks the same question on a different population" is robust; "42 hits" is not.

---

## Sources

All retrieved 2026-07-27.

| Source | Identifier | URL |
|---|---|---|
| OpenNovelty: An LLM-powered Agentic System for Verifiable Scholarly Novelty Assessment | arXiv:2601.01576 | https://arxiv.org/abs/2601.01576 |
| Literature-Grounded Novelty Assessment of Scientific Ideas | ACL SDP 2025 | https://aclanthology.org/2025.sdp-1.9.pdf |
| ResearchStudio-Idea: An Evidence-Grounded Research-Ideation Skill Suite | arXiv:2607.04439 | https://arxiv.org/pdf/2607.04439 |
| Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study | arXiv:2409.04109 | https://arxiv.org/abs/2409.04109 |
| OpenAlex API | — | https://api.openalex.org |
| Crossref REST API | — | https://api.crossref.org |
| arXiv API | — | https://export.arxiv.org/api/query |

**Grounding note.** OpenNovelty and Si et al. were read at abstract level via WebFetch; the SDP 2025 and ResearchStudio-Idea entries were surfaced by search and are listed as leads, **not read** — no claim above rests on either beyond the one-line retrieve-then-rerank characterisation of the former, which came from the search-result summary and should be verified before it is written into a skill. The availability table is first-hand: every row was executed from this machine and the HTTP status recorded.
