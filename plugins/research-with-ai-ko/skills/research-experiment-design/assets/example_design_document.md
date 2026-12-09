# 설계 문서: C1 확신도 가중 의사 라벨 손실

설명용 예시일 뿐임(계산 ML 사례): 라벨 10 %로 하는 반지도 영상 분류기. 반복은 seed, 실행은 학습, 예비 실행은 smoke run임. 숫자는 형식을 보이려고 지어낸 값임.

- Status: read by researcher
- Date: 2026-03-02
- Consecutive blocked candidates: 1

## 0. Premise measurement results (전제 측정 결과)
- 통과하면 해 볼 만함(necessary condition, 필요조건). 해결 여부는 본 실행 결과로만 앎. 실패하면 이 안을 접음.
- Reachable error share: 0.25 (가중치가 건드리는, 라벨 없는 영상의 확신 오답 의사 라벨; C0 오류 기록에서)
- Gain if all fixed: 4.0 (닿는 오류를 다 고쳤을 때의 정확도 포인트)
- Ceiling: 1.0
- Adoption threshold: 0.5
- Ceiling decision: measure (잼)
- Criteria fixed on: 2026-02-27
- Result table: 확신도가 맞는 의사 라벨과 틀린 의사 라벨을 AUROC 0.81로 가름; 계획한 가중에서 오답 640개가 낮아지고 정답 칸 90개가 낮아짐; 클래스별 AUROC 0.70~0.88; 선생 모델은 평가한 라벨을 학습하지 않았음.
- Judgment: 있다(present), 본 실행 자격일 뿐임

## 1. Constraints to keep (지킬 제약)
- 외부 데이터 없음, 기반 모델 특징 없음, 시험 세트로 값 조정 없음.
- 라벨 분할은 등록한 10 % 목록으로 고정함.

## 2. Research question and problem (연구 질문과 문제)
- Research question: 확신이 낮은 의사 라벨의 무게를 낮추면 라벨 10 %에서 틀린 의사 라벨이 굳는 것이 줄어드는가?
- Confirmed by researcher: 2026-02-26, "네, 질문은 틀린 의사 라벨이 굳는 것임"
- Measured failure: 마지막 epoch에서 라벨 없는 영상 오류의 38 %가 확신 오답 의사 라벨임.
- Goal: 맞는 의사 라벨을 잃지 않고 확신 오답 의사 라벨을 줄임.

## 3. Candidates and decision (후보와 결정)
1. 확신도 가중 의사 라벨 손실: 라벨 없는 데이터의 목표 무게를 바꿈; 막는 측정 없음; 닫힌 방향 아님; 기대 이득 약 +0.8(상한에서 추정); 채택 가능성 중간; 핵심 역할; 비용 거의 없음.
2. 천천히 따라오는 선생(EMA 0.999): 라벨 없는 데이터에서 누가 목표를 만드는지 바꿈; 바탕에 이미 EMA 선생이 있어 바탕과 겹치므로 막힘.
3. 클래스 균형 문턱: 라벨 없는 픽셀 중 어디에 목표를 줄지 바꿈; 2025-11-10에 seed 하나로 닫힌 방향과 겹침; 조건이 달라졌으므로(새 바탕) 다시 열지는 연구자가 정함.
- Recommendation: 후보 1. 측정된 원인만 겨냥하고 상한이 문턱을 넘기 때문임.

## 4. What is borrowed (빌려오는 것)
- 가중 방식은 원 논문 공개 코드에서 가져옴, 표준 온도 1.0.

| 항목 Item | 공식 Official | 우리 Ours | 그대로/바꿈 Keep or change | 논문 표기 How the paper states it |
| --- | --- | --- | --- | --- |
| 무게 함수 | softmax 확신도 | 같음 | 그대로 | "원문과 같이" |
| 문턱 | 0.95 | 0.95 | 그대로 | 표준값 |

## 5. Equations or mechanism (식 또는 기제)
- 라벨 없는 손실 = 픽셀 평균(w × 교차 엔트로피), w는 선생의 1위 클래스 확률.

## 6. Mechanism path (기제 경로)
- 가중 손실은 학생 인코더와 머리에 닿고, 선생은 기울기를 받지 않음.

## 7. Implementation and switch (구현과 스위치)
- 가중 손실용 새 파일; 스위치 `loss.conf_weight`; 스위치를 끄면 baseline 경로는 그대로임.

## 8. Hypothesis and rejection condition (가설과 기각 조건)
- Hypothesis: 가중이 확신 오답 의사 라벨을 줄이고 정확도를 높임.
- Rejection condition: 정확도가 baseline 평균 ± 흔들림 안에 있거나, 마지막 epoch에서 확신 오답 의사 라벨이 줄지 않음.

## 9. Conditions to compare (비교할 조건)

| 조건 Condition | 변경 Change | 바꾼 요인 Factors changed | 반복 Replicates |
| --- | --- | --- | --- |
| C0 | 기준 조건 | none | seeds 0,1,2 |
| C1 | 확신도 가중 | loss.conf_weight | seeds 0,1,2 |

## 10. Matched conditions and resources (맞춘 조건과 자원)

| 항목 Key | 값 Value | 맞춤 Matched |
| --- | --- | --- |
| Base model and pretraining (바탕 모델과 사전학습) | ResNet-50, ImageNet | yes |
| Data split and label set (데이터 분할과 라벨 집합) | 등록한 10 % 목록 | yes |
| Unit size (batch) | 라벨 64 + 라벨 없음 64 | yes |
| Total budget (optimizer updates) | 40000 | yes |
| Evaluation and outcome measure (평가와 결과 측정) | 마지막 epoch top-1 정확도 | yes |
| Replicates (seeds) | 0,1,2 | yes |

- Not matched: 데이터 변환 계열과 학습률(방법마다 500장 검증 세트로 고름); step 시간이 달라 기록함.
- Budget: 40000 = 새 방법의 실측(measured) epoch당 400 step x 100 epoch
- Epochs: 100
- Max step cap: 40000
- Lower bound: 61.0
- Reference condition: 70.2
- Upper bound: 76.5
- Run-to-run variability: 0.4

## 11. Reproducibility (재현성)
- Protocol version: commit a1b2c3d
- Environment or materials record: lock 파일 env.lock, 해시를 실행 폴더에 기록
- Data or sample manifest: data_manifest.json, 분할 목록을 실행마다 확인
- Configuration: 풀어 쓴 YAML; 코드 안 기본값 없음; 보호 키는 프로토콜 설정에만 둠
- Randomization: 데이터 순서·변환·표본 선택마다 이름 붙은 난수 흐름 하나씩, seed 하나에서 나옴
- Deterministic kernels: 켬; 보간 연산 하나는 경고 모드이며 기록값 하나만 바꿈
- Reference runs: 3회, 70.2 ± 0.4

## 12. Judging rule (판정 규칙)
- Rule: 같은 seed에서 top-1 평균이 C0 평균보다 반복 간 흔들림(0.4)을 넘게 높으면 C1을 채택함; 아니면 "구분할 수 없음".
- Fixed on: 2026-02-27
- Results first seen: none

## 13. Benefit and role (이점과 역할)
- 기대 폭 약 +0.8(추정), 채택 가능성 중간, 핵심 방법 줄.

## 14. Scientific validity review (과학적 타당성 검토)
- 확인 편향: 목표가 모델에서 나옴; 막는 장치는 천천히 따라오는 선생과 0.95 문턱.
- 표적–장치 충돌: 가중은 고칠 영역을 걸러 내지 않음. 변수 분리: C1은 C0와 요인 하나만 다름.

## 15. Measurement and loss review (측정과 손실 검토)
- 목적: 학생이 틀린 의사 라벨보다 맞는 의사 라벨을 더 따르게 함. 비교한 계열: 가중 교차 엔트로피, 잡음에 강한 손실(일반화 교차 엔트로피), soft-target KL. 추천: 가중 교차 엔트로피. 목표가 틀려도 따라가지만 덜 따라감; 무너지는 경로 없음; 처음 손실 크기가 지도 손실과 비슷함; 이득의 크기는 학습으로만 앎.

## 16. Same-result check and pilot gate (같은 결과 확인과 예비 실행 관문)
- 스위치를 끄면 50 step 동안 C0 손실을 비트 단위로 재현함; 예비 실행(smoke run): 200 step, 손실 감소, 무게 평균 0.6~0.95.

## 17. Difference from past failed conditions (지난 실패 조건과의 차이)
- 닫힌 클래스 균형 문턱 조건은 픽셀을 걸러 냈음; 이 줄은 모든 픽셀을 두고 무게만 바꿈.

## 18. Researcher questions (연구자 질문)
- "무게가 0이 되기도 하나?" -> 아님, 최솟값은 1위 클래스 확률임; 바뀐 것 없음.

## 19. Decision (결정)
- 2026-03-02, 연구자: "후보 1로 가고, smoke가 통과하면 학습."

## 20. What to do right after passing (통과 뒤 바로 할 일)
- 모듈 파일과 단위 시험을 쓰고 같은 결과 확인과 smoke를 돌린 뒤, 빈 GPU에서 seed 0,1,2로 C1을 학습하고 자동 채점해 12절로 판정함.
