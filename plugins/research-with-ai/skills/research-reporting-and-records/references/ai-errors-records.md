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

### 1.3 Decisions and records
Errors when carrying over and recording the researcher's decisions.

| Error type | Signal | Response |
| --- | --- | --- |
| Making the researcher's value judgments | Recommends "dropping" a candidate because of novelty risk or resemblance to an earlier manuscript, asserts the researcher's past work as an achievement, or assigns tasks by pairing them with people | Show the resemblances and constraints, and ask for the judgment as options (00 principle 1) |
| Recording a broader decision | Records a wider decision than the researcher chose, or records the leader's interpretation as if it were the researcher's decision | Record the decision in the researcher's own words, and ask back if the scope is unclear. Mark interpretations and follow-on rules the leader added separately as "leader proposal", and do not turn them into rules before the researcher confirms them. Once an added sentence spreads into several documents its source cannot be traced, and it gets proposed again on the strength of that sentence |
| Following an overturned decision from old records | Reads an old sentence from memory or a guide that differs from a decision the researcher changed (submission scope, worker use, seed procedure, etc.) and follows it as is | In the turn where the decision is overturned, fix or delete the old memory or guide sentence (01 §4.1). When using a rule as grounds, check its date against recent decisions |

## 5. Communication and operations errors
Errors that arise in conversation and run operations. Most reappear after the context grows long or is summarized. In communication with the researcher the common responses are plain words and confirming the referent; in run operations it is checking the runner's records. The operations details are in the matching chapters of 05.

| Error type | Signal | Response |
| --- | --- | --- |
| Using terms without explanation | The researcher asks "what does that mean?" or "explain it simply" | Explain in plain words with concrete magnitudes and examples. Measurement results, too, first say with examples "what was measured and what came out", then attach the table (00 §4.3) |
| Misidentifying the referent | Guesses as the most recent one a numbered item (table, section, figure), a word that can also be read as a different target from the previous work ("main", "title"), or a demonstrative with two or more candidates ("that one from before"), and gives a long answer | For a number, find that exact label and restate in one line what it is before starting. For a word readable as two targets, write in the first line of the proposal which unit of which document is being handled, and confirm first if it differs from the flow of the previous work. For a demonstrative, confirm by naming the candidates in one line, or answer both briefly. When there are several targets to compare or evaluate in the conversation, pin down the target before analysing or documenting, and do not write into the records by guesswork who made that target and with what |
| Confusing option markers | Reads an answer the researcher gave by marker alone as the same marker in a different list | Use markers that do not overlap across lists, and restate an answer received as a marker alone by the name inside it (00 §4.3) |
| Misjudging a deadline | Says the deadline has passed from an AoE or UTC date alone | Convert to the researcher's local time, write date and time together, and say whether it has passed by comparing with the current local time |
| Misreporting progress | Reports a job still in pre-check as "training" | 05 §3 |
| Guessing times | Times in the records differ from reality | 01 §6.1 |
| Personal data leak | User information goes into an external API request | 05 §5 |
| Missing documentation | Records are missed even after repeated instructions | 01 §5.3, response-end check hook (01 §5.4) |
| Watcher failure | No notification, or a late one, after the job finished | 05 §4 |
| Taking the command's end for the job's end | When the launch command ends, reports the job as finished too or launches it again. The job keeps running in the background | Before relaunching or saying it has finished, check with the process and the log (05 §4) |
| Time-estimate errors | The expected time of a short test is far off | 05 §2 |
| Excessive agent cost | Several agents wake for every job and reread the context | 05 §1 |

## 6. Common responses
Response principles shared across several types. The core is that corrections go through a source check and are kept as records, and when the same error repeats, it is blocked by a mechanism and a purpose sentence, not by words.
- Do not use AI output for visual readings, numbers, units or citations as is; pass it through a human check column or a source comparison, then keep a correction history.
- If results differ greatly from expectations, check the execution path (scoring, state, settings) before doubting the method.
- When the AI admits and corrects an error, record the correction in the log so the next session does not repeat the same judgment.

When the same mistake appears twice, do not point it out verbally again; move it into memory, instructions or an automatic mechanism. Choose an automatic mechanism if it can be judged mechanically, instructions if judgment is needed. Also, when the same kind of correction comes up several times, do not add one more case rule ("this is fine too"); write down in one sentence the purpose of what that rule is meant to prevent. If only cases pile up, the same correction repeats at the next case.
