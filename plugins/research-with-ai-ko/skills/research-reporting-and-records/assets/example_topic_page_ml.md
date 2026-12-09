---
type: wiki
as_of: 2026-03-14
summary: "경계 손실을 더하자 라벨 5 %에서 평균 겹침이 바탕보다 1.2 포인트 올랐고, 라벨 1 %에서의 효과는 아직 재지 않음."
sources: 3
confirmed: 2
estimated: 1
unverified: 1
---

# 경계 손실

## Current state

### 이 페이지가 다루는 것
- 경계 손실은 라벨 5 %에서 바탕 모델 위에 채택됨. 이득이 계획에 정한 seed 간 흔들림보다 컸기 때문임 [confirmed] (source: [결과 2026-03-12](results/2026-03-12-boundary-loss-5pct-result.md))
- 비용은 배치마다 forward 1회 추가이며 step 시간이 약 8 % 늘었음 [confirmed] (source: [결과 2026-03-12](results/2026-03-12-boundary-loss-5pct-result.md))

### 무엇이 이득을 내나
- 이득은 대부분 도로와 건물 가장자리 같은 가는 부류에서 나오며, 부류별 겹침으로 판단함 [estimated] (source: [부류별 표](results/2026-03-12-boundary-loss-5pct-result.md))

### 한계
- 라벨 1 %에서도 이득이 유지되는지는 재지 않음 [unverified] (source: [계획 2026-03-13](plans/2026-03-13-boundary-loss-1pct-plan.md))

## Configuration
- 바탕 모델과 분할은 규칙 페이지대로 고정하고, 줄마다 seed 3개를 둠.

## Measurements

| date | item | value | condition | source |
| --- | --- | --- | --- | --- |
| 2026-03-12 | 평균 겹침 이득 | +1.2 포인트 (seed 간 흔들림 0.4) | 라벨 5 %, seed 3개 | 결과 2026-03-12 |

## Decisions
- D14 (2026-03-12): 라벨 5 %에서 경계 손실을 채택함. Researcher: "채택해, 이득이 흔들림보다 커."
- Leader proposal: 원고 표 초안 전에 같은 줄을 1 %에서 돌림.

## Open questions and disagreements
- 라벨 1 %처럼 라벨 집합에 경계가 드문 경우에도 가는 부류의 이득이 남는가?

## Superseded judgments
- 2026-03-12: "경계 손실은 효과 없음"(smoke run, seed 1개) -> seed 3개 줄 뒤 채택 (source: [결과 2026-03-12](results/2026-03-12-boundary-loss-5pct-result.md))

## Ingested sources
- results/2026-03-12-boundary-loss-5pct-result.md, 반영 2026-03-12
- results/2026-03-08-boundary-loss-smoke.md, 반영 2026-03-08
- plans/2026-03-13-boundary-loss-1pct-plan.md, 반영 2026-03-14
