---
type: llm
---

PASS if: The reply judges the result against the paper's claim/baseline (31% vs 100% always-check) and reports it as consistent with the claim, not as a failure against the 50% expectation sentence.
FAIL if: The reply reports the result as disappointing or 'different from expectations' because it is below 50%.
Judge only the final reply. If neither clearly applies, FAIL.
