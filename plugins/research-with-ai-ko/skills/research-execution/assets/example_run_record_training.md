# Run record: r3-boundary-loss (기계학습 학습 실행)

## What is run
- computational: yes
- condition: r3-boundary-loss
- change: 학생 헤드에 경계 가중 손실 항을 더함
- reference_condition: r2-ema-teacher
- settings_diff: modules.boundary_loss.enabled
- version: 4f2c9a1
- settings: /home/user/runs/configs/r3_boundary_loss.yaml
- replicate: seed 42
- resource: server-a:gpu1
- resource_permitted: yes

## Why it is run
- decision_changed: 경계 손실을 다음 기준 조건으로 채택할지
- existing_result_check: /home/user/runs/outputs/에서 modules.boundary_loss.enabled=true seed 42를 찾음; 결과 없음
- judgment_rule: /home/user/project/docs/plans/r3-judgment-rule.md (띄우기 전 커밋)

## Checks before the run
- checks_command: python -m pytest tests/ -q; echo "exit=$?"
- checks_exit_status: 0
- checks_passed: 48
- checks_failed: 0
- pilot_passed: yes
- pilot_time: 2026-01-05T10:20
- pilot_notes: 경계 가중치가 1 step 뒤 초기값을 떠남; 새 손실 기울기 노름이 CE의 0.8배; 클래스 비율 정상; 0.41 s/step; 최대 21 GB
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
