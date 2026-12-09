---
name: research-reporting-and-records
description: "연구자에게 결과 보고와 연구 기록: 측정을 쉬운 말로 설명, 애매한 요청 해석, 결과·결정을 생긴 턴에 기록, AI 출력의 원본 대조, 외부 문서에서 내부 흔적 빼기. 연구자가 \"결과 보고해줘\", \"쉽게 설명해줘\", \"그 숫자가 무슨 뜻이야?\", \"문서화해줘\", \"이 결정 기록해줘\", \"위키 갱신해줘\", \"어디에 적었어?\", \"논문 원문이랑 대조했어?\", \"같은 실수 또 했네\", \"발주처에 낼 보고서로 써줘\", \"이 실험 기록해줘\"라고 하거나 다른 사람이 낀 일을 어떻게 할지 물을 때 씀. Also: 'report the result', 'document this', 'update the wiki'. research-with-ai 방법의 일부이며 분야와 무관함."
license: CC-BY-4.0
compatibility: "번들 스크립트는 Python 3.10+ 표준 라이브러리만 씀. 네트워크 호출 없음"
metadata: {version: "0.6.0", skill-author: saint0721}
---

# 연구 보고와 기록

연구자가 결과를 바로 판단하게 돕고, 결과·결정·정정을 기록해 다음 세션이 같은 상태로 시작하게 함. 결정은 연구자, 제안·측정·원본 대조·기록은 에이전트 몫임.

## 금지

- 실행(실험, 시뮬레이션, 설문 회차, 긴 분석)의 시작·끝을 기록 없이 보고하거나 시각을 짐작하지 않음(references/reporting-to-the-researcher.md, 00 §4.3; references/wiki-and-documents.md, 01 §6.1).
- 고른 것보다 넓은 결정이나 에이전트 해석을 연구자 결정으로 기록하지 않음(references/ai-errors-records.md, 07 §1.3).
- 상태 페이지·위키·노트에 숫자를 옮기지 않고 결과 문서를 인용함(references/wiki-and-documents.md, 01 §5.1, §5.4).
- 결과·결정·경로 변경을 일지에만 적고 끝내지 않음(덜 끝난 일)(references/wiki-and-documents.md, 01 §5.3).
- 기억으로 "논문 X와 가깝다"고 하지 않음(references/reporting-to-the-researcher.md, 00 §2.3 principle 15).
- 기록을 자동 스크립트로 갱신하지 않음(references/wiki-and-documents.md, 01 §5.3).
- 외부 문서에 경로, 변수 이름, 실행·시료·반복 ID, 내부 문서 이름을 넣지 않음(references/external-documents.md, 06 §3).
- 기관·게재처 AI 정책을 확인하기 전에 미공개 원고·데이터를 외부 AI 서비스에 넣지 않음(references/reporting-to-the-researcher.md, 00 §4.5).

## 시작 전에

쓰기 전에 아래를 정하고, 불분명하면 멈추고 한 줄로 물음.

1. **어떤 일인가.** (a) 연구자에게 보고, (b) 기록, (c) 외부 독자용 문서, (d) AI 출력 점검이나 반복된 실수.
2. **분야의 용어.** 분야 프로필(`docs/domain-profile.md`, research-with-ai 스킬로 만듦)이 있으면 그 용어를 씀. 없으면 필요한 용어 2~3개를 물음: 반복(replicate), 결과 측정, 보류 평가(held-out)가 각각 무엇인지.
3. **가리키는 대상.** 번호 붙은 대상(표·그림·결정)은 그 라벨을 찾아 한 줄로 되짚음. 두 대상으로 읽히는 말("메인", "아까 그것")은 후보를 짚어 확인하거나 둘 다 짧게 답하고, "가장 최근 것"으로 짐작하지 않음(references/ai-errors-records.md, 07 §5).
4. **산출물을 누가 만드나.** 요청에 다른 사람(팀원·학생)이 있거나 "어떻게 할까"를 물으면 에이전트 산출물인지 사람에게 줄 지시인지 확인하고, 불분명하면 지시안부터 냄(references/reporting-to-the-researcher.md, 00 §4.3).
5. **선택지 표식.** 목록마다 겹치지 않는 표식(A·B·C 다음 P·Q·R)을 쓰고, 연구자가 "B"만 답하면 고른 안의 이름으로 먼저 되짚음(같은 출처).
6. **기록 위치.** 기본은 `docs/`에 `results/`(측정 하나에 결과 문서 하나), `decisions.md`(결정 일지), `status.md`(상태 페이지). 큰 프로젝트는 `docs/wiki/`나 노트 저장소에 주제 페이지로 된 LLM 위키를 두고 상태 페이지를 색인으로 씀(references/wiki-and-documents.md, 01 §5.1, §6.2).
7. **현재 상태.** 상태 페이지·최근 일지·결정(있으면 주제 페이지)을 읽고, 진행 중인 실행은 그 기록에서 확인하고, 기록 안 된 끝난 결과를 먼저 기록하고, 노트를 쓰기 전 폴더 지침 파일을 읽음(references/reporting-to-the-researcher.md, 00 §4.1; references/wiki-and-documents.md, 01 §5.4).

대상, 산출물 주체, 분야 용어가 정해진 뒤에만 진행함. 템플릿의 제목·열·키·표지·`Researcher:`·`Leader proposal`은 스크립트가 검사하므로 영어로 둠.

## 작업 순서

### 1. 말하기 전에 원본과 대조

- 논문·인용·숫자·시각 판독은 원본으로, 선행·신규성 주장은 그 턴에 확인하고, 조회 못 한 것은 `unverified`로 표시함. 확인할지 묻지 않음(references/reporting-to-the-researcher.md, 00 §2.3 principle 15).
- 숫자는 모두 결과 문서에서, 지금 조건(프로토콜, 표본, 보류 평가)의 것만 가져옴(references/wiki-and-documents.md, 01 §5.1, §6.1).
- 진행 중인 실행은 그 기록(실험 노트, 장비·작업 로그)을 읽고 그렇다고 말하며, 시각은 시계에서 읽음(references/reporting-to-the-researcher.md, 00 §4.3, §5; references/wiki-and-documents.md, 01 §6.1).
- 결과 뒤 바뀐 기준, 이상하게 좋거나 나쁜 결과(채점 경로부터), 자원이 다른 조건 비교는 멈추고 확인함(references/reporting-to-the-researcher.md, 00 §5; references/ai-errors-records.md, 07 §6).

모든 숫자가 출처를 가리키거나 `unverified`일 때만 진행함.

### 2. 결과 문서 쓰기

`assets/result_record_template.md`를 `docs/results/`에 `날짜-주제-종류`로 복사해 채움(예: `assets/example_result_record.md` 설문, `assets/example_result_record_ml.md`)(references/wiki-and-documents.md, 01 §6.2).

- 머리말에 세 줄 되짚기: `what_measured`(어느 조건을 어느 조건과, 어떤 결과 측정으로), `why_measured`(+ `asked_by`, `request_vs_done`, `decision_affected`), `criterion`(+ `criterion_fixed_on`, 숫자보다 먼저)(references/reporting-to-the-researcher.md, 00 §4.3).
- `Result` 표는 값 옆에 기준 조건(reference condition: 대조군, 표준 방법, 바탕 방법) 값, 구간, `n`(반복, 참여자, 현장), `basis`(`measured`·`estimated`), 조건별 `resources`(시간, 재료, 장비·계산)를 두고, 표 아래에 맞추지 않은 것을 밝힘(references/external-documents.md, 04 §1, §3; references/ai-errors-records.md, 07 §1.2; references/fairness-costs.md, 03 §5.2).
- 계산 실험이면: 자원은 forward 수, step 시간, 최대 메모리이며 자동으로 기록함(references/fairness-costs.md, 03 §5.2).
- `verdict`는 adopted·not adopted·on hold·unverified 중 하나이고, 그 뒤 `So what changes`를 씀(references/reporting-to-the-researcher.md, 00 §4.3).

`python3 scripts/check_record.py docs/results/<file>.md`가 종료 코드 0이 될 때까지 진행하지 않음. `R3`(결과 뒤 정한 기준)은 날짜를 고치지 않고 연구자에게 알림.

### 3. 결정을 연구자 원문으로 기록

`docs/decisions.md`가 없으면 `assets/decision_log_template.md`로 만듦(예: `assets/example_decision_log.md`, 세포 배양 실험).

- 결정은 `D<n> (<날짜>): <내용>. Researcher: "<연구자 원문>".`으로 고른 범위만큼만 쓰고, 애매하면 되물음(references/ai-errors-records.md, 07 §1.3; references/reporting-to-the-researcher.md, 00 §2.3 principle 13).
- 에이전트 해석은 번호 없이 `Leader proposal: …`로 쓰며 연구자 확인 전에는 규칙이 아님(references/ai-errors-records.md, 07 §1.3; references/wiki-and-documents.md, 01 §5.2).
- 앞 결정을 뒤집는 결정이면 같은 턴에 기록·메모리·가이드의 옛 문장을 고치거나 지우고 대체 한 줄만 남김(references/ai-errors-records.md, 07 §1.3; references/wiki-and-documents.md, 01 §5.3).
- 노트에서 정정된 결정은 같은 턴에 일지와 상태 페이지에 넣음(references/wiki-and-documents.md, 01 §5.4).

`python3 scripts/check_record.py docs/decisions.md`를 돌림.

### 4. 같은 턴에 상태 페이지(위키를 쓰면 위키도) 갱신

고칠 곳(references/wiki-and-documents.md, 01 §6.1): 사건은 모두 일지, 실행 결과는 결과 문서·상태 페이지도, 예비 실행(pilot; ML의 smoke run)은 결과 문서. 실행 시작은 진행 중 표시, 이해를 바꾼 설명은 쉬운 말 절, 조건 결정(기준 조건, 프로토콜, 표본, 예산)은 통과 기준을 결과 전에 적은 계획 문서. 상태가 바뀌면 상태 페이지를 고침.

- 상태 페이지: `assets/status_page_template.md` 복사(예: `assets/example_status_page.md`). 40줄 안에 지금 한 줄, 다음 할 일, 기록 표, 최근 결정만 둠(references/wiki-and-documents.md, 01 §5.1).
- 갱신은 덧붙이기가 아닌 고쳐 쓰기임: 결과는 판단이 속한 자리에, 요약 줄은 통째로 다시 씀(references/wiki-and-documents.md, 01 §5.3).
- 논의만 한 턴은 연구자가 여는 노트에 남기고 단순 상태 확인은 기록하지 않음(references/reporting-to-the-researcher.md, 00 §2.3 principle 13; references/wiki-and-documents.md, 01 §6.1).
- 논문에 대한 연구자 판단은 같은 턴에 읽기 일지, 이어 논문 원장 줄에 넣음(references/wiki-and-documents.md, 01 §5.5).
- 위키를 쓰면: `assets/topic_page_template.md` 복사(예: `assets/example_topic_page_ml.md`). 현재 상태 항목마다 `[confirmed]`·`[estimated]`·`[unverified]` 표지(신뢰도 점수 없음)와 원천을 붙임. 늦은 실측이 분명히 대체하지 않은 어긋난 원천은 미해결 질문에 둠. 연구자에게는 바뀐 페이지만 알림. `python3 scripts/check_record.py <topic>.md --index docs/status.md`를 돌림. 현재 상태 첫 소절로 상태를 세 문장에 말할 수 있어야 함(references/wiki-and-documents.md, 01 §5.2, §5.3).
- 스크립트로 여러 파일을 고친 뒤 머리말을 모두 확인함(references/wiki-and-documents.md, 01 §6.2).

`python3 scripts/check_record.py docs/status.md`를 돌리고, 바뀐 기록이 모두 종료 코드 0일 때만 진행함.

### 5. 연구자에게 보고 쓰기

`assets/researcher_report_template.md`를 채워 답으로 씀.

- 순서: 결론, 근거와 숫자, 숫자마다 판정을 단 표, 끝에 연구자가 정할 것과 다음 할 일. 정해진 최종 산출물(원고, 제안서) 초안이 다음 할 일 첫째임. 연구자가 이끄는 검토·학습에서는 물은 것만 답함. 짧게, 같은 말 두 번 없이(references/reporting-to-the-researcher.md, 00 §4.3).
- 결론 앞에 매번 세 줄(무엇을, 왜, 판정 기준)을 다시 적고 내부 단계 이름은 풀어 씀(같은 출처).
- 쉬운 말로 쓰고 결정은 내용으로, 번호는 괄호에만 둠(예: "기준은 저용량으로 정함(D3)")(references/reporting-to-the-researcher.md, 00 §4.3; references/wiki-and-documents.md, 01 §6.2).
- 비율은 분모를 낱말로, 좋은 쪽과 비용과 함께 적고, 이름이 닮은 결과 측정은 처음 나올 때 대조함(references/reporting-to-the-researcher.md, 00 §4.3; references/external-documents.md, 04 §3).
- 분야 표준 용어를 쓰고 처음에 정의와 예 하나를 붙이며, 정말 새 이름이면 "(새로 붙인 이름)"으로 밝힘(references/reporting-to-the-researcher.md, 00 §4.3).
- 식은 경우별 표(결과, 비용), 가중한 식, 숫자 예 하나, 가정 순으로 설명함(같은 출처).
- 효과는 크기·구간·표본 수와 조건별 자원을 함께 쓰고 측정과 추정을 나눔(references/external-documents.md, 04 §3; references/fairness-costs.md, 03 §5.2).
- 두 번 설명해도 안 통하면 새 비유 대신 건너뛴 중간 단계 하나를 보임(references/reporting-to-the-researcher.md, 00 §4.3).

### 6. 외부 독자용 문서(일 c일 때만)

- 먼저 정함: 독자와 그의 판단, 장르(회의록 아닌 보고서), 기준 어휘, 절별 분량. 결론 문장부터 확인받음(references/external-documents.md, 06 §3.1).
- `assets/external_report_template.md` 복사. 위키·상태 페이지가 아닌 결과 문서를 근거로, 근거 장부는 본문 밖에, 작업 번호는 내용을 담은 이름으로 씀(references/external-documents.md, 06 §3, §3.1).
- 표현 세기를 근거 세기에 맞추고 아는 오염 요인을 밝힘(references/external-documents.md, 04 §1).

`python3 scripts/lint_external_doc.py <document>.md [--allow TERM]`를 돌려 종료 코드 0이거나 지적이 모두 독자의 용어일 때만 넘김. 이어 읽으며 셈: 회차·출처로 시작하는 문장, 구어 보고, 과업·평가 항목에 대응 없는 결론(references/external-documents.md, 06 §3.1).

### 7. 턴 마무리

- 답 끝에 기록한 곳을 한 줄로 적음(references/reporting-to-the-researcher.md, 00 §2.3 principle 13).
- 마치기 전 변경 목록의 새 문서를 상태 페이지에 반영함(references/wiki-and-documents.md, 01 §5.3).
- 에이전트가 인정한 정정은 일지에 남김(references/ai-errors-records.md, 07 §6).
- 두 번 나온 실수·지시는 기계 판별되면 훅, 아니면 지침·메모리로 옮기되 사례 대신 규칙이 지키는 목적 한 문장으로 씀(references/ai-errors-records.md, 07 §6; references/reporting-to-the-researcher.md, 00 §2.3 principle 14).
- 연구자가 정한 방법은 그 턴에 반영하고 개선 일지에 한 줄 남김. 에이전트의 교훈은 후보로 두고 매듭에서 물음(references/method-improvement.md, 01 §7.2).
- AI를 쓴 작업을 기록함(references/reporting-to-the-researcher.md, 00 §4.5).

## 산출물

- 5단계의 채운 보고: 결론·판정 먼저, 불리한 값과 `unverified` 항목도 밝힘, 불확실성은 구간·표본 수로, 선택지는 표식 붙은 안으로, 다음 할 일, "기록한 곳" 한 줄.

## 참고 문서

참고 문서는 계산 실험을 예로 쓰므로 용어는 분야 프로필로 바꿔 읽음.

| 파일 | 다루는 것 | 읽을 때 |
| --- | --- | --- |
| `references/reporting-to-the-researcher.md` | 세션 시작, 보고 순서, 되짚기, 식·비율·용어, 원칙 13–18, 멈출 신호 | 모든 보고 |
| `references/wiki-and-documents.md` | 위키와 상태 페이지, 노트, 논문 원장, 기록 시점, 형식 | 모든 기록 |
| `references/ai-errors-records.md` | 결과·결정·소통의 오류, 공통 대응 | 결정, 애매한 요청, 반복 |
| `references/fairness-costs.md` | 맞춘 자원, 조건별 비용 | 비교 결과 |
| `references/method-improvement.md` | 방법 문서 교정, 후보 | 새 작업 방식이 정해질 때 |
| `references/external-documents.md` | 외부 문서, 보고서 본문, 고지, 주장 세기, 정량 표현 | 외부 독자용 글 |

## 관련 스킬

- research-with-ai — 방법, 분야 프로필.
- research-topic — 연구 질문, 선행.
- research-experiment-design — 계획, 판정 기준.
- research-execution — 실행과 그 기록.
- research-results-judgment — 판정.
- research-paper-writing — 논문.
- research-reporting-and-records — 이 스킬.
