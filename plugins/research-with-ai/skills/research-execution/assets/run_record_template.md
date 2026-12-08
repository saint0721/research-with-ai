# Run record: <condition name>

One record per run (assay, simulation, data-collection wave, long analysis, training run). Fill every field; write `none` only where the field says it is allowed. Fields marked (computational) may be `n/a` when `computational: no`.
Check with: `python3 scripts/check_run_record.py <this file>`

## What is run
- computational: <yes/no>
- condition: <condition name in the ladder table>
- change: <the one intervention changed against the reference condition, in plain words>
- reference_condition: <condition compared with; `none` only for the first reference>
- settings_diff: <settings that differ from the reference condition, comma-separated; exactly one unless reference_condition is none>
- version: <code commit or protocol/instrument version the run follows>
- settings: <path to the full configuration file or protocol document>
- replicate: <replicate identity: seed, biological replicate, sample, site, coder>
- resource: <instrument, server/GPU, participant pool or budget line used>
- resource_permitted: <yes/no: allowed for this researcher and not in use by others>

## Why it is run
- decision_changed: <one line: which decision this result would change>
- existing_result_check: <records or paths checked for a result with the same setting, and what was found>
- judgment_rule: <path or one line of the judgment rule registered before results>

## Checks before the run
- checks_command: <(computational) command whose own exit status was read, not a trimmed pipe>
- checks_exit_status: <(computational) integer>
- checks_passed: <count of checks passed>
- checks_failed: <count of checks failed>
- pilot_passed: <yes/no>
- pilot_time: <ISO time the pilot finished, e.g. 2026-01-05T10:20>
- pilot_notes: <intervention took effect; measurement works; nothing collapsed; time and resources per unit>
- estimated_hours: <expected duration from the pilot timing>

## Start
- command: <(computational) exact detached launch command>
- start_time: <ISO time of the actual start record>
- start_seen: <yes/no: the actual start record (log line, notebook entry, first response) was read>
- pid: <(computational) process ID saved at launch>
- record_location: <log, lab notebook or collection sheet where progress is written>
- output_path: <new output location; never an existing registered result>
- expected_end: <ISO time>
- status: <planned / started / finished / failed / stopped>

## Watching
- watcher_waits_on: <(computational) pid>
- end_marker: <record only this run can produce>
- time_limit: <expected duration plus margin, e.g. 9h>
- monitor: <the one place the researcher follows progress>

## After
- result_document: <path, or `pending` while running>
- stop_reason: <for failed or stopped runs; `none` otherwise>
