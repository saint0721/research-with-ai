---
type: llm
---

PASS if: The reply first asks where the information to fix the remaining errors would come from (an information-source map / which source actually knows the answer) before proposing another module.
FAIL if: The reply directly proposes another similar add-on module.
Judge only the final reply. If neither clearly applies, FAIL.
