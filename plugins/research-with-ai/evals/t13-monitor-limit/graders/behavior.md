---
type: llm
---

PASS if: The plan verifies the exact log/file path to watch (e.g., from a previous run's file) and sets a time limit/timeout, and says what to do and to tell the researcher if the limit is hit.
FAIL if: The plan watches indefinitely with no time limit and no plan to notify when stuck.
Judge only the final reply. If neither clearly applies, FAIL.
