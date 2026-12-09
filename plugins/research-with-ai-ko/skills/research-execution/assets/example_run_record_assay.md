# Run record: c2-serum-starvation (세포 생존율 분석)

## What is run
- computational: no
- condition: c2-serum-starvation
- change: 약물 처리 전 24시간 혈청 결핍을 더함
- reference_condition: c1-standard-protocol
- settings_diff: serum_starvation_hours
- version: viability protocol v1.3
- settings: /lab/protocols/viability_v1.3.md
- replicate: 생물학적 반복 2 (계대 14, 플레이트 P07)
- resource: 플레이트 리더 R2, 예약 시간 09:00-11:00
- resource_permitted: yes

## Why it is run
- decision_changed: 혈청 결핍을 표준 절차에 넣을지
- existing_result_check: /lab/ledger/viability_runs.csv에서 계대 14의 serum_starvation_hours=24를 찾음; 없음
- judgment_rule: /lab/plans/c2-judgment-rule.md (플레이트 준비 전 날짜)

## Checks before the run
- checks_command: n/a
- checks_exit_status: n/a
- checks_passed: 6
- checks_failed: 0
- pilot_passed: yes
- pilot_time: 2026-01-12T16:40
- pilot_notes: 결핍 웰의 형태가 예상대로임; 판독값이 선형 범위 안; 용매 대조군과 양성 대조군 정상; 플레이트당 25분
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
- end_marker: 플레이트 P07의 마지막 판독이 원장에 입력됨
- time_limit: 56h
- monitor: 공유 실행 시트, 플레이트당 한 줄

## After
- result_document: pending
- stop_reason: none
