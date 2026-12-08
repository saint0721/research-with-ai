<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 07 — Research with AI — Types of AI Errors and Responses

### 1.2 Interpreting results
Errors when reading and judging measurement results.

| Error type | Signal | Response |
| --- | --- | --- |
| Over-reading early fluctuation | Says "it is improving" from mean differences in the first few epochs | Fix the judgment point in advance and judge on values after training stabilizes |
| Using a pre-measurement as grounds to proceed | Cites a small gain from a measurement without training as evidence that "it will work" | Use it only as grounds to stop (08 §1.4). Gains without training repeatedly flip sign once trained |
| Concluding from part of the metrics | Draws a conclusion from one metric only | Look again at all judgment metrics and correct the conclusion |
| Declaring a weak result an idea failure | Concludes "no effect" right away when results are flat or bad | Diagnose in the order of 08 §1.1 |
| Judging results against a sentence stated in advance | When results differ from the expectation sentence stated at proposal time, reports them as "unfavorable" | Judge against the paper's actual claim, the base rate of the experimental setting, and the comparison reference (the best fixed policy). Write expectation sentences only as hypotheses |
| Reasoning beyond the condition | Says a result under one condition also holds under other conditions | Mark it as an estimate until measured again |
| Numeric unit errors | Mixes percentage points with relative ratios | Recompute numbers from the source and state the unit alongside |
| Unfounded explanation | Answers with unmeasured examples as if they were evidence | When asked for evidence, check the records first, and separate what was measured from what is estimated |
| Treating labels and plans as facts | Judges a constraint (security, export) or interprets an observation on the basis of a descriptive label of a resource or material, or a procedure a plan document says is scheduled | State in the answer that the grounds are a label or plan, and if the judgment closes off options or changes an interpretation, confirm the fact once with the researcher before concluding. Labels and plans easily diverge from reality |
| Over-reading fairness rules | Blocks, or proposes tagging in the manuscript as "post-hoc manipulation" or "not a test", things such as picking figure examples, improving the method after validation, choosing metrics and table layout, changing the judging score for every row alike and re-judging, ablation tables on the validation split, and re-aggregating saved test runs. Raises settled points again as risks | The cause is applying the wording of the rule while forgetting its purpose (preventing cherry-picking). Before blocking or flagging, check against the purpose of 00 principle 5 and the settled correction items (04 §4), and do not block unless it is a matter of picking only good values to make the numbers |

## 4. Data and visual-reading errors
Errors that arise when the AI reads or produces images and data. Human checks are the reference. The AI's readings and generated outputs are not used as is but pass through a human check or a sample inspection, and output that touched test data is deleted and disclosed.

| Error type | Signal | Response |
| --- | --- | --- |
| Visual-reading errors | The AI's reading differs from what a person saw directly | Use the human-checked material as the reference and keep a correction history |
| Errors in generated records | Much of the records or notes produced by a model are wrong | Do not trust them as is; inspect a sample |
| Defects in generated evaluation items | Defects are mixed into evaluation items produced by the AI | If a defect is found during evaluation, discard that round without opening the scores |
| Test information exposure | There is output that saw test data information | Delete the output, and disclose in the paper that it was seen once |
