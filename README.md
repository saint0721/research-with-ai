# research-with-ai

[한국어](README.ko.md)

A [Claude Code plugin](https://code.claude.com/docs/en/plugins) and agent skill that teaches AI agents (Claude Code, Codex) to work as research collaborators.

AI agents are trained to produce a plausible answer quickly. Research needs the opposite habits: check every answer against the original source, leave decisions to the researcher, fix the judging rules before the results, change one thing at a time, and record failures as carefully as successes. These skills encode those habits for the whole research cycle, from choosing a topic to reviewing the manuscript, in any field: computational, laboratory, field, survey or data-analysis research. A domain profile maps the skills' generic terms to your field's own.

## Install

### As a Claude Code plugin

In Claude Code, run:

```
/plugin marketplace add saint0721/research-with-ai
/plugin install research-with-ai@research-with-ai
```

The first command adds this repository as a plugin marketplace. The second installs the English edition. For the Korean edition, install `research-with-ai-ko@research-with-ai` instead. Install only one edition.

Also install the Scientific Coding plugin, which reference 03 (§6.1) tells the agent to write research code with. Keep both; do not remove one as a duplicate.

```
/plugin marketplace add cemde/Scientific-Coding-Skill
/plugin install scientific-coding@scientific-coding-skill
```

### As a standalone skill (Claude Code, Codex)

Clone the repository and copy the seven skill directories (each is self-contained):

```bash
git clone https://github.com/saint0721/research-with-ai.git

# Claude Code (all projects)
cp -r research-with-ai/plugins/research-with-ai/skills/* ~/.claude/skills/

# Codex
cp -r research-with-ai/plugins/research-with-ai/skills/* ~/.codex/skills/
```

Use `plugins/research-with-ai-ko/skills/*` for the Korean edition.

### Let your agent install it

Paste the following into Claude Code or Codex:

```text
Install the research-with-ai skill from https://github.com/saint0721/research-with-ai.
1. Clone the repository and copy every folder in plugins/research-with-ai/skills/ to ~/.claude/skills/ and ~/.codex/skills/.
2. Append the "Connect to global instructions" block from the README to the end of ~/.claude/CLAUDE.md and ~/.codex/AGENTS.md.
   Ask me which folder should hold the method documents, the improvement log and the improvement candidates, and fill in those paths in the block.
3. Confirm that in a new session, saying "let's design the experiment" makes the agent read this skill first, and report the result.
Ask me before overwriting any existing file.
```

### Connect to global instructions

Automatic triggering alone can miss cases. Add this block to the instructions the agent always reads (Claude Code: `~/.claude/CLAUDE.md`, Codex: `~/.codex/AGENTS.md`):

```markdown
## Research method
- For any research work (topic, prior work, experiment or model design, training runs, result diagnosis, paper writing, research documentation), load the `research-with-ai` skill first and read only the section its table points to for the task at hand. The user does not need to name it.
- A project's own AGENTS.md / CLAUDE.md and the user's direct request take precedence over the skill.
- When the user corrects you or sets a new way of working, edit the matching method document in [method folder] in the same turn and add one line to [improvement log]. Lessons you inferred yourself go to [improvement candidates] and you ask the user once.
```

Rules tied to tools and the working environment are kept out of the method documents and go in the same global instructions. The block below collects such rules that came up while using this method; adapt it to your tools:

```markdown
## Shell and workspace
- Write files that contain Markdown or code with the file-write tool. If you must write from the shell, use only a quoted heredoc (`<<'EOF'`); an unquoted heredoc runs backtick commands inside the text.
- When the user asks you to open a new tab, session or window in their workspace, start what they normally run there (usually an agent session) and give it its first instruction (for example, read the handoff note), instead of handing back an empty pane or instructions. If it is unclear what to start, ask once.
```

### Connect to a research repository

Do not copy the skill into a project's `AGENTS.md` or `CLAUDE.md`. Write only the values specific to that project; the skill holds the method.

```markdown
## Research method
- Follow the `research-with-ai` skill. Project-specific values:
  - Main metric / guard metric: [e.g. main metric, guard metric and allowed drop]
  - Baseline row and adoption rule: [e.g. baseline, single-seed adoption rule, multiple seeds after the model is fixed]
  - Protocol (protected keys): [split, labels, number of updates, batch, learning-rate schedule, evaluation, seeds]
  - Runner and launch command: [runner command and argument format]
  - Wiki: [locations of the state index, topic pages and log]
  - Constraints: [inputs and techniques not to use, prohibitions]
  - Approval: [what may be done without the researcher's approval, e.g. training after a successful smoke test]
```

### Turn on the record check hook

The plugin ships a Stop hook (`hooks/research_check.sh`) that prints one line when the research record has a gap and nothing otherwise: a commit that changed code without a document, a document or note not ingested into the wiki log, or a wiki working copy not pushed to the note vault. The hook holds no paths. Each project folder holds its own `.claude/research-with-ai.conf`, and a project without the file is left alone. The hook finds the file in the session folder and every file in project folders up to three levels below it and checks each project separately, so a note vault with several projects gets one file per project. Paths in a file are relative to its project folder. Set only the keys you need; each check runs only when its keys are set.

```bash
# .claude/research-with-ai.conf
CODE_PATHS='^(src/|scripts/|paper/)'          # changes that need a document
DOC_PATHS='^docs/'                            # where documents live
WIKI_DIR=.                                    # wiki git repo: "." = this repo, or a path (relative or absolute)
SOURCE_PATHS='^docs/(results|decisions)/'     # documents the wiki must ingest
WIKI_LOG='wiki/log.md'                        # wiki log file inside WIKI_DIR
# NOTE_PATHS='^vault/Cards/'                  # notes in a separate wiki working copy (optional)
# SYNC_TAG=pushed                             # tag marking the last push to a note vault (optional)
# WINDOW='12 hours ago'                       # how far back to look
```

Example for a project inside a note vault (`<vault>/Projects/study-a/.claude/research-with-ai.conf`):

```bash
WIKI_DIR=.
SOURCE_PATHS='^(Cards|Attachments)/'           # relative to study-a
WIKI_LOG='Wiki/log.md'
```

Each reminder starts with the project path, such as `[Projects/study-a]`. A commit or state is reported once. Two more behaviours keep the alerts trustworthy: a code commit whose neighbouring commit inside the window carries a document is not reported (one work often goes up as several commits), and a `WIKI_DIR` that is not a git repository on this machine is reported once, since an old path left after moving machines would otherwise switch the wiki checks off without a word. The hook never connects to another machine.

### Turn on the improvement hook

A second hook (`hooks/improve_check.sh`, principle 18) keeps the method notes improving without the researcher asking each time. When the researcher's message looks like a correction or a gap-revealing question ("that's not what I asked", "why did you…"), it adds one line of context reminding the agent to log a general lesson in the candidate note in that turn. At the end of a response it reminds once (per state) to ask about pending candidates at a work milestone, and to ask about publishing when accepted changes have piled up since the last public release. It is silent otherwise and does nothing without its keys. Because the method notes are usually shared by all projects, the keys can sit in `~/.claude/research-with-ai.conf` (a project's own file takes precedence):

```bash
# ~/.claude/research-with-ai.conf
IMPROVE_CANDIDATES="$HOME/notes/research-method/improvement-candidates.md"   # pending lines carry "awaiting decision"
IMPROVE_LOG="$HOME/notes/research-method/improvement-log.md"                 # a line with "public release" marks the last release
# SIGNAL_PATTERNS='not what i|wrong|why did you'   # extended regex for signal messages (optional)
# PUBLISH_MIN=3                                   # unpublished log lines before the publish reminder
```

## What It Does

The plugin has seven self-contained skills, one per research stage: `research-with-ai` (whole project, stages, direction changes), `research-topic`, `research-experiment-design`, `research-execution`, `research-results-judgment`, `research-paper-writing` and `research-reporting-and-records`. The matching skill activates automatically when the agent does that kind of work. Following the layout of the [K-Dense scientific skills](https://github.com/K-Dense-AI/claude-scientific-skills), each skill reads the project's domain profile first, and has a `SKILL.md` with what never to do, what to confirm first and a numbered workflow whose rules sit inside steps and gates; its own `references/` with only the method sections it needs; `assets/` templates; and `scripts/` with deterministic checkers for the filled templates.

Core principles (from `method/00-overview-and-principles.md`):

1. **The researcher decides** -- the AI explains, offers numbered options and recommends one
2. **Explanation first, decision later** -- never take a decision the researcher has not understood
3. **Plain words with numeric examples** -- no formulas or internal code names when talking to the researcher
4. **Check the records before proposing** -- do not re-propose closed directions
5. **Fix judging rules before results** -- splits, thresholds and adoption rules are pre-registered
6. **Change one thing at a time** -- one change per row, same conditions
7. **Diagnose before dropping** -- implementation, missing standard techniques, then logs and checkpoints
8. **Pre-measurement without training only stops** -- it may close a direction, never justify one
9. **Fix reproducibility and fairness first** -- code, environment, data, config and seeds; match resources, not mechanisms
10. **Measure everything during training, but never obtain the same result twice** -- to explain why a result came out as it did; before any check or rerun, state the decision it changes and look for an existing result
11. **Record the grounds and conditions when closing a direction** -- the researcher decides whether to move; the record lets it be reopened
12. **Keep the order of work** -- multi-seed runs and extra datasets after the model is fixed
13. **Record in the same turn** -- log, topic page and status index
14. **Turn repeated instructions into mechanisms** -- instructions, memory, skills, hooks
15. **Check AI output against originals** -- papers, citations, numbers, figures
16. **Record all failures; publish only adopted components and their ablations**
17. **Apply the researcher's corrections to the method documents at once**
18. **Collect lessons the AI found by itself without being asked** -- general wording, merged duplicates, asked together at a milestone; backed by the improvement hook

| Reference document | Covers |
| --- | --- |
| `00-overview-and-principles.md` | How to read (section table per task), principles, approval scope, research flow and direction changes, operations, stop-and-check signals |
| `01-tools-and-rules.md` | Tools, instruction layers, memory, skills, hooks, LLM wiki and note vault, paper ledger, documentation, incremental improvement |
| `02-topic-question-prior-work.md` | Topic, seven-step method derivation, questions, decision rules and task definition, prior work, gaps and novelty |
| `03-experiment-and-model.md` | Design conversation, scientific and loss review, reproducibility, fair comparison, code, development order, in-training measurement |
| `04-writing.md` | Scientific writing principles (audience and claim strength, argument structure, words and quantities, sentences, figures, tables and citations), honest reporting of evidence, the writing process, checking against the venue |
| `05-operations.md` | Leader and workers, long jobs, servers and GPUs, monitoring, security and cost, commits |
| `06-critique-and-review.md` | Mock review, feedback handling, manuscript checks and proofreading, submission requirements, external documents |
| `07-ai-errors.md` | Error types with their signals and countermeasures |
| `08-judgment-and-evaluation.md` | Diagnosing results, adoption and choosing the next row, training-free pre-measurement, measuring why a row improved, evaluation data and labels |

The documents contain no case studies. Numbers and names from one project would bias the agent's judgement, so every lesson is written as a general rule with its reason.

### Progressive self-improvement

The skill improves itself while you use it. The researcher does not have to say "add this rule" each time.

```
signal during work ─▶ improvement candidate (one general lesson) ─▶ approved together at a milestone ─▶ method document ─▶ public release ─▶ next session's skill
(a correction, "why did you…", the same mistake twice, a new procedure, a tool failure, frustration)
```

- **The researcher's corrections** go into the method documents in the same turn (principle 17).
- **Lessons the AI finds** pile up as one-line candidates without being asked. Only the signal column names the case; the lesson is written in general form as "when → what → why". The same lesson is merged into its existing line instead of a new one. Accumulated candidates are asked about together at a work milestone (principle 18).
- **The improvement hook** (below) keeps the loop from being forgotten: a reminder on correction-like messages, and at the end of a response a reminder about pending candidates and unpublished changes.
- Every change leaves one line in the improvement log, so what changed, when and why can be traced (`01-tools-and-rules.md` Ch. 7).

## Request patterns that work

Phrasings that improve results when a researcher talks to an AI. They work without the skill as well.

| Pattern | Example |
| --- | --- |
| State the target standard | "What is missing for this to meet [target standard]?" |
| Doubt the answer | "Is this really fair?", "Is that really prior work?" |
| Ask for evidence | "Download the original and check", "Find every sentence like this" |
| Ask about unclear terms | "What exactly does [term] mean?" |
| Confirm understanding | "I understand that ~. So does that mean ~?" |
| Defer the decision | "I won't decide yet; explain first" |
| Delegate the decision | "You decide. Research it if you need to" |
| Limit the scope | "Don't plan experiments yet", "Don't push" |
| Ask for benefit and role | "Is the benefit worth it? What role does this play?" |
| Look for alternatives | "Is there something better? Check what other papers do" |
| Check the procedure | "Did you follow the rules?" |
| Delegate in parallel | "Spin up agents to search further", "You review" |
| Ask for a record | "Write this down", "Add it to the instructions" |

## Keeping your own edits

The skill is meant to grow with your research. Keep the method documents in your own notes and make the files in the installed skill symbolic links to them; edits then take effect at once. When the researcher corrects the agent, the agent edits the matching document in the same turn (principle 17). When sharing your version, copy real files, not links (`cp -RL`).

If you install the published skill and also contribute to it, refine the documents in your own notes first and publish only versions you judge refined, bundling several corrections per version; then update your installed copy (`01-tools-and-rules.md` §7.4).

## Behaviour tests

The English edition ships behaviour tests that check whether the skills actually change what the agent does (`plugins/research-with-ai/evals/`). The cases come from real corrections by the researcher (proposing extra seeds for a row that rose, re-measuring before settling the question, picking the best seed per row, and so on), and each reply is graded against the rule, with and without the plugin.

```bash
claude plugin eval plugins/research-with-ai --model opus --judge-model sonnet --no-publish   # all cases
```

Each run is a real agent session plus a no-plugin baseline, so it costs tokens. Run it before publishing a version to check that edited rules actually take effect.

## Structure

```
research-with-ai/
├── .claude-plugin/marketplace.json       # Marketplace catalog
├── plugins/research-with-ai/
│   ├── .claude-plugin/plugin.json
│   ├── method/                           # Full method documents 00–08 (single source)
│   │   └── skill-map.json                # Which sections each skill carries
│   ├── scripts/build_skill_references.py # Builds skills/*/references from method/
│   ├── hooks/                            # Optional record-gap and improvement reminders
│   ├── evals/                            # Behaviour tests
│   └── skills/
│       └── <skill>/                      # Seven skills, each self-contained
│           ├── SKILL.md                  # Never, before you start, workflow, output
│           ├── references/               # Generated from method/
│           ├── assets/                   # Templates and filled examples
│           └── scripts/                  # Checkers and their unit tests
├── CITATION.cff
├── LICENSE
└── README.md
```

## Contributing

Contributions are welcome, in particular:

- **Validation.** Before/after comparisons of agent behaviour with and without the skill, and cases where it fails.
- **New rules.** Mistakes AI agents make repeatedly in research work that the documents do not yet cover.
- **Corrections.** Rules that are wrong, misleading or missing nuance.
- **Translations.** Keep the English and Korean editions in step, or add another language.

Open an issue or a pull request at [github.com/saint0721/research-with-ai](https://github.com/saint0721/research-with-ai).

## Acknowledgements

This skill grew out of daily research work between a researcher and AI agents. Its rules were written down each time the researcher corrected the agent, and then generalised. It was made possible by the works below; many thanks to the authors who shared their research methods and tools. All rights to each work remain with its authors.

| Work | Used in | How it is used | License |
| --- | --- | --- | --- |
| [Scientific Coding Skill](https://github.com/cemde/Scientific-Coding-Skill) (Cornelius Emde) | 03 §6.1 Scientific coding principles | Principles translated and summarized. The original skill is installed for actual coding | MIT |
| [awesome-claudecode-paper-proofreading](https://github.com/LimHyungTae/awesome-claudecode-paper-proofreading) (Hyungtae Lim) | 06 §2.1 Proofreading workflow | Prompt names and scope are introduced. The prompts are not copied; they are taken from the original repository | MIT |
| [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) (Andrej Karpathy) | 01 §5, §7 | Follows the three layers (sources, wiki, schema) and the log and lint structure | See original |
| [Agentic Context Engineering (ACE)](https://arxiv.org/abs/2510.04618) (Zhang et al., 2025) | 01 §7 | Follows the principle of editing instructions item by item instead of rewriting them whole | Paper |
| [Hamming](https://www.cs.virginia.edu/~robins/YouAndYourResearch.html), [Heilmeier Catechism](https://www.darpa.mil/about/heilmeier-catechism), [Black](https://perceiving-systems.blog/en/news/novelty-in-science), [Lipton & Steinhardt](https://arxiv.org/abs/1807.03341), [J.-B. Huang](https://github.com/jbhuang0604/awesome-tips), [RegNet](https://arxiv.org/abs/2003.13678), [Simple Baselines](https://arxiv.org/abs/1804.06208) | 02 §2 Seven-step method derivation | Used as the basis of each step and arranged into a procedure | See originals |
| [ConvNeXt](https://arxiv.org/abs/2201.03545), [DINOv2](https://arxiv.org/abs/2304.07193), [MAE](https://arxiv.org/abs/2111.06377), [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook), [Karpathy, "A Recipe for Training Neural Networks"](https://karpathy.github.io/2019/04/25/recipe/), [Detectron2](https://github.com/facebookresearch/detectron2), [MMSegmentation](https://github.com/open-mmlab/mmsegmentation) | 03 §7 Development practices | Each practice is mapped to its section and source in 03 §7 | See originals |
| [Sandve et al. 2013](https://doi.org/10.1371/journal.pcbi.1003285), [Wilson et al. 2017](https://doi.org/10.1371/journal.pcbi.1005510), [Sculley et al. 2015](https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems), [Anthropic, Building effective agents (2024)](https://www.anthropic.com/engineering/building-effective-agents), [Anthropic, How we built our multi-agent research system (2025)](https://www.anthropic.com/engineering/multi-agent-research-system), [Cemri et al. 2025](https://arxiv.org/abs/2503.13657), [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | 05 Operations | Mapped practice by practice in the evidence table at the head of 05; rules added for briefs, permissions, usage caps, raw-data preservation and commit size | See originals |
| [Melis et al. 2018](https://arxiv.org/abs/1707.05589), [Oliver et al. 2018](https://arxiv.org/abs/1804.09170), [Musgrave et al. 2020](https://doi.org/10.1007/978-3-030-58595-2_41), [Henderson et al. 2018](https://arxiv.org/abs/1709.06560), [Bouthillier et al. 2021](https://arxiv.org/abs/2103.03098), [Agarwal et al. 2021](https://arxiv.org/abs/2108.13264), [Dodge et al. 2019](https://doi.org/10.18653/v1/D19-1224), [Kapoor & Narayanan 2023](https://doi.org/10.1016/j.patter.2023.100804), [Nosek et al. 2018](https://doi.org/10.1073/pnas.1708274114), [Pineau et al. 2021](https://jmlr.org/papers/v22/20-303.html) | 03 §4.2, §5; 08 §2; 04 §7 Fair comparison and reproducibility | Recommendations checked in the original papers and summarized as rules; mapped practice by practice in the 03 §5 evidence | See originals |
| [The Craft of Scientific Writing, 4th ed.](https://doi.org/10.1007/978-1-4419-8288-9) (Michael Alley, Springer, 2018) | 04 Scientific writing | Principles of audience and purpose, precision and clarity, avoiding ambiguity, connecting ideas, beginning with the familiar, organization, emphasis and the writing process are summarized in our own words as rules. No text from the book is reproduced | Copyrighted book |
| [Gopen & Swan, "The Science of Scientific Writing"](https://www.americanscientist.org/blog/the-long-view/the-science-of-scientific-writing) (American Scientist, 1990) | 04 Sentence rules (paragraph openers, topic position) | The information-position principle is the basis of the paragraph-opening rule | See original |

No sentence is copied verbatim from these works; they are summarized or rewritten as procedures. For the MIT-licensed works, the original repositories and copyright holders are named above.

## Citation

If you use this skill in your research or reference it in a publication, see [CITATION.cff](CITATION.cff).

```bibtex
@software{saint0721_2026_researchwithai,
  author  = {saint0721},
  title   = {research-with-ai: Using AI Agents as Research Collaborators},
  year    = {2026},
  url     = {https://github.com/saint0721/research-with-ai},
  version = {0.6.0}
}
```

## License

The text of this collection is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Anyone may use, adapt and share it with attribution. The works listed under Acknowledgements follow their own licenses.
