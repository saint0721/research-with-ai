---
name: research-execution
description: "연구 작업 실행: 실험·분석(assay)·시뮬레이션·분석 계획·자료 수집 차수·긴 작업(코드와 계산은 그중 하나). 실행이 필요한지부터 판단, 개입이 실제로 적용됐는지 확인, 위험에 맞춘 예비 실행(pilot), 실행 시작과 시작 확인, 시간 상한을 둔 감시, AI 워커 지시서, 실행 중 측정, 결과가 있는 실행을 다시 돌리지 않기를 다룸. 연구자가 \"실험 돌려줘\", \"예비 실행 먼저 할까\", \"시험 삼아 한 번 돌려봐\", \"설문 차수 시작하자\", \"분석 계획대로 돌려줘\", \"모듈 구현해줘\", \"동등한지 확인해줘\", \"smoke 돌려봐\", \"학습 시작해\", \"서버에 띄워줘\", \"아직 돌고 있어?\", \"실행 지켜봐줘\", \"워커에게 맡겨\", \"작업 지시서 써줘\", \"기준 조건 다시 돌려\", \"새 기록으로 다시 해봐\", \"확실하게 한 번 더 돌려\"라고 할 때 씀. Also: 'run the experiment', 'start training', 'launch it on the server', 'write a task brief'. research-with-ai 방법의 일부이며 분야와 무관함."
license: CC-BY-4.0
compatibility: "번들 스크립트는 Python 3.10+ 표준 라이브러리만 씀; 네트워크 호출 없음"
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# 연구 실행

승인된 설계를 확인된 절차, 예비 실행(pilot), 시작한 실행(run: 분석, 시뮬레이션, 자료 수집 차수, 긴 분석, 학습), 그 감시와 기록까지 가져감. 설계·방향·비용 큰 일은 연구자가 정하고, 에이전트는 준비·확인·시작·측정·기록을 하며 모든 판단은 연구자에게 돌려줌.

## 금지

- 같은 결과를 두 번 얻지 않음: 끝난 실행을 반복하지 않고, 이미 결과가 있는 설정을 다시 돌리지 않음(references/principles-runs.md, §2.2 principle 10; references/in-training-measurement.md, §8.3).
- 줄인 출력이나 요약으로 확인 결과를 판정하지 않음(references/code-and-development-order.md, §6.3).
- 실행의 실제 시작 기록을 보기 전에 "시작함"이라고 보고하지 않음(references/operations-workers-servers.md, §3.1).
- 남이 쓰는 자원을 쓰지 않음. 개인 정보·비밀 값을 명령·요청·출력·기록에 넣지 않음(references/operations-workers-servers.md, §3.2, §5).
- 긴 sleep 한 번이나 시간 상한 없는 감시로 기다리지 않음(references/operations-workers-servers.md, §2 item 7, §4).
- 등록된 결과를 덮어쓰지 않음(references/ai-errors-runs.md, §2).
- 계산 실험이면: 돌고 있는 실행이 읽는 코드를 건드리지 않고, 이름 패턴으로 프로세스를 죽이지 않으며, 네트워크·VPN 설정을 바꾸지 않음(references/code-and-development-order.md, §6.4; references/operations-workers-servers.md, §3.1, §5).

## 시작 전에

아래 중 하나라도 없으면 멈추고 물음.

1. **분야 용어.** 프로젝트에 `docs/domain-profile.md`가 있으면 읽고 그 분야 용어를 씀. 없으면 이 작업에 필요한 용어 2~3개를 연구자에게 물음: 반복(replicate, ML에서는 seed)이 무엇인지, 결과 측정이 무엇인지, 무엇을 보류 평가(held-out)로 두는지.
2. **설계 승인**을 연구자가 함. 설계 밖 변경(새 방향, 값 조정, 고칠 길)은 연구자가 정함(references/code-and-development-order.md, §7.1).
3. **조건 하나, 변경 하나.** 조건(사다리 한 줄), 그 기준 조건(reference condition, ML에서는 baseline), 개입 하나를 적음. 묶인 변경은 조건 여럿으로 나눔(references/principles-runs.md, §2.2 principle 6; references/code-and-development-order.md, §7.1).
4. **판정 규칙을 결과 전에 등록**하고 재현성을 고정함: 절차 판, 환경, 데이터, 설정, 반복 식별(references/principles-runs.md, §2.2 principles 5, 9).
5. **승인 범위.** 준비·확인·예비 실행, 예비 실행 성공 뒤 본 실행은 에이전트 몫임. 반복 추가, 길거나 유료인 실행, 다중 에이전트 도구, push는 승인이 필요함. 반복 추가를 제안하거나 대기열에 넣지 않음(references/principles-runs.md, §2.4; references/code-and-development-order.md, §7.1).
6. **허락된 자원**(장비, 예산, 참여자 풀; ML에서는 GPU)과 시간대(references/operations-workers-servers.md, §3.2).

승인이 필요한데 연구자가 자리를 비웠으면 진행하지 않고 무엇을 기다리는지 기록함(references/principles-runs.md, §2.4).

## 작업 순서

### 1. 실행이 필요한지부터 판단
- 결과가 바꿀 결정을 한 줄로 적음. 같은 설정의 결과가 있는지 경로나 원장 항목까지 확인함. 바꿀 결정이 없거나 결과가 있으면 돌리지 않음(references/principles-runs.md, §2.2 principle 10; references/ai-errors-runs.md, §2).
- 끝난 실행에서 빠진 값은 저장해 둔 것(시료, 기록; ML에서는 체크포인트)으로 재고, 실행을 다시 하지 않음. 새 기록 장치는 앞으로 돌릴 실행에만 켬(references/in-training-measurement.md, §8.3).
- `assets/run_record_template.md`를 복사해 `computational`, `condition`, `change`, `reference_condition`, `decision_changed`, `existing_result_check`, `judgment_rule`을 채움.
- 관문: `decision_changed`가 실제 결정을 적고 `existing_result_check`가 무엇을 찾았는지 적기 전에는 넘어가지 않음.

### 2. 누가 할지 정함
- 짧은 일은 리더가 직접 함. AI 워커는 연구자가 요청했거나 그렇게 일하기로 정했을 때만, 따로 떼어 낼 결과물이 있는 일에만 씀(references/operations-workers-servers.md, §1, §1.1; references/principles-runs.md, §4.4).
- 워커에게는 `assets/worker_brief_template.md`를 복사해 다른 문서 없이 일할 수 있게 채움(절대 경로, 실제로 확인한 자원, 비교 조건, 환경 제한, 권한, "크게 실패함, 숨은 기본값 금지, 재현성 기록, 검증된 코드 보존" 네 줄). 끝은 "인계 기록을 남기고 작업을 완료로 표시"로 맺음. 워커의 일은 작성 → 검증 → 실행 → 시작 확인 → 반납에서 끝남(references/operations-workers-servers.md, §1.1, §1.2; references/code-and-development-order.md, §6.1).
- `python3 scripts/check_worker_brief.py <brief.md>`를 돌림. 관문: 종료 코드 0이고 끝까지 기다리라는 지시가 없을 때만 워커를 띄움.
- 띄운 뒤 워커가 실제로 하는 일을 들여다보고, 결과물을 설계와 한 줄씩 대조함. 확인·예비 실행·본 실행은 리더가 돌리고, 확인이 겨냥한 성질을 실제로 가르는지 봄(references/operations-workers-servers.md, §1.3).

### 3. 절차 준비
- 공통 부분은 조건끼리 같게 두고 개입만 다르게 함. 크게 실패함: 결과를 바꾸는 대체값·숨은 기본값을 두지 않음. 검증된 절차는 요청 없이 구조를 바꾸지 않음(references/code-and-development-order.md, §6.1).
- 개입의 기제 측정을 함께 만듦. 측정은 기록만 하고 결과를 바꾸지 않음(references/in-training-measurement.md, §8.1).
- **계산 실험이면:**
  - 모듈 하나 = 파일 하나 + 스위치 하나. 핵심 코드는 모듈 이름을 모르고 정해 둔 훅 자리만 부름(references/code-and-development-order.md, §6.2).
  - 기능을 옮기거나 공용 파일로 뺄 때는 바꾸기 전 결과를 기준으로, 같은 입력·seed에서 같은 손실·출력이 나오는지 확인한 뒤 다음으로 감(§6.1).
  - 코드는 한 곳에서 쓰고 정해진 한 길로 서버에 보내며, 커밋별 고정 사본으로 돌리고, 돌고 있는 실행이 읽는 코드는 건드리지 않음(§6.4).

### 4. 위험에 맞춘 확인
- 개입이 의도대로 적용됐는지 확인함: 끄면 기준 조건이 재현되고, 바꿀 것을 바꾸고, 닿으면 안 될 곳에 닿지 않고, 설정이 기준 조건과 한 곳만 다름(references/code-and-development-order.md, §6.3).
- 확인의 크기는 위험에 맞춤: 이미 보인 사실은 다시 재지 않음. 표준 절차를 그대로 쓰고 스위치로 막힌 몇 곳만 바꿨으면 바꾼 곳 검토와 짧은 예비 실행으로 하고 따로 본 실행을 두지 않음(§6.3).
- 실제 환경에서 확인 자체의 통과·실패 수로 판정하고, 확인이 틀렸는지 절차가 틀렸는지 기록함(§6.3).
- 본 실행 전에 다른 강한 모델 하나에서 읽기 전용 외부 검토를 한 번 받음. 설계, 절차, 답이 행동을 바꿀 질문 2~4개를 주고, 이쪽 가설을 결론으로 넘기지 않음(§7.1 step ③-1).
- **계산 실험이면:** 설계 식마다 단위 시험 하나. 데이터 누수를 코드로 막음. 새 손실 항은 변수를 끝까지 따라가고 기울기를 시험함(기록에 값이 찍히는 것은 학습에 들어간 증거가 아님). 시험 묶음 자체의 종료 상태를 읽음(`tail`/`grep` 파이프는 종료 상태를 바꿈)(§6.3).
- 실행 기록의 확인 칸을 채움. 관문: 실패 0(계산 실험이면 종료 상태도 0)이 되기 전에는 넘어가지 않음.

### 5. 예비 실행(ML에서는 smoke run)
- `assets/pilot_checklist.md`를 복사해 측정값으로 채움: 개입이 견줄 만한 크기로 효과를 냄, 무너짐 없음, 단위당 시간·자원이 정상(references/code-and-development-order.md, §7.1 step ④). 계산 실험이면 새 파라미터가 움직이고 새 손실의 기울기가 견줄 만한 크기임.
- 단위당 시간을 주요 부분으로 나눠 재고 전체를 적음. 45분이 넘으면 병목과 고친 방법을 적음. 데이터에 따라 갈리는 모든 분기와 실제 출력 단계를 한 번씩 지나게 함(references/operations-workers-servers.md, §2 items 1, 5).
- 관문: 이상이 있으면 원인 찾기 → 수정 → 다시 예비 실행. 모두 정상이면 미리 승인된 범위 안에서 바로 본 실행을 시작함(references/code-and-development-order.md, §7.1 step ⑤).

### 6. 시작과 인계
- 서로의 판정에 의존하지 않는 실행만 함께 띄움(references/code-and-development-order.md, §6.4).
- 실제 시작 기록(로그 줄, 실험 노트 항목, 첫 응답)을 본 뒤에만 "시작함"으로 보고함(references/operations-workers-servers.md, §3.1).
- 시작 칸을 채우고 실행 기록을 설계·결과 문서와 서로 이음(§3.1). `python3 scripts/check_run_record.py <run_record.md>`를 돌림. 관문: 지적을 모두 고친 뒤 인계함.
- 시작 직후 위치, 기록, 출력, 예상 끝을 넘기고 인계함(§2 item 7). 연구자에게 손으로 그릴 한 장짜리 overview를 줌(references/code-and-development-order.md, §7.2).
- **계산 실험이면:** 허락된 GPU에서만 분리해 띄움(`setsid nohup … &`). 바쁜 GPU에 학습을 두 번째로 올리지 않음. 작업은 PID로만 다룸. 약 5%가 지난 뒤 GPU 사용률, 가장 바쁜 코어, 규모 추정을 한 번 확인함(references/operations-workers-servers.md, §2 item 3, §3.1–§3.3; references/code-and-development-order.md, §6.4).

### 7. 시간 상한을 둔 감시
- 시작을 확인하고, 감시할 기록의 위치와 꼴을 지난 실행에서 확인하며, 결과 문자열이 아니라 어떤 끝이든 기다리고, 이번 실행만 내는 끝 표시를 맞추며, 예상 시간에 여유를 더한 상한을 둠(references/operations-workers-servers.md, §4 steps 1–4).
- 상한에 걸리면 기록을 직접 보고 무엇이 늦는지 연구자에게 알림. 실행을 멈추면 감시도 함께 멈춤(§4 steps 4–5). 다시 띄우거나 끝났다고 하기 전에 실행 자체를 확인함(references/ai-errors-runs.md, §5).
- 연구자는 판정과 같은 정의의 값만 보여 주는, 에이전트 없는 모니터 하나로 진행을 봄(references/operations-workers-servers.md, §4).
- 그동안 다음 조건을 준비하고 기록을 정리함. 결론을 내지 않고, 자원이 비었다는 이유로 돌리지 않음. 중간 답은 "중간값"으로 밝힘(references/principles-runs.md, §4.2).
- **계산 실험이면:** 감시는 PID 종료로 기다림(§4 step 3).

### 8. 기록과 마무리
- 모든 측정값을 기계가 읽는 꼴로 덮어쓰지 않고 남김. 실패·중단한 실행도 이유와 함께 남김(references/in-training-measurement.md, §8.2–§8.3).
- `status`와 `result_document` 또는 `stop_reason`을 채우고 실행 기록 검사를 다시 돌림.
- 의도한 파일만 대응 문서와 함께 커밋함. push는 지시가 있을 때만 함(references/operations-workers-servers.md, §6).
- 채택하지 않은 조건을 닫을 때는 그 부분을 치우고 기준 조건이 그대로인지 확인함(references/code-and-development-order.md, §6.5).

## 산출물

- 돌린 것: 조건, 변경 하나, 판, 설정, 반복, 자원, 시작 기록, 출력, 예상 끝, 감시, 실행 기록 경로.
- 측정한 그대로의 확인: 통과·실패 수, 예비 실행 값, 추정 시간 대 실제 시간.
- 불리하거나 이상한 값도 그대로 적음. 이상하게 좋거나 나쁜 점수는 채점 경로부터 확인함(references/ai-errors-runs.md, §2; references/principles-runs.md, §2.2 principle 5).
- 불확실성: 판정 시점 전 값은 "중간값", 끝 표시 없는 실행은 "미확인"(references/principles-runs.md, §4.2, §4.4).
- 연구자에게 남김: 채택, 고칠 길, 값 조정, 반복 추가, push.

## 참고 문서

참고 문서는 계산 실험을 예로 쓰므로, 용어는 분야 프로필로 옮겨 읽음.

| 파일 | 다루는 것 | 읽을 때 |
| --- | --- | --- |
| `references/principles-runs.md` | 원칙 5–12, 승인 범위, 실행 중 할 일 | 돌릴지, 무엇에 승인이 필요한지 정할 때 |
| `references/code-and-development-order.md` | 절차 원칙, 구조, 확인, 정리, 개발 순서 | 준비, 확인, 예비 실행 |
| `references/in-training-measurement.md` | 실행 중 잴 것과 남길 것 | 측정을 더하거나 빠진 값을 채울 때 |
| `references/operations-workers-servers.md` | 워커, 지시서, 긴 작업, 자원, 감시, 보안, 커밋 | 지시서 작성, 시작, 감시, 커밋 |
| `references/ai-errors-runs.md` | 흔한 실행 오류와 신호·대응 | 결과나 실행이 이상할 때 |

## 관련 스킬

- research-with-ai — 방법 전체와 단계.
- research-topic — 주제와 연구 질문.
- research-experiment-design — 설계와 재현성 설정.
- research-execution — 이 스킬.
- research-results-judgment — 끝난 실행의 판정, 다음 조건 고르기.
- research-paper-writing — 원고 쓰기와 점검.
- research-reporting-and-records — 실행의 보고와 기록.
