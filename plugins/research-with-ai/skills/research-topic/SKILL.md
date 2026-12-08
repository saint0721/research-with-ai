---
name: research-topic
description: "Choosing and framing what to research in any field: narrowing a topic, writing the research question with falsification conditions and decision rules fixed before results, surveying prior work, judging gaps and novelty, and deciding whether a closed direction may be reopened. Use when the researcher says 'let's pick a research topic', 'is this idea new?', 'has anyone done this?', 'check prior work', 'find the gap', 'what should our research question be?', 'set the judgment criteria', 'how do we pre-register this?', 'write the analysis plan', 'what would show we are wrong?', 'is this close to paper X?', 'can we claim novelty?', 'we tried this before, can we try again?', 'is that direction still closed?', 'should we change direction?', or asks for a venue fit check or a claim sentence. Part of the research-with-ai method; domain-agnostic."
license: CC-BY-4.0
compatibility: "Python 3.10+ standard library for bundled scripts; no network calls"
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# Research Topic, Question, Prior Work and Novelty

Take an idea to a confirmed research question, judging rules fixed before results, a prior-work map with reading depth, and one defensible claim sentence, or decide whether a closed direction may reopen. Works for computational, wet-lab, field, survey and qualitative studies. The researcher decides; the agent proposes candidates with grounds, checks originals and records.

## Never

- Never say "this is close to paper X" or reject a proposal as "not there" from memory; open the original or record and cite its location (references/ai-errors-topic.md, §1.1; references/prior-work-and-novelty.md, §4.2).
- Never give a final novelty judgment on the closest prior work from its abstract; that is provisional (references/prior-work-and-novelty.md, §4.2).
- Never use bibliographic data not looked up by DOI or preprint id and matched on the original page (references/prior-work-and-novelty.md, §4.2).
- Never change held-out data, thresholds, prompts or instruments, evaluation targets or a verdict (FAIL included) after seeing results, nor the analysis to defend a rejected hypothesis (references/questions-and-judgment-rules.md, §3).
- Never let failure measurements choose the research question; they test the premises of a chosen one (references/topic-and-method-derivation.md, §2.1).
- Never use an unchecked AI-written proof as a result; it is a conjecture (references/ai-errors-topic.md, §1.1).
- Never call a direction "still closed" when its reference condition, held-out data, replicates or judging rule have changed (references/principles-and-direction-change.md, §2.1 principle 4).
- Never settle the researcher's value judgments (venue novelty bar, lineage with their earlier work, career next step) by recommendation (references/principles-and-direction-change.md, §2.1 principle 1).

## Before you start

1. Restate the request and classify it: broad direction, topic narrowing, direction reset, question and judging rules, prior-work survey, novelty, or reopening/closing a direction.
2. Domain profile: if the project has `docs/domain-profile.md` (made with the research-with-ai skill), read it and use the field's own terms. If not, ask the researcher what counts as a replicate, what the outcome measure is and what is held out, before writing any threshold.
3. Search the log, decision records and rejection list for overlapping closed directions; note each with its conditions at the time (reference condition, held-out data, replicates, judging rule) (references/principles-and-direction-change.md, §2.1 principle 4; references/ai-errors-topic.md, §1.1).
4. Confirm the research character (which field the work contributes to) and the data that can actually be used. If unknown, ask or state it as an assumption; do not guess (references/topic-and-method-derivation.md, §1).
5. For decisions only the researcher can make (venue bar, lineage, abandoning a direction), prepare options with a recommendation and reason each, one decision at a time (references/principles-and-direction-change.md, §2.1 principles 1-2).
6. Stop and ask when the question sentence is not yet confirmed and the request would lead to measurement or survey work built on it.

## Workflow

### 1. Answer broad direction questions separately
- If the researcher is thinking broadly (new industries, paradigms), lay the answer out broadly and apart from drafts in progress; link to drafts only if asked. For each industry direction, write the scientific hard problem blocking it (references/topic-and-method-derivation.md, §1).

### 2. Filter topic candidates
- Ask "what is missing from my design against the target standard", not "give me ideas" (references/topic-and-method-derivation.md, §1).
- First agree a few venue fit criteria with the researcher (e.g. new problem, controlled evaluation, method and application together). Then filter each candidate by three criteria: feasible with the data and resources (instruments, budget, participant pool, compute) available; makes a paper at the target venue under those criteria; keeps improving as data, resources and scale grow, not only in one narrow setting such as a label ratio (references/topic-and-method-derivation.md, §1).
- Drop candidates an existing general-purpose tool already does (computational example: a public foundation model) (references/topic-and-method-derivation.md, §1).
- Gate: before calling a candidate new, check the researcher's own and the lab's earlier work; record `own_earlier_work_checked` (references/topic-and-method-derivation.md, §1).
- Postpone measures that change the whole character of the study; write the boundary between entangled studies into the project instructions (references/topic-and-method-derivation.md, §1).
- For each proposal state expected gain, chance of adoption and role, and disclose overlap with closed directions (references/principles-and-direction-change.md, §2.1 principle 4).

### 3. Settle the question sentence before measuring
- On a direction reset, changed conditions or "let's re-measure the problem from scratch": present 2-3 question candidates with grounds, get confirmation, then measure. Failure measurement only tests the premises of the confirmed question (references/topic-and-method-derivation.md, §2.1).
- To derive an intervention from a measured failure, copy `assets/method_derivation_worksheet.md` and fill the seven steps in order; explore the design space only after the intervention beats the reference condition (references/topic-and-method-derivation.md, §2.1). Do not pass step 1 until its Status says "confirmed by researcher" with a date.

### 4. Formalize surviving candidates
- Before experiments, data collection or long development, write each candidate within one page: hypotheses, predictions and rejection conditions; for theory, propositions and theorems (references/topic-and-method-derivation.md, §1).
- Set `proof_status: conjecture` for any AI-written proof until a person, a formal tool or a counterexample search has checked it (references/ai-errors-topic.md, §1.1).

### 5. Write the question card and fix the judging rule
- Copy `assets/research_question_card.md` and fill it. Split the question into 2-4 axes, each with the result that would show it wrong (falsification condition), and write what is out of scope (references/questions-and-judgment-rules.md, §3).
- For a new task, benchmark or coding scheme, fill the task definition: judgeable ground-truth criterion, label layers, excluded cases and why, whether existing data is usable (references/questions-and-judgment-rules.md, §3).
- Fix held-out data, thresholds, prompts or instruments, evaluation targets and the outcome measure in `## Judging rule` with `fixed_on` before any result. With roughly under 30 samples per condition, set `claim_scope: case report` now (references/questions-and-judgment-rules.md, §3).
- Record the researcher's approval verbatim in `approved_sentence` (references/questions-and-judgment-rules.md, §3).
- Run `python3 scripts/check_question_card.py <card>.md`. Do not start measurements, data collection or intervention development until it exits 0 (or each finding is accepted) and the researcher confirms the card (references/principles-and-direction-change.md, §3.2).
- After results: keep the verdict, FAIL included. A re-measurement with a larger sample is a new plan with a new card. If the hypothesis is rejected, change the question toward what the result shows, not the analysis (references/questions-and-judgment-rules.md, §3; references/principles-and-direction-change.md, §3.3).

### 6. Survey prior work and record it in the ledger
- Investigate grounds, prior-work differences and novelty risk in the same turn, before answering, by opening originals (references/principles-and-direction-change.md, §2.3 principle 15; references/prior-work-and-novelty.md, §4.2).
- Widen the scope: `paper x element` coverage table, saturation/gap map of recent mechanism families, limits stated by recent papers, target-venue papers in one frame, a separate list of threatening papers (references/prior-work-and-novelty.md, §4.1).
- Record search terms, places and date. Copy `assets/paper_ledger.csv` (or open the project's ledger), one row per paper: bibliographic data looked up by DOI or preprint id and matched on the original page; `reading_depth`; `judged_by: AI` until the researcher confirms (references/prior-work-and-novelty.md, §4.2 and 01 §5.5).
- Gate for the closest prior work: read the full text's method section and setup; record sections read, mechanism and relevant numbers; until then the judgment is provisional. If the work is computational: check the mechanism in the public code too (references/prior-work-and-novelty.md, §4.2).
- Mark work made public after the reference date as `concurrent` (references/prior-work-and-novelty.md, §4.3).
- Run `python3 scripts/check_paper_ledger.py <ledger>.csv` and resolve or report each finding.

### 7. Judge novelty and state the differences
- Judge each intervention (ML: module) as `new mechanism`, `new combination of known parts` or `not claimable` in the card's Novelty table (references/prior-work-and-novelty.md, §5.1).
- Build the contribution on a failure confirmed by measurement (`measured_failure`), not on a technique; bring technique-driven proposals back to the measured problem (references/prior-work-and-novelty.md, §5.1; references/ai-errors-topic.md, §1.1).
- Write the most defensible `claim_sentence` and the `controls` it needs, including a measurement that the claimed mechanism occurs (references/prior-work-and-novelty.md, §5.1).
- If prior work uses the same ingredient, move the difference from "whether" to "how" it is used; list prior work you will not claim against (references/prior-work-and-novelty.md, §4.3).
- If substantially overlapping prior work appears, show overlap and remaining difference in a table, return to step 4, and stop. The researcher decides whether to abandon or claim only the difference (references/prior-work-and-novelty.md, §5.1).
- Write `## Fallback` (what is submitted if the intervention fails); match resources, not each method's own devices, with the reference condition (references/prior-work-and-novelty.md, §5.3).

### 8. Reopen or close a direction
- To reopen: read the closed record with its conditions. Separate "failed" from "no gain seen under one condition" and check the blocking criterion fits the current goal. If conditions changed, tell the researcher, who decides (references/principles-and-direction-change.md, §2.1 principle 4; references/ai-errors-topic.md, §1.1).
- A candidate hitting an old measurement of the same premise under a different reference condition is "premise needs re-checking", not "blocked" (references/prior-work-and-novelty.md, §4.2).
- To close: record whether it closed on completed runs (ML: trained rows) or was stopped by pre-measurement, with measurements and conditions, and add it to the rejection list. The researcher decides whether to move; it is not blocked by a count rule (references/principles-and-direction-change.md, §2.2 principle 11, §3.3).
- Other direction changes follow the §3.3 trigger-action pairs. If failures on one axis continue, return to the question and prior-work stages before changing the method; stage movement needs documented outputs confirmed by the researcher (references/principles-and-direction-change.md, §3.2, §3.3).

### 9. Hand back and record
- Present one decision at a time, each option with a recommendation and reason (references/principles-and-direction-change.md, §2.1 principle 2).
- When the researcher reports a judgment after reading a paper, in the same turn: reading log, bibliography looked up by id, ledger row set to `researcher`, and where it differs from the AI survey (references/prior-work-and-novelty.md, 01 §5.5).

## Output

- The filled question card and checker output (pass, or findings and why they are accepted).
- Ledger rows added or changed, checker output, and which closest papers are still provisional.
- Novelty table per intervention, claim sentence, overlap table if any, fallback.
- Unfavourable evidence stated plainly: threatening papers, overlapping closed directions, small-sample scope, estimates marked as estimates.
- Decisions left to the researcher, one at a time, with options, recommendation and reason.

## References

The references use computational experiments as the worked example; map their terms through the domain profile.

| File | Covers | Read when |
| --- | --- | --- |
| references/topic-and-method-derivation.md | Narrowing the topic (§1); seven-step derivation (§2.1); shape of good papers (§2.2) | Steps 1-4 |
| references/questions-and-judgment-rules.md | Axes, falsification, scope, task definition, rules fixed before results (§3) | Step 5 |
| references/prior-work-and-novelty.md | Scope, checking, differences (§4); novelty, target, fallback (§5); paper ledger (01 §5.5) | Steps 6-7, 9 |
| references/principles-and-direction-change.md | Researcher decides (§2.1); closing (§2.2 p.11); same-turn grounds (§2.3 p.15); stage movement (§3.2); direction change (§3.3) | Before you start; steps 5, 6, 8 |
| references/ai-errors-topic.md | Proposing and rejecting errors, plausible proofs (§1.1) | Before proposing |

## Related skills

- research-with-ai: the full method, stage map and domain profile.
- research-experiment-design: turning the question into a design and fair comparison.
- research-execution: running and monitoring runs, assays or data collection.
- research-results-judgment: judging completed conditions and choosing the next.
- research-paper-writing: manuscript drafting and mock review.
- research-reporting-and-records: recording decisions, closed directions and the wiki.
