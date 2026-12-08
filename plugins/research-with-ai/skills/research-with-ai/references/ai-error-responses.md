<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 07 — Research with AI — Types of AI Errors and Responses

## 0. Work order
The order to follow when something odd is found in AI output, and the output of each step. Once a signal is noticed, check against the source and the execution path before correcting, and after correcting, finish by moving the fix into one mechanism so the same error does not recur.

| Step | Section | Output |
| --- | --- | --- |
| Notice the signal | "Signal" column of §1–§5 | List of suspect items |
| Check against the source | §6 | Result of checking the source and execution path |
| Correct | "Response" column of §1–§5 | Corrected results and documents, correction history |
| Prevent recurrence | §6 | One memory entry, instruction or automatic mechanism |

## 6. Common responses
Response principles shared across several types. The core is that corrections go through a source check and are kept as records, and when the same error repeats, it is blocked by a mechanism and a purpose sentence, not by words.
- Do not use AI output for visual readings, numbers, units or citations as is; pass it through a human check column or a source comparison, then keep a correction history.
- If results differ greatly from expectations, check the execution path (scoring, state, settings) before doubting the method.
- When the AI admits and corrects an error, record the correction in the log so the next session does not repeat the same judgment.

When the same mistake appears twice, do not point it out verbally again; move it into memory, instructions or an automatic mechanism. Choose an automatic mechanism if it can be judged mechanically, instructions if judgment is needed. Also, when the same kind of correction comes up several times, do not add one more case rule ("this is fine too"); write down in one sentence the purpose of what that rule is meant to prevent. If only cases pile up, the same correction repeats at the next case.
