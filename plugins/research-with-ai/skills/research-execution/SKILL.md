---
name: research-execution
description: "Running research work: experiments, assays, simulations, analyses, data-collection waves and long jobs (code and compute are one case). Covers deciding whether a run is needed at all, checking that an intervention is really applied, pilots sized to the risk, starting a run and confirming it started, watchers with time limits, AI worker briefs, measuring during the run, and not re-running what already has results. Use when the researcher says things like 'run the experiment', 'pilot first?', 'run a dry run', 'start the survey wave', 'run the analysis plan', 'implement this module', 'check it is equivalent', 'run a smoke test', 'start training', 'launch it on the server', 'is it still running?', 'watch the run', 'hand this to a worker', 'write a task brief', 'rerun the baseline', 'redo it with the new logging', or 'run it again to be sure'. Part of the research-with-ai method; domain-agnostic."
license: CC-BY-4.0
compatibility: "Python 3.10+ standard library for bundled scripts; no network calls"
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# Research Execution

Take an approved design to a checked procedure, a pilot, a started run (assay, simulation, data-collection wave, long analysis, training), its watcher and its records. The researcher decides design, direction and costly work; the agent prepares, checks, starts, measures and records, and hands every judgment back.

## Never

- Never obtain the same result twice: no repeat of a finished run, no rerun of a setting that already has results (references/principles-runs.md, §2.2 principle 10; references/in-training-measurement.md, §8.3).
- Never judge a check from trimmed output or a summary (references/code-and-development-order.md, §6.3).
- Never report "started" before seeing the run's actual start record (references/operations-workers-servers.md, §3.1).
- Never use resources others are using; never put personal data or secrets in commands, requests, output or records (references/operations-workers-servers.md, §3.2, §5).
- Never wait with one long sleep or a watcher without a time limit (references/operations-workers-servers.md, §2 item 7, §4).
- Never write over a registered result (references/ai-errors-runs.md, §2).
- If the work is computational: never touch code a running run reads, kill processes by name pattern, or change network or VPN settings (references/code-and-development-order.md, §6.4; references/operations-workers-servers.md, §3.1, §5).

## Before you start

Stop and ask if any of these is missing.

1. **Domain terms.** If the project has `docs/domain-profile.md`, read it and use the field's terms. If not, ask the researcher the 2–3 terms this task needs: what is a replicate (ML: seed), what is the outcome measure, what is held out.
2. **Design approved** by the researcher; changes outside it (new direction, value tuning, fixes) are the researcher's call (references/code-and-development-order.md, §7.1).
3. **One condition, one change.** Name the condition, its reference condition (ML: baseline) and the single intervention; split bundled changes into separate conditions (references/principles-runs.md, §2.2 principle 6; references/code-and-development-order.md, §7.1).
4. **Judgment rule registered before results**, and reproducibility fixed: procedure version, environment, data, settings, replicate identity (references/principles-runs.md, §2.2 principles 5, 9).
5. **Approval scope.** Preparation, checks, pilot and the full run after a successful pilot are the agent's; more replicates, long or paid runs, multi-agent tools and push need approval. Do not propose or queue extra replicates (references/principles-runs.md, §2.4; references/code-and-development-order.md, §7.1).
6. **Permitted resources** (instruments, budget, participant pool; ML: GPUs) and time windows (references/operations-workers-servers.md, §3.2).

If approval is needed and the researcher is away, do not proceed; record what is being waited for (references/principles-runs.md, §2.4).

## Workflow

### 1. Decide whether the run is needed at all
- Write in one line which decision the result would change. Check down to the path or ledger entry whether a result with the same setting exists. If no decision changes or the result exists, do not run it (references/principles-runs.md, §2.2 principle 10; references/ai-errors-runs.md, §2).
- A value missing from a finished run is measured from what was saved (samples, records; ML: checkpoints), not by redoing the run. A new recording device is turned on only for runs still to come (references/in-training-measurement.md, §8.3).
- Copy `assets/run_record_template.md`; fill `computational`, `condition`, `change`, `reference_condition`, `decision_changed`, `existing_result_check`, `judgment_rule`.
- Gate: do not proceed until `decision_changed` names a real decision and `existing_result_check` names what was searched.

### 2. Decide who does it
- The leader does short tasks itself. AI workers are used only when the researcher asks or has decided to work that way, and only for work with a separable output (references/operations-workers-servers.md, §1, §1.1; references/principles-runs.md, §4.4).
- For a worker: copy `assets/worker_brief_template.md` and fill it so the worker needs no other document (absolute paths, resources as actually checked, comparison condition, environment limits, permissions, the four lines "fail loudly, no hidden defaults, record reproducibility, preserve verified code"), ending with "write the handoff and mark the task completed". A worker's job ends at write → verify → run → confirm start → hand back (references/operations-workers-servers.md, §1.1, §1.2; references/code-and-development-order.md, §6.1).
- Run `python3 scripts/check_worker_brief.py <brief.md>`. Gate: do not launch the worker until it exits 0 and nothing tells it to wait for the end.
- After launch, look at what the worker actually does; review its output line by line against the design; the leader runs the checks, pilot and full run, and checks that the checks discriminate what they target (references/operations-workers-servers.md, §1.3).

### 3. Prepare the procedure
- Shared parts are identical across conditions; only the intervention differs. Fail loudly: no fallback or hidden default values that change results. Do not restructure verified procedures unasked (references/code-and-development-order.md, §6.1).
- Build the intervention's mechanism measures with it; measurement only records and does not change the outcome (references/in-training-measurement.md, §8.1).
- **If the work is computational:**
  - One module = one file + one switch; core code knows no module names and calls only fixed hook points (references/code-and-development-order.md, §6.2).
  - When moving a feature or extracting a shared file, confirm against the pre-change result that the same inputs and seed give the same losses and outputs before moving on (§6.1).
  - Write code in one place, sync to the server by one fixed path, run from a fixed copy per commit, and do not touch code a running run reads (§6.4).

### 4. Check, sized to the risk
- Check that the intervention is applied as intended: off reproduces the reference condition; it changes what it should; it does not reach where it must not; settings differ from the reference condition in exactly one place (references/code-and-development-order.md, §6.3).
- Size checks to the risk: do not re-measure facts already shown. If a standard procedure is used as is and only a few switch-guarded parts change, review the changed parts and run a short pilot, without a separate full run (§6.3).
- Judge from the check's own pass/fail counts in the real environment; record whether the check or the procedure was wrong (§6.3).
- Before the full run, get one read-only external review from another strong model with the design, the procedure and 2–4 questions that would change what you do; do not hand it your hypothesis as a conclusion (§7.1 step ③-1).
- **If the work is computational:** one unit test per design equation; block data leakage in code; for a new loss term, trace the variable to the end and test its gradients, since a logged value is not evidence it entered training; read the suite's own exit status, as a pipe through `tail`/`grep` replaces it (§6.3).
- Fill the check fields of the run record. Gate: do not proceed until failures are 0 (and the exit status is 0 when computational).

### 5. Pilot (ML: smoke run)
- Copy `assets/pilot_checklist.md` and fill it with measured values: the intervention takes effect on a comparable scale, nothing collapses, time and resources per unit are normal (references/code-and-development-order.md, §7.1 step ④). If computational: new parameters move and the new loss has gradients of comparable magnitude.
- Time it per unit, split into its main parts; give the total; if over 45 minutes, state the bottleneck and fix. Pass every data-dependent branch and the real output step once (references/operations-workers-servers.md, §2 items 1, 5).
- Gate: if anything is abnormal, find the cause → fix → pilot again. If all is normal, start the full run immediately within the pre-approved scope (references/code-and-development-order.md, §7.1 step ⑤).

### 6. Start and hand off
- Start only runs that do not depend on each other's verdict together (references/code-and-development-order.md, §6.4).
- Report "started" only after seeing the actual start record (log line, notebook entry, first responses) (references/operations-workers-servers.md, §3.1).
- Fill the start fields; link the run record with the design and result documents (§3.1). Run `python3 scripts/check_run_record.py <run_record.md>`; gate: fix every finding before handing off.
- Hand off right after the start with location, record, output and expected end (§2 item 7). Give the researcher a one-page overview to draw by hand (references/code-and-development-order.md, §7.2).
- **If the work is computational:** launch detached (`setsid nohup … &`) on permitted GPUs only; no second training job on a busy GPU; handle the job only by PID; after about 5% check GPU use and the busiest core, and the scale estimate, once (references/operations-workers-servers.md, §2 item 3, §3.1–§3.3; references/code-and-development-order.md, §6.4).

### 7. Watch with a time limit
- Confirm the start; confirm the watched record's location and shape on a previous run; wait on any end, not on a result string; match an end marker only this run produces; set a limit of expected time plus margin (references/operations-workers-servers.md, §4 steps 1–4).
- At the limit, look at the records directly and tell the researcher what is late. Stop watchers with their run (§4 steps 4–5). Before restarting or calling it finished, check the run itself (references/ai-errors-runs.md, §5).
- The researcher follows progress in one agent-free monitor showing only values defined as in the judgment (references/operations-workers-servers.md, §4).
- Meanwhile prepare the next condition and tidy records; no conclusions and no runs because resources are idle; interim answers are labelled "interim" (references/principles-runs.md, §4.2).
- **If the work is computational:** the watcher waits on the PID exit (§4 step 3).

### 8. Record and close
- Keep every measured value machine-readable, without overwriting; keep failed or interrupted runs with the reason (references/in-training-measurement.md, §8.2–§8.3).
- Set `status` and `result_document` or `stop_reason`; rerun the run-record check.
- Commit only intended files, with their documents; push only on instruction (references/operations-workers-servers.md, §6).
- When closing a non-adopted condition, remove its parts and confirm the reference condition is unchanged (references/code-and-development-order.md, §6.5).

## Output

- What was run: condition, one change, version, settings, replicate, resource, start record, output, expected end, watcher; the run-record path.
- Checks as measured: pass/fail counts, pilot values, estimated versus actual time.
- Unfavourable or odd values stated plainly; for oddly good or bad scores, check the scoring path first (references/ai-errors-runs.md, §2; references/principles-runs.md, §2.2 principle 5).
- Uncertainty: values before the judgment point are "interim"; a run without an end marker is "unverified" (references/principles-runs.md, §4.2, §4.4).
- Left to the researcher: adoption, fixes, value tuning, extra replicates, push.

## References

The references use computational experiments as the worked example; map their terms through the domain profile.

| File | Covers | Read when |
| --- | --- | --- |
| `references/principles-runs.md` | Principles 5–12, approval scope, conduct during a run | Deciding whether to run or what needs approval |
| `references/code-and-development-order.md` | Procedure principles, structure, checks, cleanup, development order | Preparing, checking, piloting |
| `references/in-training-measurement.md` | What to measure and record during a run | Adding measures, filling missing values |
| `references/operations-workers-servers.md` | Workers, briefs, long jobs, resources, watchers, security, commits | Briefing, starting, watching, committing |
| `references/ai-errors-runs.md` | Typical run errors with signals and responses | When a result or run looks odd |

## Related skills

- research-with-ai — the full method and its stages.
- research-topic — the topic and research question.
- research-experiment-design — the design and reproducibility setup.
- research-execution — this skill.
- research-results-judgment — judging finished runs, choosing the next condition.
- research-paper-writing — writing and checking the manuscript.
- research-reporting-and-records — reporting and recording runs.
