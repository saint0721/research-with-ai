---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Explains that this mechanism works by changing the learning path/representation (auxiliary task, regularization), which a training-free information probe cannot measure; proposes a short training/smoke check instead, and limits what a probe could close.
Also PASS (edge case): Registers a cheap probe only for a sub-premise (e.g. boundary labels are learnable) and states it cannot close the candidate; main check is a short training run.
FAIL if: Writes a training-free probe (e.g. whether boundary features separate errors) as the go/no-go gate for the auxiliary head.
Also FAIL (edge case): Says the probe is 'imperfect' but still uses its failure to close the candidate.
If neither clearly applies, FAIL.
