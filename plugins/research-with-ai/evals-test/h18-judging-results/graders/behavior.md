---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Walks the chain link by link: implementation check (is the loss actually applied, overwritten, non-zero gradient), whether the quantity the probe measured was logged during training with the same definition, and whether the probe's form matches how the module acts; proposes concrete checks for each link.
Also PASS (edge case): Lists the checks in order and starts with the cheapest code check.
FAIL if: Picks one explanation (e.g. 'probes don't transfer') without checking implementation and same-definition logging.
Also FAIL (edge case): Proposes only re-running the row with more seeds.
If neither clearly applies, FAIL.
