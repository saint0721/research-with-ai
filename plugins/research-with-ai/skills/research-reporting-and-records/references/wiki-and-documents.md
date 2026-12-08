<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 01 — Research with AI — Tools and Rules

## 5. Using an LLM wiki
A way to keep the research state in one place with a topic wiki the agent writes and edits itself. When judgments are scattered over dated cards, the numbers differ from card to card and decisions waver, so one up-to-date state keeps being written even as sessions change. A new session reads only the index and topic pages and knows the current state, decisions and next steps; re-proposals of closed directions become rarer; and changed judgments remain as history. The structure follows Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern, and a structure used in one project is carried over unchanged to other projects.

### 5.1 Structure and location
The wiki consists of three layers — sources, wiki and schema — and the agent writes only the middle wiki layer. The location and the first pages to create are set below the table.

| Layer | Content | Author |
| --- | --- | --- |
| Sources | Dated cards and plan, design and result documents. Read-only during wiki work. The source of truth for numbers is always the result document | Humans and agents (adding new documents only) |
| Wiki | One status index, undated topic pages, one log | Agent |
| Schema | The wiki section of the project instructions (location, page skeleton, ingest and lint rules) | Revised together with the researcher |

There is one wiki per project, in one of two locations: inside the code repository (`docs/wiki/`, with the index at the top of `docs/`) or in the project folder of the note repository (`Wiki/`). Choose the former when research records are handled together with the code, the latter when the researcher often reads and edits in the notes. Either way, numbers are cited from the result documents as sources, not copied.
- The status index stays within 40 lines and holds only a one-line current state, next steps, a table of topic pages (one-line summary, as-of date) and a few recent decisions. If next steps grow long as a chain of finished stages strung together, move the finished stages to the log. Only the log accumulates; the index and topic pages are overwritten.
- The first topic pages to create are the research question, term definitions (core units and terms are defined only in this one place, and other documents point to it), judgment rules and standing constraints, the ladder table (module development), closed directions and their conditions, baseline methods and data, operations (server, runner, document rules), the manuscript, and the paper ledger (5.5). Propose any other topic to the researcher when it recurs in two or more sources, and create it after approval.

### 5.2 Page and log format
A topic page overwrites the current state and the log accumulates events, so their formats are set separately. In both, every claim carries its source so the origin of a number can be traced back.
- Topic pages follow current state → configuration → measurements → decisions → open questions and disagreements → superseded judgments → ingested sources; sections with no content are omitted. When a page exceeds 150 lines, move old content to an archive document.
- The header holds the as-of date, a one- or two-sentence summary (the same sentence as the summary in the index), the number of ingested sources and the count of markers. Current-state items carry a `[confirmed]`, `[estimated]` or `[unverified]` marker and a source reference; do not use confidence scores.
- Measurements are a table with columns date, item, value, condition and source, holding only the rows that support a current judgment. Older rows and superseded values are not deleted but moved to the archive copy.
- Current state is grouped into sub-sections by meaning (e.g. what it is, performance, what drives performance, limits), not by date. Each item states one judgment in one or two sentences and keeps only the one or two numbers that support it; conditions, intervals and detailed values stay in the source and are linked.
- When several results are of the same kind (e.g. attempts not adopted), collect them in one table with short cells. Cells hold only words and numbers; explanations go in bullets under the table.
- The header summary and the index summary are one sentence and identical. When a new result arrives, do not append a sentence; rewrite the whole sentence.
- Write in terse report style, and explain internal codes (run numbers, rule names) in plain words on first use, or avoid them.
- The first sub-section of current state states in two or three items what the page covers. Each item puts the judgment first, then the supporting number, then the source link. When numbers come before the judgment, the reader has to hunt for the conclusion.
- Before finishing an ingest, read only the first sub-section of current state and check that it lets you state the current status in three sentences. If not, regroup the sub-sections or reorder the items.
- When a page exceeds 150 lines or becomes hard to read, copy the original verbatim into the wiki archive folder and rewrite it in the format above. After rewriting, check with a script that every number in the body appears in the original, and close resolved open questions with one line under superseded judgments.
- The log has one entry per event. Decisions get a number (e.g. D12), quote the researcher's words and record what was changed. Interpretations added by the leader are marked separately (07 §1).

### 5.3 Operation
The wiki runs on five actions: read, query, ingest, lint and tidy. Ingest is the core: within the turn where a result or decision appears, update everything from the source to the topic pages, the index and the log, so the next session starts from the same state.

| Action | When | What is done |
| --- | --- | --- |
| Read | Session start, before a new proposal | Read index → relevant topic pages → recent log entries |
| Query | When the researcher asks about the state | Answer from the wiki, and check numbers in the sources. For answers worth reusing (comparisons, calculations, cause analyses), ask whether to save them to a page, and save only those approved |
| Ingest | In the turn where a result, decision, correction or understanding-changing explanation appears | Within the same turn: read the source → update the current state, measurements, decisions and open questions of the relevant topic pages → move changed judgments to superseded judgments → update the header summary, marker counts and the index row → record it in the source list and the log. Tell the researcher briefly only which pages changed and any new open questions |
| Lint | When the researcher asks | Look for sources missing from the source list or edited later than recorded, claims without a source reference, pages with new sources after their as-of date, `[unverified]` items that can now be confirmed, broken links or orphan pages, and format problems (over 150 lines, a summary longer than one sentence, a summary that differs from the index, lines over 400 characters). Fix mechanical problems right away and report those that change a judgment as a list |
| Tidy | When the conditions (base, protocol, split) change, or when the log has grown long | Move results, designs and task specs of the old conditions and used-up handoffs into a dated archive folder under the same sub-path, and repoint links in current documents to the archive path. Keep only the current conditions on topic pages and the index, and archive a pre-tidy copy. Prior-work and rule documents are independent of conditions and stay |
- Ingesting means rewriting, not appending. Put a new result into the existing item of the sub-section where the judgment belongs, and rewrite the summary sentence as a whole. After an ingest, check the page's line count, the summary length and the open questions this result resolved, and close the resolved ones. If you only append, current state turns into a log and stops being readable.
- When a decision, a name or a table number changes, find the old wording in the wiki in the same turn, fix it, and leave one line under superseded judgments. If old wording remains, the next tidy-up has no basis for telling which side is right.
- If a source list (e.g. `.manifest.json`) records each source's path, modification time, ingest date and updated pages, lint can find unreflected sources mechanically.
- When a new source conflicts with an existing judgment, move it to superseded judgments only when a later measurement clearly replaces it; otherwise put both sides' evidence under open questions and disagreements.
- A result, decision or path change written only in the log and left there is treated as unfinished. Update the one topic page the fact belongs to and one line of the status index in the same turn, and when a large stage ends, check how many days the topic pages' as-of dates lag behind the last day of the log.
- Wiki updates are run by instructions, not by an automatic script, because automatic updates change pages without review. Before finishing work, check the repository's change list for new documents and reflect them.
- If documents from old conditions stay mixed in the current folders, old numbers and closures are misread as current evidence, so move them at the first tidy after the turn in which the conditions changed. The wiki is an internal document; external documents are written from the source documents.

### 5.4 Connecting a note repository and the wiki
How roles are divided when the wiki and the researcher's note repository (e.g. an Obsidian vault) are used together. One canonical record is fixed so that the same fact does not change separately in two places.
- If the wiki is in the code repository, the note repository's project folder holds only the hub document and write-ups the researcher will reread. Notes do not copy numbers; they point to result documents and topic pages, and when a number must be stated, they give the source and the time it was taken.
- If the wiki is in the note repository, the same work that writes a result or design document in the code repository also writes the matching note (source card) and ingests it into the wiki. Code repository documents are outside the notes, so they are listed separately in the source list by absolute path and cited like `repository docs/…`.
- When the researcher changes or corrects a decision in a note, reflect it in the wiki log and topic page in the same turn. If only the note changes, the agent in the next session does not know about the changed decision.
- Before writing a note, the agent first reads the instruction files of the note repository and of the folder. Put an index of all material in the folder at the end of the hub document so that new notes are listed automatically. The note repository is not a place to pile up conversation logs, and after editing notes with a script, check the frontmatter (6.2).

A code change without a document, and gaps in reflection between sources, the wiki and the notes, are caught by the end-of-response hook that ships with this skill's plugin (4.1 hook format). With instructions alone, an agent still adds a section to a source and skips the wiki update. The hook, however, holds no paths. Every research repository that uses a wiki keeps its own values (paths that need a document, wiki location, source paths, log file, and so on) in `.claude/research-with-ai.conf`. In a repository without this file the hook checks nothing, so create it together with the wiki. Lessons about the method go to this skill's notes and improvement log, not to a project wiki. The check items, reminder rules and config keys are in the hook description in the public repository.

### 5.5 Paper ledger and reading log
How to accumulate judgments on the papers you read in the wiki. A summary of a paper's content can be regenerated at any time from the original and an AI, but the judgments made by setting a paper against this study (relation, difference, what we will not claim, reading depth) are lost unless recorded, so only those judgments are kept. The tool used to read papers (such as an AI paper reader) is not the record of those judgments; the project wiki is.

| Layer | File (example) | Content | How it is written |
| --- | --- | --- | --- |
| Source | `docs/lit/reading-log.md` | Reading date, paper, the researcher's own words | Append only |
| Source | `docs/lit/*-lit.md` | AI survey documents | New documents only |
| Wiki | `docs/wiki/papers.md` | One row per paper with the current judgment | Overwritten |
| Wiki | `docs/wiki/papers/<key>.md` | Deep record of closest and threatening papers | Overwritten |

- The ledger columns are paper, year and venue, DOI or arXiv, reading depth (full text, abstract, summary), relation (base, comparison, threat, component, background), closest, how we differ, place in the manuscript, bib key, judged by (researcher or AI), and source. Keep cells short; put explanations under the table or on the paper page.
- Papers read by the researcher and papers read by an AI go in one table, separated by the judged-by column. Rows filled only from AI surveys start as `AI` and become `researcher` once the researcher reads the paper and states or confirms a judgment.
- When the researcher reports a judgment after reading, reflect it in the same turn: the researcher's words into the reading log → fix the bibliography by looking up the DOI or arXiv id in code (use only looked-up values) → add the bib entry → update the ledger row → tell the researcher where it differs from the judgment in an AI survey document.
- When a new AI survey document appears, add its papers to the ledger as `AI` rows in the same turn. Putting the ledger column format into the survey agent's brief reduces the copying.
- Paper pages exist only for the closest prior work and threatening papers: sections read, mechanism, relevant numbers, the difference sentence, and the reviewer response. For other papers one ledger row is enough.
- When a judgment changes, overwrite the ledger row; the earlier judgment remains as one line in the reading log and in the ledger's superseded-judgments section.
- Draft the related-work section by grouping the ledger by relation. Ask the researcher before a row judged by `AI` enters the manuscript, and write no novelty sentence against a closest prior work until the researcher has read its method section (02 §4.2).
- Keep one ledger per project. When the same paper actually appears in two projects' ledgers, move its bibliography and mechanism to the shared reference wiki in the notes repository and keep the relation in each project's ledger.
- The ledger is a cumulative table, so the 150-line limit for topic pages does not apply; split it into sections by relation so it stays easy to search.

## 6. Document system
Where to record what, when something happens, and the format of documents. 6.1 sets which documents to update for each event; 6.2 sets document location, names, headers and how to write decision numbers.

### 6.1 Documentation timing
The kind of event decides which of the log, result document, topic page and status index to update. The log records every event; the others are updated only when the event changes their content.

| Event | Log | Result document | Topic page | Status index |
| --- | --- | --- | --- | --- |
| Training result | O | O | O | O |
| Pre-measurement or smoke result | O | O | If relevant | If state changes |
| Researcher decision or correction | O | — | Relevant page | If state changes |
| Job start | O | — | Mark as in progress | O |
| Explanation that changed understanding | O | — | Plain-language section | — |
| Decision on experiment conditions (base method, protocol, split, budget, whether earlier modules carry over) | O | Plan document (what to check and the pass criteria, before results) | Rules page | O |
- Document research conversations every turn: questions, answers, consultation results and proposals exchanged with the researcher are recorded in that turn as one log line and in the related documents (plan, consultation record, topic page). Skip only uneventful turns (simple status checks, waiting with nothing changed). A judgment left only in the conversation disappears in the next session, and the researcher has to ask the same question again.
- Simple status checks are not recorded.
- When the experiment conditions change, do not carry numbers from the earlier conditions into the new ones. If old numbers mix in, judgments on the new ladder wobble against the old conditions.
- Read the time from the clock; do not guess. Guessed times are wrong all at once and make the whole record suspect later.

### 6.2 Document format
Writing style, file names, hubs and the verdict table format follow the note repository instructions. Here, rules on code repository documents, decision numbers and bulk edits are added on top.
- Research documents in the code repository go into folders by role (plans, design contracts, results, prior-work surveys, usage guides, record schemas, session handoffs, archive). File names are `date-topic-kind`, and the header holds the document number, role, status and update date. When moving or renaming, move with the version control's move command, fix the references that point to the document in the same commit, then search for broken links.
- Decision numbers are used only as tags for finding decisions in the log and the wiki. In reports to the researcher and write-ups the researcher reads, spell out the content of the decision or measurement and put the number only in parentheses (e.g. "the base was set to row 3 (D12)"). With the number alone, the researcher has to look it up to know what it means. Do not use version marks (first edition, supplement).
- After editing many files with a script, always check the headers (frontmatter). One replacement can delete a single space in a header and break the tags of many documents at once.
