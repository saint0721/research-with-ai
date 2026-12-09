# 설계 문서: C1 온라인 설문의 개인화 독려 메시지

설명용 예시일 뿐임(설문 실험): 초대받은 사람을 독려 조건에 무작위 배정하고, 결과 측정은 14일째 완료율, 반복은 서로 독립인 초대 묶음 세 개, 예비 실행은 초대 60명으로 하는 시험 발송임. 숫자는 형식을 보이려고 지어낸 값임.

- Status: read by researcher
- Date: 2026-04-10
- Consecutive blocked candidates: 0

## 0. Premise measurement results (전제 측정 결과)
- 통과하면 해 볼 만함(necessary condition, 필요조건). 해결 여부는 본 실행 결과로만 앎. 실패하면 이 안을 접음.
- Reachable error share: 0.30 (초대를 열었지만 완료하지 않은 사람, 지난 차수 기록에서)
- Gain if all fixed: 20 (그들이 모두 완료했을 때의 완료율 포인트)
- Ceiling: 6
- Adoption threshold: 2
- Ceiling decision: measure (잼)
- Criteria fixed on: 2026-04-03
- Result table: 지난 차수에서 열고 완료하지 않은 사람의 41 %가 후속 문항에 "잊음" 또는 "시간 없음"을 이유로 답함; 연령대별 몫 33 %~48 %; 이유 문항 응답률은 미완료자의 62 %.
- Judgment: 있다(present), 본 실행 자격일 뿐임

## 1. Constraints to keep (지킬 제약)
- 승인한 금액을 넘는 보상 없음; 독려는 두 번까지; 문구는 연구윤리위원회 승인본만 씀.
- 배정은 미리 만든 무작위 목록으로만 함.

## 2. Research question and problem (연구 질문과 문제)
- Research question: 응답자가 끝내지 않은 절을 짚어 주는 독려 메시지가, 설문을 시작한 사람의 완료를 높이는가?
- Confirmed by researcher: 2026-04-02, "네, 질문은 시작한 뒤 이탈하는 것임"
- Measured failure: 지난 차수에서 초대받은 사람의 30 %가 설문을 열고 완료하지 않음.
- Goal: 응답 품질을 낮추지 않고 시작한 사람의 완료를 높임.

## 3. Candidates and decision (후보와 결정)
1. 끝내지 않은 절을 짚는 개인화 독려: 시작한 사람에게 가는 독려 문구를 바꿈; 막는 측정 없음; 닫힌 방향 아님; 기대 이득 약 +3포인트(선행 독려 연구에서 추정); 채택 가능성 중간; 주 조건; 비용 거의 없음.
2. 설문지 줄이기: 모든 초대자의 측정 도구를 바꿈; 결과 측정 자체를 바꾸므로 막힘.
3. 보상 올리기: 모든 초대자의 보상을 바꿈; 승인 금액 제약으로 막힘.
- Recommendation: 후보 1. 측정된 이탈만 겨냥하고 측정 도구를 그대로 두기 때문임.

## 4. What is borrowed (빌려오는 것)
- 독려 시점(3일째와 7일째)은 표준 맞춤형 설계(tailored design) 일정에서 가져옴.

| 항목 Item | 원문 Original | 우리 Ours | 그대로/바꿈 Keep or change | 논문 표기 How the paper states it |
| --- | --- | --- | --- | --- |
| 독려 날짜 | 3일, 7일 | 3일, 7일 | 그대로 | "표준 일정" |
| 문구 | 일반 문구 | 끝내지 않은 절을 짚음 | 바꿈 | 이 개입 |

## 5. Equations or mechanism (식 또는 기제)
- 기제: 끝내지 않은 절을 짚어 주면 남은 수고가 작게 느껴져 시작한 사람이 더 많이 돌아옴.

## 6. Mechanism path (기제 경로)
- 독려 문구 -> 설문 링크로 돌아옴 -> 완료; 독려마다 뒤따른 링크 클릭으로 기록함.

## 7. Implementation and switch (구현과 스위치)
- 설문 플랫폼의 독려 템플릿에 끝내지 않은 절 변수를 둠; 스위치 `reminder.personalised`; 스위치를 끄면 일반 문구가 그대로 나감.

## 8. Hypothesis and rejection condition (가설과 기각 조건)
- Hypothesis: 개인화 독려가 시작한 사람의 14일째 완료를 높임.
- Rejection condition: 완료율 차이가 기준 평균 ± 반복 간 흔들림 안에 있거나, 독려 뒤 돌아오는 클릭이 늘지 않음.

## 9. Conditions to compare (비교할 조건)

| 조건 Condition | 변경 Change | 바꾼 요인 Factors changed | 반복 Replicates |
| --- | --- | --- | --- |
| C0 | 기준 조건(일반 독려) | none | 묶음 A,B,C |
| C1 | 개인화 독려 | 독려 문구 | 묶음 A,B,C |

## 10. Matched conditions and resources (맞춘 조건과 자원)

| 항목 Key | 값 Value | 맞춤 Matched |
| --- | --- | --- |
| Base population and instrument (바탕 모집단과 도구) | 같은 표집틀, 같은 설문지 | yes |
| Split or allocation (배정) | 무작위 목록, 묶음마다 1:1 | yes |
| Unit size (단위 크기) | 묶음마다 조건당 초대 400명 | yes |
| Total budget (총 예산) | 14일 동안 독려 두 번 | yes |
| Evaluation and outcome measure (평가와 결과 측정) | 14일째 완료율, 같은 부호화 규칙 | yes |
| Replicates (반복) | 묶음 A,B,C | yes |

- Not matched: 독려 문구(개입 자체); 개인화 독려는 준비가 약 2시간 더 들며 기록함.
- Budget: 독려 두 번, 새 조건의 예비 실행 준비·발송 기록에서 잰 값(measured)
- Lower bound: 31.0 (독려 없음, 지난 차수)
- Reference condition: 38.0 (일반 독려)
- Upper bound: 52.0 (전화 후속, 지난 차수에서 도달한 최선)
- Run-to-run variability: 1.5 (일반 조건의 묶음 세 개 사이 흔들림)

## 11. Reproducibility (재현성)
- Protocol version: 프로토콜 v1.2, 2026-04-05 등록
- Environment or materials record: 설문 플랫폼 버전과 독려 템플릿을 내보내 둠
- Data or sample manifest: 식별자와 묶음 표지가 붙은 초대자 목록, 해시 처리
- Configuration: 플랫폼 설정 내보내기; 비워 둔 기본 독려 설정 없음
- Randomization: 초대 전에 기록한 seed로 만든 배정 목록
- Reference runs: 묶음 3개, 38.0 ± 1.5

## 12. Judging rule (판정 규칙)
- Rule: 같은 묶음에서 묶음 평균 완료율이 C0보다 반복 간 흔들림(1.5)을 넘게 높으면 C1을 채택함.
- Fixed on: 2026-04-05
- Results first seen: none

## 13. Benefit and role (이점과 역할)
- 기대 폭 약 +3포인트(추정), 채택 가능성 중간, 방법 노트의 주 발견.

## 14. Scientific validity review (과학적 타당성 검토)
- 변수 분리: C1은 C0와 문구만 다름. 지름길: 문항을 건너뛰어 완료가 오를 수 있으므로 문항 무응답을 품질 측정으로 봄.
- 판별성: 시작한 사람만 독려를 받으므로 시작하지 않은 사람이 차이를 묽히지 않음.

## 15. Measurement and loss review (측정과 손실 검토)
- 완료는 플랫폼의 완료 표지로 두 조건에 같은 규칙으로 부호화함; 손실은 없음(계산 실험 아님).

## 16. Same-result check and pilot gate (같은 결과 확인과 예비 실행 관문)
- 스위치를 끄면 플랫폼이 일반 문구를 바이트 단위로 같게 보냄; 예비 실행: 초대 60명, 두 템플릿 모두 발송, 변수 채워짐, 발송 오류 없음.

## 17. Difference from past failed conditions (지난 실패 조건과의 차이)
- 앞서 독려 시점을 바꾼 조건(2일째와 5일째)은 묶음 하나에서 이득이 없었음; 이 조건은 시점을 그대로 두고 문구만 바꿈.

## 18. Researcher questions (연구자 질문)
- "끝내지 않은 절이 둘이면?" -> 첫 번째 절을 짚음; 템플릿에 기록함.

## 19. Decision (결정)
- 2026-04-10, 연구자: "후보 1로 가고, 예비 실행이 통과하면 묶음 발송 시작."

## 20. What to do right after passing (통과 뒤 바로 할 일)
- 예비 실행을 돌린 뒤 미리 만든 배정으로 묶음 A, B, C를 발송하고, 14일째 완료와 문항 무응답을 내보내 자동 채점하고 12절로 판정함.
