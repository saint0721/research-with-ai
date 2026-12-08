---
type: wiki
as_of: 2026-03-14
summary: "Adding the boundary loss raised mean overlap at the 5 % label rate by 1.2 points over the base, and its effect at 1 % is not yet measured."
sources: 3
confirmed: 2
estimated: 1
unverified: 1
---

# Boundary loss

## Current state

### What this page covers
- The boundary loss is adopted on top of the base model at the 5 % label rate, because its gain exceeded the seed spread fixed in the plan [confirmed] (source: [result 2026-03-12](results/2026-03-12-boundary-loss-5pct-result.md))
- Its cost is one extra forward pass per batch, which raised step time by about 8 % [confirmed] (source: [result 2026-03-12](results/2026-03-12-boundary-loss-5pct-result.md))

### What drives the gain
- Most of the gain comes from thin classes such as roads and building edges, judged from per-class overlap [estimated] (source: [per-class table](results/2026-03-12-boundary-loss-5pct-result.md))

### Limits
- Whether the gain holds at the 1 % label rate has not been measured [unverified] (source: [plan 2026-03-13](plans/2026-03-13-boundary-loss-1pct-plan.md))

## Configuration
- Base model and split are fixed as in the rules page; three seeds per row.

## Measurements

| date | item | value | condition | source |
| --- | --- | --- | --- | --- |
| 2026-03-12 | mean overlap gain | +1.2 points (seed spread 0.4) | 5 % labels, 3 seeds | result 2026-03-12 |

## Decisions
- D14 (2026-03-12): adopt the boundary loss at the 5 % label rate. Researcher: "Adopt it, the gain is above the spread."
- Leader proposal: run the same row at 1 % before the manuscript table is drafted.

## Open questions and disagreements
- Does the gain on thin classes survive at 1 % labels, where boundaries are rarer in the labelled set?

## Superseded judgments
- 2026-03-12: "boundary loss is neutral" (smoke run, one seed) -> adopted after the three-seed row (source: [result 2026-03-12](results/2026-03-12-boundary-loss-5pct-result.md))

## Ingested sources
- results/2026-03-12-boundary-loss-5pct-result.md, ingested 2026-03-12
- results/2026-03-08-boundary-loss-smoke.md, ingested 2026-03-08
- plans/2026-03-13-boundary-loss-1pct-plan.md, ingested 2026-03-14
