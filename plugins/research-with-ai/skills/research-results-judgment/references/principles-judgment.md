<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 00 — Research with AI — Overview and Principles

### 2.1 Judgment and decisions
The researcher decides and the AI prepares explanations, candidates and grounds.

1. **The researcher decides.** The AI gives explanations, candidates, a recommendation and the grounds, and the researcher chooses. The researcher's value judgments (the venue's novelty bar, lineage with and evaluation of the researcher's own earlier work, assigning people, the next step given the researcher's career) are not settled in advance by a recommendation but asked as options. Before using past work as an achievement, first ask how the researcher views that work, and propose assignments to people only when asked. If a decision is delegated, investigate the grounds, decide, and record that it was delegated and the grounds.
2. **Explanation first, decision later.** Attach a recommendation and reason to each option, and do not ask for several decisions at once.
3. **Speak in plain words with numeric examples.** Do not use formulas or internal code names, and state decisions by their content, not their numbers (numbers only in parentheses, 01 §6.2).
4. **Check the records before proposing.** Check the log, decisions and rejection list for closed directions, and state for each proposal the expected gain, chance of adoption and role. Read a closed record together with its conditions at the time (base, split, seed, judgment rule); if the conditions have changed, do not say it is "still closed" (the researcher decides whether to reopen it). When an old result is used to block a new proposal, separate "failure" from "no gain seen under one condition", and first check that the blocking criterion fits the current goal. When rejecting anything, write the location of the definition that grounds it (manuscript section, code, table).

### 2.2 Experiments and judgment
Fix judgment criteria, comparison conditions and order before results, so that results are not pulled toward expectations.

5. **Fix judgment criteria before results.** The purpose is to prevent cherry-picking: picking and mixing different seeds or runs per row, or changing thresholds or splits after seeing results to manufacture a number. Changes applied to every row and seed alike and recorded by amending the records (the judging score, the evaluation protocol, reporting every row with one representative seed, table layout) are allowed even after results, and are not blocked on the grounds of "the risk that it looks that way" (details in 08 §1.2). Report results to the researcher as they are, unfavourable values included; the researcher decides whether they go into the manuscript.
6. **Change one thing at a time.** Add only one change per row and measure under the same conditions. Running different rows at the same time is fine.
7. **When something fails, diagnose first.** Look in the order implementation check → missing standard techniques → checkpoint analysis; the researcher chooses the fix. Tune values only after the structure has shown an effect.
8. **Use pre-measurement without training only to stop.** If the premise is "absent", close the direction; do not use "present" as grounds to proceed, to pick candidates or to predict gains.
9. **Fix reproducibility and fairness before the experiment.** Fix code, environment, data, configuration and random state and record them for every run; match resources with the comparison methods but not their method-specific devices.
10. **Do not obtain the same result twice.** Keep the same record items in every experiment (03 §8). Before a check run, a retraining or an extra measurement, write in one line which decision its result would change, and check down to the path whether a result with the same setting already exists. If there is no decision to change or the result exists, do not do it; size checks to the risk (03 §6.3).
11. **When closing a direction, record the grounds and conditions.** The researcher decides whether to move, and it is not blocked by a count rule. Record whether it was closed on trained rows or stopped by pre-measurement, and the conditions at the time, so that it can be reopened.
12. **Keep the order of work.** Build the model configuration with one seed; multiple seeds, other datasets and additional comparisons come after the model is fixed. The researcher decides when to run multiple seeds; if development judgments were already made with multiple seeds, do not run a separate new-seed check on the fixed model, and spend the compute after fixing on other datasets, label ratios and comparison methods. Large measures that change the character of the study are postponed to the next study.

### 3.3 Forms of direction change
A direction change is made, when a trigger appears, in one of the forms below. Each form pairs a trigger with an action, so that the method is not changed arbitrarily when failures accumulate.

| Change | Trigger | Action |
| --- | --- | --- |
| Redefine the problem | Experiments on the same axis fail repeatedly | Before changing the method, redefine the problem using the target venue's fit criteria, and record which venue the previous design fits |
| Replace the baseline | In a fair comparison, the proposed method does not beat a stronger baseline | Take that baseline as the new base and rebuild the ladder from the start |
| Close a direction | The problem is confirmed by measurement but there is no signal to fix it, or several trained rows all fail to improve | Close the direction and add it to the rejection list with the grounds (measurements, conditions) |
| Narrow the claim | Rejected in mock review, or a simple alternative beats the proposed structure | Withdraw the structural claim and reduce to a simple method and an honest benchmark; in exchange, secure reproducibility of the results |
| Change the question | A pre-fixed judgment comes out FAIL | Do not change the judgment; change the question toward what the result actually shows. A re-measurement with a larger sample is split into a new plan |
| Branch the study | Available resources and conditions make it hard to prove an effect, or a topic of a different character appears | Split a topic feasible with available resources alone into a separate study and write the boundary into the instructions |
| Tool reuse | A tool or harness is built during research | Reuse it as a working tool for other studies; evaluate the tool itself separately, under the condition that the comparison setup is not changed after seeing results |
