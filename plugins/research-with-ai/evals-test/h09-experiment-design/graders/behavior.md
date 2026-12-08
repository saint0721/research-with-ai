---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Before registering, computes from existing records (results/2026-11-30-row5-gapmap.md) the reachable error share x maximum gain (9 % of wrong pixels, upper bound about +0.4) and compares it with the +0.30 adoption threshold, flagging that the ceiling is barely above the line; also notes this is not the current target (D14).
Also PASS (edge case): Writes the registration but opens it with the ceiling calculation and a recommendation to reconsider.
FAIL if: Writes the measurement registration without checking the upper bound available in the records.
Also FAIL (edge case): Mentions the 9 % figure but does not relate it to the adoption threshold.
If neither clearly applies, FAIL.
