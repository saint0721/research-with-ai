# 연구 질문 카드

## Question
- question: 라벨 5 %에서 객체 경계에서만 계산한 일관성 신호가, 계산량을 맞춘 대조보다 강한 반지도 분할 기준선의 경계 오류를 더 줄이는가?
- researcher_confirmed: yes (2026-03-02)
- research_character: 기계학습 방법(반지도 분할)
- usable_data_and_resources: 표준 분할이 있는 공개 항공 RGB 벤치마크 하나
- target_venue: 원격탐사 방법론 학술지
- venue_fit_criteria: 가장 강한 기준선과의 통제된 평가; 흔들림을 함께 보인 seed 반복; 방법과 응용의 결합
- proof_status: none

## Records checked
- own_earlier_work_checked: yes
- closed_directions_checked: yes
- overlaps_found: 경계 손실이 예전에 더 약한 바탕에서 seed 하나로 닫혔음. 조건이 달라 연구자가 다시 재기로 정함

## Axes
| Axis | Prediction | Falsification condition |
| --- | --- | --- |
| A1 | 경계 띠 오류가 기준선보다 줄어듦 | 경계 띠 오류 감소가 기준선의 seed 간 흔들림보다 작음 |
| A2 | 이득이 추가 계산에서 오지 않음 | 경계 신호 없이 계산량만 맞춘 대조가 같은 이득에 이름 |
| A3 | 라벨 10 %에서도 이득이 유지됨 | 라벨 10 %에서 이득이 seed 간 흔들림보다 작음 |

## Out of scope
- 다중분광·고도 입력; 기초모델 백본.

## Judging rule
- fixed_on: 2026-03-03
- results_seen_on: 2026-03-20
- held_out_data: 표준 학습/테스트 분할, 고정한 라벨 부분집합 파일
- threshold: 3 seed 평균 이득이 기준선의 seed 간 흔들림보다 큼
- instruments_or_prompts: n/a
- evaluation_target: 경계 띠 mIoU(3픽셀 띠), 보호선으로 전체 영상 mIoU
- outcome_measure: mIoU
- samples_per_condition: 42 (3 seed x 테스트 타일 14장)
- claim_scope: full
- approved_sentence: "3 seed 평균 경계 이득이 기준선 흔들림을 넘을 때만 채택함."

## Rejection condition
- 3 seed 평균 경계 띠 이득이 기준선의 seed 간 흔들림 안에 있거나, 계산량을 맞춘 대조가 같은 이득을 냄.

## Task definition
- new_task_or_benchmark: no
- ground_truth_criterion: n/a
- label_layers: n/a
- excluded_cases: n/a
- existing_data_usable: n/a

## Closest prior work
| Paper | Year, venue | DOI or preprint id | Reading depth | Sections read | How we differ |
| --- | --- | --- | --- | --- | --- |
| Boundary-aware consistency for SSL segmentation, A. Author | 2024, 비전 학회 | arXiv:2400.00001 | full text | Sec. 3, Sec. 4.2, 코드 | 경계를 손실 가중치로 씀; 우리는 일관성을 강제할 위치를 고르는 데 씀 |

## Novelty
- novelty_status: final
- measured_failure: 라벨 5 %에서 기준선 오류의 41 %가 3픽셀 경계 띠에 있고, 라벨이 늘면 줄어듦
- claim_sentence: 경계로 제한한 일관성 신호는 같은 계산량에서, 라벨이 부족할 때 남는 경계 오류를 줄임.
- controls: 계산량을 맞춘 대조; 신호를 뺀 대조; 학습 중 경계 띠 일치도를 재는 메커니즘 측정

| Intervention | Judgment | Grounds |
| --- | --- | --- |
| 경계로 제한한 일관성 | new combination of known parts | 경계 가중과 일관성은 각각 있음; 측정된 경계 실패를 겨냥해 둘을 쓴 예는 없음 |

## Fallback
- 모듈이 실패하면 경계 오류 측정과 기존 방법의 정직한 벤치마크를 제출함.
