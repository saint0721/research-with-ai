---
name: research-results-judgment
description: "결과 판정과 다음 조건(사다리 한 줄) 고르기: 결과 전에 고정한 채택 문턱, 실행 간 흔들림과 측정 잡음, 반복을 늘릴 시점, 결과 뒤 결과 측정·평가 규약 바꾸기, 체리피킹의 범위(모든 줄에 대표 반복 하나 대 줄마다 가장 좋은 반복·현장·하위집단), 오르지 않은 변형의 진단, 기대가 아니라 논문 주장에 대 보는 판정. 연구자가 \"결과 확인해봐\", \"올랐어?\", \"왜 안 올랐지\", \"이거 채택할까\", \"효과가 진짜야 잡음이야\", \"반복 몇 번 돌려야 해\", \"seed 하나만 보고해도 돼?\", \"제일 좋은 seed로 하자\", \"이거 체리피킹이야?\", \"지금 지표 바꿔도 돼?\", \"분석 계획엔 X라고 했는데…\", \"검증은 내렸는데 시험은 올랐어\", \"기대보다 나빠\", \"다음은 뭐 하지\"라고 할 때 씀. Also: 'did it improve?', 'is this cherry-picking?', 'what's next?'. research-with-ai 방법의 일부이며 분야와 무관함."
license: CC-BY-4.0
compatibility: "번들 스크립트는 Python 3.10+ 표준 라이브러리만 씀. 네트워크 호출 없음"
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# 연구 결과 판정

끝난 실행(assay, 시뮬레이션, 설문 회차, 분석, 학습 실행)을 판정(채택·보류·되돌림·"가릴 수 없음"), 사다리 표 한 줄, 다음 조건 선택지로 가져감. 결정은 연구자가 함. 에이전트는 질문을 다시 확인하고, 결과 전에 고정한 규칙으로 판정하고, 모든 값을 있는 그대로 보고하고, 줄을 기록함.

## 금지

- 한 줄의 결과를 본 뒤 그 줄에 유리하게 문턱을 바꾸지 않음. 바꾼 문턱은 다음 줄부터 적용함(references/judgment-and-next-row.md, §1.2).
- 한 표 안에서 줄마다·비교 방법마다 다른 반복·현장·하위집단·실행을 골라 섞지 않음. 줄마다 가장 좋은 반복을 고르는 것도 포함함(references/judgment-and-next-row.md, §1.2; references/principles-judgment.md, §2.2 원칙 5).
- 한 반복 차이가 "기준 평균 ± 실행 간 흔들림" 안이면 이득·손실이라 하지 않고 "가릴 수 없음"으로 적음(references/replicates-aggregation-reporting.md, §4.2).
- 개발 중에는 반복을 더 돌리거나 제안하거나 대기열에 넣지 않음: 오른 줄에도, 떨어진 줄을 살리려고도, 흔들림을 미리 재려고도 하지 않음(references/replicates-aggregation-reporting.md, §7.1).
- 오르지 않은 변형을 진단 전에 버리지 않고, 미리 정한 고칠 후보를 자동으로 돌리지 않음(references/judgment-and-next-row.md, §1.1).
- 모든 줄에 같이 거는 변경(결과 측정, 규약, 대표 반복 하나, 표 구성)을 "사후 조작"으로 막지 않음(references/ai-errors-judgment.md, §1.2; references/principles-judgment.md, §2.2 원칙 5).
- 제안 때의 기대 문장이나 초반 흔들림에 대고 판정하지 않음(references/ai-errors-judgment.md, §1.2).

## 시작 전에

아래를 연구자와 확정함. 하나라도 비면 멈추고 물음.

1. **분야 용어.** 프로젝트에 도메인 프로필(`docs/domain-profile.md`, research-with-ai 스킬의 `assets/domain_profile.md`로 만듦)이 있으면 읽고 분야 고유 용어를 씀. 없으면 문턱을 쓰기 전에 반복 하나가 무엇인지, 결과 측정이 무엇인지, 무엇을 보류 평가(held-out)로 두는지 물음.
2. **연구 질문.** 조건이 바뀌었거나, 결과가 정체했거나, 연구자가 문제를 처음부터 다시 재려 하면 질문 문장부터 다시 정함: 질문 후보와 근거를 내고 확인받은 뒤 잼. 실패 측정은 고른 질문의 전제를 시험하며, 측정 결과나 마침 있는 파일이 질문을 고르지 않음(references/problem-to-method.md, §2.1 ① 단계와 끝 문단; references/principles-judgment.md, §2.1 원칙 1).
3. **등록된 판정 규칙.** 이 줄의 사전 등록(분석 계획)을 찾음: 결과 측정, 평가 데이터, 문턱, 실행 간 흔들림, 반복, 집계 규칙. 없는데 결과가 나왔으면 그렇게 말함. 줄은 기록할 수 있으나 지금 쓴 규칙으로 채택하지는 않음(references/judgment-and-next-row.md, §1.2).
4. **기록.** 일지·결정·기각 목록과 앞 줄들을 닫은 조건(기준 조건, 데이터 분할, 반복, 규칙)을 확인함(references/principles-judgment.md, §2.1 원칙 4).
5. **판정이 바꿀 것.** 한 줄로 적음. 바뀔 결정이 없거나 같은 결과가 이미 있으면 새로 돌리지 않음(references/principles-judgment.md, §2.2 원칙 10).

1~3이 정해지기 전에는 진행하지 않음.

## 작업 순서

### 1. 질문을 다시 적고 줄을 모음

- 판정 보고서(`assets/verdict_report_template.md` 복사) 맨 위에 확정된 질문과 이 줄이 시험하는 논문 주장을 적음.
- 모음: 이 줄의 변경 하나(개입), 부모 줄, 반복, 결과 값, 기준 흔들림, 불리한 것까지 다른 모든 점수.
- 기록은 references/replicates-aggregation-reporting.md, §8.4의 질문으로 읽음.

### 2. 규칙이 결과 전에 고정됐는지 확인

- 앞으로의 줄에 규칙이 없으면 `assets/judging_rule_template.md`를 복사해 결과 전에 연구자와 채움(references/judgment-and-next-row.md, §1.2).
- 관문: 규칙의 `registered_at`이 줄의 `result_seen_at`보다 앞서야 함. 줄의 일부 결과를 본 뒤 문턱을 바꿨으면 그 사실과 원래 기준으로도 통과하는지 적고, 변경은 다음 줄부터 적용함(references/judgment-and-next-row.md, §1.2).
- 몫의 비율로 정한 판정선은 넘을 수 있어야 함(1 ÷ 기준 몫 ≥ 선)(references/judgment-and-next-row.md, §1.2).

### 3. 사다리 표에 줄을 기록

- `assets/ladder_table_template.csv`를 복사하거나 이어 씀. 한 줄 = 한 변경이며, 묶인 변경은 줄로 나눔(references/replicates-aggregation-reporting.md, §7.1; references/principles-judgment.md, §2.2 원칙 6).
- 위 줄과 같은 반복 묶음을 씀(ML에서는 같은 seed). 고정한 조건을 반복을 늘려 다시 돌리면 별도 `rerun` 줄임(references/replicates-aggregation-reporting.md, §4.2, §7.1).
- `reported_replicate`: 결과 뒤 고른 대표 반복 하나로 싣는다면 모든 줄에 같은 것을 쓰고 밝힘. 평균 ± SD를 더할지는 연구자가 정함. 줄마다 가장 좋은 반복·현장·하위집단은 체리피킹임(references/judgment-and-next-row.md, §1.2).
- 채택하지 않은 줄도 표에 그대로 남김(references/judgment-and-next-row.md, §1.3).
- `python3 scripts/check_ladder.py <ladder.csv>` 실행(옛 `seeds`/`reported_seed` 열 허용). exit 0이 되거나 지적마다 연구자에게 설명하고 `notes`에 적기 전에는 진행하지 않음.

### 4. 등록된 결과 측정으로 판정

- **개발, 한 반복:** 위 줄과 비교하되 기준 조건을 반복해 잰 실행 간 흔들림에 대 봄. "기준 평균 ± 흔들림" 밖이면 규칙대로 채택·되돌림, 안이면 "가릴 수 없음". 쓴 흔들림 값을 적음(references/replicates-aggregation-reporting.md, §4.2; references/judgment-and-next-row.md, §1.2).
- **최종 채택, 여러 반복:** 더하는 개입은 짝 구간 하한 > 0이고 차이 ≥ 한 반복 흔들림의 2배, 빼는 줄은 하한 > 미리 정한 −여유. 하한이 0을 넘지 않은 결과는 "1-seed result"(한 반복 결과)로 표기함(references/judgment-and-next-row.md, §1.2). 짝 구간은 표와 같은 집계로 평가 단위(장면·참가자·구획…)에 bootstrap하고 단위와 반복 수를 적음(references/replicates-aggregation-reporting.md, §5.6).
- **평가 데이터끼리 어긋남**(한 번 돌린 줄에서 검증은 내림, 보류 평가는 오름): 등록한 측정으로만 판정하고, 다음 줄의 측정은 그 결과 전에 새로 못 박음(references/judgment-and-next-row.md, §1.2).
- **무엇에 대 보나:** 기대 문장이 아니라 논문의 실제 주장, 설정의 기저 비율, 비교 기준(가장 나은 고정 정책). 실행이 안정된 뒤 정해 둔 판정 시점에서 모든 판정 측정으로 보고, 단위(퍼센트포인트 대 상대)를 적음(references/ai-errors-judgment.md, §1.2).
- 새 짝 구간이 0을 포함하면 주장을 낮추고, 이전 주장과 어긋나면 철회함(references/judgment-and-next-row.md, §1.2).

### 5. 오르지 않은 변형의 진단

관문: "되돌림"이나 방향 닫기 전에 아래 순서로 진단함(references/judgment-and-next-row.md, §1.1; references/principles-judgment.md, §2.2 원칙 7).

1. 구현 점검: 개입이 설계대로 전달됐는가(규약 준수, 처치 적용, 문항 노출, 코드 경로 통과). 계산 실험이면: 스위치를 끄면 앞 줄과 같고, 새 항이 기울기에 닿음.
2. 빠진 분야 표준 기법(ML: 정규화, 무게 일정, 새 손실을 다른 손실의 크기에 맞추는 무게).
3. 실행 중 측정과 저장된 중간 상태(ML: 체크포인트) 분석(references/replicates-aggregation-reporting.md, §8.4). 영역의 오류 몫은 바탕 몫과 비교하고, 같은 측정을 기준 조건에도 등록함.

보고서는 1과 2를 한 줄씩 적고 시작함. 고칠 후보를 내되 연구자가 고르기 전에는 돌리지 않음. 구조는 선행 표준값으로 확인하고, 값 조정은 구조가 효과를 보인 뒤에 함.

### 6. 규칙·측정·보고 변경 요청 다루기

- **결과 뒤 결과 측정·평가 규약 바꾸기**는 모든 줄·반복·비교 방법에 같이 걸면 허용함: 지난 판정을 다시 계산하고 기록과 등록 원문을 고쳐 남김. "그렇게 보일 위험"으로 막지 않음(references/principles-judgment.md, §2.2 원칙 5; references/judgment-and-next-row.md, §1.2; references/replicates-aggregation-reporting.md, §5.6).
- **저장된 실행의 재집계**(새 측정·묶음)는 읽기 전용 경로로 허용함. 그 길로 새 실행·재채점·문턱 변경은 하지 않음(references/judgment-and-next-row.md, §2).
- **체리피킹 지적 전에** 목적을 확인함: 좋은 값만 골라 숫자를 만드는가? 아니면 막지 않음(references/ai-errors-judgment.md, §1.2).
- **규칙을 지키자고 할 때**는 그 규칙이 막는 잡음을 잰 숫자(같은 조건 다시 돌리기, 반복 간 흔들림)로 설명함. 결과 전이면 그대로·완화·연구자 판단 채택을 선택지로 줌(references/judgment-and-next-row.md, §1.2).

### 7. 오른 줄의 기제 측정

- 다음 줄 전에 오른 줄과 부모 줄의 저장된 출력으로, 새 실행 없이 겨냥한 문제가 줄었는지 잼: 겨냥한 오류 수, 원인 측정, 층별 값을 처음 쓴 도구·정의로(references/judgment-and-next-row.md, §1.5).
- §1.5 표로 읽고, 후속은 연구자가 정함.

### 8. 다음 줄 선택지와 반복 시점

- 후보는 측정된 실패와 연구자가 그린 overview에서 뽑고, 후보마다 기대 이득·채택 가능성·정보원을 적음(references/judgment-and-next-row.md, §1.3; references/principles-judgment.md, §2.1 원칙 4).
- 한 기준에서 후보 둘이 막히면 남은 여지 표, 셋이면 정보원 지도 먼저, 얹은 줄이 여러 개 실패하면 규칙 표(references/judgment-and-next-row.md, §1.3).
- 전체 실행 없는 사전 측정은 방향을 멈출 때("없음")만 쓰고 진행 근거로 쓰지 않음(references/judgment-and-next-row.md, §1.4).
- 반복 시점 관문: 반복을 늘릴 시점은 연구자가 정함. 기본은 조건 확정 뒤 그 조건과 비교 줄에 함께. 개발 판정을 이미 여러 반복으로 했으면 새 반복 확인을 따로 하지 않음(references/replicates-aggregation-reporting.md, §7.1; references/principles-judgment.md, §2.2 원칙 12).
- 한 축에서 실패가 되풀이되면 references/principles-judgment.md, §3.3의 형태를 제시함.

### 9. 판정 보고서 작성과 기록

- 복사한 `assets/verdict_report_template.md`를 채움: 오르지 않은 줄이면 진단 먼저, 불리한 것까지 모든 점수, 판정과 규칙, 불확실성, 계획 이탈, 누수 점검표, 선택지(references/judgment-and-next-row.md, §1.2, §2).
- `python3 scripts/check_report.py <report.md>` 실행. exit 0이 되거나 지적마다 설명하기 전에는 넘기지 않음.
- 보고서를 결과 문서로 남김. 원고에 무엇을 넣을지는 연구자가 정함(references/judgment-and-next-row.md, §1.2; references/principles-judgment.md, §2.2 원칙 5).

## 산출물

- `check_report.py`를 통과한 판정 보고서와 `check_ladder.py`를 통과한 사다리 줄.
- 불리한 것까지 모든 측정값: 단위, 반복, 쓴 흔들림, 반복이 여럿이면 짝 구간(단위·반복 수).
- 해당하면 "가릴 수 없음" 또는 "한 반복 결과". 측정과 추정을 나눔(references/ai-errors-judgment.md, §1.2).
- 사전 등록 계획에서 벗어난 점과 규칙이 결과 전에 고정됐는지.
- 연구자에게 남긴 선택: 고칠 길, 다음 줄, 반복 추가 시점, 측정을 모든 줄에 바꿀지, 원고에 넣을 것. 각각 추천과 이유를 붙이고 한 번에 결정 하나씩(references/principles-judgment.md, §2.1 원칙 2).

## 참고 문서

참고 문서는 계산 실험을 예로 듦. 용어는 도메인 프로필로 옮겨 읽음.

| 파일 | 다루는 것 | 읽을 때 |
| --- | --- | --- |
| `references/judgment-and-next-row.md` | 진단(§1.1), 채택·체리피킹 범위·여러 반복 문턱·평가 데이터 어긋남(§1.2), 다음 줄(§1.3), 사전 측정(§1.4), 기제(§1.5), 평가 데이터와 라벨(§2) | 모든 판정, 2~9단계 |
| `references/replicates-aggregation-reporting.md` | 기준 흔들림(§4.2), 반복과 집계·짝 구간(§5.6), 보고(§5.7), 개발 순서와 반복 시점(§7.1), 기록 읽기(§8.4) | 1, 3, 4, 5, 8단계 |
| `references/problem-to-method.md` | 문제에서 방법까지 7단계(§2.1), 다시 재기 전 질문 다시 정하기 | 시작 전에 2번 |
| `references/principles-judgment.md` | 누가 정하나(§2.1), 판정 원칙 5~12(§2.2), 방향 전환 형태(§3.3) | 시작 전에, 6·8단계 |
| `references/ai-errors-judgment.md` | 공정성 규칙의 과한 해석을 포함한 결과 해석 오류(§1.2), 데이터 판독 오류(§4) | 4·6단계, 보고 전 |

## 관련 스킬

- research-with-ai — 방법 전체와 도메인 프로필.
- research-topic — 연구 질문 고르기와 다시 적기.
- research-experiment-design — 다음 조건과 그 사전 등록 설계.
- research-execution — 결과를 내는 작업의 실행과 감시.
- research-paper-writing — 채택한 결과를 원고의 주장과 표로 옮김.
- research-reporting-and-records — 판정을 쉬운 말로 보고하고 기록함.
