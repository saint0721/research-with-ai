<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 07 — Research with AI — Types of AI Errors and Responses

### 1.1 Proposals and rejections
Errors when putting forward directions or candidates, or screening others' proposals.

| Error type | Signal | Response |
| --- | --- | --- |
| Re-proposing a closed direction | Proposes again, under a new name, a direction already tested and closed | Before proposing, search the log, decision records and rejection list, and disclose any overlap first (00 principle 4) |
| Blocking a proposal with weak negative evidence | Blocks a new proposal by citing an old failed row without disclosing that the row came from one seed, an old judgment rule or a different target | State the conditions of the cited row and check whether it is still a failure under the current rule, separating "failed" from "no gain seen under one condition" (00 principle 4) |
| Rejecting a proposal from memory | Rejects an external review's or the researcher's proposal as "not applicable" or "not there" from memory alone | Find the manuscript section, code or data table that would be the evidence and write its location in the reason for rejection (00 principle 4) |
| Misunderstanding the existing implementation | Proposes as a new contribution something the baseline code already does | Read the relevant code directly before proposing |
| Judging from the paper text only | Explains a prior method's behavior only from the paper's sentences | Check the actual behavior in the public code (02 §4.2) |
| Frame skewed toward a specific technique | Every proposal is built around a specific technique rather than the problem | Rebuild proposals from the measured problem, and keep the technique in the role of a tool |
| Expectation on weak grounds | States expected performance assertively, and the grounds collapse at the next question | Mark expectations as estimates with their grounds, and correct immediately when the grounds weaken |
| Plausible theorems and proofs | When an idea is formalized as a proposition or theorem, the proof reads smoothly but an assumption is missing or a step is wrong | Do not use it as a result until a person has checked each step or it has been checked with a formal verification tool or a numerical counterexample search. Mark an unchecked theorem as a conjecture |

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
