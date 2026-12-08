# Run record: c2-serum-starvation (cell-viability assay)

## What is run
- computational: no
- condition: c2-serum-starvation
- change: add 24 h serum starvation before drug treatment
- reference_condition: c1-standard-protocol
- settings_diff: serum_starvation_hours
- version: viability protocol v1.3
- settings: /lab/protocols/viability_v1.3.md
- replicate: biological replicate 2 (passage 14, plate P07)
- resource: plate reader R2, booked slot 09:00-11:00
- resource_permitted: yes

## Why it is run
- decision_changed: whether serum starvation joins the standard protocol
- existing_result_check: /lab/ledger/viability_runs.csv searched for serum_starvation_hours=24 at passage 14; none found
- judgment_rule: /lab/plans/c2-judgment-rule.md (dated before plating)

## Checks before the run
- checks_command: n/a
- checks_exit_status: n/a
- checks_passed: 6
- checks_failed: 0
- pilot_passed: yes
- pilot_time: 2026-01-12T16:40
- pilot_notes: starved wells show expected morphology; readout within linear range; vehicle and positive controls normal; 25 min per plate
- estimated_hours: 50

## Start
- command: n/a
- start_time: 2026-01-13T09:15
- start_seen: yes
- pid: n/a
- record_location: /lab/notebook/2026-01-13-c2.md
- output_path: /lab/data/c2-serum-starvation-rep2/
- expected_end: 2026-01-15T11:00
- status: started

## Watching
- watcher_waits_on: n/a
- end_marker: final read of plate P07 entered in the ledger
- time_limit: 56h
- monitor: shared run sheet, one row per plate

## After
- result_document: pending
- stop_reason: none
