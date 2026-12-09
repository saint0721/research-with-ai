---
name: research-topic
description: "분야와 무관하게 무엇을 연구할지 고르고 틀을 잡는 일: 주제 좁히기, 결과 전에 반증 조건과 판정 규칙을 고정한 연구 질문 쓰기, 선행연구 조사, 공백·신규성 판단, 닫힌 방향을 다시 열지 판단. 연구자가 '연구 주제 정하자', '이 아이디어 새로운가?', '누가 이미 했나?', '선행 확인해줘', '공백 찾아줘', '연구 질문 뭐로 하지?', '판정 기준 정하자', '사전 등록 어떻게 하지?', '분석 계획 써줘', '뭐가 나오면 틀린 거지?', 'X 논문이랑 가까운가?', '신규성 주장할 수 있나?', '전에 해 본 건데 다시 해도 되나?', '그 방향 아직 닫혔나?', '방향 바꿀까?'라고 하거나 게재처 적합성 점검, 주장 문장을 요청할 때 씀. Also: 'is this idea new?', 'check prior work', 'find the gap', 'should we change direction?'. research-with-ai 방법의 일부이며 분야와 무관함."
license: CC-BY-4.0
compatibility: "번들 스크립트는 Python 3.10+ 표준 라이브러리만 씀; 네트워크 호출 없음"
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# 연구 주제·질문·선행연구·신규성

아이디어를 확인받은 연구 질문, 결과 전에 고정한 판정 규칙, 읽은 깊이를 적은 선행 지도, 방어 가능한 주장 문장 하나로 만들거나, 닫힌 방향을 다시 열지 판단함. 계산·실험실·현장·설문·질적 연구에 모두 씀. 결정은 연구자가 하고, 에이전트는 근거 붙은 후보를 내고 원본과 기록을 확인함.

## 금지

- "X 논문과 가깝다"고 하거나 "그런 건 없다"며 제안을 기억으로 기각하지 않음. 원본·기록을 열고 위치를 적음 (references/ai-errors-topic.md, §1.1; references/prior-work-and-novelty.md, §4.2).
- 가장 가까운 선행의 신규성을 초록만 보고 최종 판정하지 않음. 그것은 잠정임 (references/prior-work-and-novelty.md, §4.2).
- DOI나 프리프린트 id로 조회해 원본 페이지와 맞추지 않은 서지 정보를 쓰지 않음 (references/prior-work-and-novelty.md, §4.2).
- 결과를 본 뒤 보류 평가(held-out) 데이터·문턱·프롬프트나 측정 도구·평가 대상·판정(FAIL 포함)을 바꾸지 않고, 기각된 가설을 지키려고 분석을 바꾸지 않음 (references/questions-and-judgment-rules.md, §3).
- 실패 측정이 연구 질문을 정하게 하지 않음. 실패 측정은 고른 질문의 전제를 시험함 (references/topic-and-method-derivation.md, §2.1).
- 점검하지 않은 AI 작성 증명을 결과로 쓰지 않음. 그것은 추측임 (references/ai-errors-topic.md, §1.1).
- 기준 조건(reference condition)·보류 평가 데이터·반복·판정 규칙이 바뀐 방향을 "지금도 닫혔다"고 하지 않음 (references/principles-and-direction-change.md, §2.1 principle 4).
- 연구자의 가치 판단(게재처 신규성 기준, 이전 연구와의 계보, 진로상 다음 단계)을 추천으로 정해 버리지 않음 (references/principles-and-direction-change.md, §2.1 principle 1).

## 시작 전에

1. 요청을 다시 말하고 분류함: 넓은 방향, 주제 좁히기, 방향 재설정, 질문과 판정 규칙, 선행 조사, 신규성, 방향 다시 열기·닫기.
2. 분야 프로파일: 프로젝트에 `docs/domain-profile.md`(research-with-ai 스킬로 만듦)가 있으면 읽고 그 분야 용어를 씀. 없으면 문턱을 쓰기 전에 무엇이 반복(ML에서는 seed)인지, 결과 측정이 무엇인지, 무엇을 보류 평가로 두는지 연구자에게 물음.
3. 일지·결정 기록·기각 목록에서 겹치는 닫힌 방향을 찾고, 각각 그때 조건(기준 조건, 보류 평가 데이터, 반복, 판정 규칙)과 함께 적음 (references/principles-and-direction-change.md, §2.1 principle 4; references/ai-errors-topic.md, §1.1).
4. 연구 성격(어느 분야의 기여인지)과 실제로 쓸 수 있는 데이터를 확인함. 모르면 짐작하지 않고 묻거나 가정으로 밝힘 (references/topic-and-method-derivation.md, §1).
5. 연구자만 할 결정(게재처 기준, 계보, 방향 포기)은 선택지마다 추천과 이유를 붙여 한 번에 하나씩 준비함 (references/principles-and-direction-change.md, §2.1 principles 1-2).
6. 질문 문장이 아직 확인되지 않았는데 요청이 그 위에 측정·조사 작업으로 이어지면 멈추고 물음.

## 작업 순서

### 1. 넓은 방향 질문은 따로 답함
- 연구자가 넓게 고민할 때(새 산업, 패러다임)는 진행 중인 초안과 떼어 넓게 펼치고, 연결은 요청받을 때만 함. 산업 방향마다 그것을 막는 과학적 난제를 적음 (references/topic-and-method-derivation.md, §1).

### 2. 주제 후보를 거름
- "아이디어를 달라"가 아니라 "목표 기준에서 내 설계에 무엇이 빠졌는가"를 물음 (references/topic-and-method-derivation.md, §1).
- 게재처 적합성 기준 몇 개(예: 새 문제, 통제된 평가, 방법과 응용의 결합)를 먼저 연구자와 합의함. 그 뒤 후보마다 세 기준으로 거름: 가진 데이터·자원(장비, 예산, 참여자 풀, 계산)으로 가능한가; 그 기준으로 목표 게재처 논문이 되는가; 라벨 비율 같은 좁은 설정 하나가 아니라 데이터·자원·규모가 늘수록 계속 좋아지는가 (references/topic-and-method-derivation.md, §1).
- 기존 범용 도구가 이미 하는 후보는 뺌(계산 예: 공개 기초모델) (references/topic-and-method-derivation.md, §1).
- 관문: 후보를 새롭다고 하기 전에 연구자 본인과 연구실의 이전 연구를 확인하고 `own_earlier_work_checked`를 기록함 (references/topic-and-method-derivation.md, §1).
- 연구 성격을 통째로 바꾸는 수단은 미루고, 얽힌 연구들의 경계를 프로젝트 지침에 적음 (references/topic-and-method-derivation.md, §1).
- 제안마다 기대 이득·채택 가능성·역할을 적고, 닫힌 방향과 겹치면 밝힘 (references/principles-and-direction-change.md, §2.1 principle 4).

### 3. 측정 전에 질문 문장을 정함
- 방향 재설정, 조건 변경, "문제를 처음부터 다시 재자"면 근거 붙은 질문 후보 2-3개를 내고 확인받은 뒤 측정함. 실패 측정은 확인된 질문의 전제만 시험함 (references/topic-and-method-derivation.md, §2.1).
- 측정된 실패에서 개입을 끌어낼 때는 `assets/method_derivation_worksheet.md`를 복사해 7단계를 순서대로 채움. 설계 공간 탐색은 개입이 기준 조건을 넘은 뒤에만 함 (references/topic-and-method-derivation.md, §2.1). 1단계 Status가 날짜와 함께 "연구자 확인"이 되기 전에는 넘어가지 않음.

### 4. 남은 후보를 정식화함
- 실험·자료 수집·긴 개발 전에 후보마다 한 쪽 안에 가설·예측·기각 조건을 씀. 이론이면 명제·정리로 씀 (references/topic-and-method-derivation.md, §1).
- AI가 쓴 증명은 사람·형식 도구·반례 탐색으로 점검하기 전까지 `proof_status: conjecture`로 둠 (references/ai-errors-topic.md, §1.1).

### 5. 질문 카드를 쓰고 판정 규칙을 고정함
- `assets/research_question_card.md`를 복사해 채움. 질문을 2-4개 축으로 나누고 축마다 틀렸음을 보일 결과(반증 조건)를 적고, 범위 밖을 적음 (references/questions-and-judgment-rules.md, §3).
- 새 과제·벤치마크·코딩 체계면 과제 정의를 채움: 판단 가능한 정답 기준, 라벨 층, 뺀 경우와 이유, 기존 데이터 사용 가능 여부 (references/questions-and-judgment-rules.md, §3).
- 보류 평가 데이터·문턱·프롬프트나 측정 도구·평가 대상·결과 측정을 결과 전에 `## Judging rule`에 `fixed_on`과 함께 고정함. 조건당 표본이 대략 30 미만이면 지금 `claim_scope: case report`로 둠 (references/questions-and-judgment-rules.md, §3).
- 연구자의 승인을 원문 그대로 `approved_sentence`에 적음 (references/questions-and-judgment-rules.md, §3).
- `python3 scripts/check_question_card.py <card>.md`를 돌림. 종료 코드 0(또는 지적마다 수용 근거)과 연구자의 카드 확인 전에는 측정·자료 수집·개입 개발을 시작하지 않음 (references/principles-and-direction-change.md, §3.2).
- 결과 뒤: 판정은 FAIL도 그대로 둠. 표본을 늘린 재측정은 새 카드의 새 계획임. 가설이 기각되면 분석이 아니라 질문을 결과가 보여 주는 쪽으로 바꿈 (references/questions-and-judgment-rules.md, §3; references/principles-and-direction-change.md, §3.3).

### 6. 선행을 조사해 원장에 기록함
- 근거·선행 차이·신규성 위험은 답하기 전에 같은 턴에 원본을 열어 조사함 (references/principles-and-direction-change.md, §2.3 principle 15; references/prior-work-and-novelty.md, §4.2).
- 범위를 넓힘: `paper x element` 커버리지 표, 최근 메커니즘 계열의 포화·공백 지도, 최근 논문이 밝힌 한계, 목표 게재처 논문을 한 틀로 보기, 위협 논문 목록 따로 (references/prior-work-and-novelty.md, §4.1).
- 검색어·검색처·날짜를 적음. `assets/paper_ledger.csv`를 복사(또는 프로젝트 원장을 엶)하고 논문당 한 행: DOI나 프리프린트 id로 조회해 원본 페이지와 맞춘 서지 정보, `reading_depth`, 연구자 확인 전까지 `judged_by: AI` (references/prior-work-and-novelty.md, §4.2 and 01 §5.5).
- 가장 가까운 선행의 관문: 전문의 방법 절과 설정을 읽고, 읽은 절·메커니즘·관련 수치를 기록함. 그 전까지 판단은 잠정임. 계산 실험이면: 공개 코드에서 메커니즘도 확인함 (references/prior-work-and-novelty.md, §4.2).
- 기준 날짜 뒤에 공개된 연구는 `concurrent`로 표시함 (references/prior-work-and-novelty.md, §4.3).
- `python3 scripts/check_paper_ledger.py <ledger>.csv`를 돌리고 지적마다 해결하거나 보고함.

### 7. 신규성을 판정하고 차이를 적음
- 개입(ML에서는 모듈)마다 카드의 Novelty 표에서 `new mechanism`, `new combination of known parts`, `not claimable` 중 하나로 판정함 (references/prior-work-and-novelty.md, §5.1).
- 기여는 기법이 아니라 측정으로 확인된 실패(`measured_failure`) 위에 세움. 기법에서 출발한 제안은 측정된 문제로 되돌림 (references/prior-work-and-novelty.md, §5.1; references/ai-errors-topic.md, §1.1).
- 가장 방어 가능한 `claim_sentence`와 필요한 `controls`를 적음. 주장한 메커니즘이 실제로 일어나는지 재는 측정을 포함함 (references/prior-work-and-novelty.md, §5.1).
- 선행이 같은 재료를 쓰면 차이를 "쓰는가"에서 "어떻게 쓰는가"로 옮기고, 대비해 주장하지 않을 선행을 적음 (references/prior-work-and-novelty.md, §4.3).
- 상당히 겹치는 선행이 나오면 겹침과 남은 차이를 표로 보이고 4단계로 돌아가 멈춤. 포기할지 차이만 주장할지는 연구자가 정함 (references/prior-work-and-novelty.md, §5.1).
- `## Fallback`(개입이 실패하면 무엇을 내는가)을 적음. 기준 조건과는 각 방법 고유 장치가 아니라 자원을 맞춤 (references/prior-work-and-novelty.md, §5.3).

### 8. 방향을 다시 열거나 닫음
- 다시 열 때: 닫힌 기록을 그때 조건과 함께 읽음. "실패"와 "한 조건에서 이득이 안 보임"을 가르고, 막는 잣대가 지금 목표에 맞는지 확인함. 조건이 바뀌었으면 연구자에게 알리고 연구자가 정함 (references/principles-and-direction-change.md, §2.1 principle 4; references/ai-errors-topic.md, §1.1).
- 다른 기준 조건에서 같은 전제를 잰 옛 측정에 걸린 후보는 "막힘"이 아니라 "전제 재확인 필요"임 (references/prior-work-and-novelty.md, §4.2).
- 닫을 때: 끝난 실행(ML에서는 학습한 줄)으로 닫았는지 사전 측정으로 멈췄는지를 측정값·조건과 함께 적고 기각 목록에 넣음. 옮길지는 연구자가 정하고 횟수 규칙으로 막지 않음 (references/principles-and-direction-change.md, §2.2 principle 11, §3.3).
- 그 밖의 방향 전환은 §3.3의 계기-행동 쌍을 따름. 한 축에서 실패가 이어지면 방법을 바꾸기 전에 질문·선행 단계로 돌아감. 단계 이동에는 연구자가 확인한 문서 산출물이 필요함 (references/principles-and-direction-change.md, §3.2, §3.3).

### 9. 돌려주고 기록함
- 결정은 한 번에 하나씩, 선택지마다 추천과 이유를 붙여 냄 (references/principles-and-direction-change.md, §2.1 principle 2).
- 연구자가 논문을 읽고 판단을 알려 주면 같은 턴에: 읽기 일지, id로 조회한 서지, 원장 행을 `researcher`로, AI 조사와 다른 점을 기록함 (references/prior-work-and-novelty.md, 01 §5.5).

## 산출물

- 채운 질문 카드와 점검 출력(통과, 또는 지적과 수용 이유).
- 추가·변경한 원장 행, 점검 출력, 아직 잠정인 가장 가까운 논문.
- 개입별 신규성 표, 주장 문장, 겹침 표(있으면), 실패 시 대안(fallback).
- 불리한 근거를 그대로 밝힘: 위협 논문, 겹치는 닫힌 방향, 소표본 범위, 추정은 추정으로 표시.
- 연구자에게 남긴 결정을 하나씩, 선택지·추천·이유와 함께.

## 참고 문서

참고 문서는 계산 실험을 예로 씀. 용어는 분야 프로파일로 옮겨 읽음.

| 파일 | 다루는 것 | 읽을 때 |
| --- | --- | --- |
| references/topic-and-method-derivation.md | 주제 좁히기(§1), 7단계 도출(§2.1), 좋은 논문의 형태(§2.2) | 1-4단계 |
| references/questions-and-judgment-rules.md | 축, 반증, 범위, 과제 정의, 결과 전 고정 규칙(§3) | 5단계 |
| references/prior-work-and-novelty.md | 범위·확인·차이(§4), 신규성·표적·대안(§5), 논문 원장(01 §5.5) | 6-7, 9단계 |
| references/principles-and-direction-change.md | 결정은 연구자(§2.1), 닫기(§2.2 p.11), 같은 턴 근거(§2.3 p.15), 단계 이동(§3.2), 방향 전환(§3.3) | 시작 전; 5, 6, 8단계 |
| references/ai-errors-topic.md | 제안·기각 오류, 그럴듯한 증명(§1.1) | 제안 전 |

## 관련 스킬

- research-with-ai: 전체 방법, 단계 지도, 분야 프로파일.
- research-experiment-design: 질문을 설계와 공정 비교로 옮김.
- research-execution: 실행(run)·분석·자료 수집의 진행과 감시.
- research-results-judgment: 끝난 조건을 판정하고 다음 조건을 고름.
- research-paper-writing: 원고 작성과 모의 심사.
- research-reporting-and-records: 결정·닫힌 방향·위키 기록.
