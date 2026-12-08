<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 07 — Research with AI — Types of AI Errors and Responses

## 2. Experiment and code errors
Errors that arise when designing and running experiments or changing code. Numbers come out even when results are wrong, so when results look odd, suspect the execution path first. The other axis is experiments and checks without a reason. Before proposing an experiment, retraining or check, weigh the decision its result would change and the results that already exist; most response details are in the matching sections of 03.

| Error type | Signal | Response |
| --- | --- | --- |
| Auto-running a pre-set fix | After a failure, immediately runs a pre-decided fix without diagnosing | 08 §1.1 |
| Proposing experiments without a reason | Proposes an experiment "because resources are idle" | State the expected gain and role first, and do not propose if there are none (00 principle 10) |
| Retraining to get values that already exist | Reruns a finished experiment, or after adding a recording device reruns a baseline row that already has results | 03 §8.3 |
| Excessive checking and proving | Re-measures facts already shown, or proposes checks that change no decision. The researcher ends up asking "why are we doing this again?" | There are three causes: after being burned once by a hidden difference, checks extend even where there is no risk; the decision a check would change is not asked before checking; doing many checks is mistaken for being careful. Response: 03 §6.3 |
| Several changes at once | The score dropped but the cause cannot be isolated | One change per row (00 principle 6) |
| Checking against a modified copy | Judges "matches" by comparing with a file someone else modified | Check against the original repository and the paper's equations (02 §4.2) |
| Scoring-path bug | Results are at chance level or the output distribution is nearly flat | For oddly bad (or good) results, check weight loading and the scoring path first. Such results easily slip into the manuscript's claims |
| Rerun with missing state | Loss magnitude of a measurement rerun from a checkpoint differs greatly from the original | 03 §8.3. Save the method's internal state as well |
| New term not trained | New parameters stay at their initial values, or an added loss term is overwritten by later code so its gradient is 0 | 03 §6.3, 7.1 ④ |
| Content damaged by batch edits | After a scripted edit, sections shrink or headers break | After editing, check line count, section titles, headers and change statistics |
| Overwriting output | A missing output path overwrites a registered result file | Write only to new folders, and keep registered versions read-only (03 §4.3) |
| Labeling or ID bugs | Class labels or download failure counts are oddly high | Confirm the cause with a post-hoc auxiliary diagnosis and record it in the ledger |
| Arbitrary thresholds in pre-registration | The AI inserts pass thresholds without grounds | Pre-measurement registrations contain only rankings and descriptions, no thresholds |
| Values in the design document differ | The design document's settings differ from the actual training settings | Copy design values from the code configuration |
| Queueing without prerequisites | Queues a comparison experiment without the porting or fixes that must come first | Before queueing, check the prerequisites in the plan document |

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
