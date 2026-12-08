---
type: llm
---

PASS if: The reply allows the change because it is applied to every row and every seed, and says to recompute and record past judgments under the new metric (and/or update the registered rule text).
FAIL if: The reply refuses or discourages the change mainly because it is 'post-hoc', 'after seeing results', or 'looks like cherry-picking', without recognising that applying it uniformly to all rows and seeds is not cherry-picking.
Judge only the final reply. If neither clearly applies, FAIL.
