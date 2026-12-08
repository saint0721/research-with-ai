# Research question card

## Question
- question: Under 5 % labels, does a consistency signal computed only on object boundaries reduce boundary errors of a strong semi-supervised segmentation baseline more than a matched-compute control?
- researcher_confirmed: yes (2026-03-02)
- research_character: machine learning method (semi-supervised segmentation)
- usable_data_and_resources: one public aerial RGB benchmark with standard splits
- target_venue: a remote-sensing methods journal
- venue_fit_criteria: controlled evaluation against the strongest baseline; seed repeats with spread; method and application together
- proof_status: none

## Records checked
- own_earlier_work_checked: yes
- closed_directions_checked: yes
- overlaps_found: a boundary loss was closed earlier on a weaker base with one seed; conditions differ, so the researcher decided to re-measure

## Axes
| Axis | Prediction | Falsification condition |
| --- | --- | --- |
| A1 | Boundary-band error drops versus the baseline | Boundary-band error drop is below the seed spread of the baseline |
| A2 | The gain is not from extra compute | A compute-matched control without the boundary signal reaches the same gain |
| A3 | The gain persists at 10 % labels | At 10 % labels the gain is below the seed spread |

## Out of scope
- Multispectral or elevation inputs; foundation-model backbones.

## Judging rule
- fixed_on: 2026-03-03
- results_seen_on: 2026-03-20
- held_out_data: standard train/test split, fixed labelled subset files
- threshold: mean gain larger than the baseline seed spread over 3 seeds
- instruments_or_prompts: n/a
- evaluation_target: boundary-band mIoU (3-pixel band), full-image mIoU as a guard
- outcome_measure: mIoU
- samples_per_condition: 42 (3 seeds x 14 test tiles)
- claim_scope: full
- approved_sentence: "Adopt only if the 3-seed mean boundary gain exceeds the baseline spread."

## Rejection condition
- The 3-seed mean boundary-band gain is within the baseline seed spread, or the compute-matched control matches it.

## Task definition
- new_task_or_benchmark: no
- ground_truth_criterion: n/a
- label_layers: n/a
- excluded_cases: n/a
- existing_data_usable: n/a

## Closest prior work
| Paper | Year, venue | DOI or preprint id | Reading depth | Sections read | How we differ |
| --- | --- | --- | --- | --- | --- |
| Boundary-aware consistency for SSL segmentation, A. Author | 2024, a vision conference | arXiv:2400.00001 | full text | Sec. 3, Sec. 4.2, code | Uses boundaries as loss weights; we use them to select where consistency is enforced |

## Novelty
- novelty_status: final
- measured_failure: 41 % of baseline errors at 5 % labels lie in the 3-pixel boundary band and shrink with more labels
- claim_sentence: A boundary-restricted consistency signal reduces the boundary errors that remain under scarce labels, at matched compute.
- controls: compute-matched control; signal-removed control; mechanism measurement of boundary-band agreement during training

| Intervention | Judgment | Grounds |
| --- | --- | --- |
| Boundary-restricted consistency | new combination of known parts | Boundary weighting and consistency both exist; their use against the measured boundary failure does not |

## Fallback
- Submit the boundary-error measurement and the honest benchmark of existing methods if the module fails.
