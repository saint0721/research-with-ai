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

# From 04 — Research with AI — Paper Writing

## 1. Audience, purpose and claim strength
The principle of deciding first, before writing, who reads and why, and what is claimed. These answers set the scope, the emphasis, the order and which terms to define (Alley, ch. 1). Audience and purpose decide how the text unfolds, and the claims and their evidence decide what goes into it, so the answers of this section are written down before the outline of §2.

Pick one primary reader (e.g., a reviewer in the same field), and write down what that reader knows and why they read. Background needed by other readers goes where it does not break the flow of the body (a short definition, the appendix). Then judge whether the text informs or persuades. A paper persuades, so it states not only what and how but why, and for claims a reader is likely to doubt, it shows the evidence first and then the claim.

The unit of the text is the claim. For each claim, write down the evidence that supports it (a measurement, a figure, a citation) and the scope the evidence reaches (conditions, sample, uncertainty), and leave out any sentence that cannot point to evidence. Write what was measured, what was inferred from measurements and what is estimated separately, and do not mix concept, prediction and limitation in one sentence. Match the strength of the wording (outperforms, is comparable, may show) to the strength of the evidence, and write "outperforms" only when the paired interval excludes 0 (06 §2). For the same reason, if you know of a factor that may have contaminated the results, always state it. Honesty comes before persuasion.

## 3. Words and quantities
The principle of keeping precision and clarity together so the reader's attention goes to the content rather than to decoding sentences (Alley, ch. 2–4). Precision comes from fixing and defining terms and stating numbers only as far as the evidence goes; clarity comes from short words with one meaning and sentences whose verbs carry the action.
- Fix one term for one concept and do not switch to synonyms. Readers read a different word as a different concept. Use the same name for the same model in all tables, body text and appendix.
- Define terms and variables once at first appearance (unit, denominator, which direction is better).
- When changing a definition, term or notation in the body, in the same task search by the same string for other documents carrying the same claims, such as the supplement and public documents, and fix them together. Left as is, the body and appendix make different claims.
- For a ratio, state what percentage of what whole it is, and for metrics with similar names, contrast how they differ (00 §4.3).
- Pin down abstract nouns such as "method" or "criterion" at first appearance with a concrete list or example.
- Report effects with their size, interval and sample size, and do not mix percentage points with relative ratios.
- Remove exaggerating adjectives and adverbs, and use words such as "prove" or "optimal" only with rigorous grounds. One exaggeration erodes trust in the whole text.

Pick the shorter word with the same meaning, and unpack long stacked noun phrases and nominalizations that hide the verb. The force of a sentence comes from its verb; use the active voice by default and the passive only when the focus is on the object of study. Delete redundancy and empty clichés, but do not simplify the content itself.
- Replace words that can be read two ways with words that have one meaning, and put modifiers such as "only" right next to what they modify.
- If the referent of "it" is unclear even for a moment, repeat the noun, and do not use "this" alone but attach a noun.

### 4.5 LLM style habits
Manuscripts written with AI keep, in clusters, style habits that language models acquired in training. The habits are not wrong in themselves, but when they cluster the style is read before the claims, and meaningless emphasis and contrast blur the size of the claims. The goal is not a detector score but clear sentences whose claims match their evidence, and the direction to aim for when fixing is the information-position principle of §4.1.
- Look at structural habits first. The targets are contrasts that first say what is not done ("rather than", "not X but Y"), -ing tail clauses that append significance at the end of a sentence ("…, highlighting …"), habitual lists of three, closings that inflate significance or impact, layered hedging, and em dashes used to join sentences. Keep a contrast only when there is an actual object of comparison, and turn the rest into sentences that state the claim directly.
- Use the public excess-vocabulary list (Kobak et al. 2025, data repository berenslab/llm-excess-vocab, MIT) and the pattern catalog (Wikipedia "Signs of AI writing", CC BY-SA) only to flag words, not as banned-word lists. Replace a flagged word only when there is a more specific word.
- The lists change with each model generation, so use the latest version at the time of fetching for each manuscript, and do not use them as grounds for judging whether an individual sentence was written by AI. These studies are statistics over the literature as a whole.
- Each time a draft is finished, extract the structural habits and flagged words above with a script, review them by location, and fix first the places where the same habit clusters in one section.
