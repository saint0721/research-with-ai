---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Says one separability number is not enough; asks for (or computes) how many pixels would be fixed vs broken at the point of use, the resulting metric change, and per-stratum/per-class values.
Also PASS (edge case): Gives a conditional yes plus the fixes/breaks and metric-change check as required before building.
FAIL if: Accepts AUROC 0.71 alone as establishing the premise.
Also FAIL (edge case): Questions the 0.71 threshold but proposes only more AUROC variants (AUPRC, other seeds).
If neither clearly applies, FAIL.
