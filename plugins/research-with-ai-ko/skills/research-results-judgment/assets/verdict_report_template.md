# 판정 보고서: <row_id>

각 줄의 콜론 앞 영어 표지는 `scripts/check_report.py`가 찾는 키이므로 고치지 않음. 값은 한국어로 채우고, Verdict 값만 영어 어휘(adopt / hold / revert / cannot be told apart)로 적음.

## 진단 먼저 (오르지 않은 줄이면 필수)
- Implementation check (개입이 설계대로 전달됐는가):
- Missing standard techniques of the field (빠진 분야 표준 기법):
- Measurement during the run / saved intermediate states (실행 중 측정·저장된 중간 상태):

## 측정한 그대로의 결과
- Outcome measure (registered rule <rule_id>) 결과 측정:
- Difference from the row above (위 줄과의 차이, 단위 포함: 퍼센트포인트 또는 상대):
- Reference variability used (run-to-run, from repeats of the reference condition) 쓴 기준 흔들림:
- Other scores, including unfavourable ones (불리한 것을 포함한 다른 점수):
- Disagreeing evaluation data (어긋난 평가 데이터가 있으면 그것과 판정에 쓴 측정):

## 판정
- Verdict (adopt / hold / revert / cannot be told apart):
- Rule applied and whether it was fixed before results (적용 규칙과 결과 전 고정 여부):
- Compared against (paper claim, base rate, comparison reference) 비교 대상:
- Result label (결과 표지, 예: "1-seed result" / 한 반복 결과):

## 불확실성과 이탈
- Replicates, paired interval, unit and resamples (반복, 짝 구간, 단위, 재표집 수):
- Deviations from the pre-registered plan (사전 등록 계획에서 벗어난 점: 무엇을, 왜, 숫자):
- Leakage checklist (누수 점검표, 항목마다 "없음"과 근거: 개발·보류 평가 데이터 분리, 예측·결정 시점에 쓸 수 없는 입력, 보류 평가 모집단과 주장 대상 모집단의 차이):

## 연구자의 선택
- Next-row candidates (다음 줄 후보, 각각 기대 이득·채택 가능성·정보원):
- Fix candidates (고칠 후보, 고르기 전에는 돌리지 않음):
