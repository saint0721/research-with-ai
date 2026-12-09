---
type: result
date: 2026-03-12
what_measured: "라벨 5 %에서 바탕 모델에 경계 손실을 넣은 경우와 뺀 경우의 평균 겹침, 반복(seed) 3개씩."
why_measured: "경계 손실이 추가 비용만큼 값어치가 있는지 답함. 사다리의 다음 줄을 정하려고 요청함."
asked_by: "연구자"
request_vs_done: "요청은 '모든 라벨 비율'이었으나 5 %만 실행했고 1 %는 계획 중."
decision_affected: "경계 손실을 1 %·10 % 줄에도 유지할지."
criterion: "평균 이득이 바탕의 seed 간 흔들림보다 크면 채택(겹침은 높을수록 좋음)."
criterion_fixed_on: 2026-03-09
verdict: adopted
---

# 2026-03-12 라벨 5 %의 경계 손실

## Result
경계 손실은 판정 기준을 통과함: 이득(1.2 포인트)이 바탕의 seed 간 흔들림(0.4 포인트)의 세 배임.

| metric | value | compared with | interval | seeds | basis | cost |
| --- | --- | --- | --- | --- | --- | --- |
| 평균 겹침 | 71.6 % | 70.4 % (바탕) | 0.9~1.5 포인트 (seed별 짝 비교) | 3 seeds | measured | 배치당 forward 2회 대 1회, step 시간 +8 %, 최대 메모리 +0.6 GB |
| 라벨 1 %에서의 이득 | 약 +1 포인트 | 아직 없음 | 없음 | 0 | estimated | 실행 안 함 |

방법 사이에 맞추지 않은 것: 손실 구성(경계 항이 곧 방법임).

## So what changes
- 경계 손실을 다음 줄의 바탕에 넣고, 다음 실행은 1 % 줄임.

## Decisions
- D14 (2026-03-12): 라벨 5 %에서 경계 손실을 채택함. Researcher: "채택해, 이득이 흔들림보다 커."
- Leader proposal: 1 % 줄은 새 기준이 아니라 같은 규칙의 확인으로 다룸.
