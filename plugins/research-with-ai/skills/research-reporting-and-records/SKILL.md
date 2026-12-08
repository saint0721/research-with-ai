---
name: research-reporting-and-records
description: "Reporting results to the researcher and keeping research records: explaining a measurement in plain language, interpreting ambiguous requests, recording results and decisions in the same turn, checking AI output against sources, and keeping outside documents free of internal traces. Use when the researcher says 'report the result', 'explain it simply', 'what does that number mean?', 'document this', 'record this decision', 'update the wiki', 'where did you write it?', 'did you check that against the paper?', 'you made the same mistake again', 'write this up for the funder', 'log this assay', or asks how to do something that involves other people. Part of the research-with-ai method; domain-agnostic."
license: CC-BY-4.0
compatibility: "Python 3.10+ standard library for bundled scripts; no network calls"
metadata: {version: "0.6.0", skill-author: saint0721}
---

# Research Reporting and Records

Helps the researcher judge a result at once and records results, decisions and corrections so the next session starts from the same state. The researcher decides; the agent proposes, measures, checks against sources and records.

## Never

- Never report a run (assay, simulation, survey wave, long analysis) as started or finished without its records, or guess a time (references/reporting-to-the-researcher.md, 00 §4.3; references/wiki-and-documents.md, 01 §6.1).
- Never record a decision broader than the researcher chose, or the agent's interpretation as the researcher's decision (references/ai-errors-records.md, 07 §1.3).
- Never copy numbers into the status page, wiki or notes; cite the result record (references/wiki-and-documents.md, 01 §5.1, §5.4).
- Never leave a result, decision or path change only in the log; that is unfinished work (references/wiki-and-documents.md, 01 §5.3).
- Never say from memory that something "is close to paper X" (references/reporting-to-the-researcher.md, 00 §2.3 principle 15).
- Never update records with an automatic script (references/wiki-and-documents.md, 01 §5.3).
- Never put paths, variable names, run, sample or replicate IDs or internal document names into an outside document (references/external-documents.md, 06 §3).
- Never put unpublished manuscripts or data into an external AI service before checking institution and venue AI policy (references/reporting-to-the-researcher.md, 00 §4.5).

## Before you start

Establish these before writing. Stop and ask in one line when one is unclear.

1. **Which job.** (a) report to the researcher, (b) record, (c) document for outside readers, (d) check AI output or a repeated mistake.
2. **The field's terms.** If the project has a domain profile (`docs/domain-profile.md`, made with the research-with-ai skill), read it and use its terms. If not, ask the 2–3 terms this task needs: what is a replicate, what is the outcome measure, what is held out.
3. **The referent.** For a numbered item (table, figure, decision), find that exact label and restate it in one line. If a word can mean two targets ("main", "that one from before"), name the candidates and confirm, or answer both briefly; never guess "the most recent one" (references/ai-errors-records.md, 07 §5).
4. **Who makes the output.** If the request names other people (team members, students) or asks "how should we do this", confirm whether the agent makes the output or writes an instruction for people; if unclear, give the instruction draft first (references/reporting-to-the-researcher.md, 00 §4.3).
5. **Option labels.** Use labels that do not overlap across lists (A, B, C, then P, Q, R); if the researcher answers "B" alone, restate the option by name first (same source).
6. **Where records live.** Default: a plain `docs/` folder with `results/` (one record per measurement), `decisions.md` (decision log) and `status.md` (status page). Option for larger projects: an LLM wiki of topic pages in `docs/wiki/` or a note vault, with the status page as its index (references/wiki-and-documents.md, 01 §5.1, §6.2).
7. **The current state.** Read the status page, recent log and decisions (and topic pages if any); check ongoing runs in their records; record unrecorded finished results first; read the folder's instruction files before writing a note (references/reporting-to-the-researcher.md, 00 §4.1; references/wiki-and-documents.md, 01 §5.4).

Proceed only once the referent, output owner and field terms are fixed.

## Workflow

### 1. Check against the originals before stating anything

- Check papers, citations, numbers and visual readings against the originals, and prior-work or novelty claims in this turn. Mark what could not be looked up as `unverified`. Do not ask whether to check; check (references/reporting-to-the-researcher.md, 00 §2.3 principle 15).
- Take every number from its result record, under current conditions only (protocol, sample, held-out evaluation) (references/wiki-and-documents.md, 01 §5.1, §6.1).
- For a run in progress, read its records (lab notebook, instrument or job log) and say so; read times from the clock (references/reporting-to-the-researcher.md, 00 §4.3, §5; references/wiki-and-documents.md, 01 §6.1).
- Stop and check on: a criterion changed after results, suspiciously good or bad results (check the scoring path first), conditions compared with unequal resources (references/reporting-to-the-researcher.md, 00 §5; references/ai-errors-records.md, 07 §6).

Proceed only when every number points to a source or is marked `unverified`.

### 2. Write the result record

Copy `assets/result_record_template.md` to `docs/results/` as `date-topic-kind` and fill it (examples: `assets/example_result_record.md`, survey; `assets/example_result_record_ml.md`) (references/wiki-and-documents.md, 01 §6.2).

- The header holds the three-line restatement: `what_measured` (which condition against which, on which outcome measure), `why_measured` (+ `asked_by`, `request_vs_done`, `decision_affected`), `criterion` (+ `criterion_fixed_on`, before the numbers) (references/reporting-to-the-researcher.md, 00 §4.3).
- The `Result` table puts each value next to the reference condition (control group, standard method, baseline) with interval, `n` (replicates, participants, sites), `basis` (`measured` or `estimated`) and `resources` per condition (time, materials, instrument or compute use); below it, state what was not matched (references/external-documents.md, 04 §1, §3; references/ai-errors-records.md, 07 §1.2; references/fairness-costs.md, 03 §5.2).
- If the work is computational: the resources are the number of forward passes, step time and peak memory, recorded automatically (references/fairness-costs.md, 03 §5.2).
- `verdict` is adopted, not adopted, on hold or unverified; then `So what changes` (references/reporting-to-the-researcher.md, 00 §4.3).

Run `python3 scripts/check_record.py docs/results/<file>.md`. Do not proceed until it exits 0. Never fix `R3` (criterion fixed after the result) by editing the date; tell the researcher.

### 3. Record decisions in the researcher's words

Create `docs/decisions.md` from `assets/decision_log_template.md` if absent (example: `assets/example_decision_log.md`, a cell-culture assay).

- Write each decision as `D<n> (<date>): <content>. Researcher: "<their words>".`, no broader than chosen; if the scope is unclear, ask back (references/ai-errors-records.md, 07 §1.3; references/reporting-to-the-researcher.md, 00 §2.3 principle 13).
- Write the agent's interpretations as `Leader proposal: …`, unnumbered, not rules until confirmed (references/ai-errors-records.md, 07 §1.3; references/wiki-and-documents.md, 01 §5.2).
- When a decision overturns an earlier one, fix or delete the old wording in records, memory and guides in the same turn, leaving one superseded line (references/ai-errors-records.md, 07 §1.3; references/wiki-and-documents.md, 01 §5.3).
- A decision corrected in a note goes to the log and status page in the same turn (references/wiki-and-documents.md, 01 §5.4).

Run `python3 scripts/check_record.py docs/decisions.md`.

### 4. Update the status page (and wiki, if used) in the same turn

What to update (references/wiki-and-documents.md, 01 §6.1): every event goes to the log; a run result also to a result record and the status page; a pilot (dry run; smoke run in ML) to a result record; a run start is marked in progress; an explanation that changed understanding to a plain-language section; a decision on conditions (reference condition, protocol, sample, budget) to a plan with pass criteria written before results. Update the status page whenever the state changes.

- Status page: copy `assets/status_page_template.md` (example: `assets/example_status_page.md`); within 40 lines: one-line state, next steps, records table, recent decisions (references/wiki-and-documents.md, 01 §5.1).
- Updating is rewriting, not appending: put the result where the judgment belongs and rewrite the summary line as a whole (references/wiki-and-documents.md, 01 §5.3).
- A discussion-only turn goes into a note the researcher opens; simple status checks are not recorded (references/reporting-to-the-researcher.md, 00 §2.3 principle 13; references/wiki-and-documents.md, 01 §6.1).
- A researcher's judgment on a paper goes into the reading log, then the paper ledger row, in the same turn (references/wiki-and-documents.md, 01 §5.5).
- If a wiki is used: copy `assets/topic_page_template.md` (example: `assets/example_topic_page_ml.md`); each current-state item carries `[confirmed]`, `[estimated]` or `[unverified]` (no confidence scores) and a source; a conflicting source without a clearly replacing measurement goes under open questions; tell the researcher only which pages changed. Run `python3 scripts/check_record.py <topic>.md --index docs/status.md`; the first current-state sub-section must state the status in three sentences (references/wiki-and-documents.md, 01 §5.2, §5.3).
- After script edits to many files, check every header (references/wiki-and-documents.md, 01 §6.2).

Run `python3 scripts/check_record.py docs/status.md`; proceed only when every changed record exits 0.

### 5. Write the report to the researcher

Fill `assets/researcher_report_template.md` as the reply.

- Order: conclusion first, then grounds and numbers; a table with a verdict on each number; end with what the researcher must decide and what comes next, drafting the defined final output (manuscript, proposal) first. In researcher-led review or learning, answer only what was asked. Keep it short; say nothing twice (references/reporting-to-the-researcher.md, 00 §4.3).
- Restate the three lines (what, why, criterion) before the conclusion every time; spell out internal stage names (same source).
- Plain words; decisions by content with the number in parentheses, e.g. "the reference is the low dose (D3)" (references/reporting-to-the-researcher.md, 00 §4.3; references/wiki-and-documents.md, 01 §6.2).
- A ratio states its denominator in words, good direction and cost; contrast similar-named outcome measures at first mention (references/reporting-to-the-researcher.md, 00 §4.3; references/external-documents.md, 04 §3).
- Use the field's standard term, defined with one example at first use; mark a truly new name "(newly coined name)" (references/reporting-to-the-researcher.md, 00 §4.3).
- Explain a formula as a table of cases (outcome, cost), then the weighted formula, one numeric example and its assumptions (same source).
- Report effects with size, interval and sample size, and resources per condition alongside; separate measured from estimated (references/external-documents.md, 04 §3; references/fairness-costs.md, 03 §5.2).
- After two failed explanations, show the one intermediate step assumed, not a new analogy (references/reporting-to-the-researcher.md, 00 §4.3).

### 6. Documents for outside readers (only for job c)

- Settle first: reader and their judgment, genre (a report, not minutes), reference vocabulary, section lengths; get conclusion sentences confirmed first (references/external-documents.md, 06 §3.1).
- Copy `assets/external_report_template.md`; base it on result records, not the wiki or status page; keep the evidence ledger out of the body; name working numbers by content (references/external-documents.md, 06 §3, §3.1).
- Match the wording strength to the evidence and state known contaminating factors (references/external-documents.md, 04 §1).

Run `python3 scripts/lint_external_doc.py <document>.md [--allow TERM]`. Hand over only when it exits 0 or each finding is a term the reader uses. Then count by reading: sentences opening with a session or source, spoken-report forms, conclusions with no matching task or evaluation item (references/external-documents.md, 06 §3.1).

### 7. Close the turn

- End the answer with one line saying where it was recorded (references/reporting-to-the-researcher.md, 00 §2.3 principle 13).
- Before finishing, reflect new documents from the project's change list in the status page (references/wiki-and-documents.md, 01 §5.3).
- Log each correction the agent admits (references/ai-errors-records.md, 07 §6).
- When the same mistake or instruction appears twice, move it into a hook if mechanically checkable, else into instructions or memory, as one sentence of the purpose the rule protects, not one more case (references/ai-errors-records.md, 07 §6; references/reporting-to-the-researcher.md, 00 §2.3 principle 14).
- A method the researcher sets is applied in the same turn with one improvement-log line; a lesson the agent found is only a candidate, asked about at a milestone (references/method-improvement.md, 01 §7.2).
- Record which work used AI (references/reporting-to-the-researcher.md, 00 §4.5).

## Output

- The filled report from step 5: conclusion and verdict first; unfavourable values and `unverified` items stated, not dropped; uncertainty as interval and sample size; choices as labelled options; next step; one "Recorded in" line.

## References

The references use computational experiments as the worked example; map their terms through the domain profile.

| File | Covers | Read when |
| --- | --- | --- |
| `references/reporting-to-the-researcher.md` | Session start, report order, restatement, formulas, ratios, terms; principles 13–18; stop signals | Every report |
| `references/wiki-and-documents.md` | Wiki and status page, notes, paper ledger, timing, format | Any recording |
| `references/ai-errors-records.md` | Errors in results, decisions, communication; common responses | Decisions, ambiguous requests, repeats |
| `references/fairness-costs.md` | Matched resources, per-condition costs | Comparison results |
| `references/method-improvement.md` | Corrections to method documents, candidates | A new way of working is set |
| `references/external-documents.md` | Outside documents, report body, disclosure, claim strength, quantities | Text for outside readers |

## Related skills

- research-with-ai — method, domain profile.
- research-topic — questions, prior work.
- research-experiment-design — plans, criteria.
- research-execution — runs and their records.
- research-results-judgment — the verdict.
- research-paper-writing — papers.
- research-reporting-and-records — this skill.
