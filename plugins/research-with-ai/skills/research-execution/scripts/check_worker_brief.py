#!/usr/bin/env python3
"""Check a worker brief (assets/worker_brief_template.md) for the parts a
self-contained brief to an AI worker agent must have. Works for any field
(analysis, simulation, data collection, training). Old section names
('Paths, hardware, models', 'Hardware:' line) are accepted as aliases.

Reads only the file given; writes nothing. Exit 0 = pass, 1 = findings,
2 = usage error. One finding per line, each with its rule source.
"""
import argparse
import re
import sys

OPS = "references/operations-workers-servers.md"
CODE = "references/code-and-development-order.md"

SECTIONS = {
    "goal and boundaries": f"{OPS} 1.2 (goal and boundaries)",
    "scientific coding": f"{CODE} 6.1 (four lines for workers)",
    "paths, resources, tools": f"{OPS} 1.2 (paths, hardware, models)",
    "comparison model": f"{OPS} 1.2 (comparison model)",
    "steps": f"{OPS} 1.1 (write, verify, run, confirm start, hand back)",
    "long runs": f"{OPS} 1.2 (long runs)",
    "environment": f"{OPS} 1.2 (environment)",
    "questions": f"{OPS} 1.2 (questions)",
    "permissions": f"{OPS} 1.2 (permissions)",
    "handoff": f"{OPS} 1.1 step 5",
}
SECTION_ALIASES = {"paths, hardware, models": "paths, resources, tools"}
CODING_LINES = ["fail loudly", "no hidden defaults", "record reproducibility", "preserve verified code"]
STEP_WORDS = [("write", "write"), ("verify", "verify"), ("run", "run"), ("confirm start", "confirm start")]
HANDOFF_FIELDS = ["pid", "start time", "expected end"]
WAIT_RE = re.compile(r"\bwait (until|for) (it|the (job|run|training|first epoch|end))\b", re.I)
NEGATED_RE = re.compile(r"\b(do not|don't|never|not) wait\b", re.I)
OTHER_BRIEF_RE = re.compile(r"same as (the )?(other|previous|earlier) brief|see (the )?(other|previous) brief", re.I)
SLEEP_RE = re.compile(r"\bsleep\s+(\d+)")
REL_PATH_RE = re.compile(r"(?<![\w/])\.\.?/")


def split_sections(text):
    sections, current = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            current = m.group(1).strip().lower()
            current = SECTION_ALIASES.get(current, current)
            sections[current] = []
        elif current is not None:
            sections[current].append(line)
    return {k: "\n".join(v) for k, v in sections.items()}


def unfilled(body):
    return not body.strip() or bool(re.search(r"<[^<>\n]+>", body))


def check(text):
    out = []
    secs = split_sections(text)
    for name, src in SECTIONS.items():
        if name not in secs:
            out.append(f"missing section '## {name.title()}' ({src})")
        elif unfilled(secs[name]):
            out.append(f"section '{name}' empty or has unfilled <placeholders> ({src})")

    coding = secs.get("scientific coding", "").lower()
    for line in CODING_LINES:
        if "scientific coding" in secs and line not in coding:
            out.append(f"scientific coding line missing: '{line}' ({CODE} 6.1)")

    paths = secs.get("paths, resources, tools", "")
    if REL_PATH_RE.search(paths):
        out.append(f"relative path in paths section; give absolute paths ({OPS} 1.2)")
    if paths and not re.search(r"(^|\s)(/|[A-Za-z]:\\)\S", paths):
        out.append(f"no absolute path in paths section ({OPS} 1.2)")
    hw = [l for l in paths.splitlines() if re.match(r"^\s*-\s*(resources|hardware)\b", l.lower())]
    if paths and (not hw or not re.search(r"\d", hw[0]) or "check" not in hw[0].lower()):
        out.append(f"resources line must give amounts as actually checked (e.g. GPU count and memory, instrument slots, budget) ({OPS} 1.2 hardware values)")

    steps = secs.get("steps", "")
    numbered = [l.strip() for l in steps.splitlines() if re.match(r"^\s*\d+\.\s", l)]
    low = steps.lower()
    for word, label in STEP_WORDS:
        if steps and word not in low:
            out.append(f"steps lack the '{label}' step ({OPS} 1.1)")
    if steps and "exit status" not in low and "pass/fail count" not in low:
        out.append(f"verify step must read the checks' own exit status or pass/fail counts, not trimmed output ({CODE} 6.3, {OPS} 1.1)")
    if numbered:
        last = numbered[-1].lower()
        if not ("handoff" in last and "completed" in last):
            out.append(f"last step is not the end marker 'write the handoff and mark the task completed' ({OPS} 1.2 end marker)")
    elif steps:
        out.append(f"steps are not a numbered list ({OPS} 1.1)")

    handoff = secs.get("handoff", "").lower()
    for f in HANDOFF_FIELDS:
        if "handoff" in secs and f not in handoff:
            out.append(f"handoff lacks '{f}' ({OPS} 1.1 step 5, 2 item 7)")

    for line in text.splitlines():
        m = WAIT_RE.search(line)
        if m and not NEGATED_RE.search(line):
            out.append(f"brief contains a waiting step '{m.group(0)}'; hand off right after start ({OPS} 1.2)")
    if OTHER_BRIEF_RE.search(text):
        out.append(f"brief refers to another brief; write everything into it ({OPS} 1.2)")
    for m in SLEEP_RE.finditer(text):
        if int(m.group(1)) >= 300:
            out.append(f"long sleep ({m.group(1)} s); waiting belongs to one leader watcher ({OPS} 2 item 7)")
    if re.search(r"\b(pkill|killall)\b", text):
        out.append(f"computational: kill by name pattern; stop only by process ID ({OPS} 3.1)")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Check a worker brief for the required self-contained parts. "
        "Exit 0 = pass, 1 = findings, 2 = usage error."
    )
    ap.add_argument("brief", help="path to the worker brief .md")
    args = ap.parse_args(argv)
    try:
        with open(args.brief, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"error: cannot read {args.brief}: {e}", file=sys.stderr)
        return 2
    if not re.search(r"^##\s", text, re.M):
        print("error: no '## ' sections found", file=sys.stderr)
        return 2
    findings = check(text)
    for line in findings:
        print(line)
    if not findings:
        print("PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
