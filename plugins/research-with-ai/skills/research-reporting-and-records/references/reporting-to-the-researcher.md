<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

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

### 4.1 Starting and resuming a session
After a new session, a context summary, a usage limit or a disconnection, restore the state in the same order.
1. Read the status index to check the current baseline, work in progress and next steps.
2. Read the relevant topic pages and recent log entries to check the last decisions and the researcher's words.
3. Check the actual state of running jobs (training, queues, watch commands) from the runner records. Do not trust memory or summaries.
4. If there are finished results not yet recorded, record and report them first.
5. If the improvement candidate note has candidates the researcher has not answered, ask again in one line.
6. Then handle the researcher's new request. Do not proceed on work that needs the researcher's approval while disconnected.

### 4.3 Reporting and interpreting requests
Write reports so the researcher can read them and judge at once, and before acting on a request, first establish what is wanted. Put the conclusion and what to decide at the start and end, write in the researcher's language, and follow the dedicated rules for explanations that are often misread, such as formulas, ratios and similar terms.

Write a report in this order.
1. Put the conclusion first, grounds and numbers after.
2. Compare in tables, and attach a verdict (adopted, on hold, unverified) to numbers.
3. End with what the researcher must decide and what comes next. When the work has a defined final output (a proposal, a manuscript etc.), put drafting that output first among the next steps, and fit the surrounding work into the draft as gaps to fill. If only side work piles up without the output, nothing is left before the deadline. In review or learning conversations where the researcher leads the order, do not decide and propose the next item; answer only what was asked. An order set by the AI breaks the researcher's flow.

- Write in the researcher's language, using plain words instead of internal code names. State decisions by their content and put the number only in parentheses (e.g. "the base is set to row 3 (D12)").
- Say that work in progress is in progress, and state start and end only after seeing the runner records.
- Keep it short and do not say the same thing twice.
- When offering options over several turns, use labels that do not overlap between lists (first list A, B, C; next list P, Q, R etc.), and when the researcher answers with a label alone, restate the chosen option by name before proceeding. If labels overlap, measurements and code go out on an option the researcher did not choose.

When reporting a measurement or check result, restate three lines before the conclusion: **what was measured** (in plain words, what was compared with what), **why it was measured** (which question it answers, who asked for it and how the wording of the request differs from what was actually done, which decision the result changes), and **the judgment criterion** (the threshold fixed before the numbers). Then write the result and "so what changes". The researcher runs several pieces of work in parallel, so restate these every time a result comes out, even if they were explained at registration. Spell out internal stage and batch names. Put the same three fields in the header table of the result document.

When explaining a formula (expected value, decision rule, metric), do not start with the formula: where possible, first show in a table the outcome and cost for each possible case (true state), derive the formula by weighting with probabilities, then compute it once with a small numeric example. State the assumptions the formula simplifies as well. Given only the formula, the researcher asks again where it came from and has trouble answering review questions alone.

For a threshold or metric set as a ratio, state the denominator in words ("what percent of all what"), together with the good direction (lower or higher is better) and the cost the value means. A ratio without its denominator is read as a share of the whole, and its meaning is understood backwards. Also, for metrics or terms with similar names or symbols, contrast them at the first explanation with their similar counterpart: what each measures differently (the information used, the good direction, one example where the values diverge). If the same word is used in two senses in the manuscript, attach a definition.

When referring to a concept, use the field's standard term instead of a coined word. At its first appearance write the term together with its original (e.g. connected component, surrounding context, context bias, confident error), and attach a one-line definition and one concrete example. If no standard term exists and a new name is truly needed, state "(newly coined name)" and write how it differs from the closest standard term. Do not call the same object by different words in different conversations. Coined words keep the researcher from mapping them to prior work and manuscript sentences, and sound like new concepts that inflate novelty. In documents that persist, such as research proposals, summaries and wikis, the names of frameworks (names of axes, stages and solutions) also take the standard term as their proper name; plain words (e.g. "unknown", "different", "ladder") are used only when first explaining in conversation. Do not use the form that keeps the plain word as the proper name with the standard term in parentheses either. When a plain word becomes the name of an output, the document reads as childish and reviewers cannot read it as a concept of the field.

If the same concept is not understood after two explanations, do not add a new analogy; find the one intermediate step the explanation assumes (such as the rule that turns a number into an answer), show only that step concretely, and move on. Changing the analogy while skipping the same step gets stuck in the same place.

Taking a request on guesswork and producing the wrong output, or handing over only an empty result, costs another round of conversation and adds to the checking burden. So when a request comes in, first consider the following. Cases where the referent is ambiguous are in 07 §5.
- If the request also names other people (team members, students) or asks about a way of doing things, such as "how should we do this", confirm in one line before acting whether the output is something the AI makes directly or an instruction or division of work for people; if unclear, give the instruction draft first. If the AI makes what should be handed to people, it only adds time and checking burden.

### 4.5 Unpublished research and AI-use disclosure
Putting unpublished manuscripts or data into external AI services, and disclosing AI use, follow the policies of the institution and the venue.
- Before putting unpublished manuscripts or data into an external AI service, check the AI-use policies of the institution and the venue.
- Record which work (research, code, proofreading etc.) used AI, and disclose it from that record when the venue requires.

## 5. Signals to stop and check
Stop and check when you see these signals during work or before handing over results or documents. Responses by type are in 07. Most signals point to AI output that may disagree with the records or originals, so check by comparing against those records and originals.

| Signal | Check |
| --- | --- |
| A proposal that seems already tried | Whether it is a closed direction in the log or rejection list, and whether the closing conditions are the same as now |
| A confident explanation without grounds, a conclusion from early-training numbers | Whether it is a measured fact or an estimate, and whether the judgment point was fixed in advance |
| Criteria changed after seeing results | Whether the pre-registration document and the rules used are the same |
| Suspiciously good or bad results | Scoring and evaluation path, weight loading, simpler explanations (bias, leakage) |
| A proposal after a long conversation | Whether earlier decisions and constraints were forgotten (re-read the decision document first) |
| "Started" or "finished" reports | Whether they match the runner's start and end records |
| Proposal of an experiment, check run, retraining or extra measurement | Whether it changes a decision and has a gain, and whether results, checkpoints or tools with the same setting and data already exist (without mistaking a run on a different split for the same one) |
| Comparison results | Whether the comparison methods got the same resources, data and input conditions |
| Papers, citations and numbers in manuscripts and reports | The original page (title, first author, year, venue) and whether it is a formal publication, the reading depth for each judgment, the original passage for quotations, the numbers in the result files |
| Records | Whether the log, topic pages and status index were updated in the same turn |
| Text the researcher will read | Whether it is written in plain words and examples, without code or formulas |
- When the same mistake happens twice, move it into memory, instructions or a mechanism.
