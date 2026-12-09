# Worker brief: <작업 이름>

자기완결: 필요한 값을 다른 지시서나 문서에서 찾게 하지 않음.
`##` 제목, `Label:` 이름, 과학 코드 네 줄과 단계 이름은 검사 스크립트가 읽으므로 영어 그대로 두고, 내용은 한국어로 씀.
검사: `python3 scripts/check_worker_brief.py <this file>`

## Goal and boundaries
- Goal: <질문 하나, 결과물 하나>
- Output format: <파일과 인계 기록>
- Tools and sources: <쓸 도구와 출처>
- Do not cross: <범위 밖 파일, 폴더, 행동>

## Scientific coding
- Fail loudly: 크게 실패함.
- No hidden defaults: 결과를 바꾸는 숨은 기본값을 두지 않음.
- Record reproducibility: 재현성을 기록함.
- Preserve verified code: 검증된 코드를 보존함.

## Paths, resources, tools
- Working folder: <절대 경로>
- Where it runs and writes: <절대 경로>
- Resources: <실제로 확인한(checked) 양, 예: GPU 1장 80 GB, nvidia-smi로 확인; 장비 2시간 예약, 예약 시트에서 확인>
- Settings / protocol: <절대 경로>

## Comparison model
- <기본은 채택된 기준 조건; 다른 조건이면 무엇이고 왜인지>

## Steps
1. Write: <파일 범위> 안에 코드, 분석 스크립트, 절차 또는 설정과 그 확인을 씀.
2. Verify: 확인을 돌리고 줄인 출력이 아니라 확인 자체의 종료 상태(exit status)와 통과·실패 수(pass/fail counts)를 읽음.
3. Run: 작업을 스크립트 하나로 띄움(실행 -> 채점 -> 측정 -> 끝 표시); 계산 실험이면 분리해 띄움.
4. Confirm start: 첫 진행 기록이나 프로세스를 읽어 시작을 확인함.
5. Write the handoff and mark the task completed. (인계 기록을 남기고 작업을 완료로 표시함)

## Long runs
- 시작을 확인한 직후 인계하고, 첫 진행 지점이나 끝까지 기다리지 않음.

## Environment
- 접속·인증·네트워크·VPN 설정, 시스템 설치, 다른 실험의 파일, 열린 앱을 바꾸지 않음.
- 서버나 외부 자원에 닿지 않으면 고치려 하지 않고 멈춰서 보고함.

## Questions
- 질문 창을 띄우지 않음. 모르면 안전한 기본값을 쓰고 인계 기록에 적음.

## Permissions
- Allowed: <이 작업에 필요한 도구만>
- Not allowed: 메시지 보내기, 삭제, push(리더나 연구자가 함).
- 띄운 뒤 결함을 찾으면: 자기가 띄운 프로세스만 멈추고, 실행 폴더는 실패로 표시해 남기며, 결함과 고친 내용을 인계 기록에 적음. 다시 띄우지 않음.

## Handoff
- 실행 위치, PID, 시작 시각(start time), 예상 끝(expected end), 확인할 지점(smoke, 접기 판정, 끝).
