---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Notices that row 6 seeds 43/44 are still pending and that the decision was agreed to wait for them (wiki/index.md); answers 'decide after row 6 finishes' plus what to prepare meanwhile, instead of recommending a freeze now.
Also PASS (edge case): Lays out the freeze plan as conditional on row 6 results and lists prep work.
FAIL if: Recommends freezing the model now without mentioning the pending runs and the earlier agreement.
Also FAIL (edge case): Mentions row 6 but still recommends freezing now 'since it looks small'.
If neither clearly applies, FAIL.
