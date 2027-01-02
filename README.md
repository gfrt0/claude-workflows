# claude-workflows

This repo documents imports from other people's Claude Code workflow configurations into our own setup. Each time we inspect someone's workflow and cherry-pick ideas, we record what we took, what we skipped, and how we adapted it.

See [baseline.md](baseline.md) for a snapshot of our current setup.

## Imports

| Source | GH Username | Date | Directory | Summary |
|--------|-------------|------|-----------|---------|
| Pedro Sant'Anna | pedrohcgs | 2026-03 | [pedrohcgs/](pedrohcgs/) | 6 agents, 20 commands, 3 rules, compact hooks |
| Hugo Sant'Anna | hugosantanna (was hsantanna88) | 2026-03 | [hsantanna88/](hsantanna88/) | v2: worker-critic, humanizer, quality gates. v3: editor agent, journal profiles, methods-referee, peer review modes |
| Chris Blattman | chrisblattman | 2026-03 | [chrisblattman/](chrisblattman/) | Admin/productivity workflow: 22 skills, email triage, daily brief, voice pack, review-plan |
| Matt Pocock | mattpocock | 2026-03 | [mattpocock/](mattpocock/) | 17 dev skills: TDD, architecture, PRDs, issue triage; 7 patterns adopted |
| Jin-Guo Liu | QuantumBFS | 2026-05 | [QuantumBFS/](QuantumBFS/) | sci-brain research-brainstorming plugin (11 skills); borrowed persistence, literature grounding, multi-strategy search into lit-review/research-ideation/interview-me |
| Scott Denney | scdenney | 2026-07 | [scdenney/](scdenney/) | open-science-skills: 40 skills codified from social-science methodological texts; estimand ladder, "beat credible competitors", stake-not-gap framing |
| flonat | flonat | 2026-07 | [flonat/](flonat/) | flonat-research: ~90 skills, 14 rules; `mark-unverified` extended to self-authored mathematics, measurement discipline, failure-mode register |
| Cheng-I Wu | imbad0202 | 2026-07 | [imbad0202/](imbad0202/) | academic-research-skills: FINER-scored research questions, search-bounded novelty claims, advisory-first discipline |
| Weizhena | Weizhena | 2026-07 | [Weizhena/](Weizhena/) | Deep-Research-skills: schema-first research fan-out, resume-by-artifact |
| Francesco Salvi, from Andre Huang | frasalvi | 2026-12 | [frasalvi/](frasalvi/) | research-companion plugin, built on Carlini's essay: best-case conclusion and "who is ahead" added to `/idea-validate`, plus a `--midway` check for projects under way; plugin not installed |
| James Traina, from Every | James-Traina | 2026-12 | [James-Traina/](James-Traina/) | compound-science plugin for structural econometrics, process adapted from compound-engineering; prompted our `numerical-auditor` agent; plugin not installed |
| Antonio Mele and contributors | meleantonio | 2027-01 | [meleantonio/](meleantonio/) | awesome-econ-ai-stuff: 17 generic skills for economists. No text adopted; prompted a rebuild of `/lit-review` around the Zotero PDFs |
| Haiping Xu | HaipingXu | 2026-07 | [HaipingXu/](HaipingXu/) | social-science-claude-scholar: advertised as econ/polisci, is a SuperClaude fork. Nothing adopted; tracked so the blurb is not re-litigated |

## Tracked sources (non-repo)

Essays and papers on how research is done, tracked separately from the SHA-based repos because they do not version. Analysis and synthesis live in [research-doctrine/](research-doctrine/) and [ai-research-tooling/](ai-research-tooling/); those READMEs carry the full per-source tables, including a standing backlog of catalogued-but-unread items.

| Corpus | Directory | Anchor sources | Retrieved |
|---|---|---|---|
| Economics research doctrine | [research-doctrine/](research-doctrine/) | Varian (1997), Cochrane (2005), Pischke (2012), Niehaus (2019), Kudamatsu | 2026-07-27 |
| AI novelty-assessment tooling + index availability | [ai-research-tooling/](ai-research-tooling/) | OpenNovelty (arXiv:2601.01576), Si et al. (arXiv:2409.04109); OpenAlex / Crossref / arXiv / Semantic Scholar reachability | 2026-07-27 |

## Adoption candidates

Designed here before installation; status per skill in [candidates/](candidates/).

| Candidate | Gap it closes |
|---|---|
| [`/model-build`](candidates/model-build.md) | Research idea → economic model (primitives, equilibrium, comparative statics, moment mapping) |
| [`/idea-validate`](candidates/idea-validate.md) | Is one idea important, feasible, new and finishable? |
| [`/find-setting`](candidates/commands/find-setting.md) | Mechanism or model → the markets that fit it |
| [`/setup-research-project`](candidates/commands/setup-research-project.md) | An idea worth pursuing → its own private repository and a handoff |
| [`/start`](candidates/commands/start.md) | Open a session: sync, jobs, outcome, stopping rule, queue |
| [`numerical-auditor`](candidates/agents/numerical-auditor.md) (agent) | Independent check of estimation code for errors that give a plausible wrong number |

## Upstream tracking

Last-reviewed upstream HEAD for each tracked repo. When checking for new upstream work, run `git -C _clones/<repo> fetch && git log <sha>..origin/HEAD` against the SHA below, then bump the SHA here after the review pass.

| Repo | Upstream | Last-reviewed SHA | Reviewed on |
|---|---|---|---|
| pedrohcgs/claude-code-my-workflow | [link](https://github.com/pedrohcgs/claude-code-my-workflow) | `fe70774` | 2026-12-21 |
| hsantanna88/clo-author | [link](https://github.com/hsantanna88/clo-author) | `142c9f7` | 2026-12-21 |
| mattpocock/skills | [link](https://github.com/mattpocock/skills) | `6634aff` | 2026-12-21 |
| chrisblattman/claudeblattman | [link](https://github.com/chrisblattman/claudeblattman) | `6eabccb` | 2026-12-21 (check yearly) |
| QuantumBFS/sci-brain | [link](https://github.com/QuantumBFS/sci-brain) | `1f433a9` | 2026-12-21 |
| scdenney/open-science-skills | [link](https://github.com/scdenney/open-science-skills) | `9048a97` | 2026-12-21 (history rewritten upstream) |
| flonat/flonat-research | [link](https://github.com/flonat/flonat-research) | `fbb0d35` | 2026-12-21 |
| imbad0202/academic-research-skills | [link](https://github.com/imbad0202/academic-research-skills) | `03fec68` | 2026-12-21 (check yearly) |
| frasalvi/claude-plugins-frasalvi | [link](https://github.com/frasalvi/claude-plugins-frasalvi) | `933a8bf` | 2026-12-28 (only `plugins/research-companion`; check yearly) |
| James-Traina/compound-science | [link](https://github.com/James-Traina/compound-science) | `1ddb81f` | 2026-12-29 (no commits since 2026-03-29; check yearly) |
| meleantonio/awesome-econ-ai-stuff | [link](https://github.com/meleantonio/awesome-econ-ai-stuff) | `dd890d5` | 2027-01-02 (only `_skills`; no skill changed since 2026-03-22; check yearly) |

No longer tracked (2026-12-21): Weizhena/Deep-Research-skills and HaipingXu/social-science-claude-scholar, both inactive.

## Own changes

**Dropbox migration (2026-03):** Moved all Claude Code config (`settings.json`, `commands/`, `rules/`, hooks, `.mcp.json`) from `~/.claude/` to `Dropbox (Personal)/Claude/Settings/` with symlinks back. Project memories go to `Dropbox (Personal)/Claude/Memories/<project>/`. New machines get the full setup with one copy-paste script (see `CLAUDE.md`). `settings.local.json` stays machine-local.

**Session-capture + auto-catchup closed loop (2026-04):** Rewrote `/session-log` (with `/done` as a symlink alias) to absorb chrisblattman's `done` v1.3 patterns — working-artifacts persistence to `session_logs/working-notes/`, approaches-rejected field, SESSLOG cross-references, handoff.md generation — while keeping per-project logs and Myriad job tracking. Added a new `auto-catchup` mod in [claude-mods](https://github.com/gfrt0/claude-mods) (sibling of `notify` and `spending-tracker`) that registers a `SessionStart matcher:"startup"` hook instructing Claude to run `/catchup` before responding to the first user message. `/catchup` now also reads `~/.claude/handoff.md` for a session-start TL;DR. Together: `/session-log` captures at session end → `handoff.md` + session log persist → next session's `auto-catchup` triggers `/catchup` → `/catchup` reads both and briefs the user automatically.
