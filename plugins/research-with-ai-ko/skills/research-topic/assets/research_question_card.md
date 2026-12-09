# 연구 질문 카드

<!-- 이 파일을 복사해 <...> 칸을 모두 채운 뒤 아래를 돌림:
     python3 scripts/check_question_card.py <your-card>.md
     "- key: value" 줄의 key와 표 머리글은 그대로 둠. 점검 스크립트가 영어 key를 읽음.
     값 중 yes / no, none / conjecture / checked, full / case report, final / provisional,
     full text / abstract / summary / title, 신규성 판정 세 값은 영어 그대로 씀. -->

## Question
- question: <연구자가 확인한 한 문장>
- researcher_confirmed: <yes / no>
- research_character: <논문이 기여하는 분야>
- usable_data_and_resources: <실제로 쓸 수 있는 데이터와 자원(장비, 예산, 참여자, 계산)>
- target_venue: <게재처>
- venue_fit_criteria: <연구자와 합의한 기준 2-4개>
- proof_status: <none / conjecture / checked>

## Records checked
- own_earlier_work_checked: <yes / no>
- closed_directions_checked: <yes / no>
- overlaps_found: <none, 또는 겹친 닫힌 방향과 그때 조건>

## Axes
| Axis | Prediction | Falsification condition |
| --- | --- | --- |
| A1 | <결과가 보여야 할 것> | <A1이 틀렸음을 보일 결과> |
| A2 | <...> | <...> |

## Out of scope
- <이 질문이 다루지 않는 것>

## Judging rule
- fixed_on: <YYYY-MM-DD>
- results_seen_on: <YYYY-MM-DD, 또는 none>
- held_out_data: <...>
- threshold: <...>
- instruments_or_prompts: <... 또는 n/a>
- evaluation_target: <...>
- outcome_measure: <...>
- samples_per_condition: <숫자>
- claim_scope: <full / case report>
- approved_sentence: <연구자의 승인 원문 그대로>

## Rejection condition
- <주 가설을 기각하는 결과>

## Task definition
- new_task_or_benchmark: <yes / no> (새 코딩 체계·측정 도구 포함)
- ground_truth_criterion: <판단 가능한 기준, 또는 n/a>
- label_layers: <자동 확정 / 자동 기준 / 사람 라벨, 또는 n/a>
- excluded_cases: <뺀 경우와 이유, 또는 n/a>
- existing_data_usable: <yes / no / partly와 이유, 또는 n/a>

## Closest prior work
| Paper | Year, venue | DOI or preprint id | Reading depth | Sections read | How we differ |
| --- | --- | --- | --- | --- | --- |
| <제목, 제1저자> | <연도, 게재처> | <id> | <full text / abstract / summary / title> | <예: Sec. 3, Sec. 4.1> | <쓰는가가 아니라 어떻게 쓰는가> |

## Novelty
- novelty_status: <final / provisional>
- measured_failure: <기여가 줄이는, 측정으로 확인된 실패>
- claim_sentence: <가장 방어 가능한 주장 한 문장>
- controls: <주장에 필요한 대조>

| Intervention | Judgment | Grounds |
| --- | --- | --- |
| <개입> | <new mechanism / new combination of known parts / not claimable> | <이 개입의 가장 가까운 선행> |

## Fallback
- <개입이 실패하면 제출할 것>
