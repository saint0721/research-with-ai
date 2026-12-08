---
name: research-with-ai
description: 'How to use an AI agent as a research collaborator across a whole research project, in any field (computational, lab, field, survey, qualitative, data analysis). Use when starting, planning or resuming a project as a whole, bringing an archived project back, setting up its instructions, wiki and domain profile, deciding stage transitions or direction changes, or turning the researcher''s corrections into method edits. Triggers: "let''s start a new research project", "plan the research", "plan the study", "where are we in the project?", "should we change direction?", "should we drop this line of work?", "pick up where we left off", "walk me through the whole method". For a specific task use the narrower skill: research-topic, research-experiment-design, research-execution, research-results-judgment, research-paper-writing, research-reporting-and-records. Part of the research-with-ai method; domain-agnostic.'
license: CC-BY-4.0
compatibility: Python 3.10+ standard library for bundled scripts; no network calls.
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# Research with AI (project orchestrator)

Run a whole research project with an AI agent: restore state, place the work in a stage, move or change direction only through defined gates, and turn corrections into method edits. The researcher decides; the agent proposes, measures and records.

## Never

- Never take the researcher's decisions (topic, scope, judgment rules, design, direction change, lifting constraints, value tuning, choosing a fix, costly work, push); offer options, a recommendation and grounds (references/principles-and-flow.md, §2.1 #1, §2.4).
- Never change criteria, thresholds or data splits selectively after seeing results, mix replicates or runs per condition, choose values on held-out data, or open it more than once (§2.2 #5, §2.4, §3.2).
- Never report "started" or "finished" without the run's own records; no end marker means "unverified" (§4.1, §4.4).
- Never use other people's resources or put personal information or secrets in arguments, output or commits. If the work is computational: never change network or VPN settings or kill processes by name pattern (§2.4, §4.4).
- Never copy method rules into a project's instructions; point to the section (references/tools-and-rule-layers.md, §3).
- Never rewrite a method document wholesale or make a principle out of a single event (references/method-improvement.md, §7.3).
- Never put unpublished manuscripts or data into an external AI service before checking the institution's and venue's AI-use policies (principles-and-flow §4.5).

## Before you start

1. Classify the request with the step 1 table. For a specific task, name the sibling skill and use it; stay here only for whole-project work.
2. If the project has `docs/domain-profile.md`, read it and use the field's own terms. If not, create it in step 3; for a quick task, at least ask the researcher what a replicate, the outcome measure and the held-out evaluation are before applying any threshold.
3. Restate the request and your output in one line; if it involves other people or asks "how should we do this", confirm whether you make the output or draft instructions for people (principles-and-flow §4.3).
4. Stop and ask if the work needs approval under §2.4; if the researcher is away, do not proceed and record what is waited for (§2.4).

## Workflow

### 1. Route the request
Do not proceed until the task matches a row. Read only the needed section, up to the next heading of the same level (principles-and-flow §1).

| Current work | Skill |
| --- | --- |
| Starting or resuming; new or archived project; domain profile; stage transitions; direction changes; project instructions; method improvement | research-with-ai (this skill) |
| Topic, method from measured failures, questions and judgment rules, prior work, gap, novelty, reopening a closed direction | research-topic |
| Intervention design, design document, reproducibility, fair comparison and reference condition, pre-measurement | research-experiment-design |
| Running experiments, analyses, simulations and data collection: pilots, long runs, measurement during runs, workers | research-execution |
| Judging results, next condition, run-to-run variability, held-out evaluation and freezing | research-results-judgment |
| Manuscript, figures, tables, citations, mock review, external reports, AI-use disclosure | research-paper-writing |
| Reporting to the researcher, interpreting requests, wiki and log records, checking AI output against sources | research-reporting-and-records |

### 2. Restore state (session start or resume)
After a new session, summary, usage limit or disconnection, in order (principles-and-flow §4.1):
1. Status index: current reference condition, work in progress, next steps.
2. Topic pages and recent log: last decisions and the researcher's words.
3. Running work from its own records (runner, instrument log, collection tracker), not memory.
4. Record and report finished but unrecorded results first.
5. Unanswered improvement candidates: ask again in one line (§2.3 #18).
6. Then the new request; no approval-needing work while disconnected.

### 3. Set up or bring back a project (stage ① Preparation)
- Copy `assets/domain_profile.md`, fill it with the researcher (each generic term mapped to the field's term, plus the field's norms for replication, pre-registration and reporting; see `assets/example_domain_profile.md`), save it as `docs/domain-profile.md`, and run `python3 scripts/check_domain_profile.py docs/domain-profile.md`. Do not proceed until every term is mapped.
- Place each rule in the narrowest layer (researcher > nearest instructions > higher > global; memory for incident lessons, skills for procedures); multi-agent tools only on explicit request (references/tools-and-rule-layers.md, §2–3).
- Copy `assets/project_instructions_skeleton.md`; fill in only the study's values and pointers to method sections (§3); each study rule is one rule line plus one reason line (§4).
- Copy `assets/flow_record_template.csv` as the flow record (or keep its fields in the wiki log) (principles-and-flow §3.4).
- Fix reproducibility and fairness before any run: protocol, environment, data, settings, randomization; match resources with comparison methods, not their specific devices (§2.2 #9). If the work is computational: this includes code version and random state.

### 4. Locate the stage and check the records
- Place the work in one of 12 stages: preparation, topic, method-derivation, question-and-judgment, prior-work-and-gap, reference-condition, design, development-and-runs, judgment, direction-review, freeze-and-holdout, manuscript-and-verification. Each has an AI part, a researcher decision and an output (§3.1).
- Before proposing, check the log, decisions and rejection list. Read a closed record with its conditions (reference, split, replicates, rule); if they changed, it is not "still closed"; separate "failure" from "no gain under one condition"; cite the definition when rejecting (§2.1 #4).
- Investigate grounds in the same turn for questions, direction, prior-work differences and novelty; never say "it is close to paper X" from memory; mark unchecked items `unverified` (§2.3 #15).
- Before any check run, repeat run or extra measurement, write which decision it would change and check that no result with the same setting exists; if none would change or it exists, do not run it (§2.2 #10).

### 5. Stage-movement gate
Do not move forward until the stage's outputs are documented and the researcher has confirmed them (principles-and-flow §3.2).
- Do not start designing or developing an intervention without fixed judgment criteria; fix them before results (§3.2, §2.2 #5).
- One intervention per condition (ladder row) under the same settings; different conditions may run at the same time (§2.2 #6).
- Keep the order: build the configuration with one replicate; more replicates, other datasets or sites and extra comparisons come after it is fixed, when the researcher decides (§2.2 #12).
- The held-out evaluation happens once, after freezing; the same ranking on development and held-out data counts as reproduced (§3.2).
- The manuscript stays a draft until the configuration is fixed and the replicate repeats and needed extra datasets are done (§3.2).
- While a run is going, prepare the next condition (design, result template, measurements on saved outputs, records); no extra runs just because resources are idle, no early conclusions; numbers before the judgment point are "interim" (§4.2).
- Add one row to the flow record (date, stage, move, entry criterion, met, outputs, decision, decision number, who decided, researcher's words), then run `python3 scripts/check_flow_record.py <flow_record.csv>` and fix every finding before reporting.

### 6. Direction-change gate
When failures accumulate, do not change the method ad hoc (principles-and-flow §3.3).
1. Diagnose first: implementation or protocol check, then missing standard techniques, then analysis of saved intermediate outputs; the researcher chooses the fix; tune values only after the structure shows an effect (§2.2 #7).
2. Show the number of completed runs in that direction and their results, and say so when there are few; the researcher decides, and no count blocks the move (§3.2, §2.2 #11).
3. Pre-measurement without a full run may only stop: "absent" closes a direction; "present" is never grounds to proceed or predict gains (§2.2 #8).
4. If failures on the same axis continue, go back to the question and prior-work stages before changing the method further (§3.2).
5. Pick one form by its trigger: redefine the problem (same-axis failures); replace the reference (a stronger one wins fairly); close a direction (no fix signal, or completed runs fail); narrow the claim (mock-review rejection, or a simple alternative wins); change the question (a pre-fixed judgment FAILs: keep the judgment); branch the study (resources cannot prove it, or a different topic); tool reuse (§3.3).
6. Present it as an option with a recommendation; the researcher decides (§2.4). Record grounds (measurements), conditions at the time, and whether closed on completed runs or by pre-measurement, on the closed-directions page and as a `direction-change` row; run the checker (§2.2 #11, §3.4).
7. Large measures that change the study's character go to the next study (§2.2 #12).

### 7. Stop and check before handing over
Check each signal against records and originals (principles-and-flow §5).
- A proposal that seems already tried: closed in the log or rejection list under the same conditions?
- A confident claim without grounds, or a conclusion from early numbers: measured or estimated; was the judgment point fixed?
- Criteria changed after results: same as the pre-registration document?
- Suspiciously good or bad results: check scoring, data handling, bias and leakage (if computational: weight loading) before doubting the method (references/ai-error-responses.md, §6).
- Long conversation: re-read the decision document. "Started"/"finished": matches run records? Comparisons: same resources, data, inputs? Records updated? Plain words?
- Papers, citations, numbers, visual readings: check against the original page, passage or result file; keep a correction history (§5; ai-error-responses §6).

### 8. Report and record
- Conclusion first, numbers in tables with a verdict (adopted, on hold, unverified); end with the decision asked and next steps, final output first. For each measurement restate what was measured, why (which decision it changes) and the pre-fixed criterion, then the result and "so what changes" (principles-and-flow §4.3).
- A recommendation and reason per option; one decision at a time; plain words and numeric examples, no formulas or code names; decisions by content, number in parentheses; option labels never reused across turns (§2.1 #2–3, §4.3).
- Report unfavourable values as they are; the researcher decides what enters the manuscript (§2.2 #5). Record all failures; only adopted components and their ablations go in the paper (§2.3 #16).
- Record results, decisions and explanations in the same turn: wiki log, topic page, status index; stage moves and pivots in the log with decision number and the researcher's words; end with one line on where it was recorded; skip simple status checks (§2.3 #13, §3.4).
- Record which work used AI, for disclosure if the venue requires it (§4.5).

### 9. Turn corrections into method edits
- Researcher correction or new way of working: edit the matching document in the same turn without asking (cross-stage rules in 00, stage methods in their chapter, one-study rules in its instructions; non-research lessons stay out); add one line or edit the sentence; one improvement-log line per day; commit if in git (references/method-improvement.md, §7.2 steps 1–3, 5; principles-and-flow §2.3 #17).
- A lesson the AI found: only on a repeated mistake or the researcher's frustration, add one general line (≤300 characters) to the candidate note (copy `assets/improvement_candidates_template.md`); ask at a milestone; log and delete answered lines; delete unanswered ones after 14 days. Run `python3 scripts/check_candidates.py <candidate_note.md>` (method-improvement §7.2 step 4; §2.3 #18).
- An instruction repeated twice goes into instructions, memory, a skill or a hook (a silent hook if mechanically judgeable); for a repeated correction, write the rule's purpose in one sentence, not another case (principles-and-flow §2.3 #14; tools-and-rule-layers §4; ai-error-responses §6).
- No names, numbers or paths in shared documents; publish and push only when told (method-improvement §7.3–7.4).

## Output

- A short report: conclusion, current stage, gate result (met, or the missing output), and one decision for the researcher with options, recommendation and grounds.
- Unfavourable values, `unverified` items and interim numbers marked as such.
- Flow-record rows and checker output; one line on where things were recorded; method edits made or candidates pending.

## References

The references use computational experiments as the worked example; map their terms through the domain profile.

| File | Covers | Read when |
| --- | --- | --- |
| references/principles-and-flow.md | §1 task table; §2 principles 1–18, approval scope; §3 stages, movement, direction changes, flow record; §4 operating principles; §5 signals | Every whole-project task; §2 first |
| references/tools-and-rule-layers.md | §1–2 tools; §3 rule layers; §4 instructions, memory, skills, hooks | Project setup; writing rule tools |
| references/method-improvement.md | §7 candidates, method edits, improvement log, lint, publishing | A correction or repeated mistake |
| references/ai-error-responses.md | §0 order; §6 common responses | AI output looks wrong |

## Related skills

- research-with-ai: this skill.
- research-topic: topic, questions, prior work.
- research-experiment-design: design, fairness.
- research-execution: running experiments, analyses, data collection.
- research-results-judgment: judging results.
- research-paper-writing: papers.
- research-reporting-and-records: reports, records.
