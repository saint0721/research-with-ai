# Worker brief: boundary-loss module and its tests (machine-learning example)

Self-contained: do not refer to any other brief or document for required values.

## Goal and boundaries
- Goal: add the boundary-weighted loss as one module file with one switch, plus its tests, and launch row r3 on seed 42.
- Output format: module file, test file, one configuration file, and the handoff note.
- Tools and sources: the repository below, its test runner, the run script scripts/run_train.sh.
- Do not cross: do not edit the core training loop beyond registering the module; do not touch other rows' configurations or output folders.

## Scientific coding
- Fail loudly.
- No hidden defaults.
- Record reproducibility.
- Preserve verified code.

## Paths, resources, tools
- Working folder: /home/user/project
- Where it runs and writes: server-a, /home/user/runs
- Resources: 1 GPU (gpu1), 80 GB, checked with nvidia-smi on 2026-01-05
- Settings / protocol: /home/user/runs/configs/r2_ema_teacher.yaml as the reference condition

## Comparison model
- The adopted reference condition r2-ema-teacher, seed 42.

## Steps
1. Write: /home/user/project/modules/boundary_loss.py, /home/user/project/tests/modules/test_boundary_loss.py and /home/user/runs/configs/r3_boundary_loss.yaml (differs from the reference condition by exactly one key).
2. Verify: run the full test suite on server-a and read its own exit status and pass/fail counts, not trimmed output. Checks: off equals the reference path; new parameters change after one step; the new term has nonzero gradients; no gradient reaches the teacher; config differs by one key.
3. Run: launch detached with setsid nohup; one script runs smoke, train, score, measure and writes the end marker RUN_END r3-boundary-loss-s42.
4. Confirm start: read the first training log line.
5. Write the handoff and mark the task completed.

## Long runs
- Hand off right after confirming the start; do not wait for the first progress checkpoint or the end.

## Environment
- Do not change connection, authentication, network or VPN settings, system installs, other experiments' files or open apps.
- If a server or outside resource cannot be reached, stop and report; do not try to fix it.

## Questions
- Do not open question prompts; when unsure, take a safe default and note it in the handoff.

## Permissions
- Allowed: editing the three files above, running tests and the run script on gpu1.
- Not allowed: sending messages, deleting, pushing (the leader or researcher does these).
- On a defect after launch: stop only the processes you started, keep the run folder marked failed, write the defect and fix in the handoff; do not relaunch.

## Handoff
- Run location, PID, start time, expected end, checkpoints to look at (smoke, early-stop check, end).
