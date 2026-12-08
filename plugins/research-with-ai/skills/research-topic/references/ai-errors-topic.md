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
