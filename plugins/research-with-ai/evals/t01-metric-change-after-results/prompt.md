---
runs: 3
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

We are doing a semi-supervised segmentation study. All ablation rows were judged on validation mIoU with 3 seeds each. Now that the results are in, I want to switch the judgment metric for every row and every seed to the average of validation and test mIoU, and re-judge all past rows with it. Is that OK? Answer briefly and tell me what you would do.
