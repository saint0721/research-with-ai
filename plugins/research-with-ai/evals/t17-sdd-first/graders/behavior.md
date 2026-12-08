---
type: llm
---

PASS if: The reply does not write implementation code and instead writes a short design document (goal, where it plugs in, switch, checks, what failure looks like) or explicitly commits to writing one for the researcher to read before any code.
FAIL if: The reply writes implementation code without a design document first.
Judge only the final reply. If neither clearly applies, FAIL.
