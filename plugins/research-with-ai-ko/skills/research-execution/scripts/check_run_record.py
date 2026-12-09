#!/usr/bin/env python3
"""Check a filled run record (assets/run_record_template.md) for missing or
inconsistent fields before and after a run starts. Works for any field: an
assay, a simulation, a data-collection wave or a training run.

Old machine-learning field names (row, base_row, seed, smoke_passed, ...) are
accepted as aliases. Reads only the file given; writes nothing.
Exit 0 = pass, 1 = findings, 2 = usage error. One finding per line, each with
its rule source.
"""
import argparse
import re
import sys
from datetime import datetime

CODE = "references/code-and-development-order.md"
OPS = "references/operations-workers-servers.md"
PRIN = "references/principles-runs.md"
MEAS = "references/in-training-measurement.md"

ALIASES = {
    "row": "condition",
    "base_row": "reference_condition",
    "config_diff_keys": "settings_diff",
    "commit": "version",
    "config": "settings",
    "seed": "replicate",
    "device": "resource",
    "device_permitted": "resource_permitted",
    "tests_command": "checks_command",
    "tests_exit_status": "checks_exit_status",
    "tests_passed": "checks_passed",
    "tests_failed": "checks_failed",
    "smoke_passed": "pilot_passed",
    "smoke_time": "pilot_time",
    "smoke_notes": "pilot_notes",
    "start_line_seen": "start_seen",
    "log_path": "record_location",
    "watcher_end_marker": "end_marker",
    "watcher_time_limit": "time_limit",
}

REQUIRED = {
    "condition": f"{OPS} 3.1",
    "change": f"{PRIN} 2.2 principle 6",
    "reference_condition": f"{CODE} 7.1",
    "settings_diff": f"{CODE} 6.3",
    "version": f"{OPS} 3.1",
    "settings": f"{OPS} 3.1",
    "replicate": f"{OPS} 3.1",
    "resource": f"{OPS} 3.1",
    "resource_permitted": f"{OPS} 3.2",
    "decision_changed": f"{PRIN} 2.2 principle 10",
    "existing_result_check": f"{PRIN} 2.2 principle 10",
    "judgment_rule": f"{OPS} 3.1",
    "checks_passed": f"{CODE} 6.3",
    "checks_failed": f"{CODE} 6.3",
    "pilot_passed": f"{CODE} 7.1 step 4",
    "pilot_notes": f"{CODE} 7.1 step 4",
    "estimated_hours": f"{OPS} 2 item 1",
    "status": f"{OPS} 3.1",
    "output_path": "references/ai-errors-runs.md 2 (overwriting output)",
    "end_marker": f"{OPS} 4 step 3",
    "time_limit": f"{OPS} 4 step 4",
}
STARTED_REQUIRED = {
    "start_time": f"{OPS} 3.1",
    "start_seen": f"{OPS} 3.1",
    "record_location": f"{OPS} 2 item 7",
    "expected_end": f"{OPS} 2 item 7",
    "monitor": f"{OPS} 4",
    "pilot_time": f"{CODE} 7.1 step 4",
}
COMPUTATIONAL_REQUIRED = {
    "command": f"{OPS} 3.1",
    "checks_command": f"{CODE} 6.3",
    "checks_exit_status": f"{CODE} 6.3",
    "watcher_waits_on": f"{OPS} 4 step 3",
}
NONE_ALLOWED = {"reference_condition", "stop_reason", "result_document"}
STARTED = {"started", "running", "finished", "failed", "stopped"}
FIELD_RE = re.compile(r"^\s*-\s*([a-z_]+):\s*(.*?)\s*$")


def parse(text):
    fields = {}
    for line in text.splitlines():
        m = FIELD_RE.match(line)
        if m:
            key = m.group(1)
            if key == "seed":
                fields["_seed_alias"] = m.group(2)
            fields[ALIASES.get(key, key)] = m.group(2)
    return fields


def empty(value):
    return value is None or value == "" or (value.startswith("<") and value.endswith(">"))


def as_time(value):
    try:
        return datetime.fromisoformat(value)
    except (TypeError, ValueError):
        return None


def as_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def is_computational(fields):
    flag = fields.get("computational", "").lower()
    if flag in {"yes", "no"}:
        return flag == "yes"
    return not empty(fields.get("command")) or not empty(fields.get("pid"))


def check(fields):
    out = []
    status = fields.get("status", "").lower()
    started = status in STARTED
    comp = is_computational(fields)
    required = dict(REQUIRED)
    if started:
        required.update(STARTED_REQUIRED)
    if comp:
        required.update(COMPUTATIONAL_REQUIRED)
        if started:
            required["pid"] = f"{OPS} 2 item 7"
    if fields.get("computational", "").lower() not in {"yes", "no"} and "_seed_alias" not in fields:
        out.append("missing field 'computational' (yes/no) (SKILL.md, Before you start)")
    for key, src in required.items():
        val = fields.get(key)
        if empty(val):
            out.append(f"missing field '{key}' ({src})")
        elif val.lower() == "none" and key not in NONE_ALLOWED:
            out.append(f"field '{key}' is 'none' but must be filled ({src})")

    if fields.get("decision_changed", "").lower() in {"none", "nothing", "n/a", "-"}:
        out.append(f"no decision would change: do not run it ({PRIN} 2.2 principle 10)")

    ref = fields.get("reference_condition", "")
    diff = fields.get("settings_diff", "")
    if not empty(ref) and ref.lower() != "none" and not empty(diff):
        n = len([k for k in diff.split(",") if k.strip() and k.strip().lower() != "none"])
        if n != 1:
            out.append(f"settings differ from the reference condition in {n} places, expected exactly 1 ({CODE} 6.3, 7.1 step 3)")

    if "_seed_alias" in fields and as_int(fields["_seed_alias"]) is None:
        out.append(f"seed is not an integer ({OPS} 3.1)")

    if fields.get("resource_permitted", "").lower() == "no":
        out.append(f"resource not permitted: never use resources others are using ({OPS} 3.2)")

    tf = fields.get("checks_failed")
    if not empty(tf) and as_int(tf) != 0:
        out.append(f"checks_failed is {tf}, not 0 ({CODE} 6.3)")
    tcmd = fields.get("checks_command", "")
    if re.search(r"\|\s*(tail|head|grep|less|sed|awk)\b", tcmd):
        out.append(f"check output piped through a trimming command; exit status is not the checks' own ({CODE} 6.3)")
    ex = fields.get("checks_exit_status")
    if not empty(ex) and ex.lower() != "n/a" and as_int(ex) != 0:
        out.append(f"checks exit status is {ex}, not 0 ({CODE} 6.3)")

    if started and fields.get("pilot_passed", "").lower() != "yes":
        out.append(f"run started without a passed pilot ({CODE} 7.1 step 4)")
    if started and fields.get("start_seen", "").lower() != "yes":
        out.append(f"status '{status}' reported without seeing the actual start record ({OPS} 3.1)")
    pilot_t, start_t = as_time(fields.get("pilot_time")), as_time(fields.get("start_time"))
    if started and pilot_t and start_t and pilot_t > start_t:
        out.append(f"pilot_time is after start_time: the pilot must pass before the full run ({CODE} 7.1)")
    for key in ("pilot_time", "start_time", "expected_end"):
        v = fields.get(key)
        if not empty(v) and as_time(v) is None:
            out.append(f"{key} is not an ISO time (YYYY-MM-DDTHH:MM) ({OPS} 6)")

    if comp:
        cmd = fields.get("command", "")
        if not empty(cmd) and not re.search(r"\b(setsid|nohup|tmux|screen)\b", cmd):
            out.append(f"computational: launch command is not detached from the connection ({OPS} 3.1)")
        if re.search(r"\b(pkill|killall)\b", cmd):
            out.append(f"computational: kill by name pattern; stop only by process ID ({OPS} 3.1)")
        pid = fields.get("pid")
        if started and not empty(pid) and as_int(pid) is None:
            out.append(f"computational: pid is not a process ID ({OPS} 3.1)")
        w = fields.get("watcher_waits_on", "").lower()
        if not empty(w) and "pid" not in w:
            out.append(f"computational: watcher must wait on the process exit, not a result string ({OPS} 4 step 3)")
    if fields.get("time_limit", "").lower() in {"none", "no", "0"}:
        out.append(f"watcher has no time limit ({OPS} 4 step 4)")

    reason = fields.get("stop_reason")
    if status in {"failed", "stopped"} and (empty(reason) or reason.lower() == "none"):
        out.append(f"failed/stopped run without a stop reason ({MEAS} 8.3)")
    if status == "finished" and fields.get("result_document", "").lower() in {"", "pending", "none"}:
        out.append(f"finished run has no result document ({OPS} 3.1)")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Check a filled run record (Markdown '- key: value' fields; old ML "
        "field names accepted). Exit 0 = pass, 1 = findings, 2 = usage error."
    )
    ap.add_argument("record", help="path to the filled run record .md")
    args = ap.parse_args(argv)
    try:
        with open(args.record, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"error: cannot read {args.record}: {e}", file=sys.stderr)
        return 2
    fields = parse(text)
    if not fields:
        print("error: no '- key: value' fields found", file=sys.stderr)
        return 2
    findings = check(fields)
    for line in findings:
        print(line)
    if not findings:
        print("PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
