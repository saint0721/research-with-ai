<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 01 — Research with AI — Tools and Rules

## 7. Incremental improvement of method documents
A way to make lessons from work accumulate in the method documents (instructions, skills) without the researcher having to say "fix it" (progressive self-improvement). The researcher's corrections are applied in the same turn, lessons the AI finds pile up as candidates and are approved at a milestone, and approved changes go into the public release and become the next session's skill. Hooks keep this loop from being forgotten. Run only with documents and instructions, without code. Follows the log and periodic lint of the [LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) and the approach of editing instructions item by item instead of rewriting them wholesale ([ACE, Agentic Context Engineering](https://arxiv.org/abs/2510.04618)).

### 7.1 Structure with documents only
The improvement loop runs on the four documents below only: the candidate note is where lessons come in, the method documents are where they are applied, and the improvement log is where they are recorded; the folder instructions and template set the rules in between.

| Document | Role |
| --- | --- |
| Improvement candidate note | Where lesson candidates from work accumulate one line at a time. Lines that have been applied or rejected are recorded in the improvement log and then deleted, so the only lines left are candidates awaiting an answer |
| Method documents (00–08) | Targets of changes. The source of the skill, installed after being moved into the public edition |
| Folder instructions and template | Rules for how candidates are recorded and applied |
| Improvement log | One line each for when researcher decisions and candidate applications or rejections were made, and in which document. It only grows, and it is the starting point for choosing the changes to publish (7.4) |
- Links between documents are written as standard markdown links so that the documents become skill reference files as they are.
- When you install a published skill and contribute to it, follow the steps in 7.4.

### 7.2 Operation
The key is to treat what the researcher sets differently from what the AI finds. The former is applied in that turn; the latter is collected as candidates and asked about at a work milestone; either way, it is recorded in the improvement log. Proceed in this order.
1. **Apply what the researcher sets immediately**: in a turn where the researcher corrects you or sets a new way of working, edit the relevant document and chapter within that turn and add one line to the improvement log. The researcher's words are the decision, so do not wait. If you fix it later, sessions in between work by the old rule.
2. **Choose where to apply**: if it is common to every stage, the body (00); if it is a method within one stage, the relevant chapter document; if it applies to one study only, that study's repository instructions. Lessons from work that is not research (contract deliverables, presentation material, surveys and so on) do not go into the method documents; if needed, they go into that project's instructions.
3. **How to apply**: add one rule line to the relevant chapter or edit an existing sentence. If the same rule exists, edit that sentence instead of adding a new one. Do not rewrite wholesale.
4. **What the AI found goes to candidates, without being asked**: for a lesson the researcher did not set, add one line to the candidate note, as `date / signal / generalized lesson / target document·chapter / kind of change`, only in a turn where the same mistake appears a second time or the researcher shows frustration. A single correction is something the researcher set, so handle it as in 1 and do not log it as a candidate. A line is at most 300 characters, and a line with no answer within 14 days is deleted (not recorded in the log). Write the lesson in general form (the case only in the signal column; the lesson column as "when → what → why" without project or tool names or numbers; if it would not change behaviour in another study, send it to that study's repository instructions). If the same lesson exists, add the signal to that line. Ask about accumulated candidates together, once, at a work milestone; if accepted, apply at once as in 1; if rejected, reject it; either way, record it in the log and then delete the candidate line.
5. **Record**: in the improvement log, add one line per work milestone (day) grouping `date / what changed / document·chapter changed / trigger (researcher decision, candidate approval)` (installation and tool-state changes are not recorded; when the month changes, move last month's lines to `Archive/`), and if the document repository is git, commit so it can be reverted.
6. **Lint**: periodically (e.g. once a week) look for contradictions, duplicates and chapters that have grown too long and report them; clean up only after approval. Before publishing the public edition, and after splitting chapters or moving rules, run a find-by-reading test: give a fresh agent that has never seen the documents about 10 real situations, and have it find the right section and rule by following only the table in 00 §1 and the section headings, without file search. For situations it cannot find or finds only by a detour, fix the table row or the rule's location, and retest only the places fixed. This is because reading cost is set by the path to the content more than by its length.
7. **Back it with hooks**: at the end of a response, remind once per state about pending candidates (4.1 hook format: no output normally, never re-alert on the same state). Reminders about changes accumulated since the public release are switched off in the config, because under 7.4 the agent does not ask about them. Do not keep a hook that looks for signals in every researcher message and injects a request to log a candidate (it fired on every message and candidates piled up too often, 2026-12-08).

### 7.3 What to keep
Rules that keep the method documents from shrinking or tilting toward a single case while they are being edited.
- Do not rewrite wholesale. Shortening tends to drop detailed rules.
- Do not make a principle out of a single event. Promote to a common principle only lessons that appeared twice or more or whose effect has been confirmed.
- These documents are shared, so before applying, check that no names, numbers or paths slipped in.
- If there are no candidates, do no cleanup.

### 7.4 Refining in notes and publishing to the public skill
How a contributor to a published skill refines the method documents in their own note repository and publishes to the public skill only what is well refined. Corrections during research are applied to the notes at once, but the installed skill and other users receive only reviewed versions.

| Step | What to do | Criterion |
| --- | --- | --- |
| Refine in notes | Apply corrections and accepted candidates to the method documents in the notes at once, as in 7.2 | Until published, the edited note takes precedence over the installed copy |
| Choose what to publish | Collect the changes since the last publication from the improvement log and check that the wording is settled and agrees with the other chapters | Publish only what the researcher judges refined and asks to publish. The agent does not ask first whether to publish because changes have piled up |
| Move to the public repository | Remove note-only frontmatter and note links and save under the repository file names. If there are other language editions, re-translate only the changed documents | Search for names, numbers, paths, accounts and secret values |
| Check | Check the format with the skill validator and the plugin validator, and bump the version | Checks pass |
| Publish | Commit, then push with the researcher's permission | Never push without permission |
| Update installed copies | Fetch the skill again in every tool where it is installed (update the plugin; re-copy a copied install) | Confirm in a new session that the skill loads in its new version |
- Publish a version that bundles several log lines, not each correction. Frequent version changes spread unreviewed rules to users.
- Before publishing, turn research-specific content that exists only in the notes (cases, numbers, paths) into general rules or remove it.
