# 연구 질문 카드

## Question
- question: 급여 신청서에 예상 대기 시간을 보여 주면, 무작위 배정 온라인 설문 실험에서 현행 신청서보다 제출 전 이탈이 줄어드는가?
- researcher_confirmed: yes (2026-04-10)
- research_character: 행정학(행동 설문 실험)
- usable_data_and_resources: 성인 약 1,200명의 온라인 패널; 설문 2차 웨이브 예산
- target_venue: 행정학 학술지
- venue_fit_criteria: 무작위 배정 설계; 사전 등록한 분석 계획; 정책에 관련된 결과
- proof_status: none

## Records checked
- own_earlier_work_checked: yes
- closed_directions_checked: yes
- overlaps_found: none

## Axes
| Axis | Prediction | Falsification condition |
| --- | --- | --- |
| A1 | 대기 시간 안내가 있으면 이탈이 낮음 | 이탈 차이의 95 % 구간이 0을 포함함 |
| A2 | 효과가 신청서가 길어진 탓이 아님 | 길이를 맞춘 위약 안내가 같은 이탈 감소를 냄 |

## Out of scope
- 제출 뒤 실제 급여 수령; 오프라인 신청 경로.

## Judging rule
- fixed_on: 2026-04-14
- results_seen_on: none
- held_out_data: 2차 웨이브를 확인 표본으로 남겨 둠
- threshold: 이탈이 3 %p 이상 줄고 95 % 구간이 0을 제외함
- instruments_or_prompts: 설문지 2판, 2026-04-14 동결
- evaluation_target: 마지막 페이지 전에 나간 응답자 비율
- outcome_measure: 이탈 비율 차이(처치 - 통제)
- samples_per_condition: 400
- claim_scope: full
- approved_sentence: "2차 웨이브에서 3 %p 이상 줄고 구간이 0을 제외할 때만 효과를 주장함."

## Rejection condition
- 2차 웨이브에서 구간이 0을 포함하거나, 위약 안내가 처치와 같은 효과를 냄.

## Task definition
- new_task_or_benchmark: no
- ground_truth_criterion: n/a
- label_layers: n/a
- excluded_cases: n/a
- existing_data_usable: n/a

## Closest prior work
| Paper | Year, venue | DOI or preprint id | Reading depth | Sections read | How we differ |
| --- | --- | --- | --- | --- | --- |
| Waiting-time information and administrative burden, D. Author | 2023, 행정학 학술지 | 10.0000/example.2023.42 | full text | Design, Results, Appendix B | 서비스 뒤 만족도를 봄; 우리는 신청 중 이탈을 봄 |

## Novelty
- novelty_status: final
- measured_failure: 예비 웨이브에서 응답자의 38 %가 제출 전에 현행 신청서를 떠났고, 대부분 서류를 요구하는 페이지에서 떠남
- claim_sentence: 서류 페이지 앞에 둔 대기 시간 안내는 길이를 맞춘 위약 이상으로 신청 이탈을 줄임.
- controls: 현행 신청서(기준 조건); 길이를 맞춘 위약 안내; 메커니즘 측정으로 페이지별 이탈

| Intervention | Judgment | Grounds |
| --- | --- | --- |
| 서류 페이지 앞의 대기 시간 안내 | new combination of known parts | 대기 시간 정보와 이탈 측정은 각각 있음; 신청 이탈에 둘을 결합한 예는 없음 |

## Fallback
- 페이지별 이탈 측정과 영(null) 결과를 사전 등록 계획과 함께 보고함.
