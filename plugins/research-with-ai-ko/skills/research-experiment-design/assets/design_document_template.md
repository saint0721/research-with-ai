# 설계 문서: <조건 또는 개입 이름>

- Status: <draft | under review | read by researcher>
- Date: <YYYY-MM-DD>
- Consecutive blocked candidates: <이 바탕에서 연달아 막힌 후보 수, 없으면 0>

<!-- 모든 절을 둠. 해당하지 않는 절은 지우지 않고 "Not applicable — <이유>"로 적음.
     절 제목의 영어 부분, `- 항목명:`의 영어 항목명, 표 머리의 영어 낱말, 그리고 값 중
     `yes`, `none`, `measured`, `close`, `necessary condition`, `read by researcher`는 점검기가 읽으므로 그대로 둠.
     괄호 안 한국어와 값은 자유롭게 씀. 분야 용어(분야 프로필)를 쓰고, ML 대응어는 대괄호에 둠. 점검:
     python3 scripts/check_design_doc.py <이 파일> [--before-code] -->

## 0. Premise measurement results (전제 측정 결과)
- 통과하면 해 볼 만함(necessary condition, 필요조건). 해결 여부는 본 실행 결과로만 앎. 실패하면 이 안을 접음.
- Reachable error share: <개입이 닿을 수 있는 오류·실패의 몫, 예: 0.20>
- Gain if all fixed: <닿는 오류를 다 고쳤을 때 결과 측정의 이득>
- Ceiling: <몫 x 이득>
- Adoption threshold: <채택할 만한 가장 작은 이득>
- Ceiling decision: <measure | close without measuring>
- Criteria fixed on: <YYYY-MM-DD>
- Result table: <가르는 정도, 쓰는 지점에서 고쳐지는 수와 망가지는 수, 결과 변화, 층별 값>
- Judgment: <없다(absent, 이 꼴을 닫음) | 있다(present, 본 실행 자격일 뿐)>

## 1. Constraints to keep (지킬 제약)
- <쓰지 않을 입력이나 재료, 금지 기법, 공정성 조건>

## 2. Research question and problem (연구 질문과 문제)
- Research question: <한 문장>
- Confirmed by researcher: <YYYY-MM-DD, 원문 그대로>
- Measured failure: <무엇을 쟀고 현재 방법이 어디서 실패하는가>
- Goal: <이 설계가 줄이려는 것>

## 3. Candidates and decision (후보와 결정)
1. <후보: 실패 지점 -> 원인 하나 -> 가장 작은 개입; 어느 데이터·단위의 어떤 목표를 바꾸는가; 막는 측정; 닫힌 방향과의 겹침; 기대 이득(추정, 근거); 채택 가능성; 역할; 비용>
2. <후보>
- Recommendation: <후보 하나와 이유>

## 4. What is borrowed (빌려오는 것)
- <출처 논문·프로토콜·코드; 원문 식이나 절차; 표준값>

| 항목 Item | 원문 Original | 우리 Ours | 그대로/바꿈 Keep or change | 논문 표기 How the paper states it |
| --- | --- | --- | --- | --- |
| <투여량 / 문구 / 무게 / 문턱 / 단계> | <> | <> | <> | <> |

## 5. Equations or mechanism (식 또는 기제)
- <한 장에 들어가는 식이나 인과 기제, 기호·단계마다 설명>

## 6. Mechanism path (기제 경로)
- <개입이 결과 측정까지 어떻게 닿는가 [ML: 어느 손실이 어느 파라미터에 닿는가]>

## 7. Implementation and switch (구현과 스위치)
- <변경이 사는 곳(프로토콜 단계, 기기 설정, 스크립트, 코드 파일)과 스위치; 스위치를 끄면 기준 경로는 그대로임>

## 8. Hypothesis and rejection condition (가설과 기각 조건)
- Hypothesis: <결과 전에 적음>
- Rejection condition: <가설이 틀렸다는 뜻이 되는 결과>

## 9. Conditions to compare (비교할 조건)

| 조건 Condition | 변경 Change | 바꾼 요인 Factors changed | 반복 Replicates |
| --- | --- | --- | --- |
| C0 | 기준 조건 | none | <반복 목록 [ML: seeds]> |
| C1 | <변경 하나> | <요인 정확히 하나> | <같은 반복 목록> |

## 10. Matched conditions and resources (맞춘 조건과 자원)

| 항목 Key | 값 Value | 맞춤 Matched |
| --- | --- | --- |
| Base (바탕: 재료, 모집단 또는 모델) | <> | yes |
| Split or allocation (분할 또는 배정) | <> | yes |
| Unit size (단위 크기) [ML: batch] | <> | yes |
| Total budget (총 예산) [ML: optimizer updates] | <> | yes |
| Evaluation and outcome measure (평가와 결과 측정) | <> | yes |
| Replicates (반복) [ML: seeds] | <> | yes |

- Not matched: <맞추지 않은 방법 고유 장치와 서로 다른 비용>
- Budget: <새 방법에서 잰(measured) 양 [ML: 실측 epoch당 step x epoch 수]>
- Lower bound: <가장 약한 합리적 조건, 같은 조건에서>
- Reference condition: <현재 기준 방법>
- Upper bound: <도달 가능한 가장 좋은 조건>
- Run-to-run variability: <기준 조건 세 번쯤의 흔들림>

## 11. Reproducibility (재현성)
- Protocol version: <버전 또는 커밋>
- Environment or materials record: <기기, 시약 로트, 소프트웨어 lock 파일>
- Data or sample manifest: <식별자가 붙은 단위·파일·표본 목록>
- Configuration: <전체 설정 기록; 숨은 기본값 없음>
- Randomization: <기록한 seed에서 나온 이름 붙은 난수 흐름이나 배정 절차>
- Reference runs: <실행 수, 평균 ± 흔들림>

## 12. Judging rule (판정 규칙)
- Rule: <결과 측정, 채택 문턱, "기준 평균 ± 흔들림 밖일 때만 다름">
- Fixed on: <YYYY-MM-DD>
- Results first seen: <none | YYYY-MM-DD>

## 13. Benefit and role (이점과 역할)
- <기대 폭(추정), 채택 가능성, 논문에서의 역할>

## 14. Scientific validity review (과학적 타당성 검토)
- <걸린 항목: 가설–개입 연결, 전제 확인, 표적–장치 충돌, 확인 편향, 반증 가능성, 대조, 지름길, 판별성, 변수 분리, 사람 수준 확인>

## 15. Measurement and loss review (측정과 손실 검토)
- <결과를 어떻게 재고 무엇이 그것을 왜곡할 수 있는가; 계산 실험이고 손실이 있으면: 목적, 후보 계열, 맞비교 근거, 추천, 틀린 정답, 무너짐, 평균 함정, 신호가 닿는 곳, 크기, 모르는 것>

## 16. Same-result check and pilot gate (같은 결과 확인과 예비 실행 관문)
- <스위치를 끄면 기준을 재현함; 예비 실행 통과 기준 [ML: smoke run]>

## 17. Difference from past failed conditions (지난 실패 조건과의 차이)
- <닮은 닫힌 조건, 그때 조건, 지금 다른 점>

## 18. Researcher questions (연구자 질문)
- <질문 원문 -> 답 -> 바뀐 점>

## 19. Decision (결정)
- <무엇을 누가 정했는지 원문 그대로; 위임받은 결정이면 그 근거>

## 20. What to do right after passing (통과 뒤 바로 할 일)
- <만들기, 시험, 같은 결과 확인, 예비 실행 기준, 조건, 반복, 일정, 판정 규칙, 자동 채점과 분석>
