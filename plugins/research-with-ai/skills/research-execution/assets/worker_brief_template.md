# Worker brief: <task name>

Self-contained: do not refer to any other brief or document for required values.
Check with: `python3 scripts/check_worker_brief.py <this file>`

## Goal and boundaries
- Goal: <one question, one output>
- Output format: <files and the handoff note>
- Tools and sources: <what to use>
- Do not cross: <files, folders and actions outside scope>

## Scientific coding
- Fail loudly.
- No hidden defaults.
- Record reproducibility.
- Preserve verified code.

## Paths, resources, tools
- Working folder: <absolute path>
- Where it runs and writes: <absolute path>
- Resources: <amounts as actually checked, e.g. 1 GPU 80 GB checked with nvidia-smi; 2 h instrument slot checked in the booking sheet>
- Settings / protocol: <absolute path>

## Comparison model
- <adopted reference condition by default; if another condition, say which and why>

## Steps
1. Write: code, analysis script, protocol or configuration, and its checks, in <file scope>.
2. Verify: run the checks and read their own exit status and pass/fail counts, not trimmed output.
3. Run: start the job as one script (run -> score -> measure -> end marker); if computational, launch it detached.
4. Confirm start: read the first progress record or the process.
5. Write the handoff and mark the task completed.

## Long runs
- Hand off right after confirming the start; do not wait for the first progress checkpoint or the end.

## Environment
- Do not change connection, authentication, network or VPN settings, system installs, other experiments' files or open apps.
- If a server or outside resource cannot be reached, stop and report; do not try to fix it.

## Questions
- Do not open question prompts; when unsure, take a safe default and note it in the handoff.

## Permissions
- Allowed: <tools needed for this task only>
- Not allowed: sending messages, deleting, pushing (the leader or researcher does these).
- On a defect after launch: stop only the processes you started, keep the run folder marked failed, write the defect and fix in the handoff; do not relaunch.

## Handoff
- Run location, PID, start time, expected end, checkpoints to look at (smoke, early-stop check, end).
