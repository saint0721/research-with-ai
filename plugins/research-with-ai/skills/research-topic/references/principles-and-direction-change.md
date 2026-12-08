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

### 2.3 Recording and improvement
Record results and decisions in the turn they appear, and move repeated instructions into mechanisms.

13. **Record results, decisions and explanations in the turn they appear.** Update the wiki log, topic page and index (01 §5) in the same turn, and keep each decision with its number and the researcher's words. A turn with discussion only is reflected in a card the researcher opens, and the end of the answer says in one line where it was recorded. Simple status checks are not recorded.
14. **Move an instruction repeated twice into an instruction file, memory, skill or hook.**
15. **Check AI output against the originals.** Check papers, citations, numbers and visual readings against the originals, and mark what could not be looked up as `unverified`. For research questions, direction, differences from prior work and novelty risk, investigate the grounds in that turn before answering, and do not say from memory that "it is close to paper X". Do not ask separately whether to record or check. Survey card format in 02 §4.2.
16. **Record all failures, but put only adopted components and their ablations in the paper.**
17. **Apply methods the researcher sets in the same turn.** Edit the relevant chapter without approval, and group the improvement log into one line per day. If it applies to one study only, put it in that study's repository instructions; lessons from work that is not research do not go in (01 §7.2).
18. **Keep lessons the AI found only as candidates.** Add one, within 300 characters, only in a turn where the same mistake appears a second time or the researcher shows frustration; collect them and ask at a work milestone, and delete them if there is no answer within 14 days. Publish to the public release only when the researcher says to.
- The locations of the method documents, the improvement log and the candidate note follow the global instructions; if none is given, only inform the researcher.

### 3.2 Stage movement criteria
Movement between stages is judged by outputs and the researcher's confirmation. The conditions for going forward, staying, going back, and moving to the test and manuscript stages are set out below.
- **Move to the next stage**: only when the stage's outputs are documented and confirmed by the researcher. Do not start module development without judgment criteria.
- **Stay in the same stage**: when proposing a direction change, show how many trained rows the direction has and their results; the researcher decides whether to move (principle 11). Moving after one or two failures leaves no direction checked to the end, so state it when there are few trained rows, but do not block the move by a count.
- **Go back to an earlier stage**: if failures on the same axis continue, return to the question and prior-work stages and revisit the problem definition and fit criteria before changing the method further.
- **The test stage happens once**: open the test data only once after freezing the main system, and do not re-select the system after seeing the result. If the ranking on validation and test is the same, treat it as reproduced.
- **Condition for the manuscript stage**: finalize the manuscript after the model configuration is fixed and the multi-seed repeats and needed additional dataset experiments are done. Until then the manuscript stays a draft.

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
