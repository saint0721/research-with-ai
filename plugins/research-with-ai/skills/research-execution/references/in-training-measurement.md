<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 03 — Research with AI — Experiments and Model Development

## 8. In-training measurement
How to measure and keep, without omission, everything measurable inside an actual training run. In-training measurement has one use only: explaining why the result came out as it did. Adoption is decided by the final metrics; in-training measurement is used to reveal the reason.

### 8.1 Measurement principles
Measure without omission, with items fixed before the experiment, and without changing training results.
- Measure everything measurable, and turn on the same items for every experiment. Record now the values that might be needed later so finished experiments are not retrained, and separate causes by comparing rows.
- Fix the measurement items before the experiment, and when building a new module, build that module's mechanism metrics with it.
- Keep measurement as a record-only module, and test that turning it on and off gives the same training results. Save and restore state so the randomness used by measurement does not change training randomness. If measurement is costly, increase the interval but do not drop items.

### 8.2 Measurement items
The items turned on for every experiment and when they are recorded.

| Category | Recorded items | When |
| --- | --- | --- |
| Run information | Full configuration, commit, environment and data hashes, seed, GPU, start and end times | Start and end |
| Loss | Value per loss term, actual contribution of each term multiplied by its weight, value and share per stage (layer) | Every step or epoch average |
| Training state | Learning rate, gradient norm (total and per module), gradient-clipping rate, parameter norm, count of NaN/Inf occurrences | Every epoch |
| Performance | Main metric, guard metric, per-class, per-bin, and boundary metrics | At fixed epochs; if several models are evaluated (e.g., the original and the moving-average model), all of them |
| Prediction distribution | Per-class predicted share versus ground-truth share, confidence distribution, confidence–accuracy mismatch | At fixed epochs |
| Quality of self-made answers | Accuracy, acceptance rate, and change rate of answers the model makes (pseudo-labels, etc.), on validation data with known ground truth | At fixed epochs |
| Mechanism | Internal state the method aims to change (quality of intermediate representations, per-stage contribution, pass rate of new devices, etc.) | At fixed epochs |
| Error location | Share of errors in regions where errors concentrate (hard conditions, near boundaries, confident but wrong) | At fixed epochs |
| New parameters | Trajectories of new values such as gates and weights | Every epoch |
| Cost | Step time, peak memory, number of forwards | Every epoch |
| State preservation | Checkpoints (model, optimizer, method's internal state, random state included) | At fixed intervals (e.g., 10 epochs) and at the end |
| Per-sample results | Prediction and confidence for every evaluation sample (for segmentation: per-image confusion counts, prediction map, confidence map, reduced class probabilities), for every model worth evaluating (original, moving average, auxiliary heads) | At the last and intermediate checkpoints |
| Early state | If results split early in training, a checkpoint every early epoch (moving-average model, optimizer and random state included) | Every early epoch |

### 8.3 How to record
Keep records machine-readable so a script builds the result document, and fill missing values from checkpoints instead of retraining.
- Keep every value in the run folder in a machine-readable format (one record per line), without overwriting. Keep it separate from the human-readable log.
- Fix the record format (fields and meanings) in a schema document with a version; when the format changes, issue a new version, and reading code checks the version.
- Do not delete records of failed or interrupted runs; record why they stopped.
- A script builds the draft result document from these records (run information, judgment, per-class differences, per-bin changes, loss shares, diagnostic trends); humans only write the interpretation.
- Do not cut records to save storage. The final evaluation keeps per-sample results, not only metrics, so later analyses (paired bootstrap, splits by sample or region, confidence, comparisons between models) read only that file without re-scoring. Before producing a new value, a later analysis script first checks that it reproduces the stored headline numbers (e.g., the confusion-matrix sum) and records whether it did in an index.
- If a value missing from a finished experiment is needed, measure it from the saved checkpoints instead of retraining. Also when a recording device such as diagnostics or seed fixing is newly added, do not rerun a setting that already has results; turn it on from the runs still to come. When rerunning training steps from a checkpoint, compare the first-step loss magnitude with the original experiment to confirm the internal state is right.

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
