# research-with-ai

Agent skills that teach Claude to work as a research collaborator in any field (computational, laboratory, field, survey or data-analysis research), across the whole research cycle: choosing a topic and checking prior work, setting decision rules before results, designing studies and interventions, keeping runs reproducible and comparisons fair, running and monitoring experiments, judging results against run-to-run variability, and reviewing manuscripts.

AI agents are trained to produce a plausible answer quickly. Research needs the opposite habits: check every answer against the original source, leave decisions to the researcher, fix the judging rules before the results, change one thing at a time, and record failures as carefully as successes. This skill encodes those habits.

## Skills

The plugin has seven self-contained skills, one per research stage. Each skill folder carries everything it needs, in the layout of the [K-Dense scientific skills](https://github.com/K-Dense-AI/claude-scientific-skills):

- `SKILL.md`: what never to do, what to confirm before starting, a numbered workflow whose rules sit inside steps and gates, the output to hand back, and which reference to read when.
- `references/`: only the method sections that stage needs.
- `assets/`: templates the workflow tells the agent to copy and fill, with filled examples.
- `scripts/`: deterministic checkers for the filled templates and documents, with unit tests.

| Skill | Use when | Checkers |
| --- | --- | --- |
| `research-with-ai` | Starting, planning or resuming a research project as a whole; stage transitions and direction changes; project instructions; method improvement | research-flow record, improvement candidates |
| `research-topic` | Choosing a topic, research question and decision rules, prior-work search, gaps and novelty, reopening closed directions | research-question card, paper ledger |
| `research-experiment-design` | Designing interventions and measurements, the design document before running, fair comparison and reproducibility, baselines, premise measurements | design document |
| `research-execution` | Running experiments, assays, simulations, analyses and data-collection waves: pilots, launching and monitoring long jobs, worker briefs; code, servers and GPUs when the work is computational | worker brief, run record |
| `research-results-judgment` | Judging a condition and choosing the next one, adoption thresholds, outcome-measure changes after results, cherry-picking, replicates, noise | ladder table, verdict report |
| `research-paper-writing` | Manuscript writing and revision, claims, figures, tables and citations, split reporting, mock review, AI-use disclosure | claim–evidence matrix, manuscript linter |
| `research-reporting-and-records` | Reporting to the researcher in plain language, recording results and decisions, wiki pages, external reports | wiki page and result record, external-document linter |

## Any field: the domain profile

The skills use generic terms (condition, intervention, replicate, run-to-run variability, pilot, run, held-out evaluation, reference condition) and give the machine-learning term only as an example. At project start, `research-with-ai` fills `assets/domain_profile.md` with the researcher, mapping each term to the field's own (a replicate may be a seed, a plate, a participant sample or a site) and recording the field's norms for replication, pre-registration and reporting; the project keeps it as `docs/domain-profile.md` and every skill reads it first. Rules that apply only to computational work are marked "If the work is computational". Records default to a plain `docs/` folder; an LLM wiki or note vault is optional.

## Where the method lives

`method/00–08` hold the full method documents, written with computational experiments as the worked example. Each skill's `references/` is generated from them by `scripts/build_skill_references.py` according to `method/skill-map.json`; edit `method/`, then run the script (`--check` reports stale files). Do not edit generated references by hand.

## What it runs and sends

The skills are Markdown plus small Python 3 standard-library scripts. The scripts only read the files given as arguments and print findings; they make no network or model calls and write nothing. The plugin's hook is described in the repository README. Some rules tell Claude to read files in your repository or to check sources on the web when you ask for research work; Claude does that with its normal tools and permissions.

## More

Installation for Codex, global-instruction setup, request patterns, acknowledgements and citation: https://github.com/saint0721/research-with-ai

License: CC BY 4.0.
