---
name: research-experiment-design
description: "실험·개입·분석을 돌리기 전에 설계함: 개입과 측정 후보 제안(ML에서는 모듈·손실), 연구자가 먼저 읽는 설계 문서 작성, 과학적 검토, 본 실행 전 전제 확인, 재현성·조건 맞추기·자원·기준 조건 고정, 덧붙인 개입이 계속 실패할 때의 정보원 지도. 연구자가 '실험 설계하자', '분석 계획 써줘', '예비 실행부터 할까?', '반복은 몇 번?', '이 비교 공정해?', '대조군은 뭘로 하지?', '이 효과 진짜야, 흔들림이야?', '다음 조사 차수 설계하자', '본 실행 전에 확인할 수 있어?', '뭘 얹어도 안 올라', ML에서는 '모듈 추가하자', '손실 뭐 쓰지?', '일단 구현하자', '학습 예산 맞춰줘', 'seed 고정해줘'라고 할 때 씀. Also: 'design the experiment', 'pilot first?', 'is this comparison fair?', 'add a module', 'which loss?'. research-with-ai 방법의 일부이며 분야와 무관함."
license: CC-BY-4.0
compatibility: "번들 스크립트는 Python 3.10+ 표준 라이브러리만 씀; 네트워크 호출 없음"
metadata:
  version: "0.6.0"
  skill-author: saint0721
---

# 연구 실험 설계

정한 방향을, 무엇을 만들거나 돌리기 전에 연구자가 읽은 설계 문서까지 가져감. 전제는 확인하고 재현성은 고정하며 조건과 자원은 맞춤. 결정은 연구자가 하고, 에이전트는 후보 제안·전제 확인·설계 문서 작성·결정 기록을 맡음.

용어: 조건(사다리 한 줄; ML에서는 모델 줄), 개입(ML: 모듈·손실), 결과 측정(ML: 지표), 반복(ML: seed), 반복 간 흔들림, 예비 실행(ML: smoke), 실행(ML: 학습), 기준 조건(ML: baseline).

## 금지

- 설계 문서가 확정되고 연구자가 읽기 전에는 아무것도 만들거나 돌리지 않음. 대화 속 후보 표나 식은 설계 문서가 아님 (references/design-dialogue-and-validity.md, §1, §1.6).
- 본 실행 없는 확인을 후보 고르기·값 정하기·이득 예측에 쓰지 않음. 방향을 멈추는 데만 씀 (references/next-row-and-premeasurement.md, §1.4; references/principles-experiments.md, §2.2 원칙 8).
- 한 조건에 변경을 둘 이상 묶지 않음 (references/principles-experiments.md, §2.2 원칙 6).
- "자원이 비어서"를 후보나 실험의 이유로 쓰지 않음 (references/design-dialogue-and-validity.md, §1.3).
- 결과를 본 뒤 문턱·분할·반복·표본 묶음을 골라 바꾸지 않음. 보류 평가(held-out) 데이터로 값을 고르지 않음 (references/principles-experiments.md, §2.2 원칙 5, §2.4; references/reproducibility-and-fairness.md, §5.6).
- 근거 없는 통과 문턱을 전제 확인 등록에 넣지 않음 (references/ai-errors-design.md, §2).
- 예산을 기준 방법의 문서값으로 정하지 않고, 다른 데이터셋에서 맞춘 값을 비교 방법에 옮기지 않음 (references/reproducibility-and-fairness.md, §5.3–5.4).
- 실행 기록이나 등록한 결과를 덮어쓰지 않음 (§4.1, §4.3).

## 시작 전에

연구자와 아래를 확인함. 하나라도 비면 멈추고 물음.

1. **분야 용어.** 프로젝트에 `docs/domain-profile.md`(research-with-ai 스킬의 `assets/domain_profile.md`로 만든 것)가 있으면 읽고 그 분야 용어를 씀. 없으면 문턱을 적용하기 전에 반복이 무엇인지, 결과 측정이 무엇인지, 무엇을 보류 평가로 두는지 물음.
2. **연구 질문 다시 말하기.** 주제를 한 문장으로 다시 말해 확인받음 (references/design-dialogue-and-validity.md, §1.1–1.2). 결과가 막혔거나 연구자가 문제를 처음부터 다시 재고 싶어 하면, 질문 후보를 근거와 함께 내고 확인받은 뒤 잼. 실패 측정은 고른 질문의 전제를 시험하는 것이므로, 측정값이나 없는 파일이 질문을 고르게 두지 않음 (references/problem-to-method.md, §2.1; references/principles-experiments.md, §2.1 원칙 1).
3. **닫힌 방향.** 일지·결정·기각 목록을 찾아 겹침을 먼저 알림. 닫힌 기록은 그때 조건(바탕·분할·반복·판정 규칙)과 함께 읽고, "실패"와 "한 조건에서 이득이 안 보임"을 가름 (references/principles-experiments.md, §2.1 원칙 4; references/ai-errors-design.md, §1.1).
4. **지킬 제약**(쓰지 않을 입력, 금지 기법, 공정성 조건). 모든 설계 문서 맨 앞에 둠 (references/design-dialogue-and-validity.md, §1.5).
5. **판정 점수와 채택 문턱.** 어떤 결과보다 먼저 고정함 (references/principles-experiments.md, §2.2 원칙 5).
6. **승인 범위.** 초안·코드·시험·예비 실행은 에이전트 몫이고, 설계 확정·판정 규칙·방향 전환·비용 큰 작업(반복 추가, 긴 실행)은 연구자 승인이 필요함. 연구자가 자리를 비웠으면 진행하지 않고 기다리는 것을 기록함 (references/principles-experiments.md, §2.4).

## 작업 순서

### 1. 주제와 바탕 맞추기
- 화두 종류에 맞게 답함: 빌려오기는 원문 식·프로토콜·표준값, 문제는 측정과 원인 후보, 걱정은 위험이 생기는 조건과 막는 장치 (references/design-dialogue-and-validity.md, §1.2).
- 바탕 방법이 지키는 불변(누가 목표를 만들고 어느 부분이 무엇을 하는가)을 논문만이 아니라 실제 코드나 프로토콜에서 읽어 표로 적음 (§1.3; references/ai-errors-design.md, §1.1).
- 바탕을 고정하기 전에 하한·바탕·상한(ML: 라벨만, 바탕 방법, 전체 라벨)을 같은 조건에서 잼. 남은 몫 = 상한 − 바탕, 채운 비율 = (바탕 − 하한) ÷ (상한 − 하한)을 같은 계열 선행과 나란히 둠. 남은 몫이 반복 간 흔들림보다 뚜렷이 크지 않으면 조건부터 다시 잡음 (references/reproducibility-and-fairness.md, §5.5).

### 2. 후보 2~4개 제안
- 후보는 측정된 실패 지점 → 원인 하나 → 그 원인만 겨냥하는 가장 작은 개입으로 만들고, 번호를 붙이고 추천은 이유와 함께 하나만 둠 (references/problem-to-method.md, §2.1; references/design-dialogue-and-validity.md, §1.3).
- 후보마다 어느 데이터의 어떤 목표를 바꾸는지, 막을 수 있는 기존 측정, 닫힌 방향과의 겹침, 선행 대조, 기대 이득(근거 있는 추정), 채택 가능성, 역할, 비용을 적음. 세부 값은 선행 표준값으로 둠 (§1.3; references/ai-errors-design.md, §1.1).
- 관문: 같은 바탕에서 후보가 둘 막히면 바탕의 남은 여지와 겹침을 표로 적고 "후보 바꾸기"와 "바탕 바꾸기"를 연구자에게 냄. 셋 막히면 정보원 지도부터 씀: 남은 오류를 가를 정보가 무엇인지, 후보마다 그 정보원이 이미 시스템에 있는지 새로 들어오는지, 정보원이 답을 아는지 본 실행 없이 확인한 결과. 남은 오류를 고친다는 설계는 첫 줄에 그 정보원과 근거를 적고, 없으면 돌려보냄 (references/next-row-and-premeasurement.md, §1.3).
- 덧붙인 조건이 여러 개 연달아 실패하면 규칙 표(무엇이 점수를 올리고 내리는가)를 뽑고 그 규칙 아래서 설계함 (§1.3).
- 선택은 원문 그대로 기록함. 위임받은 선택은 위임 사실과 근거를 기록함 (references/design-dialogue-and-validity.md, §1.4).

### 3. 전제 확인 (멈출 때만)
- 설계가 확정되고, 전제가 불확실하고, 본 실행이 비쌀 때만 함. 아니면 예비 실행으로 감 (references/next-row-and-premeasurement.md, §1.4).
- 등록 전 관문: 상한 = 닿을 수 있는 오류 몫 × 다 고쳤을 때 이득. 채택 문턱보다 낮으면 측정 없이 닫음. 같은 이유로 세 번 닫히면 공통 벽을 적고, 다음 후보는 그 벽에 먼저 답함 (references/design-dialogue-and-validity.md, §1.6).
- 등록: 기준은 결과 전에 고정하고 근거 없는 문턱은 두지 않음 (references/ai-errors-design.md, §2). 첫 줄은 "통과하면 해 볼 만함(필요조건), 해결 여부는 본 실행 결과로만 앎, 실패하면 이 안을 접음" (references/next-row-and-premeasurement.md, §1.4).
- 크기가 아니라 있다·없다를 읽음: 가르는 정도, 쓰는 지점에서 고쳐지는 수와 망가지는 수와 결과 변화, 층별 값. 순환과 이미 본 라벨의 편향을 따짐. "없다"는 잰 꼴 하나만 닫고 "있다"는 본 실행 자격일 뿐임 (§1.4). 확인마다 결과 문서 하나 (references/design-dialogue-and-validity.md, §1.6).

### 4. 조건, 가설, 판정 규칙
- 조건마다 변경 하나: 직전 조건과 요인 하나만 다르고, 묶인 변경은 조건을 나눔. 순서는 가져오기 → 설계 → 만들기(스위치를 끄면 직전 조건 재현) → 예비 실행 → 본 실행이며, 단계마다 조건을 넘어야 다음으로 감 (references/next-row-and-premeasurement.md, 03 §7.1; references/principles-experiments.md, §2.2 원칙 6).
- 가설과 그것을 기각할 결과를 결과 전에 적음 (references/design-dialogue-and-validity.md, §2 반증 가능성).
- 판정 규칙과 고정 날짜를 어떤 결과보다 먼저 적고, 결과를 처음 본 날짜를 기록함 (references/principles-experiments.md, §2.2 원칙 5).
- 추가 확인이나 재실행 전에 그 결과가 바꿀 결정을 적고, 같은 결과가 이미 없는지 확인함 (원칙 10).

### 5. 재현성 고정
- 프로토콜 버전, 환경 또는 재료, 데이터·표본 목록(manifest), 숨은 기본값 없는 설정을 기록함. 하나라도 다르면 시작을 거부함. 실행 때 바뀌는 것은 반복 ID·장치·실행 이름뿐임 (references/reproducibility-and-fairness.md, §4.1, §4.3).
- 기록한 이름 붙은 난수 흐름으로 무작위화해, 한 변경이 다른 쪽을 뒤섞지 않게 함 (§4.2).
- 기준 조건을 세 번쯤 돌림. "기준 평균 ± 흔들림" 밖일 때만 다르다고 하고, 안이면 "구분할 수 없음" (§4.2).
- 계산 실험이면: 커밋과 lock 파일 고정, 결정적 커널 켜기, 같은 seed로 몇 step 뒤 파라미터가 비트 단위로 같은지 확인 (§4.1–4.2).
- `assets/fairness_checklist.md`를 복사해 A부를 채움.

### 6. 조건과 자원 맞추기
- 비교를 가르는 값(분할, 정답, 노출량, 단위 크기, 일정, 평가, 반복)은 프로토콜 기록 한 곳에만 둠 (references/reproducibility-and-fairness.md, §5.1).
- 방법 고유 장치가 아니라 자원(바탕, 분할, 단위 크기, 총 예산, 평가, 반복)을 맞추고, 맞추지 않은 것을 밝힘 (§5.2).
- 예산은 기준 방법 문서값이 아니라 새 방법의 측정량으로 정함. 계산 실험이면: T = 새 방법의 실측 epoch당 step × epoch 수. 같은 batch에서 기준 방법의 step을 재고, epoch 수와 step 상한을 둘 다 적음 (§5.3).
- 비교 방법은 같은 구현·바탕·조정 절차·시도 횟수, 같은 반복 수, 하나의 집계 규칙을 씀 (§5.4, §5.6). 체크리스트를 마저 채움.

### 7. 설계 문서 쓰기
- `assets/design_document_template.md`를 복사함(예시: `assets/example_design_document.md`는 ML, `assets/example_design_document_survey.md`는 설문 실험). 모든 절을 채움: 맨 앞 전제 결과, 제약, 빌려온 부분과 이식 차이 표, 식이나 기제, 기제 경로, 구현과 스위치, 같은 결과 확인과 예비 실행 관문, 지난 실패 조건과의 차이, 조건, 맞춘 자원, 판정 규칙, 검토, 결정, 통과 뒤 바로 할 일 (references/design-dialogue-and-validity.md, §1.6).
- 초안도 모든 절을 둠. 지우지 않고 "해당 없음"과 이유를 적음. 끝에는 검토 통과 뒤 바로 할 일을 적어 다시 묻지 않고 진행하게 함 (§1.6).
- 본 실행 없는 분석은 짧은 설계 문서를 먼저 씀: 목적, 입력, 측정과 구간, 결과 전 고정한 관문, 바꾸지 않을 것 (§1.6).
- 값은 실제 설정이나 프로토콜에서 옮김 (references/ai-errors-design.md, §2).

### 8. 과학·측정 검토
- 걸린 항목을 기록함: 가설–개입 연결, 전제 확인, 표적–장치 충돌, 확인 편향, 반증 가능성, 대조의 충분성, 지름길, 판별성, 변수 분리, 사람 수준 확인 (references/design-dialogue-and-validity.md, §2).
- 계산 실험이면: 손실은 목적을 한 문장으로 적고, KL·MSE·JS 너머 계열까지 펼치고, 맞비교를 찾고, 하나를 추천하고, 쉬운 말로 답함: 틀린 정답, 무너짐, 평균 함정, 신호가 닿는 곳, 크기, 모르는 것 (§3.1–3.2).

### 9. 점검과 넘기기
- `python3 scripts/check_design_doc.py <design.md>`를 돌림. exit 0이거나 지적마다 설명이 있을 때만 넘김.
- 연구자가 읽기 전에는 아무것도 만들지 않음. 연구자가 말했을 때만 `Status: read by researcher`로 두고 `python3 scripts/check_design_doc.py <design.md> --before-code`를 돌림 (§1.6).
- 결정은 원문 그대로 기록하고 정정은 바로 반영함 (§1.4).

## 산출물

- 설계 문서 경로, 점검기 결과, 쉬운 요약: 질문, 추천 후보, 가설과 기각 조건, 판정 규칙.
- 불리한 사실도 밝힘: 막는 측정, 문턱보다 낮은 상한, 흔들림 안의 남은 몫, 맞추지 않은 것 (references/principles-experiments.md, §2.2 원칙 5; references/reproducibility-and-fairness.md, §5.2).
- 기대 이득은 근거 있는 추정으로 적음. 크기는 본 실행만 확정함 (references/design-dialogue-and-validity.md, §3.2).
- 연구자에게 남긴 선택은 하나씩, 각각 추천과 함께 냄 (references/principles-experiments.md, §2.1 원칙 2).

## 참고 문서

참고 문서는 계산 실험을 예로 씀. 용어는 분야 프로필로 옮겨 읽음.

| 파일 | 다루는 것 | 읽을 때 |
| --- | --- | --- |
| `references/principles-experiments.md` | 결정 역할, 실험 원칙, 승인 범위 | 시작 전 |
| `references/problem-to-method.md` | 문제에서 방법까지 7단계, 질문 다시 정하기 | 시작 전, 2단계 |
| `references/design-dialogue-and-validity.md` | 설계 대화, 후보, 결정, 설계 문서 틀, 과학·손실 검토 | 1–2, 7–8단계 |
| `references/next-row-and-premeasurement.md` | 개발 순서(03 §7.1), 다음 조건, 정보원 지도, 전제 확인 | 2–4단계 |
| `references/reproducibility-and-fairness.md` | 고정할 것, 난수, 실행 기록, 보호 값, 예산, 비교군, 바탕 남은 몫, 집계 | 1, 5–6단계 |
| `references/ai-errors-design.md` | 제안·실험에서 에이전트가 흔히 틀리는 유형 | 제안 전, 결과가 이상할 때 |

## 관련 스킬

- research-with-ai — 방법 전체와 분야 프로필.
- research-topic — 연구 질문, 판정 규칙, 선행연구.
- research-experiment-design — 이 스킬.
- research-execution — 설계를 읽은 뒤 만들기·예비 실행·실행.
- research-results-judgment — 결과가 나온 조건의 판정.
- research-paper-writing — 원고 쓰기와 검토.
- research-reporting-and-records — 결과 문서, 일지, 위키 기록.
