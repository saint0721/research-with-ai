# Run record: <조건 이름>

실행 하나(분석, 시뮬레이션, 자료 수집 차수, 긴 분석, 학습 실행)마다 기록 하나를 씀. 모든 칸을 채우고, `none`은 칸 설명이 허락한 곳에만 씀. (computational) 표시 칸은 `computational: no`이면 `n/a`로 둘 수 있음. 칸 이름(`key:`)은 검사 스크립트가 읽으므로 영어 그대로 둠.
검사: `python3 scripts/check_run_record.py <this file>`

## What is run
- computational: <yes/no>
- condition: <사다리 표의 조건 이름>
- change: <기준 조건 대비 바꾼 개입 하나, 쉬운 말로>
- reference_condition: <비교하는 조건; 첫 기준 조건일 때만 `none`>
- settings_diff: <기준 조건과 다른 설정, 쉼표로 구분; reference_condition이 none이 아니면 정확히 하나>
- version: <실행이 따르는 코드 커밋 또는 절차·장비 판>
- settings: <전체 설정 파일 또는 절차 문서 경로>
- replicate: <반복 식별: seed, 생물학적 반복, 시료, 현장, 코더>
- resource: <쓰는 장비, 서버/GPU, 참여자 풀 또는 예산 항목>
- resource_permitted: <yes/no: 이 연구자에게 허락됐고 남이 쓰고 있지 않음>

## Why it is run
- decision_changed: <한 줄: 이 결과가 바꿀 결정>
- existing_result_check: <같은 설정의 결과를 찾은 기록·경로와 찾은 것>
- judgment_rule: <결과 전에 등록한 판정 규칙의 경로 또는 한 줄>

## Checks before the run
- checks_command: <(computational) 자체 종료 상태를 읽은 명령; 출력을 자르는 파이프 아님>
- checks_exit_status: <(computational) 정수>
- checks_passed: <통과한 확인 수>
- checks_failed: <실패한 확인 수>
- pilot_passed: <yes/no>
- pilot_time: <예비 실행이 끝난 ISO 시각, 예: 2026-01-05T10:20>
- pilot_notes: <개입이 효과를 냄; 측정이 작동함; 무너짐 없음; 단위당 시간과 자원>
- estimated_hours: <예비 실행 시간으로 낸 예상 소요 시간>

## Start
- command: <(computational) 분리해 띄운 정확한 명령>
- start_time: <실제 시작 기록의 ISO 시각>
- start_seen: <yes/no: 실제 시작 기록(로그 줄, 실험 노트 항목, 첫 응답)을 읽음>
- pid: <(computational) 띄울 때 저장한 프로세스 번호>
- record_location: <진행이 적히는 로그, 실험 노트 또는 수집 시트>
- output_path: <새 출력 위치; 등록된 결과 위치는 쓰지 않음>
- expected_end: <ISO 시각>
- status: <planned / started / finished / failed / stopped>

## Watching
- watcher_waits_on: <(computational) pid>
- end_marker: <이 실행만 낼 수 있는 기록>
- time_limit: <예상 시간에 여유를 더한 상한, 예: 9h>
- monitor: <연구자가 진행을 보는 한 곳>

## After
- result_document: <경로, 도는 동안은 `pending`>
- stop_reason: <실패·중단한 실행의 이유; 아니면 `none`>
