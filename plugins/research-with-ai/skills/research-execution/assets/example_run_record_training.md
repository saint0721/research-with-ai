# Run record: r3-boundary-loss (machine-learning training run)

## What is run
- computational: yes
- condition: r3-boundary-loss
- change: add a boundary-weighted loss term on the student head
- reference_condition: r2-ema-teacher
- settings_diff: modules.boundary_loss.enabled
- version: 4f2c9a1
- settings: /home/user/runs/configs/r3_boundary_loss.yaml
- replicate: seed 42
- resource: server-a:gpu1
- resource_permitted: yes

## Why it is run
- decision_changed: whether the boundary loss is adopted as the next reference condition
- existing_result_check: /home/user/runs/outputs/ searched for modules.boundary_loss.enabled=true seed 42; no result found
- judgment_rule: /home/user/project/docs/plans/r3-judgment-rule.md (committed before launch)

## Checks before the run
- checks_command: python -m pytest tests/ -q; echo "exit=$?"
- checks_exit_status: 0
- checks_passed: 48
- checks_failed: 0
- pilot_passed: yes
- pilot_time: 2026-01-05T10:20
- pilot_notes: boundary weights left init after step 1; new-loss grad norm 0.8x of CE; class share normal; 0.41 s/step; peak 21 GB
- estimated_hours: 7.5

## Start
- command: setsid nohup bash scripts/run_train.sh configs/r3_boundary_loss.yaml > logs/r3.log 2>&1 &
- start_time: 2026-01-05T10:31
- start_seen: yes
- pid: 381724
- record_location: /home/user/runs/logs/r3.log
- output_path: /home/user/runs/outputs/r3-boundary-loss-s42/
- expected_end: 2026-01-05T18:05
- status: started

## Watching
- watcher_waits_on: pid
- end_marker: RUN_END r3-boundary-loss-s42
- time_limit: 9h
- monitor: monitor.py r3-boundary-loss-s42 --compare r2-ema-teacher-s42

## After
- result_document: pending
- stop_reason: none
