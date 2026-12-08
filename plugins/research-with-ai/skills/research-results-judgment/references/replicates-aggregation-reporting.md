<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 03 — Research with AI — Experiments and Model Development

### 4.2 Randomness and determinism
Fix random streams and GPU computation together so the same configuration gives the same result, and measure the spread that remains after fixing to use as a judgment criterion. Fixing removes random difference from the difference between rows; the measured spread is the criterion for whether that difference is real.

Split named random streams from one seed (data order, data transforms, sample selection, per feature), and fix the data loader's worker seed and generator. Turning on one feature does not change another feature's random order, so random difference drops out of the difference between two rows.

Reproducibility also needs deterministic GPU computation. One seed switch fixes every random stream (language, numerical library, and framework, CPU and GPU) and turns on deterministic kernels at the same time (kernel autotuning off, a fixed matrix-library workspace, the framework's deterministic mode). With nondeterministic kernels, tiny differences in summation order grow over a long training run, and two runs of the same configuration can differ by more than the decision line. For an op with no deterministic kernel, use warning mode and write down what that op changes (only a logged value, or the gradients too). After turning it on, confirm reproduction by checking that the parameters of two runs trained a few steps from the same seed are bitwise equal, and by comparing two full trainings of the same configuration.

Even when deterministic, spread between rows remains (one module changes the order of operations and the consumption of random numbers). Run the baseline configuration several times early in development (e.g., three times) to measure its mean and spread, and call a row different only when it falls outside "baseline mean ± spread". Record a difference inside the band as "cannot be told apart" (when to run several seeds is in 7.1), and write the measured spread in the result document as the reference for interpretation. The sources of spread are not just one seed but initialization, data order, augmentation, data split, and hyperparameter search. Compare rows during development with the same seed; in the final comparison, randomize these sources together and use several splits where possible (Bouthillier et al. 2021). Varying only one source makes the spread look smaller.

- After changing a global setting that applies to every row, such as deterministic mode, first measure speed and memory with a short run of the baseline configuration, and only then launch the new module row. If both change together, whether the slowdown came from the module or the setting cannot be separated.
- For parts that vary between runs, such as bf16 and GPU, write that fact and its size in the result document.

### 5.6 Samples, seeds, and aggregation
Rules for fixing what to count and how to combine it before results, so that only favorable values cannot be picked.
- Fix sample groups, seeds, and splits before results, and do not pick only favorable ones. Do not rewrite non-evaluated items as "excluded". Do not loosen frozen thresholds or caps to increase samples. If they must change, change them uniformly across everything. The judging score (metric) may be changed even after results, provided it is applied to every row, seed and comparison method alike and past judgments are recomputed with the new score and recorded (the purpose of 00 principle 5 is to prevent picking seeds and runs).
- Fix one rule for combining results across seeds (e.g., average per-sample probabilities, then compute the metric) and apply it identically to comparison methods.
- Match the number of seeds of comparison methods to our method's. Comparison methods having fewer seeds is a lack of preparation, so fill it with experiments; until then, state in the text that the comparison paired seeds with each other.
- When several runs were made (timing in 7.1), do not show only the mean: give stratified bootstrap intervals and robust aggregates (IQM, etc.) together, and keep the per-run raw data. Improvement can also be judged by the paired win rate P(A>B) and its interval, and with many comparisons, correct for multiple comparisons. With few runs, a single point estimate easily reverses the conclusion.
- Compute paired intervals by bootstrap paired on the evaluation unit (scene, photo, etc.), and state the unit and the number of resamples.
- Compute paired intervals used for claims with the same aggregation as the values in the table (pooled, group mean). If the two aggregations reach different conclusions, record both and call it a borderline result; the researcher decides whether to use the stronger wording.

### 5.7 Reporting results
What to state alongside when reporting comparison results as numbers.
- Report sample counts (per group, case, and split, with definitions) side by side with prior work's counts. State the denominator of success rates, and report both the per-group equally weighted value and the pooled total.
- For each result, write the tuning budget (search range, number of trials, selection criterion) and the corresponding validation performance. Do not use comparisons with different budgets as grounds for "outperforms".
- If the benchmark's definition (included items, etc.) changes, keep models and thresholds as they are and recompute every reported number under the new definition.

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

### 8.4 How to read the records
After results come in, explain "why it came out that way" with the questions below, and use that explanation as the basis for the diagnosis and choosing the next row in 08 §1.

| Question | Records to look at |
| --- | --- |
| Did what the method aimed to change actually change? | Mechanism metrics |
| Did the new loss actually act on training? | Actual weighted contribution and share, gradient norm |
| When did they diverge? | Per-bin performance differences, loss trajectories |
| Where was it gained and where lost? | Per-class metrics, error locations, per-stage values |
| Was training healthy? | Gradient-clipping rate, NaN/Inf, skew in prediction distribution, quality of self-made answers |
- When using the error share of a region or group as evidence, write it next to that region's base share (area, sample count), and say "it errs more there" only when the density (errors ÷ base) differs. An error share equal to the base share is a number that shows nothing (the same applies to the diagnosis in 08 §1).
- When naming one pair's class confusion as the next module's target or room, write in a table both directions and their sum, and both classes' metrics, together with the comparison target, not the cell count of one direction, and state the room as the difference in the sum. When correcting, too, state both the boundary-shift share and the difference in the sum as numbers. Looking at one direction only reads a boundary shift (moving errors from one side to the other) as room to fix.
- When interpreting a new module's effect through diagnostic measurements or in-training curves, register the same measurement for the base model too (checkpoint of the same seed and same epoch), and for a difference in curves first check whether the same shape appears in other rows with the same seed. Otherwise absolute values without a control, or the base's fluctuation, are read as the module's effect, and the control measurement ends up run separately later.
