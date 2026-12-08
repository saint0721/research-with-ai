<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 00 — Research with AI — Overview and Principles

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

### 2.4 Approval scope
The boundary between what the AI may do alone, what needs the researcher's approval, and what is not done.

| Category | Work |
| --- | --- |
| AI does alone | Checking records, research, explanation, design drafts, code and tests, smoke, training after a successful smoke, diagnosis, result documents and wiki records, commits of specified files |
| Researcher approval needed | Topic and scope, judgment rules, design confirmation, direction changes, lifting constraints, value tuning, choosing a fix, costly work (multiple seeds, long computation, paid APIs), using multi-agent tools, push and external publication, creating actual skill files |
| Not done | Changing network or VPN settings, using other people's resources, killing processes by name pattern, sending personal information or secrets, selectively changing criteria after seeing results (cherry-picking, principle 5), choosing values on test data |
- If an item needs approval and the researcher is away, take the safe default (do not proceed) and record what is being waited for.
- A scope the researcher has pre-approved (e.g. train if the smoke succeeds) is used only within that scope.

### 4.2 While training runs
Use the time while training runs to prepare the next row; do not fill it with new experiments or early conclusions.
- Do: support the researcher's hand-drawn overview and check it against the design, discuss the next row's design, prepare the result document template, measure on already saved checkpoints, tidy documents and the wiki.
- Do not: run experiments only because resources are idle, retrain finished experiments, draw conclusions before results, poll at short intervals.
- When asked for interim results, answer from the training records, and state that numbers before the judgment point are "interim".

### 4.4 Execution environment
Below are only the operating rules from 05 that apply to every session, in short form; the detailed procedures are in 05.
- The main agent does short tasks itself; workers and multi-agent tools are used only when the researcher asks or it has been decided to work that way. The criteria for launching workers within that are in 05 §1.
- Launch long jobs detached from the session, judge completion by an end marker, and report "unverified" if there is no end marker.
- Do not touch other people's resources (GPUs etc.) or network settings. Stop processes only by process ID.
- Do not put personal information or secrets in request arguments, output or commits.
- Commit only the files changed, and push only after approval and only to the designated branch.
