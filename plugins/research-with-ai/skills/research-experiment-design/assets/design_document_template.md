# Design document: <condition or intervention name>

- Status: <draft | under review | read by researcher>
- Date: <YYYY-MM-DD>
- Consecutive blocked candidates: <number of candidates blocked in a row on this base, 0 if none>

<!-- Keep every section. If one does not apply, write "Not applicable — <reason>". Use the field's own terms
     (domain profile); ML equivalents are in brackets. Check with:
     python3 scripts/check_design_doc.py <this file> [--before-code] -->

## 0. Premise measurement results
- Passing makes it worth trying (necessary condition); whether it solves the problem is known only from the full run; on failure this option is dropped.
- Reachable error share: <share of errors or failures the intervention can reach, e.g. 0.20>
- Gain if all fixed: <outcome-measure gain if all reachable errors were fixed>
- Ceiling: <share x gain>
- Adoption threshold: <smallest gain worth adopting>
- Ceiling decision: <measure | close without measuring>
- Criteria fixed on: <YYYY-MM-DD>
- Result table: <separability, number fixed vs broken at the point of use, outcome change, per-stratum values>
- Judgment: <absent (close this form) | present (qualifies for a full run only)>

## 1. Constraints to keep
- <inputs or materials not to use, banned techniques, fairness conditions>

## 2. Research question and problem
- Research question: <one sentence>
- Confirmed by researcher: <YYYY-MM-DD, verbatim wording>
- Measured failure: <what was measured and where the current method fails>
- Goal: <what this design aims to reduce>

## 3. Candidates and decision
1. <candidate: failure point -> one cause -> smallest intervention; which target of which data or units it changes; blocking measurement; overlap with closed directions; expected gain (estimate, grounds); adoption chance; role; cost>
2. <candidate>
- Recommendation: <one candidate and the reason>

## 4. What is borrowed
- <source paper, protocol or code; original equations or procedure; standard values>

| Item | Original | Ours | Keep or change | How the paper states it |
| --- | --- | --- | --- | --- |
| <dose / wording / weight / threshold / step> | <> | <> | <> | <> |

## 5. Equations or mechanism
- <equations or the causal mechanism on one page, each symbol or step explained>

## 6. Mechanism path
- <how the intervention reaches the outcome measure [ML: which loss reaches which parameters]>

## 7. Implementation and switch
- <where the change lives (protocol step, instrument setting, script, code file) and the switch; with the switch off the reference path is unchanged>

## 8. Hypothesis and rejection condition
- Hypothesis: <written before results>
- Rejection condition: <the result that would mean the hypothesis is wrong>

## 9. Conditions to compare

| Condition | Change | Factors changed | Replicates |
| --- | --- | --- | --- |
| C0 | reference condition | none | <replicate list [ML: seeds]> |
| C1 | <one change> | <exactly one factor> | <same replicate list> |

## 10. Matched conditions and resources

| Key | Value | Matched |
| --- | --- | --- |
| Base (material, population, or model) | <> | yes |
| Split or allocation | <> | yes |
| Unit size [ML: batch] | <> | yes |
| Total budget [ML: optimizer updates] | <> | yes |
| Evaluation and outcome measure | <> | yes |
| Replicates [ML: seeds] | <> | yes |

- Not matched: <method-specific devices left unmatched, and differing costs>
- Budget: <amount measured from the new method [ML: measured steps per epoch x epochs]>
- Lower bound: <weakest sensible condition, same conditions>
- Reference condition: <current reference method>
- Upper bound: <best attainable condition>
- Run-to-run variability: <spread from about three reference runs>

## 11. Reproducibility
- Protocol version: <version or commit>
- Environment or materials record: <instruments, reagent lots, software lock file>
- Data or sample manifest: <list of units, files or samples with identifiers>
- Configuration: <full settings record; no hidden defaults>
- Randomization: <named random streams or allocation procedure, from a recorded seed>
- Reference runs: <number of runs, mean ± variability>

## 12. Judging rule
- Rule: <outcome measure, adoption threshold, "different only outside reference mean ± variability">
- Fixed on: <YYYY-MM-DD>
- Results first seen: <none | YYYY-MM-DD>

## 13. Benefit and role
- <expected margin (estimate), adoption chance, role in the paper>

## 14. Scientific validity review
- <hits on: hypothesis–intervention link, premise check, target–device conflict, confirmation bias, falsifiability, controls, shortcuts, discriminability, variable isolation, human-level check>

## 15. Measurement and loss review
- <how the outcome is measured and what could distort it; if the work is computational and a loss is involved: purpose, candidate families, head-to-head evidence, recommendation, wrong target, collapse, averaging trap, where the signal reaches, magnitude, unknowns>

## 16. Same-result check and pilot gate
- <switch off reproduces the reference; pilot pass criteria [ML: smoke run]>

## 17. Difference from past failed conditions
- <closed conditions this resembles, their conditions at the time, and what differs now>

## 18. Researcher questions
- <verbatim question -> answer -> what it changed>

## 19. Decision
- <what was decided, by whom, verbatim; for delegated decisions the evidence>

## 20. What to do right after passing
- <build, tests, same-result check, pilot criteria, conditions, replicates, scheduling, judging rule, automatic scoring and analysis>
