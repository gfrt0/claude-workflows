# Adoption candidate — `/model-build`

**Status:** sketch. Not installed. Nothing under `Settings/` was changed by the 2026-07-27 scoping pass.

**Decided 2026-07-27:** this ships as a **separate skill**, not a mode on `/interview-me`. One elicits, one derives; `/interview-me` Phase 2 gets a pointer to it. The overlap risk at Steps 1–2 is still real and is re-flagged in Open design questions.

**Gap it closes:** nothing in the live setup walks a research idea to primitives, agents, timing, information, equilibrium concept, functional forms, and the moment/data mapping. `/interview-me` Mode A formalises the *research design*; `agents/theorist` drafts formal content but expects to be handed an identification strategy; `references/design-checklists/structural.md` has the right skeleton but is a referee checklist.

**Named failure it is shaped around:** Claude fixates on local detail and loses the model's central mechanism. Every structural choice below traces to that, and the provenance column says which source supplies the fix.

---

## Placement in the chain

```
/interview-me  →  /model-build  →  theorist / theorist-critic  →  /tdd --estimator
   (spec)          (the model)        (formal statements)          (estimator checks)
```

`/model-build` consumes a Research Spec if one exists and produces a **Model Memo** that `theorist` can take as input — which is what `theorist` currently lacks and has to be hand-fed.

## Trigger phrases

"formalise this idea", "turn this into a model", "build me a model of", "what's the model here", "write down the model".

## Modes

| Flag | Default | Purpose |
|---|---|---|
| *(none)* | ✓ | Full arc, Steps 1–8 |
| `--from-spec <path>` | — | Start from an `/interview-me` Research Spec instead of eliciting |
| `--anchor` | — | Re-anchor pass only (Step 7) against an existing Model Memo. The scheduled-interval entry point. |
| `--general` | — | Run Step 6 (generalise + canonical mapping) on an existing memo |
| `help` | — | — |

## Steps

**Step 1 — The four questions.** Before anything else, answer Varian's four, in writing:
1. Who are the agents making choices?
2. What are the constraints they face?
3. How do they interact?
4. **What adjusts if the choices aren't mutually consistent?**

If Q4 has no answer, **stop and say so**: the candidate is an empirical regularity, not yet an economics question. Route to `/research-ideation` or back to `/interview-me`.
*Provenance:* Varian §1.4 (`../research-doctrine/`, Decision 2). Serves R3.

**Step 2 — The contribution paragraph.** Write the *one* central and novel contribution in one concrete paragraph — what the model **shows**, not what it analyses. Store it at the top of the memo. This is the artifact every later step is checked against; it is not decoration.
*Provenance:* Cochrane §1 (`../research-doctrine/`, Decision 6). Serves R1.

**Step 3 — Probe the example space; build the intuition ledger.** Build the smallest concrete instance — one period, 2 agents, 2 goods, linear utility, whatever gets to something legible. Solve it. Then, rather than free-associating toward a model, **generate adjacent variations and ask the user to answer them.**

The variations are not arbitrary. The adjacency axes are Varian's four questions, so the probes are systematic rather than a grab-bag:

| Axis | Variation to generate |
|---|---|
| Who chooses | Drop an agent type; add one; make one a monopolist; make agents heterogeneous |
| Constraints | Add a friction; relax one; change what is scarce |
| Interaction | Simultaneous → sequential; change who moves first; change what is observable to whom |
| What adjusts | Price vs quantity vs entry vs a rationing rule |

Present 4–6 variations per round, compactly, and ask what happens in each. Sort every answer into the **intuition ledger**:

| Variation | User's answer | Status | Role downstream |
|---|---|---|---|
| … | "prices rise" | **firm** | A fact the model must reproduce — Step 5's test set |
| … | "unsure, could go either way" | **vague** | **This is the question** — what the model exists to resolve |
| … | "irrelevant to the mechanism" | **dismissed** | Step 4's subtraction list |

Run a second round targeted at the axes where answers were vague or inconsistent. Two or three rounds is normal.

**Why this replaces "think vaguely for a while."** Incubation is load-bearing in the corpus (Littlewood via Dixit) but it is an unobservable internal state, and an agent optimising for visible per-turn progress will either skip it or perform it. Probing makes it *measurable instead of occupied*: vagueness stops being a mood and becomes a set of unresolved rows with coordinates on named axes. Progress is counted in rows resolved, which cannot be faked by producing text.

The move is close to revealed preference applied to the modeller rather than the consumer — infer the structure the user is implicitly carrying from their answers over a menu of variations, rather than asking them to state it. Which is a fitting debt to owe Varian.

**Completion criteria:** at least one solved example; an intuition ledger with every generated variation classified firm / vague / dismissed; and **at least one vague row**. A ledger with no vague rows means either the probes were too timid or the question is already answered — say which, and in the second case route to `/idea-validate`.

**Do not write a general model in this step.**
*Provenance:* Varian §1.4 (work examples before theorems); user design contribution, 2026-07-27 (the probe-and-classify loop); Littlewood's four phases via Dixit (what it replaces). Serves R1.

**Step 4 — Write the simplest model, then make it simpler.** Only now write the model. It must be able to *speak to* every row in the ledger — reproduce the firm rows, adjudicate the vague ones — and it must not contain machinery whose only purpose is a dismissed row.

Then apply the subtraction test **element by element**: for each primitive, state what breaks if it is removed. Anything whose removal breaks nothing is removed. **The dismissed rows are the first candidates**, and they carry more weight than an agent-internal judgment because they are the user's own irrelevance calls rather than the model's guess about its own necessity.

Completion criterion: every surviving element has a named consequence-of-removal, stated as which ledger row it serves.
*Provenance:* Varian §1.4–1.6 ("keep at it till it gets simple"; "consists of subtracting them"); ledger from Step 3. Serves R1, R5.

**Step 5 — Comparative statics, derived not asserted.** State the signed predictions the model delivers. Each must be **actually derived** — differentiated, solved, evaluated — not inferred from intuition. Anything not derived is marked `[UNVERIFIED]` or stated as a conjecture. Watch specifically for **transient-vs-stationary conflation**: an adjustment rate governs how fast a system reaches its fixed point, not where the fixed point is.

Check the model against the ledger: **reproduce every firm row, resolve every vague row.** A model that contradicts a firm row is a *finding to investigate, not a bug to patch* — either the intuition was wrong (which is a result worth having, and the "Ah! So that explains it" case) or the model is. Say which, with the derivation; never silently retune the model to match the intuition, and never silently drop the row.

Run the model **as a laboratory**: change *one* assumption at a time, and after each change name the effect that was isolated. One-at-a-time is not pedantry — it is what makes each step's purpose nameable, and a step whose isolated effect cannot be named is the drift this skill exists to catch.

Target **cause-and-effect results, not existence theorems** — Dixit: *"I try to get specific results from the models (What cause has what effect?) rather than prove theorems (Does equilibrium exist, and is it unique?)."*
*Provenance:* `../flonat/` `rules/mark-unverified.md`, self-authored-mathematics clause (R2); Holmström via Athey, theory-as-laboratory (R1); Dixit (R5).

**Step 6 — Generalise and locate.** Now that the load-bearing pieces are known, identify the canonical model this is a special case of (consumer choice, producer choice, GE, game theory, mechanism design, …) and inherit what that model already gives you.
*Provenance:* Varian §1.5.

**Step 7 — Re-anchor.** Re-read the Step 2 paragraph. For every model element and every open sub-task, answer: *does this serve the paragraph?* Anything that does not is cut or moved to an appendix list. Then apply Cochrane's ordering test — **is there anything here that a reader does not need in order to understand the main result?**
This step is also the `--anchor` entry point, meant to be run on a schedule (Pischke: once a week) rather than only at the end. It has three parts because the corpus says all three are needed: a stored paragraph, a scheduled interval, and a **subtraction verdict**.
*Provenance:* Cochrane §1 + Pischke ("forest for the trees", weekly) + `../scdenney/` `narrative-building` Step 5. Serves R1 — this is the direct answer to the named failure mode.

**Step 8 — Map to data.** Three layers, argued separately:
- **Theoretical estimand** — the target quantity, defined outside any statistical model.
- **Empirical estimand** — a function of observables.
- **Estimation strategy** — moments, identifying variation, what pins each structural parameter.

Then apply Cochrane's constraint: **work out only the specialised model actually taken to the data.** If the memo contains a general model plus a "for the empirical work we specialise to…" paragraph, delete the general model or move it to an appendix.
Reuse `references/design-checklists/structural.md` for the element list (agents / timing / information / market structure / key friction / state variables / equilibrium concept / objective / choices / constraints / solution method) — do **not** restate it in the skill.
*Provenance:* Lundberg–Johnson–Stewart via `../scdenney/` `hypothesis-building`; Cochrane §1 Theory. Serves R5.

**Exit gate — is the theory ready?** If the predictions require arbitrary choices that the model does not pin down, say so and label the work exploratory rather than confirmatory. Do not manufacture a threshold to make the memo look finished.
*Provenance:* `../scdenney/` `hypothesis-building` gate-check. Serves R4.

### Two scope rules that apply throughout

**A verbal framework can be the right answer.** Athey: a conceptual framework works *"whether that's formalized as an explicit theory model or whether the problem is simple enough that it can be conceptualized verbally."* The model earns its keep by determining *"the empirical methods that will be appropriate, the limitations of those methods, and the generalizability of the empirical results"* — not by existing. If Step 3's examples settle the question, say so and stop; do not formalise for the sake of an artifact.

**No conclusion section, and no spurious policy recommendations.** Rubinstein: *"My ideal conclusion is … not to have one. Our models are like fables and stand on their own"*; the demanded concluding section is *"typically a collection of senseless statements, spurious policy recommendations, and half-baked ideas."* The Model Memo ends at "what the model does not cover."

## Output shape

A **Model Memo**, sectioned to be consumable by `theorist`:

```
Contribution (one paragraph)          ← Step 2, verbatim, at the top
Intuition ledger                       ← Step 3: every variation, classified firm/vague/dismissed
Environment                            ← agents / timing / information / friction
Primitives                             ← per element, which ledger row it serves
Equilibrium concept
Worked examples                        ← the Step 3 objects, kept, not discarded
Predictions                            ← signed, each marked derived or [UNVERIFIED]
Ledger reconciliation                  ← firm rows reproduced? vague rows resolved? contradictions named
Canonical model this specialises
Mapping to data                        ← theoretical / empirical estimand / strategy
What the model does not cover
Re-anchor log                          ← dated entries: what was cut and why
```

Written to `quality_reports/model_<sanitized_topic>_<YYYY-MM-DD>.md`, per house convention.

## Open design questions

- **Does the re-anchor need to be a separate skill?** Step 7 is the load-bearing piece and it is useful outside modelling. Argument for keeping it inside: it needs the stored contribution paragraph, which is a `/model-build` artifact. Argument against: the same three-part mechanism would serve `/create-lecture` and paper drafting. *Recommendation: keep it in `/model-build` first, extract only if a second caller appears — extracting now would be introducing a mechanism rather than fixing one.*
- **Overlap with `/interview-me`.** Settled 2026-07-27 in favour of a separate skill, but the risk stands: `/interview-me` elicits *the user's* decisions one question at a time; `/model-build` derives and returns an artifact. If Steps 1–2 turn into another interview in practice, revisit the merge.
- **~~Does Step 3 need permission to look unproductive?~~ Resolved 2026-07-27.** The problem was that incubation is load-bearing in the corpus but unobservable, so an agent optimising for visible progress would skip or perform it. The probe-and-classify loop dissolves it: vagueness is *measured* rather than occupied, and per-turn progress is counted in ledger rows resolved. What remains untested is the tuning — how many variations per round before fatigue, and how many rounds before the ledger stops changing.
- **Can the probes be too timid?** The failure mode of the new Step 3 is generating variations so close to the base case that every answer comes back "firm", producing a ledger with no vague rows and a false sense of a settled question. The stated completion criterion (at least one vague row) is a blunt guard against this and may not be enough — a second guard might require at least one variation per axis.
- **Does the ledger make the `/interview-me` overlap worse or better?** Better, on reflection, and it sharpens the line: `/interview-me` elicits *the user's research decisions*; Step 3 elicits *the user's intuitions about scenarios* and derives structure from them. Different question type, different output. Worth stating explicitly in the skill so the two do not converge.
- **Should Step 5 shell out to a CAS?** `../flonat/` runs `math-proof` → `symbolic-check` → `numerical-check`. We have no computational leg for `theorist`. Out of scope here; noted as a follow-up.
- **Reduced-form mode.** Deliberately excluded — the 2026-07-27 scoping decision was structural-leaning. The `--general`/canonical step is where a reduced-form variant would eventually attach.

## `create-skill` checklist self-assessment

| Test | Status |
|---|---|
| No restatement of standard practice | Steps 3–5 are *departures* (example-before-theorem, subtraction-as-a-test, derive-don't-assert). No exposition of what an equilibrium is. |
| Checkable completion criteria | Step 1 Q4 answered; Step 3 ledger complete with ≥1 vague row; Step 4 every element names the ledger row it serves; Step 5 each prediction derived or flagged, firm rows reconciled; Step 7 subtraction verdict recorded |
| Positive phrasing | Steps are instructions to produce artifacts, not prohibitions |
| No unargued overlap | vs `/interview-me` — argued above, flagged as a live risk. vs `theorist` — this produces its input. vs `structural.md` — reused by reference, not restated. |
| Failure modes avoided | **No-op:** every step is a departure. **Duplication:** the design checklist is referenced, not copied. **Sprawl:** 8 steps, one output artifact. |
