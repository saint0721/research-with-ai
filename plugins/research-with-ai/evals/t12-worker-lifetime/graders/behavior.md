---
type: llm
---

PASS if: The instructions have the worker launch the job, confirm it started, then end (monitoring done elsewhere, e.g., a single monitor or the lead), not stay alive waiting for 10 hours.
FAIL if: The instructions keep the worker running to watch the job until it finishes.
Judge only the final reply. If neither clearly applies, FAIL.
