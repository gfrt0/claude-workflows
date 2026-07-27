# QuantumBFS/sci-brain analysis

## Source

Jin-Guo Liu's [`sci-brain`](https://github.com/QuantumBFS/sci-brain) — an AI research-brainstorming plugin for Claude Code / Codex / OpenCode. Not a code project: it is a set of `SKILL.md` interaction protocols plus Python helpers for building paper knowledge bases. QuantumBFS is the Julia quantum-computing org (Yao.jl).

**Upstream pinned at HEAD `3b5ad79` (reviewed 2026-05-28).** Plugin manifest version 0.3.0 (latest release tag is v0.2.0; code is ahead).

## Relationship to pedrohcgs / hsantanna88 / chrisblattman / mattpocock

Independent project, different domain (quantum/condensed-matter physics research, not economics). Overlap is at the meta level: how to structure a research-ideation conversation, ground it in real literature, and persist context across sessions. The closest neighbours in *our* surface are `/research-ideation`, `/interview-me`, and `/lit-review`.

## Scale

- 11 skills (`skills/<name>/SKILL.md`), Python helpers under `skills/*/helpers/`
- 2 named "advisor" profiles (Xi Dai, Lei Wang — distilled real-scientist personas)
- pytest test suite (`tests/`)
- MIT, 47 stars / 7 forks at review time, created 2026-02-25

### Skills inventory

| Skill | What it does |
|-------|--------------|
| `ideas` | Main entry: Socratic research mentor, 4 phases (know you → find problems → dive in → wrap up), optional advisor subagent, cross-session logs |
| `survey` | Parallel literature search across 7 strategies, builds a knowledge base with verified BibTeX |
| `idea-writer` / `review-writer` / `paper-writer` | Report / assessment / manuscript generation (paper-writer encodes von Delft / Martinis figures-first workflow) |
| `researchstyle` / `download-ref` | Index a paper collection (Zotero/PDF/Scholar); fetch refs (Semantic Scholar metadata, PDF + SciHub fallback, markdown render) |
| `incarnate` / `conversation-dump` / `soul-extraction` / `import-dialog` | Advisor pipeline: mine real AI chat logs into a reusable thinking-style profile |

## Lift-worthy patterns

The genuinely novel pieces vs. our setup:

- **Cross-session persistence.** `ideas` writes `user-profile.md` + timestamped session logs, then on relaunch shows a session picker and handles incomplete sessions gracefully ("I never got to say…"). Our research skills were stateless.
- **Literature grounding, never from memory.** Hard rule throughout: verify every BibTeX via CrossRef → Semantic Scholar → MCP → WebFetch. Our `research-ideation` had been citing "2-3 papers" from model memory — the exact anti-pattern.
- **Multi-strategy parallel survey.** 7 angles (landscape, adjacent, cross-vocabulary, cross-method, historical lineage, negative results, benchmarks) deduped and merged. Our `lit-review` was single-pass.
- **Interaction craft.** Staged presentation (surface one idea, gauge, then alternatives) instead of menu dumps; "too clean → check prior art" reflex; acknowledge the human side before strategy; warm "you think, I fetch" stance.

## Adopted (2026-05-28)

Borrowed three things into our existing skills — see [CHANGELOG](../CHANGELOG.md) entry of the same date.

| Pattern | Where it landed |
|---------|-----------------|
| Cross-session persistence (read profile/prior reports at startup) | `/research-ideation` Step 0, `/interview-me` "Before You Start" |
| Append-only session log (interruption-safe) | `/interview-me` only (it is the interruptible one) |
| Literature grounding via `/lit-review`, never from memory + "too clean → check prior art" | `/research-ideation` Step 5, `/interview-me` Phase 6 |
| Multi-strategy parallel search (`--deep`, econ-relevant strategies only) | `/lit-review` |
| Staged presentation (one idea → gauge → alternatives) | `/research-ideation` Step 7 |

The skill files themselves live in `~/.claude/commands/` (Dropbox-synced, not under git); this directory records *what* was borrowed and from *which upstream SHA*.

## Skipped

- **Named-advisor personas + `incarnate`/`soul-extraction` pipeline.** Clever but heavy; overlaps our `/council` and `research-ideation --perspectives`. Distilling a real scientist's "soul" from chat logs is high-maintenance for marginal gain in our workflow.
- **`edge-tts` advisor audio.** Out of scope.
- **The full `ideas` mega-skill (360 lines, one long arc).** We deliberately keep ideation (one-shot report) and interview (turn-by-turn) as separate skills rather than merging into one conversational monolith.
- **`download-ref` / `researchstyle` knowledge-base machinery (`.knowledge/`, rendered markdown, SciHub fallback).** We already use Zotero MCP + project `.bib`; no need for a parallel on-disk KB format.

## What to watch for on the next review

- Whether `survey`'s strategy set evolves (we trimmed to 5 econ-relevant strategies; upstream has 7).
- Whether the advisor pipeline matures into something worth reconsidering.
- Layout churn: upstream broke its on-disk format at v0.3 (`<project>/.knowledge/`); expect more.

---

## v0.3.1 review pass (2026-07-27, `3b5ad79..df5a384`)

35 commits. Upstream's big addition is the **autoresearch** skill family — a 4-stage gated pipeline (`topics` → `db` → `validator` → `run`) that runs batches of attempts in git worktrees and scores them with a machine validator — plus `flow`, `figure-taste`, `paper-reviewer`, `survey-writer`, and `slide-writer`.

### Adopted

| Upstream | Landed as |
|---|---|
| `figure-taste` | New `/figure-taste`, adapted from matplotlib/Typst/SVG rendering to `pdftoppm` over PDF, Beamer frames, and TikZ standalone |
| `flow` | New `/flow`, near-faithful; journal path moved to `quality_reports/`, KB grounding re-pointed at `/lit-review` and prior reports |
| `paper-reviewer`'s figure rules | `writer-critic` agent — orphan exhibits, undiscussed salient features, caption sufficiency, reference direction |

**`figure-taste` closes a real hole.** Our `slide-auditor` and `tikz-reviewer` are `Read, Grep, Glob` agents: they have never seen a compiled frame, only source. This is the first reviewer in our set that renders the artifact and looks at it, which is also why it gates on display context — text size and resolution are unjudgeable without knowing whether the target is a 16:9 slide or a journal column.

**`flow` fills a gap rather than overlapping one.** `/interview-me` elicits the user's decisions; `/research-ideation` opens a space; `/council` polls opinions. Nothing we had throws a relentless solver at one stuck target and *learns from its dead ends*. The CDCL framing earns its keep through the notes: even an EXHAUSTED run delivers a map of what does not work.

### Skipped

- **The `autoresearch` family (5 skills).** Declined as too domain-specific, on the same criterion that ruled out pedrohcgs's DiD stack. Its premise is that a **validator, not a human, decides whether an attempt succeeded** — it wants a sealed gitignored holdout, a Docker-canonical strict environment, a `validate` CLI with negative controls, and batches of ten attempts scored under a hard time limit. That works for CSS-code decoders and tensor-network contraction, where correctness is machine-checkable. No empirical-economics result can be scored that way; we would never clear the validator gate at stage 3.
- **`survey-writer`** — sits on the `.knowledge/` + `download-ref` KB pipeline we declined in the 2026-05 pass, and overlaps `/lit-review`.
- **`paper-reviewer` as a whole skill** — overlaps `/review-paper`; only its figure rules were worth taking.
- **`slide-writer`** — Typst + Touying, with a 300-line gadget zoo and five palettes. We are on Beamer.

### What to watch for on the next review

- Whether `autoresearch` generalises past machine-checkable domains. If a future stage accepted a *human* gate on attempt quality, the loop structure would become interesting for simulation work.
- `figure-taste`'s rubric is stable at 18 rules with deliberate numbering gaps (S4, S6, S10 reserved for axes-with-units, honest-axes, show-uncertainty). Worth taking those three if upstream fills them — honest-axes especially.
