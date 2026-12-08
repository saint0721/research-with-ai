---
name: research-experiment-design
description: "Designing an experiment, intervention or analysis before running it: proposing intervention and measurement candidates (in ML, a module or loss), writing the design document the researcher reads first, scientific review, premise checks before any full run, fixing reproducibility, matched conditions, resources and reference conditions, and the information-source map when added interventions keep failing. Use when the researcher says 'let's design the experiment', 'write the analysis plan', 'pilot first?', 'how many replicates?', 'is this comparison fair?', 'what should the control be?', 'is this effect real or noise?', 'plan the next survey wave', 'can we check this before the full run?', 'nothing we add helps', or, in ML, 'add a module', 'which loss should we use?', 'let's just implement it', 'match the training budget', 'fix the seeds'. Part of the research-with-ai method; domain-agnostic."
license: CC-BY-4.0
compatibility: "Python 3.10+ standard library for bundled scripts; no network calls"
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# Research Experiment Design

Take a chosen direction to a design document the researcher has read, with premises checked, reproducibility fixed and conditions and resources matched, before anything is built or run. The researcher decides; the agent proposes candidates, checks premises, writes the design document and records decisions.

Terms: condition (one row of the ladder; ML: model row), intervention (ML: module, loss), outcome measure (ML: metric), replicate (ML: seed), run-to-run variability, pilot (ML: smoke run), run (ML: training), reference condition (ML: baseline).

## Never

- Never build or run anything before the design document is finalized and the researcher has read it; a candidate table or equations in a dialogue are not a design document (references/design-dialogue-and-validity.md, §1, §1.6).
- Never use a check without a full run to choose candidates, set values or predict gains; it can only stop a direction (references/next-row-and-premeasurement.md, §1.4; references/principles-experiments.md, §2.2 principle 8).
- Never bundle more than one change into a condition (references/principles-experiments.md, §2.2 principle 6).
- Never propose a candidate or experiment because "resources are idle" (references/design-dialogue-and-validity.md, §1.3).
- Never change thresholds, splits, replicates or sample groups selectively after seeing results; never choose values on held-out evaluation data (references/principles-experiments.md, §2.2 principle 5, §2.4; references/reproducibility-and-fairness.md, §5.6).
- Never put ungrounded pass thresholds into a premise-check registration (references/ai-errors-design.md, §2).
- Never set the budget from the reference method's documentation, or carry values tuned on another dataset to a comparison method (references/reproducibility-and-fairness.md, §5.3–5.4).
- Never overwrite a run record or a registered result (§4.1, §4.3).

## Before you start

Establish these with the researcher; stop and ask if any is missing.

1. **Domain terms.** If the project has `docs/domain-profile.md` (made with the research-with-ai skill from its `assets/domain_profile.md`), read it and use the field's terms. If not, ask what a replicate is, what the outcome measure is and what is held out, before applying any threshold.
2. **The research question, restated.** Restate the topic in one sentence and get it confirmed (references/design-dialogue-and-validity.md, §1.1–1.2). When results have stalled or the researcher wants to re-measure the problem from scratch, present question candidates with their grounds, get confirmation, then measure; failure measurement tests the premises of the chosen question, so do not let measurements or missing files choose the question (references/problem-to-method.md, §2.1; references/principles-experiments.md, §2.1 principle 1).
3. **Closed directions.** Search the log, decisions and rejection list; disclose overlap first, read each closed record with its conditions at the time (base, split, replicates, judging rule), and separate "failed" from "no gain seen under one condition" (references/principles-experiments.md, §2.1 principle 4; references/ai-errors-design.md, §1.1).
4. **Constraints to keep** (inputs not to use, banned techniques, fairness conditions); they head every design document (references/design-dialogue-and-validity.md, §1.5).
5. **Judging score and adoption threshold**, fixed before any result (references/principles-experiments.md, §2.2 principle 5).
6. **Approval scope.** Drafts, code, tests and pilots are the agent's; design confirmation, judging rules, direction changes and costly work (more replicates, long runs) need the researcher. If the researcher is away, do not proceed; record what is awaited (references/principles-experiments.md, §2.4).

## Workflow

### 1. Align on the topic and the base
- Answer by topic type: for borrowing, the original equations, protocol and standard values; for a problem, the measurement and candidate causes; for a concern, when the risk occurs and the safeguards (references/design-dialogue-and-validity.md, §1.2).
- Tabulate the invariants the base method keeps (who produces the targets, which part does what), read from its actual code or protocol, not only the paper (§1.3; references/ai-errors-design.md, §1.1).
- Before fixing the base, measure lower bound, base and upper bound (ML: labelled-only, base method, all labels) under the same conditions; compute remaining gap = upper − base and filled ratio = (base − lower) ÷ (upper − lower), next to prior work of the same family. If the gap is not clearly larger than run-to-run variability, reset the conditions before going on (references/reproducibility-and-fairness.md, §5.5).

### 2. Propose 2–4 candidates
- Build each from measured failure point → one cause → the smallest intervention targeting only that cause; number them and give exactly one recommendation with a reason (references/problem-to-method.md, §2.1; references/design-dialogue-and-validity.md, §1.3).
- For each, state which target of which data it changes, any existing measurement that could block it, overlap with a closed direction, prior-work comparison, expected gain (an estimate with grounds), adoption chance, role and cost. Set detailed values to prior-work standard values (§1.3; references/ai-errors-design.md, §1.1).
- Gate: after two blocked candidates on the same base, tabulate the base's remaining room and overlap, with "change the candidate" vs "change the base" for the researcher. After three, write the information-source map first: what information would separate the remaining errors, whether each candidate's source is already in the system or newly brought in, and a check without a full run that the source knows the answer. A design claiming to fix the remaining errors states that source and evidence in its first line, or it is sent back (references/next-row-and-premeasurement.md, §1.3).
- If several added conditions failed in a row, extract a rule table (what raises, what lowers the score) and design under it (§1.3).
- Record the choice verbatim; a delegated choice records the delegation and evidence (references/design-dialogue-and-validity.md, §1.4).

### 3. Premise checks (only to stop)
- Only when the design is finalized, the premise is uncertain and the full run is expensive; otherwise go to the pilot (references/next-row-and-premeasurement.md, §1.4).
- Gate before registering: ceiling = reachable error share × gain if all fixed. Below the adoption threshold, close without measuring. After three closures for the same reason, write the common wall; the next candidate answers it first (references/design-dialogue-and-validity.md, §1.6).
- Registration: criteria fixed before results, no ungrounded thresholds (references/ai-errors-design.md, §2); first line "passing makes it worth trying (necessary condition); whether it solves the problem is known only from the full run; on failure this option is dropped" (references/next-row-and-premeasurement.md, §1.4).
- Read present/absent, not size: separability, number fixed and broken at the point of use with the outcome change, per-stratum values; check circularity and seen-label bias. "Absent" closes only the form measured; "present" only qualifies for a full run (§1.4). One result document per check (references/design-dialogue-and-validity.md, §1.6).

### 4. Conditions, hypothesis and judging rule
- One change per condition: it differs from the previous one by exactly one factor; bundled changes become separate conditions. Order: borrow → design → build (switch off reproduces the previous condition) → pilot → full run, moving on only after each step's condition (references/next-row-and-premeasurement.md, 03 §7.1; references/principles-experiments.md, §2.2 principle 6).
- Write the hypothesis and the result that would reject it before results (references/design-dialogue-and-validity.md, §2 falsifiability).
- Fix the judging rule and its date before any result; record when results were first seen (references/principles-experiments.md, §2.2 principle 5).
- Before any extra check or rerun, name the decision it would change and confirm no such result exists (principle 10).

### 5. Fix reproducibility
- Record protocol version, environment or materials, a data or sample manifest and the configuration with no hidden defaults; refuse to start when any differs; only replicate ID, device and run name vary at run time (references/reproducibility-and-fairness.md, §4.1, §4.3).
- Randomize from recorded, named streams so one change does not reshuffle another (§4.2).
- Run the reference condition about three times; call a condition different only outside "reference mean ± variability", otherwise "cannot be told apart" (§4.2).
- If the work is computational: fix commit and lock file, turn on deterministic kernels, confirm bitwise-equal parameters after a few steps from the same seed (§4.1–4.2).
- Copy `assets/fairness_checklist.md` and tick part A.

### 6. Match conditions and resources
- Keep the comparison-deciding values (split, ground truth, amount of exposure, unit size, schedule, evaluation, replicates) in one protocol record only (references/reproducibility-and-fairness.md, §5.1).
- Match resources (base, split, unit size, total budget, evaluation, replicates), not method-specific devices; state what was not matched (§5.2).
- Set the budget from the new method's measured amount, not the reference's documentation. If the work is computational: T = new method's measured steps per epoch × epochs; measure the reference's steps at the same batch; state epochs and step cap (§5.3).
- Comparison methods get the same implementation, base, tuning procedure and number of trials, the same replicate count and one aggregation rule (§5.4, §5.6). Finish the checklist.

### 7. Write the design document
- Copy `assets/design_document_template.md` (examples: `assets/example_design_document.md`, ML; `assets/example_design_document_survey.md`, survey experiment) and fill every section: premise results at the top, constraints, borrowed parts with a porting-difference table, equations or mechanism, mechanism path, implementation and switch, same-result check and pilot gate, difference from past failed conditions, conditions, matched resources, judging rule, review, decision, what to do right after passing (references/design-dialogue-and-validity.md, §1.6).
- Even a draft keeps every section; write "not applicable" and why rather than deleting. End with what to do right after the review passes, so execution proceeds without another turn (§1.6).
- An analysis without a full run gets a short design document first: purpose, inputs, measures and intervals, gates fixed before results, what will not change (§1.6).
- Copy values from the actual configuration or protocol (references/ai-errors-design.md, §2).

### 8. Scientific and measurement review
- Record each hit: hypothesis–intervention link, premise check, target–device conflict, confirmation bias, falsifiability, sufficient controls, shortcuts, discriminability, variable isolation, human-level check (references/design-dialogue-and-validity.md, §2).
- If the work is computational: for a loss, state its purpose in one sentence, lay out families beyond KL/MSE/JS, find head-to-head comparisons, recommend one, and answer in plain words: wrong target, collapse, averaging trap, where the signal reaches, magnitude, unknowns (§3.1–3.2).

### 9. Check and hand over
- Run `python3 scripts/check_design_doc.py <design.md>`; hand over only at exit 0 or with each finding explained.
- Nothing is built until the researcher has read it: set `Status: read by researcher` only on their word, then run `python3 scripts/check_design_doc.py <design.md> --before-code` (§1.6).
- Record the decision verbatim; apply corrections at once (§1.4).

## Output

- Design document path, checker result, and a plain summary: question, recommended candidate, hypothesis and rejection condition, judging rule.
- Unfavourable facts stated: blocking measurements, ceiling below threshold, gap within variability, what was not matched (references/principles-experiments.md, §2.2 principle 5; references/reproducibility-and-fairness.md, §5.2).
- Expected gains as estimates with grounds; only the full run confirms the size (references/design-dialogue-and-validity.md, §3.2).
- Choices left to the researcher, one at a time, each with a recommendation (references/principles-experiments.md, §2.1 principle 2).

## References

The references use computational experiments as the worked example; map their terms through the domain profile.

| File | Covers | Read when |
| --- | --- | --- |
| `references/principles-experiments.md` | Decision roles, experiment principles, approval scope | Before starting |
| `references/problem-to-method.md` | Seven steps from problem to method; re-settling the question | Before starting; step 2 |
| `references/design-dialogue-and-validity.md` | Design dialogue, candidates, decisions, design document template, scientific and loss review | Steps 1–2, 7–8 |
| `references/next-row-and-premeasurement.md` | Development order (03 §7.1), next condition, information-source map, premise checks | Steps 2–4 |
| `references/reproducibility-and-fairness.md` | What to fix, randomness, run records, protected values, budget, comparison groups, base gap, aggregation | Steps 1, 5–6 |
| `references/ai-errors-design.md` | Typical agent errors in proposals and experiments | Before proposing; when a result looks odd |

## Related skills

- research-with-ai — the full method and domain profile.
- research-topic — research question, decision rules, prior work.
- research-experiment-design — this skill.
- research-execution — building, piloting and running after the design is read.
- research-results-judgment — judging a condition once results are in.
- research-paper-writing — manuscript writing and review.
- research-reporting-and-records — result documents, logs, wiki records.
