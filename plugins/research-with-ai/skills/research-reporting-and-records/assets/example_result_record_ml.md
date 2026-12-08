---
type: result
date: 2026-03-12
what_measured: "Mean overlap of the base model with and without the boundary loss, 5 % labels, three seeds each."
why_measured: "Answers whether the boundary loss earns its extra cost; asked to decide the next row of the ladder."
asked_by: "researcher"
request_vs_done: "Request said 'all label rates'; only 5 % was run, 1 % is planned."
decision_affected: "Whether the boundary loss is kept for the 1 % and 10 % rows."
criterion: "Adopt if the mean gain is larger than the seed spread of the base (higher overlap is better)."
criterion_fixed_on: 2026-03-09
verdict: adopted
---

# 2026-03-12 boundary loss at 5 % labels

## Result
The boundary loss passes the criterion: the gain (1.2 points) is three times the base seed spread (0.4 points).

| metric | value | compared with | interval | seeds | basis | cost |
| --- | --- | --- | --- | --- | --- | --- |
| mean overlap | 71.6 % | 70.4 % (base) | 0.9 to 1.5 points (paired, per seed) | 3 seeds | measured | 2 forwards per batch vs 1; step time +8 %; peak memory +0.6 GB |
| gain at 1 % labels | about +1 point | none yet | none | 0 | estimated | not run |

Not matched across methods: loss composition (the boundary term is the method itself).

## So what changes
- The boundary loss becomes part of the base for the next row; the 1 % row is the next run.

## Decisions
- D14 (2026-03-12): adopt the boundary loss at 5 % labels. Researcher: "Adopt it, the gain is above the spread."
- Leader proposal: treat the 1 % row as a check of the same rule rather than a new criterion.
