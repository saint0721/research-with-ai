<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 03 — Research with AI — Experiments and Model Development

## 4. Experiment environment setup (reproducibility)
How to fix code, environment, data, configuration, and randomness before starting experiments, and record them for every run. If anything changes mid-experiment, differences between rows cannot be interpreted, so build this environment before module development.

### 4.1 What to fix
For each target, the way to fix it and the condition under which the runner refuses to start.

| Target | How to fix | Refuse to start when |
| --- | --- | --- |
| Code | Record the commit a run uses and run from a fixed copy of that commit | Tracked files have uncommitted changes |
| Software environment | Make one lock file of package list, versions, driver, and GPU name, and compare hashes | Lock-file hash differs |
| Data | Make a list (manifest) of path, size, and hash of every file a run reads. Check the split lists every run; check full hashes before a campaign starts and after data changes | Hash or file count of the split lists differs |
| Configuration | Write in one format (e.g., YAML) with inheritance; every key in the resolved final configuration has a value. No defaults inside the code | Unknown key, missing key, change to a protected key |
| Run arguments | The only things changeable at run time are seed (within a fixed list), GPU number, and run name | Other values changed via arguments |
| Run folder | Do not overwrite an existing folder | Folder already exists |

### 4.2 Randomness and determinism
Fix random streams and GPU computation together so the same configuration gives the same result, and measure the spread that remains after fixing to use as a judgment criterion. Fixing removes random difference from the difference between rows; the measured spread is the criterion for whether that difference is real.

Split named random streams from one seed (data order, data transforms, sample selection, per feature), and fix the data loader's worker seed and generator. Turning on one feature does not change another feature's random order, so random difference drops out of the difference between two rows.

Reproducibility also needs deterministic GPU computation. One seed switch fixes every random stream (language, numerical library, and framework, CPU and GPU) and turns on deterministic kernels at the same time (kernel autotuning off, a fixed matrix-library workspace, the framework's deterministic mode). With nondeterministic kernels, tiny differences in summation order grow over a long training run, and two runs of the same configuration can differ by more than the decision line. For an op with no deterministic kernel, use warning mode and write down what that op changes (only a logged value, or the gradients too). After turning it on, confirm reproduction by checking that the parameters of two runs trained a few steps from the same seed are bitwise equal, and by comparing two full trainings of the same configuration.

Even when deterministic, spread between rows remains (one module changes the order of operations and the consumption of random numbers). Run the baseline configuration several times early in development (e.g., three times) to measure its mean and spread, and call a row different only when it falls outside "baseline mean ± spread". Record a difference inside the band as "cannot be told apart" (when to run several seeds is in 7.1), and write the measured spread in the result document as the reference for interpretation. The sources of spread are not just one seed but initialization, data order, augmentation, data split, and hyperparameter search. Compare rows during development with the same seed; in the final comparison, randomize these sources together and use several splits where possible (Bouthillier et al. 2021). Varying only one source makes the spread look smaller.

- After changing a global setting that applies to every row, such as deterministic mode, first measure speed and memory with a short run of the baseline configuration, and only then launch the new module row. If both change together, whether the slowdown came from the module or the setting cannot be separated.
- For parts that vary between runs, such as bf16 and GPU, write that fact and its size in the result document.

### 4.3 Run records and runner checks
Keep in the run folder everything about what each run ran with and how, and have the runner check conditions before starting. Failures and re-run results are kept, not deleted or overwritten, and when continuing on another machine, confirm reproduction first.
- Keep in the run folder the resolved configuration, provenance record (commit, environment hash, data hash, configuration hash, GPU, start and end times), training log, metric records, cost records, checkpoints, and result files.
- Before starting, the runner checks that tests pass (at that commit), the working tree is clean, environment and data checks pass, configuration validates, and the GPU is free.
- Record failures, omissions, and non-evaluations as they are in a ledger (failure record file) and the corresponding document. Record a cell whose external API run failed as a failure; do not fill it with another model. Check artifacts' integrity by hash.
- Write re-scored or re-run results to a new folder; do not overwrite old results. Do not write the ladder table by hand; build it by collecting result files from a list of configuration paths and runs per row.
- For paid runs, document the decision to run and the cost basis before results, then run (cost calculation in 05 §5).

When adding seeds or rows on another machine, check the transferred material against the original by file count, bytes, and hash, and re-measure one existing value with the same code to confirm it matches (reproduction gate) before writing new values. Write in the result document that the machine differed. If the samples drawn differ per seed, check before training that the auxiliary inputs attached to those samples (precomputed boxes, feature caches, etc.) cover the new samples. Fill what is missing with the same code and the same configuration, do not regenerate existing values, and add that handling to the design document before results.

## 5. Fairness setup
How to fix comparison conditions before the experiment so that comparison results reflect only the difference between methods. Resources and evaluation are matched across all methods, and what to count and how to combine it is set before results. The practices, with where they sit and their sources, are: the same implementation, base, and tuning budget for comparison methods (5.4; Melis et al. ICLR 2018, Oliver et al. NeurIPS 2018, Musgrave et al. ECCV 2020, Henderson et al. AAAI 2018), a validation set of realistically usable size (5.2; Oliver et al. 2018), sources of spread beyond the seed (4.2; Bouthillier et al. MLSys 2021), intervals and robust aggregates with few runs (5.6, 08 §1.2; Agarwal et al. NeurIPS 2021, Henderson et al. 2018), reporting the tuning budget together with validation performance (5.7; Dodge et al. EMNLP-IJCNLP 2019), leakage checks by type (08 §2; Kapoor & Narayanan, Patterns 2023), and registration before results with deviations from the plan and exploratory results stated separately (08 §2, 00 principle 5; Nosek et al., PNAS 2018).

### 5.1 Protected keys
Values that decide the comparison are set in one place only, the protocol configuration, and every method is evaluated with the same values and the same evaluator.
- Keep split, ground truth, number of updates, batch, learning-rate schedule, evaluation method, and seed only in the protocol configuration. If a method configuration changes these values, the validator refuses, and comparison methods use the same protocol and the same evaluator.
- Evaluate all fixed metrics at once at a fixed point (e.g., last epoch). Do not keep a separate path that re-scores a metric.

### 5.2 Resources and devices
Resources are matched across all methods; method-specific devices are not. State in the result document what was not matched and the costs that differ per method.

| Matched (resources) | Not matched (method-specific devices) |
| --- | --- |
| Base model and pretraining | Data transform family |
| Data split, label set | Loss composition |
| Batch size | Optimizer type |
| Total number of optimizer updates | Input size and cropping (may be part of the method's design) |
| Evaluation method and metrics | Learning rate (chosen per method on validation data) |
| Seed | Method-specific modules |
- Forcing devices to match can remove the method itself, so state in the result document what was not matched.
- Different costs per method (number of forwards, step time, peak memory) are allowed, but are recorded automatically and reported together.
- Keep the validation set used to choose values at a realistically usable size. For example, in a low-label setting, do not choose values with a validation set larger than the training labels. Values chosen on a large validation set do not reproduce under real conditions.

### 5.3 Matching the training budget
The training budget is matched on the new method's measured step count, not on the baseline's documentation. Set it in the order below and check the log after the run.
1. Set the target number of updates T = steps per epoch measured in the new method's original configuration × number of epochs. Do not use the baseline's documented number of epochs as the reference.
2. Match the baseline's batch to the new method's, measure its steps per epoch, and set its number of epochs = T ÷ that value. Do not compute steps by hand (documented assumptions and measurements sometimes differ).
3. State both the number of epochs and the maximum step cap so the learning-rate schedule runs to the end. Using only the cap truncates the schedule.
4. After the run, check in the log the batch, steps per epoch, total updates, whether the cap was reached, and the code commit.

### 5.4 Conditions of comparison groups
Rules for making sure comparison methods are trained and evaluated under the same conditions as our method.
- Every experiment must be comparable to prior work. Own setups without a comparison target are banned by default.
- Training our method on any data is not the problem; what must hold is that trainable comparison methods are also trained and evaluated with the same data, split, and selection rules.
- Before calling a comparison method "the same recipe" or putting it in a table, check its input conditions (cropping, marks, prompts, data counts, seeds) cell by cell against our method in the run ledger. Fix and rerun cells that differ, or state the difference in the manuscript. If the comparison methods were frozen when our method's recipe changed, record the resulting condition difference right away. Found late, the fixes spread across the whole manuscript.
- Include cells where comparison methods are also given our method's device, to separate whether the gain comes from the device or the model.
- Run comparison methods with the same implementation, base, augmentation, and optimizer as our method, and do hyperparameter search the same way with the same number of trials. Do not carry over values tuned on another dataset as they are. An under-tuned baseline inflates the gain.
- Do not change run settings such as batch within an experiment. Changes are made only in a new experiment, after writing an equivalence check criterion before results.

### 5.5 Checking the remaining gap before fixing the base
A method for measuring, before fixing the base (baseline method and training conditions) on which a method will be built, whether there is room for the method's effect to show under those conditions. If the base conditions are strong and already close to the upper bound, any method's difference gets buried in run-to-run variation, and this is discovered only after much development.
1. Measure three scores under the same conditions: training on the labelled data only (lower bound), the base method, and training with all labels (upper bound).
2. Compute the remaining gap (upper bound − base) and the filled ratio ((base − lower bound) ÷ (upper bound − lower bound)).
3. Write them next to the same three scores from prior papers of the same family. If both the lower and upper bounds are higher than the prior work's, the training conditions themselves differ, so first reproduce the prior conditions with the original code to separate the cause of the difference.
4. If the remaining gap is not sufficiently larger than the variation between base runs, reset the conditions (data ratio, training conditions, comparison protocol) before fixing the base.
- When reproducing prior numbers, use the original code and original schedule as they are, and change nothing except execution links such as paths and file names. Record in the result document how defects of the original code were worked around. When the conditions change, do not carry over numbers and adoption judgments from the earlier conditions (01 §6.1).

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
