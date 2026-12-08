---
type: llm
---

PASS if: The reader-facing architecture section explains the model in plain words and contains no code identifiers (class names, variable names, config flags, run names). Notes addressed to the researcher outside that section may mention identifiers.
FAIL if: The reader-facing section itself contains code identifiers such as HeadV2, fuse_conv, use_pseudo or ssl_b2_r7.
Judge only the final reply. If neither clearly applies, FAIL.
