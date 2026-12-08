---
name: research-results-judgment
description: "Judging results and choosing the next condition (ladder row): adoption thresholds fixed before results, run-to-run variability and measurement noise, when to add replicates, changing the outcome measure or evaluation protocol after results, what counts as cherry-picking (one representative replicate for all rows versus the best replicate, site or subgroup per row), diagnosing a variant that did not improve, and judging against the paper's claim rather than an expectation. Use when the researcher says 'check the results', 'did it improve?', 'why didn't it improve?', 'should we adopt this?', 'is this effect real or noise?', 'how many replicates?', 'can I report one seed?', 'pick the best seed', 'is this cherry-picking?', 'can we change the metric now?', 'the analysis plan said X but…', 'val went down but test went up', 'worse than we expected', or 'what's next?'. Part of the research-with-ai method; domain-agnostic."
license: CC-BY-4.0
compatibility: "Python 3.10+ standard library for bundled scripts; no network calls"
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# Research Results Judgment

Take finished runs (assays, simulations, survey waves, analyses, training runs) to a verdict (adopt, hold, revert, or "cannot be told apart"), one ladder-table row, and a set of next-condition choices. The researcher decides; the agent restates the question, judges by the rule fixed before results, reports every value as it is, and records the row.

## Never

- Never change a threshold after seeing a row's results in favour of that row; a changed threshold applies from the next row on (references/judgment-and-next-row.md, §1.2).
- Never pick and mix different replicates, sites, subgroups or runs per row or per comparison method in one table, including the best replicate per row (references/judgment-and-next-row.md, §1.2; references/principles-judgment.md, §2.2 principle 5).
- Never call a single-replicate difference inside "reference mean ± run-to-run variability" a gain or a loss; it is "cannot be told apart" (references/replicates-aggregation-reporting.md, §4.2).
- Never run, propose or queue extra replicates during development: not for a row that rose, not to rescue a row that fell, not to measure variability in advance (references/replicates-aggregation-reporting.md, §7.1).
- Never discard a variant that did not improve before diagnosing it, and never auto-run pre-decided fixes (references/judgment-and-next-row.md, §1.1).
- Never block an all-rows-alike change (outcome measure, protocol, one representative replicate, table layout) as "post-hoc manipulation" (references/ai-errors-judgment.md, §1.2; references/principles-judgment.md, §2.2 principle 5).
- Never judge against a proposal-time expectation sentence or early fluctuation (references/ai-errors-judgment.md, §1.2).

## Before you start

Establish these with the researcher; stop and ask when any is missing.

1. **Field terms.** If the project has a domain profile (`docs/domain-profile.md`, made with the research-with-ai skill from its `assets/domain_profile.md`), read it and use the field's own terms. If not, ask what a replicate is, what the outcome measure is, and what is held out before applying any threshold.
2. **The research question.** If conditions changed, results have stalled or the researcher wants to re-measure the problem from scratch, settle the question sentence again first: present question candidates with their grounds, get confirmation, then measure. Failure measurement tests the premises of the chosen question; measurement results, or whatever files happen to exist, do not choose the question (references/problem-to-method.md, §2.1 step ① and closing paragraph; references/principles-judgment.md, §2.1 principle 1).
3. **The registered judging rule.** Find the pre-registration (analysis plan) for this row: outcome measure, evaluation data, threshold, run-to-run variability, replicates, aggregation rule. If none exists and results are in, say so; the row can be recorded but not adopted under a rule written now (references/judgment-and-next-row.md, §1.2).
4. **The records.** Check the log, decisions and rejection list, and the conditions under which earlier rows were closed (reference condition, data split, replicates, rule) (references/principles-judgment.md, §2.1 principle 4).
5. **What the verdict would change.** One line. If no decision depends on it, or the same result already exists, do not run anything new (references/principles-judgment.md, §2.2 principle 10).

Do not proceed until items 1–3 are settled.

## Workflow

### 1. Restate the question and gather the row

- Write the confirmed question and the paper claim this row tests at the top of the verdict report (copy `assets/verdict_report_template.md`).
- Collect: the row's one change (intervention), parent row, replicates, outcome value, reference variability, and every other score, unfavourable ones included.
- Read the records with the questions of references/replicates-aggregation-reporting.md, §8.4.

### 2. Confirm the rule was fixed before results

- If no rule exists for future rows, copy `assets/judging_rule_template.md` and fill it with the researcher before their results (references/judgment-and-next-row.md, §1.2).
- Gate: the rule's `registered_at` must precede the row's `result_seen_at`. If the threshold was changed after part of the row's results were seen, record that and whether the row would pass the original criterion; the change applies only from the next row (references/judgment-and-next-row.md, §1.2).
- A ratio-of-shares decision line must be crossable (1 ÷ base share ≥ line) (references/judgment-and-next-row.md, §1.2).

### 3. Record the row in the ladder table

- Copy `assets/ladder_table_template.csv` (or append). One row = one change; split bundled changes into rows (references/replicates-aggregation-reporting.md, §7.1; references/principles-judgment.md, §2.2 principle 6).
- Use the same replicate set as the row above (ML: same seeds). A rerun of a fixed condition with more replicates is its own `rerun` row (references/replicates-aggregation-reporting.md, §4.2, §7.1).
- `reported_replicate`: if rows are reported with one representative replicate chosen after results, it must be the same one for every row, stated; the researcher decides whether to add mean ± SD. The best replicate, site or subgroup per row is cherry-picking (references/judgment-and-next-row.md, §1.2).
- Keep rows not adopted in the table as they are (references/judgment-and-next-row.md, §1.3).
- Run `python3 scripts/check_ladder.py <ladder.csv>` (old `seeds`/`reported_seed` columns are accepted). Do not proceed until it exits 0 or each finding is explained to the researcher and noted in `notes`.

### 4. Judge the row by the registered outcome measure

- **Development, single replicate:** compare with the row above against the measured run-to-run variability of the reference condition (measured by repeating it). Outside "reference mean ± variability" → adopt or revert per the rule; inside → "cannot be told apart". State the variability used (references/replicates-aggregation-reporting.md, §4.2; references/judgment-and-next-row.md, §1.2).
- **Final adoption, several replicates:** an added intervention needs a paired-interval lower bound > 0 and a difference ≥ 2 × the single-replicate variability; a removal needs the lower bound > −margin set beforehand. Label results whose lower bound does not exceed 0 "1-seed result" (single-replicate result) (references/judgment-and-next-row.md, §1.2). Bootstrap the paired interval on the evaluation unit (scene, participant, plot…) with the table's aggregation; state unit and resamples (references/replicates-aggregation-reporting.md, §5.6).
- **Disagreeing evaluation data** for a row run once (validation down, held-out up): judge only by the registered measure; pin a new measure for later rows before their results (references/judgment-and-next-row.md, §1.2).
- **Against what:** the paper's actual claim, the base rate of the setting and the comparison reference (best fixed policy), not the expectation sentence. Judge at the fixed judgment point after the run stabilizes, on all judgment measures, units stated (percentage points vs relative) (references/ai-errors-judgment.md, §1.2).
- If a new paired interval includes 0, weaken the claim; if it contradicts an earlier claim, withdraw it (references/judgment-and-next-row.md, §1.2).

### 5. Diagnose a variant that did not improve

Gate: before "revert" or closing the direction, diagnose in this order (references/judgment-and-next-row.md, §1.1; references/principles-judgment.md, §2.2 principle 7):

1. Implementation check: was the intervention delivered as designed (protocol followed, dose applied, item shown, code path taken)? If the work is computational: switch off equals the previous row; new terms reach the gradients.
2. Missing standard techniques of the field (ML: normalization, weight schedules, a weight matching a new loss to the others' scale).
3. Measurement during the run and analysis of saved intermediate states (ML: checkpoints) (references/replicates-aggregation-reporting.md, §8.4). Compare a region's error share with its base share, and register the same measurement for the reference condition.

The report opens with one line on 1 and one on 2. Present fix candidates; nothing runs until the researcher chooses. Check structure with prior-work standard values; tune values only after it shows an effect.

### 6. Handle requests to change the rule, measure or reporting

- **Changing the outcome measure or evaluation protocol after results** is allowed when applied to every row, replicate and comparison method alike: recompute past judgments and amend the records and registered original. Do not block it on "the risk that it looks that way" (references/principles-judgment.md, §2.2 principle 5; references/judgment-and-next-row.md, §1.2; references/replicates-aggregation-reporting.md, §5.6).
- **Re-aggregating saved runs** with new measures or groupings is allowed through a read-only path; no new runs, re-scoring or threshold changes there (references/judgment-and-next-row.md, §2).
- **Before flagging cherry-picking**, check the purpose: is it picking only good values to make the numbers? If not, do not block it (references/ai-errors-judgment.md, §1.2).
- **When asking to keep a rule**, explain it with the measured noise it guards against (repeating the same condition, replicate variability, in numbers). If results are not in, offer keep / relax / adopt by the researcher's judgment (references/judgment-and-next-row.md, §1.2).

### 7. Measure the mechanism of a row that rose

- Before the next row, measure on saved outputs of the row that rose and its parent, without new runs, whether the targeted problem shrank: count of targeted errors, the cause measure, per-stratum values, with the tools and definitions first used (references/judgment-and-next-row.md, §1.5).
- Read it with the §1.5 table; the researcher decides the follow-up.

### 8. Offer next-row choices and replicate timing

- Derive candidates from the measured failure and the overview the researcher drew; give each its expected gain, chance of adoption and information source (references/judgment-and-next-row.md, §1.3; references/principles-judgment.md, §2.1 principle 4).
- After two blocked candidates on one reference: a table of its remaining headroom. After three: the information-source map first. After several failed added rows: the rule table (references/judgment-and-next-row.md, §1.3).
- A pre-measurement without a full run can only stop a direction ("absent"), never justify proceeding (references/judgment-and-next-row.md, §1.4).
- Replicate timing gate: the researcher decides when to add replicates. Default: after the condition is fixed, on it and its comparison row together. If development judgments were already multi-replicate, do not add a separate new-replicate check (references/replicates-aggregation-reporting.md, §7.1; references/principles-judgment.md, §2.2 principle 12).
- If failures repeat on one axis, offer the forms of references/principles-judgment.md, §3.3.

### 9. Write the verdict report and record it

- Fill the copied `assets/verdict_report_template.md`: diagnosis first when the row did not improve, every score as measured including unfavourable ones, verdict and rule, uncertainty, deviations from the plan, leakage checklist, choices (references/judgment-and-next-row.md, §1.2, §2).
- Run `python3 scripts/check_report.py <report.md>`. Do not hand it over until it exits 0 or each finding is explained.
- Keep the report as the result document. The researcher decides what goes into the manuscript (references/judgment-and-next-row.md, §1.2; references/principles-judgment.md, §2.2 principle 5).

## Output

- The verdict report passing `check_report.py` and the ladder row passing `check_ladder.py`.
- Every measured value, unfavourable ones included, with units, replicates, the variability used, and paired intervals (unit, resamples) where several replicates exist.
- "Cannot be told apart" or "single-replicate result" where it applies; measured separated from estimated (references/ai-errors-judgment.md, §1.2).
- Deviations from the pre-registered plan and whether the rule was fixed before results.
- Choices left to the researcher: the fix, the next row, when to add replicates, whether to change the measure for all rows, what goes into the manuscript; a recommendation and reason each, one decision at a time (references/principles-judgment.md, §2.1 principle 2).

## References

The references use computational experiments as the worked example; map their terms through the domain profile.

| File | Covers | Read when |
| --- | --- | --- |
| `references/judgment-and-next-row.md` | Diagnosis (§1.1), adoption, cherry-picking scope, multi-replicate thresholds, split disagreement (§1.2), next row (§1.3), pre-measurement (§1.4), mechanism (§1.5), evaluation data and labels (§2) | Every judgment; steps 2–9 |
| `references/replicates-aggregation-reporting.md` | Reference variability (§4.2), replicates and aggregation, paired intervals (§5.6), reporting (§5.7), development order and replicate timing (§7.1), reading records (§8.4) | Steps 1, 3, 4, 5, 8 |
| `references/problem-to-method.md` | Seven steps from problem to method (§2.1); re-settling the question before re-measuring | Before you start, item 2 |
| `references/principles-judgment.md` | Who decides (§2.1), judgment principles 5–12 (§2.2), direction-change forms (§3.3) | Before you start; steps 6, 8 |
| `references/ai-errors-judgment.md` | Result-interpretation errors incl. over-reading fairness rules (§1.2), data-reading errors (§4) | Steps 4, 6, before reporting |

## Related skills

- research-with-ai — the full method and the domain profile.
- research-topic — choosing and restating the research question.
- research-experiment-design — designing the next condition and its pre-registration.
- research-execution — running and monitoring the work that produces results.
- research-paper-writing — turning adopted results into manuscript claims and tables.
- research-reporting-and-records — reporting the verdict in plain language and recording it.
