# Design document: R1 confidence-weighted pseudo-label loss

Illustrative example only: a semi-supervised image classifier with 10 % labels. All numbers are invented to show the format.

- Status: read by researcher
- Date: 2026-03-02
- Consecutive blocked candidates: 1

## 0. Premise measurement results
- Passing makes it worth trying (necessary condition); whether it solves the problem is known only from training; on failure this option is dropped.
- Reachable error share: 0.25 (confident wrong pseudo-labels on unlabelled images that the weighting touches, from the R0 error records)
- Gain if all fixed: 4.0 (accuracy points if all reachable errors were fixed)
- Ceiling: 1.0
- Adoption threshold: 0.5
- Ceiling decision: measure
- Criteria fixed on: 2026-02-27
- Result table: confidence separates right from wrong pseudo-labels with AUROC 0.81; at the planned weighting 640 errors are down-weighted and 90 correct cells are down-weighted; per-class AUROC 0.70 to 0.88; teacher has not trained on the evaluated labels.
- Judgment: present (qualifies for a training try only)

## 1. Constraints to keep
- No external data, no foundation-model features, no test-set tuning.
- Labelled split fixed at the registered 10 % list.

## 2. Research question and problem
- Research question: Does down-weighting low-confidence pseudo-labels reduce confirmation of wrong pseudo-labels at 10 % labels?
- Confirmed by researcher: 2026-02-26, "yes, the question is wrong pseudo-labels hardening"
- Measured failure: 38 % of unlabelled-image errors at the last epoch are confident wrong pseudo-labels.
- Goal: reduce confident wrong pseudo-labels without losing correct ones.

## 3. Candidates and decision
1. Confidence-weighted pseudo-label loss: changes the target weight on unlabelled data; no blocking measurement; not a closed direction; expected gain about +0.8 (estimate from the ceiling); medium adoption chance; core role; cost negligible.
2. Slowly following teacher (EMA 0.999): changes who makes targets on unlabelled data; the base already has an EMA teacher, so it overlaps the base and is blocked.
3. Class-balanced threshold: changes which unlabelled pixels get targets; overlaps a direction closed on 2025-11-10 under one seed; conditions differ (new base), so the researcher decides whether to reopen.
- Recommendation: candidate 1, because it targets only the measured cause and its ceiling clears the threshold.

## 4. What is borrowed
- Weighting from the original paper's public code, standard temperature 1.0.

| Item | Official | Ours | Keep or change | How the paper states it |
| --- | --- | --- | --- | --- |
| Weight function | softmax confidence | same | keep | "as in the original" |
| Threshold | 0.95 | 0.95 | keep | standard value |

## 5. Equations
- Unlabelled loss = mean over pixels of w times cross-entropy, where w is the teacher's top-class probability.

## 6. Gradient path
- The weighted loss reaches the student encoder and head; the teacher gets no gradient.

## 7. Code location and switch
- New file for the weighted loss; switch `loss.conf_weight`; with the switch off the baseline path is unchanged.

## 8. Hypothesis and rejection condition
- Hypothesis: weighting reduces confident wrong pseudo-labels and raises accuracy.
- Rejection condition: accuracy within baseline mean ± spread, or confident wrong pseudo-labels not reduced at the last epoch.

## 9. Rows to compare

| Row | Change | Keys changed | Seeds |
| --- | --- | --- | --- |
| R0 | baseline | none | 0,1,2 |
| R1 | confidence weighting | loss.conf_weight | 0,1,2 |

## 10. Comparison conditions

| Key | Value | Matched |
| --- | --- | --- |
| Base model and pretraining | ResNet-50, ImageNet | yes |
| Data split and label set | registered 10 % list | yes |
| Batch size | 64 labelled + 64 unlabelled | yes |
| Total optimizer updates | 40000 | yes |
| Evaluation method and metrics | top-1 accuracy at last epoch | yes |
| Seed | 0,1,2 | yes |

- Not matched: data transform family and learning rate (chosen per method on a 500-image validation set); step time differs and is logged.
- Training budget T: 40000 = measured 400 steps per epoch of the new method x 100 epochs
- Epochs: 100
- Max step cap: 40000
- Lower bound: 61.0
- Base: 70.2
- Upper bound: 76.5
- Baseline spread: 0.4

## 11. Reproducibility
- Commit: a1b2c3d
- Lock file: env.lock, hash recorded in the run folder
- Data manifest: data_manifest.json, split lists checked every run
- Configuration: resolved YAML; no in-code defaults; protected keys only in the protocol configuration
- Random streams: data order, transforms, sample selection, one per feature, from one seed
- Deterministic kernels: on; one interpolation op in warning mode, changes only a logged value
- Baseline runs: 3 runs, 70.2 ± 0.4

## 12. Judging rule
- Rule: adopt R1 if mean top-1 exceeds the R0 mean by more than the baseline spread (0.4) with the same seeds; otherwise "cannot be told apart".
- Fixed on: 2026-02-27
- Results first seen: none

## 13. Benefit and role
- Expected margin about +0.8 (estimate), medium adoption chance, core method row.

## 14. Scientific validity review
- Confirmation bias: targets come from the model; safeguards are the slowly following teacher and the 0.95 threshold.
- Target–device conflict: the weighting does not filter out the region to be fixed. Variable isolation: R1 differs from R0 by one key.

## 15. Loss and equation review
- Purpose: make the student follow right pseudo-labels more than wrong ones. Families compared: weighted cross-entropy, noise-robust (generalized cross-entropy), soft-target KL. Recommendation: weighted cross-entropy. When the target is wrong it still follows, but less; no collapse path; initial loss similar in size to the supervised loss; the size of the gain is known only from training.

## 16. Same-result check and smoke gate
- Switch off reproduces R0 losses for 50 steps bitwise; smoke: 200 steps, loss decreases, weight mean between 0.6 and 0.95.

## 17. Difference from past failed rows
- The closed class-balanced threshold row filtered pixels; this row keeps all pixels and only reweights them.

## 18. Researcher questions
- "Does the weight ever reach zero?" -> no, minimum is the top-class probability; nothing changed.

## 19. Decision
- 2026-03-02, researcher: "go with candidate 1, train if smoke passes."

## 20. What to do right after passing
- Write the module file and unit test, run the same-result check and smoke, then train R1 with seeds 0,1,2 on free GPUs, score automatically and judge by section 12.
