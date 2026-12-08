<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 01 — Research with AI — Tools and Rules

## 0. Work order
The steps and outputs when first setting up a research environment.

| Step | Chapter | Output |
| --- | --- | --- |
| Set up tools | 1 Always-used tools, 2 On-request tools | Agent, screen, server and document repository setup |
| Set rules | 3 Rule layers, 4 Writing rule tools | Instruction files, memory, skills, hooks |
| Record system | 5 LLM wiki, 6 Document system | Wiki skeleton, documentation timing table, document format |
| Keep improving | 7 Incremental improvement of method documents | Improvement candidate note, improvement log |

## 1. Always-used tools
The role and operating principles of tools used in everyday research work. Tools fall into agents, screen, compute, documents, rules and outputs; the layers and writing of the rule tools (instructions, memory, skills, hooks) are covered in §3 and §4.

| Category | Tool | Role and operating principles |
| --- | --- | --- |
| Agent | Main working agent | Does design, analysis, code, verification, commits and documentation itself. The criteria for work to hand to workers are in 05 §1.1 |
| Screen | Terminal pane manager | Splits agents and monitors into visible panes. The monitor pane sits below the conversation pane, not beside it |
| Compute | Remote GPU server | Runs training and measurement. The agent runs on the laptop and computation runs on the server; training is launched through a queue runner |
| Documents | Code repository documents | Plan, design and result documents. The source of truth for numbers |
| Documents | Project wiki | Status index, topic pages and log. Kept in either the code repository or the note repository (5.1) |
| Documents | Note repository | Human-readable write-ups. Not a place to pile up conversation logs. Each project has a hub document and an index of all its material |
| Rules | Instruction files | Rules the agent reads when starting work |
| Rules | Memory | Keeps lessons from incidents and the researcher's decision principles together with their reasons |
| Rules | Skills | Bundle repeated procedures and load them automatically when the situation matches |
| Rules | Hooks | Check scripts that run automatically at set points |
| Outputs | Browser pages | Used for outputs viewed in a browser, such as labeling pages, qualitative examples and inspection pages |

## 2. On-request tools
Tools that combine several agents are used only when the researcher explicitly asks. Do not use them merely because a pane is open or parallel gains are expected, because cost and confusion grow; this restriction is written into the global instructions.

| Function | Role | Condition of use |
| --- | --- | --- |
| Consultation | Multi-turn discussion with a read-only peer agent. The peer does not edit files, and its conclusion is grounds for judgment, not approval | Review of an idea or design before confirming it; a second opinion on finished work |
| Session handoff | Writes the current state into one file, and a new session reads it and takes over | When the conversation becomes long and responses heavy; at the boundary after a stage ends |
| Session takeover | Another session takes over work interrupted by a usage limit or a lost pane. Includes searching past conversation logs | Usage limit reached; work interrupted by a closed terminal |
| Worker group | Assigns non-overlapping work to several workers and proves completion by commits | Several independent tasks, and parallel execution was requested |
| Remote work | Lets a worker on the laptop work on a remote server | Handing server work to a separate worker |
- The default budget of the consultation tool often ends after a few exchanges, so give a real discussion enough turns and time, and keep a summary of the conclusion as the record when closing.
- Before sending a consultation query, show the draft query to the researcher for confirmation, and write it in three parts. ① Material to give: copy result and measurement numbers verbatim from the documents and give the document paths so the counterpart reads them directly; state the fixed conditions and the research goal as well. ② 3–4 questions whose answers change the next action: choosing the next row (have the counterpart first write, for each candidate, the predicted result under each hypothesis, and pick the row that best separates the decisions), mechanism candidates and one measurement to check without training, design (down to the formula and the gradient path), and the control for the chosen row and the judgment criterion to register before results. ③ Manner: read-only; get a design, not just critique; leave the answer in a new section of the consultation record and explain it to the researcher in summary; a new design goes through the design document and review sequence. Do not repeat the same question, and do not pass a hypothesis off as a conclusion.
- Use the expensive consultation counterpart (the top-tier model) sparingly. ① The leader prepares: before consulting, write a one-page summary document (purpose, supporting numbers, what is closed, the conditions under which old failures repeat, risks), and narrow the files the counterpart reads to that document, the related survey documents and a few code locations needed for the design (do not have it read broad records from the start). ② If prior work needs reinforcing, hand it beforehand to a cheap research agent separately, and give its results as material. ③ Ask in one go and set the answer length: direction judgment, ranking of alternatives (existing candidates + at most two), design for the first-ranked one only (formula, gradient path, cost, code location, control, criterion before results). ④ The default number of uses of the counterpart is one design plus one SDD review. The query order is: a cheap research agent finds → the leader organizes (survey document, one-page summary, draft query, researcher confirmation) → the expensive counterpart fixes the judgment and design. If the counterpart rereads broad records, one round costs a lot, spent on re-finding facts the leader already knows.
- Hand off a session only after finishing the file work in progress. The handoff file holds the remaining work, the location of evidence and the next commands; the new session gets only a two- or three-line instruction to read that file.

## 3. Rule layers
Rules are layered by scope, and each rule goes in the narrowest layer. Precedence is researcher instruction > nearest instructions > higher-level instructions > global instructions.

| Layer | Rules it holds |
| --- | --- |
| Researcher's direct instruction | Takes precedence over every rule |
| Global instructions | Coding posture, assembly-style model development principles, tool-use restrictions |
| Note repository instructions | Writing style, file names, hub documents, verdict table format |
| Project instructions | Project boundaries, wiki structure, document layers |
| Code repository instructions | Build and run commands, development order, measurement rules |
| Memory | Lessons from incidents and decision principles |
| Skills | Repeated procedures |

A research repository's instructions do not copy the method; they hold only that study's values (metrics, thresholds, paths, protected keys, seed list) and point to the method by the skill's section number (e.g. 03 §7). The agent reads that section only when needed. A copied rule stays behind and diverges when the original changes.
- Keep the same rule in both the human-facing document and the agent instructions, and change them together.

## 4. Writing rule tools
The basic direction: when the same instruction keeps being repeated, do not say it again; move it into instructions, memory, a skill or a hook. The four tools differ in when they are created and how they are verified, so they are split as in the table below; the detailed formats for memory, skills and hooks are in 4.1.

| Tool | When to create | Format | Verification |
| --- | --- | --- | --- |
| Instructions | When the same instruction has been repeated twice or more, or a project-specific rule appears | One line of rule and one line of reason. Long explanations go into an operations document, with only its location noted | In a new session, give a task that needs the rule and check compliance |
| Memory | When an incident, a researcher correction or a researcher decision occurs | One file per rule: rule → reason → how to apply | Check that the same mistake does not recur in the same situation |
| Skill | When the same procedure has been explained several times | One folder and one procedure file; split into reference files when long | Check that saying the trigger phrase loads the skill |
| Hook | When a rule is not kept by instructions alone and can be judged mechanically | A check script registered in the settings file | Test with fake inputs both a case that must be blocked and one that must pass |

### 4.1 Format
Format criteria to follow when creating memory, skills and hooks. Hooks placed in other chapters (5.4, 7.2) also follow this hook format.

| Tool | Format criteria |
| --- | --- |
| Memory | One rule per file. The header holds a name, a one-line description and a type; the body is written as rule → reason (triggering incident) → how to apply. The index file holds only the title and a one-line summary. If the same content exists, edit it instead of creating a new file, and delete wrong memories |
| Skill | The header's `description` is the trigger condition, so it should say when to read the skill and the actual phrases used (including in the user's language), rather than describing the function. If the body grows long, split it into reference files and keep only a table of which file to read in which situation |
| Hook | Its output takes up conversation context, so it outputs nothing in normal operation. Example: a hook that, at the end of a response, checks "did this turn launch a job or show a new result without updating the log?" and reports it in one line. Results already seen are remembered separately so the same result does not trigger the reminder again (without this, old results cause the same reminder to repeat) |
