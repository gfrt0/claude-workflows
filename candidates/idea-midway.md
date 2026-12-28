# `/idea-validate --midway <project>` (design record)

For a project already under way: continue, test first, pivot, park or stop. Replaces the legs. **Installed 2026-12-28** in [commands/idea-validate.md](commands/idea-validate.md), which is now the version to edit.

Revised 2026-12-28 after a run on two of the user's own stalled projects. The first version did not ask whether the current question matters, which input the headline depends on, or whether anything had been estimated on real data. It also had no verdict for a project whose main claim was never tried. The revised version had not been run when it was installed.

---

## Midway

Read the design note, the result tables, the oldest and newest session logs, and those where the direction changed. Work from the record: do not run new analysis, name the check instead. Cite a file for every statement about the project, and open the passage around any line a verdict rests on.

1. **The question, then and now.** Each version, with its date and what forced the change. Was the old question answered, or replaced before it was tested? The same model or data looking for a new question is a warning.
2. **Does the current question matter?** Apply leg 1 to it, including the best-case conclusion.
3. **What the headline rests on.** List what must hold: the opening fact, the data, the model and its solution, the primitives and what identifies each. Mark each one:
   - **established**, with the evidence
   - **untested**
   - **failed with the data held**: tried properly without success, with no credible route left
   - **failed**: no data would fix it, because the argument does not go through

   Then name the **one input the headline depends on most**, whether the data held can identify it, and whether its plausible range still leaves an answer. Say what has been estimated on real data; simulated data and calibration do not count.
4. **Its own tests.** Which make-or-break checks did the project set itself? Were they run, and was the answer followed?
5. **Where the time went.** Of the last ten logs, how many moved something in step 3 (a failed test counts), and how many were supporting work? How long has the project been idle?
6. **Who is ahead, and why you?** As in leg 3, from searches on record. If there are none, say "not searched".
7. **What survives.** Data, code, facts or a smaller paper that stand without the headline. For a smaller paper, say whether it would pass legs 0 and 1.

| Verdict | When |
|---|---|
| **CONTINUE** | The input that matters most is established or has a credible route |
| **TEST FIRST** | It is untested. Name the cheapest check that could end the project, the result that would end it, and a date. Nothing else until it is run |
| **PIVOT** | It failed, and evidence already in hand supports another question that passes leg 1. State it in one sentence |
| **PARK** | It failed with the data held, and one named source or event would fix it. Say who can confirm that |
| **STOP** | It failed and nothing named would fix it, or the question fails leg 1 |

If two verdicts are close, give both and the fact that separates them. Time already spent is not a reason to continue, and a newer idea looking more exciting is not a reason to stop.
