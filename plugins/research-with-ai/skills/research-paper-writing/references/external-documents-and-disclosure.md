<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 06 — Research with AI — Critique, Manuscript Review, External Documents

## 3. Documents for external readers
Rules for documents given, outside the manuscript, to readers seeing the research results for the first time (result reports, model design and structure descriptions). These readers cannot see the internal run records or other documents, so an external document must read on its own, and the evidence stays in the internal records.
- Do not use execution terms such as code variables, column names, file and folder paths, run names, commits, seeds or folds, internal code names, or mentions of other internal documents; write the same content in plain words (e.g. `p_fut` → risk probability, sealed test → an evaluation test kept apart and not used in development). Keep the reproduction details in the internal run records.
- State the scope of observation, and do not add estimate markers, change history or a section that repeats a summary.
- The wiki is an internal document; external documents are based on the dated cards and result documents that serve as evidence.

### 3.1 Body of reports and proposals
The order and sentence form for writing the body of documents that a client or evaluation panel reads to decide (commissioned research reports, research proposals). This writing is a report that sets conclusions and selects evidence, not a research log or meeting minutes that transcribe material in order. Following an instruction to carry over all material sentence by sentence produces minutes led by sources and sessions, so decide the genre first.
- Design the text: before writing, settle with the researcher the reader and the judgment they will make, the genre, the reference vocabulary (the terms of the statement of work, the call and the evaluation items), and the length of each section.
- Conclusion sentences first: write only the conclusion sentence of each section first, get the researcher's confirmation, then flesh it out.
- Separate the evidence ledger from the body: collect material and sources in a separate ledger, and check for omissions in the ledger by topic and claim. In the body, select only what supports the conclusion, and do not put evidence-tracking marks in the body.
- Working numbers stay outside the body: numbers given during discussion and design (sub-problems D1–D6, settled items numbered C, sub-technologies numbered N, sub-questions Q1–Q3, axes 1 and 2) are not used in the body; even when defined within the document, call them by a name that carries the content (e.g. Q1 → size versus structure, axis 1 → wake-up). As when writing a paper, a reviewer reading for the first time must understand without a number key. Numbers stay only in review memos and internal cards (2026-12-01).
- Sentence form: the subject is the phenomenon, not the material or session, and one sentence carries the phenomenon, the cause or condition, and the result or implication. Tie a positive and a limitation together in one contrasting sentence, and write the scope of the claim at the end of the conclusion sentence. Use report-style endings, not spoken-report forms ("a remark came up", "responded").
- Placement: anecdotes go to quote boxes; sessions, headcounts and sources go to figures, tables or the survey-method section; a list of more than five items moves to a table, and the body states only that table's conclusion.
- Exemplars: if there are researcher-approved pairs of draft and final sentences, read them before writing and follow their form. Paired examples convey sentence form better than a list of rules.
- Check before handing over: count sentences starting with a session or source, spoken-report forms, headcount expressions in the body, and long list sentences, and confirm that every conclusion sentence corresponds to at least one task or evaluation item.

In an AI-use disclosure (such as a venue's LLM Usage Statement), state only what the AI actually did: writing and running code, drawing figures from result files, polishing text, checking numbers, searching the literature. Research ideas, experimental design and figure layout belong to the researcher; the AI answers questions and carries out and organizes what the researcher decided. The basis of the disclosure is the work records (00 §4.5).

# From 00 — Research with AI — Overview and Principles

### 2.3 Recording and improvement
Record results and decisions in the turn they appear, and move repeated instructions into mechanisms.

13. **Record results, decisions and explanations in the turn they appear.** Update the wiki log, topic page and index (01 §5) in the same turn, and keep each decision with its number and the researcher's words. A turn with discussion only is reflected in a card the researcher opens, and the end of the answer says in one line where it was recorded. Simple status checks are not recorded.
14. **Move an instruction repeated twice into an instruction file, memory, skill or hook.**
15. **Check AI output against the originals.** Check papers, citations, numbers and visual readings against the originals, and mark what could not be looked up as `unverified`. For research questions, direction, differences from prior work and novelty risk, investigate the grounds in that turn before answering, and do not say from memory that "it is close to paper X". Do not ask separately whether to record or check. Survey card format in 02 §4.2.
16. **Record all failures, but put only adopted components and their ablations in the paper.**
17. **Apply methods the researcher sets in the same turn.** Edit the relevant chapter without approval, and group the improvement log into one line per day. If it applies to one study only, put it in that study's repository instructions; lessons from work that is not research do not go in (01 §7.2).
18. **Keep lessons the AI found only as candidates.** Add one, within 300 characters, only in a turn where the same mistake appears a second time or the researcher shows frustration; collect them and ask at a work milestone, and delete them if there is no answer within 14 days. Publish to the public release only when the researcher says to.
- The locations of the method documents, the improvement log and the candidate note follow the global instructions; if none is given, only inform the researcher.

### 4.5 Unpublished research and AI-use disclosure
Putting unpublished manuscripts or data into external AI services, and disclosing AI use, follow the policies of the institution and the venue.
- Before putting unpublished manuscripts or data into an external AI service, check the AI-use policies of the institution and the venue.
- Record which work (research, code, proofreading etc.) used AI, and disclose it from that record when the venue requires.
