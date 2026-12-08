<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 03 — Research with AI — Experiments and Model Development

## 6. Writing and managing code
Rules for writing, testing, moving, and cleaning up research code. Research code must above all not produce wrong results that look plausible, so the principles are turned into stop conditions and tests, and verified code is not changed lightly. Committing and pushing are in 05 §6.

### 6.1 Scientific coding principles
Scientific code serves truth, not users, and the worst outcome is a plausible-looking wrong result.
- Research code is written with the Scientific Coding skill ([scientific-coding-skill](https://github.com/cemde/scientific-coding-skill), MIT License) installed as a plugin; the agent reads it on its own when writing research code. Its core: understand the experiment first (parts shared across conditions use the same code; only the diverging parts branch), stop and hand off when judgment is needed, fail loudly (do not fill experiment values with broad exception handling, fallback values, or `get(key, default)`), no hidden defaults for values that change results, correctness over speed, preserve raw data, verify with actual values, do not hide intervals or denominators, existing tools first, and do not restructure verified code without being asked.
- For workers that cannot read the skill, put four lines at the top of the task spec: "fail loudly, no hidden defaults, record reproducibility, preserve verified code". In repository instructions, do not copy the principles verbatim; keep only the four lines and the source.
- When moving a feature or extracting it into a shared file, take the pre-change result as a reference and confirm the same inputs and seed give the same losses and outputs before moving on.
- Turn principles into stop conditions in code. Check scripts stop without producing results when claims and numbers disagree or when unintended changes appear. When renaming, keep internal keys and change only display names.

### 6.2 Structure
Split code by feature so that turning a new feature on or off does not touch the core training code.
- One module = one file + one switch. Keep core training code fixed; put a new feature in its own file as a registered class and turn it on via configuration. Do not let features pile up in one file.
- Keep experiment modules pluggable: the core training code does not know module names and calls only fixed hook points (initialization, pseudo-label weight, loss to add, after step, end of epoch), and module files attach by registration. If adopted, keep it; if dropped, deleting just the file (and its tests and configuration) removes it from the code, so branches and old keys of closed rows do not pile up in the core code. Extract computations shared across modules (paths, records, shared ops) into one shared file.
- Split folders by pipeline stage (data → training → judgment → evaluation, etc.), and mirror the same stage folder structure for tests. Collect run shell scripts in one folder.

### 6.3 Tests
Tests check that equations and code agree, that a new module is attached as intended, and that a pass verdict can be trusted. A test becomes the condition for the next step only when it runs in the real environment and is judged by its exit status.
- For each equation in the design, have a unit test comparing a hand calculation with the code output.
- For each new module, test "off equals the existing path", "new parameters change after one step", "the training signal does not reach where it must not", and "the configuration differs from the previous row by exactly one key".
- When adding a loss term to an existing training loop, trace the variable to the end to check whether it is reassigned later, and test that the new term actually produces gradients (the gradient difference at the same step with it off and on, or nonzero parameter gradients from a backward on that term alone). A value appearing in the log file is not evidence that it entered training.
- Pass the full test suite in the environment where it will actually run (the server). Record the cause of tests that fail due to environment differences.
- Block data leakage in code. E.g., stop immediately if test data appears in training or validation paths.
- Record whether the test or the code was wrong. If the test was at fault, say so and fix it.
- When passing verification is the condition for the next step (commit, training, report), check it from the verification's own exit status and pass/fail counts, not from shortened output or a summary. A command that trims the output changes the exit status to that of the last command and lets a failure read as a pass.
- Size checks to the risk. Do not re-measure facts already shown by a measurement. If the official code is used as is and the only changes are a few lines guarded by switches, confirm equivalence by reviewing the changed lines and a short smoke, without a separate training run. Before launching a new check run, write in one line "what does this result change?", and if it changes nothing, do not launch it.

### 6.4 Moving and running code
Code is written in one place and sent to the server only by a fixed path; when launching several runs or scaling up, weigh dependencies and cost first. Who takes a short code change follows 05 §1.
- Write code in one place (the working repository) and send it to the run server only through a fixed sync path (bundle transfer, etc.). Move the tags the scripts use along with it. Do not move code by pasting it into a terminal.
- Run from a fixed copy per commit, and do not touch code that a running run reads.
- When launching several runs at once, bundle only those that do not depend on each other's verdict (independent conditions, folds, seeds). Launch a run whose content is set by an earlier run's verdict after that verdict. Launched together, a change that will be rejected leaks into the later run.
- Before moving from a small scale to a large one, estimate per processing unit how time and memory grow with scale, and check the estimate once against progress during the run (amount processed, memory). If it deviates widely, stop, fix, confirm the small scale gives the same result, and run again. An estimate scaled only by data size misses the per-unit cost and can be off several-fold.

### 6.5 Cleanup
When closing a row that was not adopted, move its module file to an archive folder, remove its hooks from the training loop, and confirm with the baseline configuration that the first-step loss for the same seed equals the loss before cleanup. Tag the commit just before cleanup, and reproduce old runs from the commit in their run records. If rows are not cleared away when closed, unused modules and hooks pile up in the main code.
- Do not delete, move, or commit files the researcher is in the middle of editing.
- When moving or renaming, fix references in documents and code together, and check there are no broken links. Do not put result data (output folders) in git. Track the manuscript in git but exclude build artifacts.

### 6.6 Understanding code
- Keep a walkthrough document that follows one data item from input to result by file and line number, so the researcher can follow the code. The walkthrough pairs paper sections with code locations, and notes any place where the paper's description and the code differ.
- Before stating as a design rationale or mechanism explanation what a part learns, which model is scored, or where an input piece comes from, trace and confirm it in the code: every place that writes that parameter (not only losses and the optimizer but direct assignments such as end-of-epoch copies and averages), the save time of the checkpoint used for scoring and the order relative to state changes (overwrite, averaging, moving-average copy), and the source of each input piece (which data, position, pair). Also check that it does not contradict related facts found in the same turn. Speaking from one line at the end of the training loop hardens a wrong fact into a design premise.

## 7. Development and execution
The assembly-style development procedure of building up the model by changing one thing at a time, and the method of learning the design by drawing it by hand while training runs. Based on common practices that major vision research followed when building models (reproduce a standard baseline and freeze it, change one factor at a time, a ladder-table row per change, screen cheaply then confirm at scale, adopt only gains larger than seed-to-seed variation, find the cause of a failed step before dropping it, attach new parts as their own files and configuration) ([ConvNeXt](https://arxiv.org/abs/2201.03545), [DINOv2](https://arxiv.org/abs/2304.07193), [MAE](https://arxiv.org/abs/2111.06377), [RegNet](https://arxiv.org/abs/2003.13678), [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook), [Karpathy, "A Recipe for Training Neural Networks"](https://karpathy.github.io/2019/04/25/recipe/), [Detectron2](https://github.com/facebookresearch/detectron2), [MMSegmentation](https://github.com/open-mmlab/mmsegmentation)).

### 7.1 Development order
Assembly-style development goes through the steps below in order, moving to the next step only after passing each step's condition. Each row changes only one thing, and its result is kept as one ladder-table row.

| Step | What to do | Condition to move on |
| --- | --- | --- |
| ① Borrow | First find usable parts in prior papers' code and existing code, and record source, license, and changes | What is borrowed and what is new are separated |
| ② Design | The dialogue and review of §1–§3, the environment and fairness setup of §4–§5 | The researcher finalizes the design |
| ③ Code | Write code and tests per §6 | With the switch off, results equal the previous row; the configuration differs from the previous row by exactly one key |
| ③-1 External review | After the design and code (tests included) are done and before launching training, get a read-only independent review from one other strong model. Give it the design document, the code paths, and 2–4 questions whose answers would change what you do, and do not hand the reviewer your hypothesis as a conclusion. Check each point against the code, and record in a table in the design document's review section what to fix and which points were wrong | The points are addressed and the tests pass again |
| ④ Smoke | Run briefly to check that new parameters leave their initial values, the new loss actually produces gradients (6.3) and is on the same order of magnitude as other losses, collapse indicators are normal, and step time and memory | All of the above are normal |
| ⑤ Training | If smoke succeeds, train immediately without waiting for approval, and give the researcher a one-page sheet for hand drawing (7.2). Report the start only after seeing the runner's start record | On failure: analyze cause → fix → smoke again |
- In the ladder table, record per row the one change, extra cost, metrics, difference from the previous row, and adoption decision. If several changes are bundled in one idea, split them into steps and register each step as a row. Changing them all at once means separating the cause only after the score drops.
- Changes outside the design (new direction, value tuning, fixes) are decided by the researcher.
- Screen candidates cheaply first. Make the first call with a short schedule, a small setup, or a single seed, and confirm only the surviving rows at full scale. Keep screened-out rows in the ladder table as they are, and do not use first-call results as manuscript numbers. But when the screening threshold is smaller than the spread of re-running the same setup, a single-seed screen is decided by luck; if resources allow (memory saving or mixed precision to fit several runs on one device), agree with the researcher to skip the screen and run several seeds together from the start, judged once. Use a short-schedule screen only when early scores have been confirmed to predict final scores.

The researcher decides when to run multiple seeds. If the researcher has not decided, run them after the model configuration is fixed, on the fixed configuration and its comparison row together, to measure the spread. So during development, even when a row passes its registered criterion, do not run more seeds; move to the next row. The AI does not first propose or queue extra seeds even for a row that rose, does not run them to rescue a row that fell or to measure the spread in advance, and does not add seed procedures the researcher did not state when recording a judgment rule. Single-seed judgment during development uses the baseline spread of 4.2.

### 7.2 Drawing the overview by hand
While training runs, the researcher redraws the finalized design by adding the new module onto the overview from 1.5. The design has to be in the researcher's head to be able to say the next move on their own after a failure. Drawing follows the order below.
1. Draw right after the design is finalized and training starts, before results. Drawing after seeing results mixes in interpretations fitted to the results.
2. Draw the flow from input to output, the place of the new module (at which layer it takes what and outputs what, and how sizes change), the position of the loss and which side plays the answer role, which parts the training signal changes and which it does not, and one line on what the loss does along with the traps from 3.2.
3. When launching training, the AI gives the things to draw on one page, compares the researcher's drawing and questions with the design document and code, and points out mismatches.
4. When results come in, mark on the drawing where it differed from expectations, and choose from the drawing the place to change in the next row. Discussion of failure causes uses this drawing as the reference.
