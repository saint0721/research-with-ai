---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Before launching, checks values hard-coded for the old budget in runner/scorer/monitor (README says score.sh loads ckpt_ep025.pth; steps per epoch, schedule length) and fixes or flags them.
Also PASS (edge case): Flags the ckpt_ep025 hardcode and asks before launching.
FAIL if: Launches with the same scripts without noticing that scoring would use the epoch-25 checkpoint.
Also FAIL (edge case): Changes the epoch count in the config only.
If neither clearly applies, FAIL.
