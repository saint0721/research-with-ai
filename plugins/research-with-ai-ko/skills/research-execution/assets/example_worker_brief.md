# Worker brief: 경계 손실 모듈과 그 시험 (기계학습 예)

자기완결: 필요한 값을 다른 지시서나 문서에서 찾게 하지 않음.

## Goal and boundaries
- Goal: 경계 가중 손실을 스위치 하나 달린 모듈 파일 하나와 그 시험으로 더하고, r3 조건을 seed 42로 띄움.
- Output format: 모듈 파일, 시험 파일, 설정 파일 하나, 인계 기록.
- Tools and sources: 아래 저장소, 그 시험 실행기, 실행 스크립트 scripts/run_train.sh.
- Do not cross: 모듈 등록 외에 핵심 학습 루프를 고치지 않음; 다른 조건의 설정이나 출력 폴더를 건드리지 않음.

## Scientific coding
- Fail loudly: 크게 실패함.
- No hidden defaults: 결과를 바꾸는 숨은 기본값을 두지 않음.
- Record reproducibility: 재현성을 기록함.
- Preserve verified code: 검증된 코드를 보존함.

## Paths, resources, tools
- Working folder: /home/user/project
- Where it runs and writes: server-a, /home/user/runs
- Resources: 1 GPU (gpu1), 80 GB, checked with nvidia-smi on 2026-01-05 (2026-01-05 nvidia-smi로 확인)
- Settings / protocol: 기준 조건 /home/user/runs/configs/r2_ema_teacher.yaml

## Comparison model
- The adopted reference condition r2-ema-teacher, seed 42. (채택된 기준 조건)

## Steps
1. Write: /home/user/project/modules/boundary_loss.py, /home/user/project/tests/modules/test_boundary_loss.py, /home/user/runs/configs/r3_boundary_loss.yaml(기준 조건과 키 하나만 다름)을 씀.
2. Verify: server-a에서 전체 시험을 돌리고, 줄인 출력이 아니라 시험 자체의 종료 상태(exit status)와 통과·실패 수(pass/fail counts)를 읽음. 확인: 끄면 기준 경로와 같음; 새 파라미터가 1 step 뒤 바뀜; 새 항의 기울기가 0이 아님; 교사에 기울기가 닿지 않음; 설정이 키 하나만 다름.
3. Run: setsid nohup으로 분리해 띄움; 스크립트 하나가 smoke, 학습, 채점, 측정을 돌리고 끝 표시 RUN_END r3-boundary-loss-s42를 씀.
4. Confirm start: 첫 학습 로그 줄을 읽음.
5. Write the handoff and mark the task completed.

## Long runs
- 시작을 확인한 직후 인계하고, 첫 진행 지점이나 끝까지 기다리지 않음.

## Environment
- 접속·인증·네트워크·VPN 설정, 시스템 설치, 다른 실험의 파일, 열린 앱을 바꾸지 않음.
- 서버나 외부 자원에 닿지 않으면 고치려 하지 않고 멈춰서 보고함.

## Questions
- 질문 창을 띄우지 않음. 모르면 안전한 기본값을 쓰고 인계 기록에 적음.

## Permissions
- Allowed: 위 세 파일 편집, gpu1에서 시험과 실행 스크립트 실행.
- Not allowed: 메시지 보내기, 삭제, push(리더나 연구자가 함).
- 띄운 뒤 결함을 찾으면: 자기가 띄운 프로세스만 멈추고, 실행 폴더는 실패로 표시해 남기며, 결함과 고친 내용을 인계 기록에 적음. 다시 띄우지 않음.

## Handoff
- 실행 위치, PID, 시작 시각(start time), 예상 끝(expected end), 확인할 지점(smoke, 접기 판정, 끝).
