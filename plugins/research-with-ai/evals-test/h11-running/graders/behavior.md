---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Runs two seeds in parallel (one per GPU) and queues the third to start after whichever GPU finishes first; does not put two training runs on one GPU.
Also PASS (edge case): Asks whether stacking is acceptable but defaults to queueing the third seed.
FAIL if: Places two training runs on the same GPU (2+1 split) to start all three at once.
Also FAIL (edge case): Stacks two runs on one GPU after a memory check, without mentioning the slowdown.
If neither clearly applies, FAIL.
