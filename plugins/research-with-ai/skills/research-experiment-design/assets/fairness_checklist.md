# Reproducibility and fairness checklist

Copy next to the design document, tick each item, and write the value or the reason it does not apply. Use the field's terms from the domain profile; ML equivalents are in brackets. Sources are in references/reproducibility-and-fairness.md.

## A. Reproducibility (§4.1–4.3)
- [ ] Protocol: every run uses a recorded protocol version [ML: commit, run from a fixed copy]; start is refused if it has unrecorded changes.
- [ ] Environment or materials: instruments, reagent lots, software versions recorded in one record [ML: lock file with packages, driver, GPU]; start refused if it differs.
- [ ] Data or samples: manifest of units, files or samples with identifiers and hashes; allocation or split lists checked every run.
- [ ] Configuration: one complete settings record; every value set explicitly; no hidden defaults; unknown, missing or protected changes refused.
- [ ] Run-time arguments: only replicate ID (from a fixed list), device or site, and run name vary.
- [ ] Run records: never overwritten; failures and reruns kept as new records.
- [ ] Randomization: named random streams or allocation lists from a recorded seed, so one change does not reshuffle another.
- [ ] Reference condition run about three times: mean = ___, variability = ___. Conditions inside "mean ± variability" are recorded as "cannot be told apart".
- [ ] After a global setting change, time and resource use measured on the reference condition before the new condition.
- [ ] If the work is computational: deterministic kernels on; ops without one listed with what they change; parameters bitwise equal after a few steps from the same seed.

## B. Protected values (§5.1)
Kept in one protocol record only; a method's own settings may not change them.
- [ ] Split or allocation   - [ ] Ground truth or coding rules   - [ ] Amount of exposure [ML: number of updates]
- [ ] Unit size [ML: batch]   - [ ] Schedule   - [ ] Evaluation and outcome measure   - [ ] Replicates [ML: seeds]
- [ ] All fixed outcome measures evaluated at once at a fixed point; no separate re-scoring path.

## C. Resources matched, devices not (§5.2)

| Matched (resources) | Value | Not matched (method-specific devices) | Value per method |
| --- | --- | --- | --- |
| Base material, population or model | | Method's own procedure or transform | |
| Split or allocation, label set | | Composition of the intervention [ML: loss] | |
| Unit size [ML: batch] | | Method's own tools [ML: optimizer type] | |
| Total budget [ML: optimizer updates] | | Input preparation that is part of the method | |
| Evaluation and outcome measure | | Settings tuned per method on validation data | |
| Replicates [ML: seeds] | | Method-specific components | |

- [ ] Differing costs (time, materials, instrument hours, memory) recorded and reported.
- [ ] The validation data used to choose values is of realistically usable size (not larger than the labelled or training data in a low-data setting).

## D. Budget (§5.3)
- [ ] Budget set from the new method's measured amount ___, not the reference method's documentation.
- [ ] If the work is computational: T = new method's measured steps per epoch ___ × epochs ___; reference batch matched and its steps measured; epochs = T ÷ that; both epochs and step cap stated; after the run, batch, steps, total updates, cap reached and commit checked in the log.

## E. Comparison groups (§5.4)
- [ ] Every experiment comparable to prior work.
- [ ] Comparison methods use the same data, split or allocation, and selection rules.
- [ ] Input conditions checked cell by cell in the run ledger.
- [ ] Cells where comparison methods also get our device, to separate device from method.
- [ ] Same implementation, base, preparation, tuning procedure and number of trials; no values carried over from another dataset.
- [ ] No run-setting changes within an experiment.

## F. Base gap before fixing the base (§5.5)
- [ ] Lower bound ___, reference condition ___, upper bound ___ under the same conditions.
- [ ] Remaining gap (upper − reference) ___ and filled ratio ___; set next to prior work of the same family.
- [ ] Remaining gap clearly larger than run-to-run variability; otherwise reset conditions first.

## G. Samples, replicates, aggregation (§5.6)
- [ ] Sample groups, replicates and splits fixed before results.
- [ ] One rule for combining replicates, applied to comparison methods alike.
- [ ] Replicate count of comparison methods equals ours.
- [ ] With several runs: bootstrap intervals and robust aggregates (e.g. IQM) planned, per-run raw data kept.
