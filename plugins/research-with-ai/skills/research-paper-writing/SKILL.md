---
name: research-paper-writing
description: "Writing, revising and checking a manuscript or external document in any field: claim wording, structure, figures, tables, citations, which data to choose on and which to report, what goes in the paper, mock review, proofreading, submission requirements, AI-use disclosure, reports for outside readers. Use when the researcher says 'revise the paper', 'write the introduction', 'can we say outperforms?', 'can we call this effect significant?', 'fix this table', 'check the citations', 'should ablations be on val or test?', 'report the pilot or the confirmatory sample?', 'put the failed runs in the paper?', 'run a mock review', 'proofread this', 'check the submission requirements', 'write the AI-use disclosure', 'explain the method to someone outside the project', or 'write the report for the funder'. Part of the research-with-ai method; domain-agnostic."
license: CC-BY-4.0
compatibility: "Python 3.10+ standard library for bundled scripts; no network calls"
metadata: {version: "0.6.0", skill-author: saint0721}
---

# Research paper writing

Helps the researcher turn results into a manuscript (Word, Markdown or LaTeX, any field) whose every claim matches its evidence, checked by machine, by a separate AI reviewer and against the venue. The researcher decides what is claimed; the agent proposes, measures, checks and records.

## Never

- Write "outperforms" when the paired interval does not exclude 0 (references/writing.md, §1; references/mock-review-and-verification.md, §2).
- Change a comparison to protect a claim; withdraw the claim (references/mock-review-and-verification.md, §1).
- Drop datasets, sites or sample groups after bad results, or regroup a table so compared methods lose within groups (references/writing.md, §5.2).
- Mix replicates, scenes or runs per row in one table, or change thresholds or data partitions after seeing results (references/writing.md, §5.2).
- Copy numbers by hand, or fill a bibliography entry or cited passage from memory (references/mock-review-and-verification.md, §2, §2.1; references/writing.md, §4.4).
- Let the AI that wrote the text review it, or comment and fix in one go (references/mock-review-and-verification.md, §2.1).
- State uncalibrated mock-review scores as an acceptance probability (references/mock-review-and-verification.md, §1).
- Send manuscript text to scholarly databases in the reference check (references/mock-review-and-verification.md, §2).
- Paste sentences from external tools as is (references/writing.md, §6).
- Credit the AI with ideas or design, or prior work with our own parts (references/ai-errors-manuscript.md, §3; references/external-documents-and-disclosure.md, §3.1).
- Put unpublished manuscripts or data into an external AI service before checking institution and venue AI policies (references/external-documents-and-disclosure.md, §4.5).

## Before you start

1. If the project has a domain profile (`docs/domain-profile.md`, made with the research-with-ai skill), read it and use the field's own terms. If not, ask the researcher what a replicate is, what the outcome measure is, and what the held-out evaluation is before applying any threshold.
2. Name the task (drafting, revising, claim wording, tables or figures, which data to report, proofreading, mock review, venue check, AI-use disclosure, outside-reader document) and go to its step; steps 1–2 apply whenever claims or numbers change.
3. Read the manuscript's document of fixed terms and settled proofreading items; settled items are not fixed or flagged again (references/writing.md, §4). If none exists, propose one.
4. Confirm the primary reader and purpose, the target venue and the date its guidelines were read, and where the result report (the source of every number) lives.
5. Stop and ask when the choice is the researcher's: structure or narrative, scope (e.g. submitting an appendix), title and contribution candidates, withdrawing a claim, keeping a weak-grounds sentence, putting a result shown in conversation into the manuscript (references/writing.md, §5.2, §6, §7; references/mock-review-and-verification.md, §2.1).

## Workflow

### 1. Fix audience, purpose and claims
- Write down one primary reader, what they know, and whether the text informs or persuades (references/writing.md, §1).
- Copy `assets/claim_evidence_matrix.csv`; fill one row per claim: evidence location, scope, measured / inferred / estimated, and wording (`outperforms`, `comparable`, `may`, `states`) matched to evidence strength. Leave out any sentence without evidence. "Outperforms" only when the paired interval against the reference condition is above 0; recompute with every new result and weaken to "comparable" if it falls short (old rule 1; references/writing.md, §1; references/mock-review-and-verification.md, §2). Examples: `assets/example_claim_evidence_matrix.csv` (ML), `assets/example_claim_evidence_matrix_assay.csv` (cell assay).
- State any factor known to have contaminated the results (references/writing.md, §1).
- Run `python3 scripts/check_claims.py <matrix.csv>`. Do not draft until it exits 0 or each finding is resolved with the researcher.

### 2. Decide which data to report and what goes in
- Choose on development data, report on the held-out evaluation (ML: validation vs official test split; elsewhere e.g. pilot vs confirmation sample). Write "design and component tests on development data, final comparison on the held-out evaluation" and show both for the full method. Once stated, do not criticise development-data component tests (ablations) for not being held-out or propose moving them to the supplement (old rule 2; references/writing.md, §5.1). `check_claims.py` checks `evaluation_set`.
- Report only adopted interventions and their component tests; variants that did not improve stay in internal records. Do not drop datasets or sample groups after bad results or regroup tables so compared methods lose within groups (old rule 3; references/writing.md, §5.2; references/external-documents-and-disclosure.md, §2.3 principle 16).
- Do not tag analyses "post-result" or "additional analysis after test"; timing stays in the registration document. A new analysis of saved outputs is not cherry-picking, and reporting every row with one representative replicate is allowed (old rule 3; references/writing.md, §5.2).
- Sort each "we did not do X": limitation (deliberate scope or confirmed weakness → limitations section) or preparation gap (fill it before freezing, or redefine scope and record it; status `fill_gap`) (old rule 4; references/writing.md, §5.2).
- Name the contribution type; back it with a component test differing only in that component (references/writing.md, §5.2).

### 3. Outline and draft
- Agree an outline mixed with sentences: problem and gap → question and hypothesis → method → evidence → interpretation → limitations, with 2–3 numbered challenges repeated in abstract, Figure 1, introduction, method, component tests and conclusion (references/writing.md, §2, §6).
- Draft to the end without polishing; revise blocks before sentences; finishing corrects errors only; abstract last (references/writing.md, §6).

### 4. Write sentences, method, figures, tables and citations
- Write the method's parts as our design: cite prior work and state only the difference; never "follows X", "adopts X" (old rule 5; references/writing.md, §4.1).
- Apply the sentence, equation, figure, table and citation rules (references/writing.md, §3, §4.1–§4.4). Conditions go in checkmark columns or group headers, not in method names (references/writing.md, §4.3; references/ai-errors-manuscript.md, §3).
- Put every manuscript number in a placeholder checked against the result report (LaTeX macro, Word field, linked cell); record it with report and manuscript values in the matrix (old rule 6; references/mock-review-and-verification.md, §2).
- Add bibliography entries only after checking the publisher's record, never from memory (old rule 6; references/writing.md, §4.4).
- After changing a table's or figure's content or structure, reread every sentence and hand-written number pointing to it (references/mock-review-and-verification.md, §2.1).

### 5. Machine checks
- Run `python3 scripts/lint_manuscript.py <manuscript.docx|.md|.tex> [--known DNA,ANOVA] [--vocab <latest list>]`; rules are in `--help`. Each finding is a place to read: fix it or record why it stays (references/writing.md, §4.5).
- Build or export with the venue's official template; errors and broken cross-references must be 0; check page count, section positions and that the conclusion ends within the allowed pages (references/mock-review-and-verification.md, §2).
- Check every table cell, checkmark and summary number against the result report by hand; automatic checks miss them (references/ai-errors-manuscript.md, §3).
- Do not proofread until the claim matrix and the build pass.

### 6. Proofreading by a separate AI
- Use a reviewer AI that did not write the text; do not tell it the writer's intent (old rule 8; references/mock-review-and-verification.md, §2, §2.1).
- Three passes in order: source and build review, paper proofreading, citation-support check. Retrieve each cited passage; anything not retrieved is `UNVERIFIED` in `citation_status` (old rule 6; references/mock-review-and-verification.md, §2.1).
- Get comments → judge (fact / rule violation / structure / taste) → fix → recheck. Open the evidence before fixing or rebutting; record fixed / partial / rebutted / awaiting decision in section 2 of a copy of `assets/mock_review_report.md`; re-review with the same reviewer; turn comments seen twice into a check (references/mock-review-and-verification.md, §2.1).
- Proofread once per stage; after small edits run only machine checks (references/mock-review-and-verification.md, §2.1).

### 7. Venue check and AI-use disclosure
- Copy `assets/venue_checklist.md` and fill it: guideline date, review-axis slots, attack points, submission requirements, reporting checklist, title and contribution candidates for the researcher (references/writing.md, §7; references/mock-review-and-verification.md, §2).
- Check cited references for hallucination; confirm each automatic result directly in a table of item, verdict, evidence, action (references/mock-review-and-verification.md, §2).
- Write the AI-use disclosure in the guidelines' wording and position, stating only what the AI did (writing and running code, drawing figures from result files, polishing text, checking numbers, searching literature), based on the work records; ideas, study design and figure layout belong to the researcher (old rule 9; references/external-documents-and-disclosure.md, §3.1, §4.5; references/ai-errors-manuscript.md, §3). Before putting unpublished manuscripts or data into an external AI service, check institution and venue AI policies; do not proceed until confirmed (old rule 9; references/external-documents-and-disclosure.md, §4.5).

### 8. Mock review
- After step 7, follow the venue's actual form: three reviewers from different fields and an AC (area chair or editor); first review on the main text only → rebuttal → final scores → meta-review, in a copy of `assets/mock_review_report.md` (old rule 7; references/mock-review-and-verification.md, §1).
- Read scores only after calibration on published real reviews with the same prompt; else mark "uncalibrated". Keep the prompt fixed across rounds; no one-directional questions (references/mock-review-and-verification.md, §1).
- Judge each comment correct or wrong; rebut wrong ones with evidence, turn correct ones into study or manuscript items. If a new comparison breaks a claim, withdraw the claim that day (old rule 7; references/mock-review-and-verification.md, §1).
- Run the two-step purpose–process alignment check, giving the intended chain only in step 2 (references/mock-review-and-verification.md, §1).

### 9. Documents for readers outside the project
- Use no code variables, column names, paths, run names, commits, replicate IDs or internal code names; use plain words and keep reproduction details internal. Build from dated cards and result documents, not the wiki; state the scope of observation; no change history or repeated summary (old rule 10; references/external-documents-and-disclosure.md, §3). For reports and proposals settle reader, genre and vocabulary first, confirm conclusion sentences, and keep the evidence ledger and working numbers out of the body (references/external-documents-and-disclosure.md, §3.1). Spell out abbreviations (references/writing.md, §7) and run `lint_manuscript.py` on the draft.

### 10. Record and hand back
- Record structural checks and changes in the result document's manuscript-revision section (references/writing.md, §2); keep the matrix, response table and checklist with the manuscript.

## Output

- The edited text, the filled claim matrix and both scripts' output (finding lines, exit codes).
- Every weakened or withdrawn claim with its interval; unfavourable values stated.
- `UNVERIFIED` items, cells not yet hand-checked, and "uncalibrated" scores.
- Choices left to the researcher as options with what each promises.

## References

The references use computational experiments as the worked example; map their terms through the domain profile.

| File | Covers | Read when |
| --- | --- | --- |
| `references/writing.md` | Claims, structure, words, sentences, figures, tables, citations, LLM style habits, evaluation data, what goes in, process, venue check | Drafting, revising, deciding what to report |
| `references/mock-review-and-verification.md` | Mock review, alignment check, machine checks, proofreading, polishing | Verification, proofreading, mock review, submission |
| `references/external-documents-and-disclosure.md` | External documents, report and proposal body, AI-use disclosure, recording, unpublished material | Outside-reader documents, funder reports, disclosure |
| `references/ai-errors-manuscript.md` | Manuscript and table error signals | Before handing over any manuscript or table |

## Related skills

- research-with-ai — the full method, stages and domain profile.
- research-topic — prior work and novelty behind the claims.
- research-experiment-design — registering studies that attack points need.
- research-execution — producing the runs the manuscript reports.
- research-results-judgment — which results are adopted.
- research-reporting-and-records — plain-language reports and checking AI output.
