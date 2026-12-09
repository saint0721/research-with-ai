---
name: research-paper-writing
description: "분야와 무관하게 원고·외부 문서를 쓰고 고치고 점검함: 주장 표현, 구성, 그림·표, 인용, 어느 데이터로 고르고 어느 데이터로 보고할지, 논문에 무엇을 실을지, 모의 심사, 교정, 투고 요건, AI 사용 고지, 외부 독자용 보고서. 연구자가 '논문 고쳐줘', '서론 써줘', '앞선다고 써도 돼?', '이 효과를 유의하다고 해도 되나?', '이 표 고쳐줘', '인용 확인해줘', 'ablation은 검증에서 해 시험에서 해?', '예비 실험을 보고해 확인 표본을 보고해?', '실패한 실행도 논문에 넣어?', '모의 심사 해줘', '교정 봐줘', '투고 요건 확인해줘', 'AI 사용 고지 써줘', '프로젝트 밖 사람에게 방법 설명해줘', '연구비 기관 보고서 써줘'라고 할 때 씀. Also: 'revise the paper', 'run a mock review', 'proofread this', 'write the AI-use disclosure'. research-with-ai 방법의 일부이며 분야와 무관함."
license: CC-BY-4.0
compatibility: "번들 스크립트는 Python 3.10+ 표준 라이브러리만 씀. 네트워크 호출 없음"
metadata: {version: "0.6.0", skill-author: saint0721}
---

# 논문 쓰기

결과를 원고(Word·Markdown·LaTeX, 분야 무관)로 옮기되, 모든 주장이 근거와 맞는지를 기계, 따로 둔 검토 AI, 게재처 기준으로 점검하도록 도움. 무엇을 주장할지는 연구자가 정하고, 에이전트는 제안·측정·점검·기록함.

## 금지

- 짝 구간이 0을 넘지 않으면 "앞선다(outperforms)"를 쓰지 않음(references/writing.md, §1; references/mock-review-and-verification.md, §2).
- 주장을 지키려고 비교를 바꾸지 않음. 주장을 철회함(references/mock-review-and-verification.md, §1).
- 결과가 나쁘다고 데이터셋·장소·표본 묶음을 빼거나, 비교군이 묶음 안에서 지도록 표를 다시 묶지 않음(references/writing.md, §5.2).
- 한 표 안에서 줄마다 다른 반복·장면·실행을 섞거나, 결과를 보고 문턱·데이터 분할을 바꾸지 않음(references/writing.md, §5.2).
- 숫자를 손으로 옮기거나, 서지 항목·인용 구절을 기억으로 채우지 않음(references/mock-review-and-verification.md, §2, §2.1; references/writing.md, §4.4).
- 글을 쓴 AI가 검토하게 하거나, 지적과 수정을 한 번에 하지 않음(references/mock-review-and-verification.md, §2.1).
- 보정하지 않은 모의 심사 점수를 합격 확률로 말하지 않음(references/mock-review-and-verification.md, §1).
- 참고문헌 검사에서 원고 본문을 학술 데이터베이스로 보내지 않음(references/mock-review-and-verification.md, §2).
- 외부 도구가 준 문장을 그대로 붙이지 않음(references/writing.md, §6).
- 아이디어·설계의 공을 AI에, 우리 부품의 공을 선행 연구에 돌리지 않음(references/ai-errors-manuscript.md, §3; references/external-documents-and-disclosure.md, §3.1).
- 소속 기관·게재처의 AI 정책을 확인하기 전에 미공개 원고·데이터를 외부 AI 서비스에 넣지 않음(references/external-documents-and-disclosure.md, §4.5).

## 시작 전에

1. 프로젝트에 분야 프로필(`docs/domain-profile.md`, research-with-ai 스킬로 만듦)이 있으면 읽고 그 분야의 용어를 씀. 없으면 문턱을 적용하기 전에 반복(ML에서는 seed)이 무엇인지, 결과 측정이 무엇인지, 보류 평가(held-out)가 무엇인지 연구자에게 물음.
2. 작업을 정하고(초고, 고쳐 쓰기, 주장 표현, 표·그림, 보고할 데이터, 교정, 모의 심사, 게재처 점검, AI 사용 고지, 외부 독자용 문서) 해당 단계로 감. 주장이나 숫자가 바뀌면 늘 1–2단계를 거침.
3. 원고의 고정 용어와 교정 확정 항목 문서를 읽음. 확정 항목은 다시 고치거나 지적하지 않음(references/writing.md, §4). 없으면 만들자고 제안함.
4. 주 독자와 목적, 목표 게재처와 그 지침을 읽은 날짜, 결과 보고서(모든 숫자의 출처) 위치를 확인함.
5. 연구자가 고를 일이면 멈추고 물음: 구조·서사, 범위(예: 부록 제출), 제목·기여 후보, 주장 철회, 근거가 약한 문장 유지, 대화에서 보인 결과를 원고에 넣기(references/writing.md, §5.2, §6, §7; references/mock-review-and-verification.md, §2.1).

## 작업 순서

### 1. 독자·목적·주장 정하기
- 주 독자 하나, 그 독자가 아는 것, 글이 알리는 글인지 설득하는 글인지 적음(references/writing.md, §1).
- `assets/claim_evidence_matrix.csv`를 복사해 주장마다 한 줄을 채움: 근거 위치, 범위, 측정/추론/추정, 근거 세기에 맞춘 표현(`outperforms`, `comparable`, `may`, `states`). 근거 없는 문장은 넣지 않음. "앞선다"는 기준 조건(reference condition) 대비 짝 구간이 0보다 클 때만 쓰고, 새 결과마다 다시 계산해 못 미치면 "비슷하다"로 낮춤(옛 규칙 1; references/writing.md, §1; references/mock-review-and-verification.md, §2). 예시: `assets/example_claim_evidence_matrix.csv`(ML), `assets/example_claim_evidence_matrix_assay.csv`(세포 실험).
- 결과를 오염시켰다고 아는 요인은 밝힘(references/writing.md, §1).
- `python3 scripts/check_claims.py <matrix.csv>`를 돌림. 종료 코드 0이 되거나 지적마다 연구자와 정리하기 전에는 초고를 쓰지 않음.

### 2. 보고할 데이터와 실을 것 정하기
- 개발 데이터에서 고르고 보류 평가로 보고함(ML: 검증 split 대 공식 시험 split, 그 밖: 예비 실행(pilot) 대 확인 표본). "설계와 구성요소 시험은 개발 데이터, 최종 비교는 보류 평가"라고 쓰고 전체 방법은 둘 다 보임. 이렇게 밝혔으면 개발 데이터의 구성요소 시험(ablation)을 보류 평가가 아니라고 지적하거나 보충으로 내리자고 하지 않음(옛 규칙 2; references/writing.md, §5.1). `check_claims.py`가 `evaluation_set`을 검사함.
- 채택한 개입과 그 구성요소 시험만 실음. 오르지 않은 변형은 내부 기록에만 둠. 결과가 나쁘다고 데이터셋·표본 묶음을 빼거나 비교군이 지도록 표를 다시 묶지 않음(옛 규칙 3; references/writing.md, §5.2; references/external-documents-and-disclosure.md, §2.3 원칙 16).
- 분석에 "결과 뒤", "시험 뒤 추가 분석" 꼬리표를 붙이지 않음. 시점은 등록 문서에만 둠. 저장한 출력의 새 분석은 체리피킹이 아니며, 대표 반복 하나로 모든 줄을 싣는 것은 허용함(옛 규칙 3; references/writing.md, §5.2).
- "하지 않았다"는 문장은 둘로 가름: 한계(일부러 정한 범위나 확인한 약점 → 한계 절) 또는 준비 부족(동결 전에 메우거나 범위를 다시 정하고 기록, status `fill_gap`)(옛 규칙 4; references/writing.md, §5.2).
- 기여의 종류를 정확히 부르고, 그 요소만 다른 구성요소 시험으로 받침(references/writing.md, §5.2).

### 3. 개요와 초고
- 문장이 섞인 개요를 연구자와 맞춤: 문제와 공백 → 질문과 가설 → 방법 → 근거 → 해석 → 한계. 번호 붙인 난제 2–3개를 초록, 그림 1, 서론, 방법, 구성요소 시험, 결론에 되풀이함(references/writing.md, §2, §6).
- 다듬지 않고 끝까지 씀. 문장보다 덩어리를 먼저 고치고, 마무리는 오류 교정만 하며, 초록은 마지막에 씀(references/writing.md, §6).

### 4. 문장·방법·그림·표·인용
- 방법의 부품은 우리 설계로 씀. 선행은 인용하고 차이만 적으며 "X를 따름", "X를 채택함"을 쓰지 않음(옛 규칙 5; references/writing.md, §4.1).
- 문장·식·그림·표·인용 규칙을 적용함(references/writing.md, §3, §4.1–§4.4). 조건은 방법 이름이 아니라 체크 열이나 묶음 머리에 둠(references/writing.md, §4.3; references/ai-errors-manuscript.md, §3).
- 원고의 모든 숫자를 결과 보고서와 대조되는 자리표시(LaTeX 매크로, Word 필드, 연결된 셀)에 넣고, 보고서 값·원고 값과 함께 매트릭스에 적음(옛 규칙 6; references/mock-review-and-verification.md, §2).
- 서지 항목은 출판사 기록을 확인한 뒤에만 넣고 기억으로 채우지 않음(옛 규칙 6; references/writing.md, §4.4).
- 표·그림의 내용이나 구성을 바꾸면 그것을 가리키는 모든 문장과 손으로 적은 번호를 다시 읽음(references/mock-review-and-verification.md, §2.1).

### 5. 기계 점검
- `python3 scripts/lint_manuscript.py <manuscript.docx|.md|.tex> [--known DNA,ANOVA] [--vocab <최신 목록>]`를 돌림. 규칙은 `--help`에 있음. 지적마다 읽을 자리이며, 고치거나 남기는 이유를 기록함(references/writing.md, §4.5).
- `lint_manuscript.py`의 낱말·문장 규칙은 영어 원고 기준임(영어 낱말 패턴, `Figure N.`·`Table N:` 캡션). 한국어 원고에는 같은 규칙을 사람이 읽어 점검함.
- 게재처 공식 템플릿으로 빌드·내보내기함. 오류와 깨진 상호 참조는 0이어야 하고, 쪽수, 절 위치, 결론이 허용 쪽 안에서 끝나는지 확인함(references/mock-review-and-verification.md, §2).
- 표 칸, 체크 표시, 요약 수치는 결과 보고서와 손으로 대조함. 자동 점검이 놓침(references/ai-errors-manuscript.md, §3).
- 주장 매트릭스와 빌드가 통과하기 전에는 교정하지 않음.

### 6. 다른 AI의 교정
- 글을 쓰지 않은 검토 AI를 쓰고, 쓴 쪽의 의도를 알려 주지 않음(옛 규칙 8; references/mock-review-and-verification.md, §2, §2.1).
- 세 가지를 순서대로 돌림: 소스·빌드 검토, 논문 교정, 인용 지지 검사. 인용한 구절을 원문에서 가져오고, 가져오지 못한 것은 `citation_status`에 `UNVERIFIED`로 둠(옛 규칙 6; references/mock-review-and-verification.md, §2.1).
- 지적 받기 → 판정(사실 / 규칙 위반 / 구조 / 취향) → 고치기 → 다시 확인. 고치거나 반박하기 전에 근거를 열어 봄. 고침 / 부분 / 반박 / 결정 대기를 `assets/mock_review_report.md` 사본의 2절에 적고, 같은 검토자에게 재검토받으며, 두 번 나온 지적은 검사로 옮김(references/mock-review-and-verification.md, §2.1).
- 교정은 단계마다 한 번 돌림. 작은 수정 뒤에는 기계 점검만 함(references/mock-review-and-verification.md, §2.1).

### 7. 게재처 점검과 AI 사용 고지
- `assets/venue_checklist.md`를 복사해 채움: 지침 날짜, 심사 축별 자리, 공격점, 투고 요건, 보고 체크리스트, 연구자가 고를 제목·기여 후보(references/writing.md, §7; references/mock-review-and-verification.md, §2).
- 인용한 참고문헌의 환각을 검사하고, 자동 결과는 항목·판정·근거·처리 표에서 하나씩 직접 확인함(references/mock-review-and-verification.md, §2).
- AI 사용 고지는 지침의 문구와 위치대로, 작업 기록을 근거로 AI가 한 일만 씀(코드 작성·실행, 결과 파일로 그림 그리기, 글 다듬기, 숫자 대조, 문헌 검색). 아이디어·연구 설계·그림 배치는 연구자의 것임(옛 규칙 9; references/external-documents-and-disclosure.md, §3.1, §4.5; references/ai-errors-manuscript.md, §3). 미공개 원고·데이터를 외부 AI 서비스에 넣기 전에 기관·게재처 AI 정책을 확인하고, 확인 전에는 진행하지 않음(옛 규칙 9; references/external-documents-and-disclosure.md, §4.5).

### 8. 모의 심사
- 7단계 뒤에 게재처의 실제 양식을 따름: 분야가 다른 심사자 셋과 AC(영역 의장 또는 담당 편집자). 본문만 읽은 1차 심사 → 반박 → 최종 점수 → 메타리뷰를 `assets/mock_review_report.md` 사본에 적음(옛 규칙 7; references/mock-review-and-verification.md, §1).
- 점수는 공개된 실제 심사로 같은 지시문을 보정한 뒤에만 읽고, 아니면 "보정 전"으로 적음. 회차 간 지시문을 고정하고 한 방향 질문을 넣지 않음(references/mock-review-and-verification.md, §1).
- 지적마다 맞음 / 틀림을 판정함. 틀린 지적은 근거로 반박하고 맞는 지적은 연구·원고 항목으로 옮김. 새 비교가 주장을 깨면 그날 주장을 철회함(옛 규칙 7; references/mock-review-and-verification.md, §1).
- 두 단계 목적–과정 정합 점검을 돌리고, 의도한 사슬은 2단계에서만 줌(references/mock-review-and-verification.md, §1).

### 9. 프로젝트 밖 독자용 문서
- 코드 변수, 열 이름, 경로, 실행 이름, 커밋, 반복 ID, 내부 코드명을 쓰지 않고 쉬운 말로 씀. 재현 정보는 내부에 둠. 위키가 아니라 날짜별 카드와 결과 문서로 쓰고, 관측 범위를 밝히며, 변경 이력과 반복 요약을 두지 않음(옛 규칙 10; references/external-documents-and-disclosure.md, §3). 보고서·제안서는 독자·장르·기준 어휘를 먼저 정하고, 결론 문장을 확인받으며, 근거 장부와 작업 번호를 본문 밖에 둠(references/external-documents-and-disclosure.md, §3.1). 약어는 풀어 쓰고(references/writing.md, §7) 초안에 `lint_manuscript.py`를 돌림.

### 10. 기록하고 넘기기
- 구조 점검과 변경은 결과 문서의 원고 교정 절에 기록함(references/writing.md, §2). 매트릭스, 답변 표, 체크리스트는 원고와 함께 둠.

## 산출물

- 고친 원고, 채운 주장 매트릭스, 두 스크립트의 출력(지적 줄, 종료 코드).
- 낮추거나 철회한 주장과 그 구간. 불리한 값도 적음.
- `UNVERIFIED` 항목, 아직 손으로 대조하지 않은 칸, "보정 전" 점수.
- 연구자에게 남긴 선택지와 각각이 약속하는 것.

## 참고 문서

참고 문서는 계산 실험을 예로 듦. 용어는 분야 프로필로 옮겨 읽음.

| 파일 | 다루는 것 | 읽을 때 |
| --- | --- | --- |
| `references/writing.md` | 주장, 구성, 낱말, 문장, 그림, 표, 인용, LLM 문체 버릇, 평가 데이터, 실을 것, 쓰는 과정, 게재처 점검 | 초고, 고쳐 쓰기, 보고할 것 정하기 |
| `references/mock-review-and-verification.md` | 모의 심사, 정합 점검, 기계 점검, 교정, 다듬기 | 검증, 교정, 모의 심사, 투고 |
| `references/external-documents-and-disclosure.md` | 외부 문서, 보고서·제안서 본문, AI 사용 고지, 기록, 미공개 자료 | 외부 독자용 문서, 연구비 기관 보고서, 고지 |
| `references/ai-errors-manuscript.md` | 원고와 표의 오류 신호 | 원고나 표를 넘기기 전 |

## 관련 스킬

- research-with-ai — 방법 전체, 단계, 분야 프로필.
- research-topic — 주장 뒤의 선행 연구와 신규성.
- research-experiment-design — 공격점이 요구하는 연구 등록.
- research-execution — 원고가 보고하는 실행 만들기.
- research-results-judgment — 어떤 결과를 채택할지.
- research-reporting-and-records — 쉬운 말 보고서와 AI 출력 점검.
