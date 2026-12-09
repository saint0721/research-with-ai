#!/usr/bin/env python3
"""Check an improvement-candidate note (Markdown) against the method-improvement
rules: five fields per line, at most 300 characters, general lesson wording
(when -> what -> why, no numbers or paths), a target document/chapter, a kind
of change, and deletion after 14 days without an answer.

Candidate lines are bullet lines under the '## Candidates' heading, in the form
  - YYYY-MM-DD / signal / lesson / target / kind

Exit codes: 0 = no findings, 1 = findings, 2 = usage or file error.
"""
import argparse
import re
import sys
from datetime import date

SRC = "references/method-improvement.md"
KINDS = {"add", "edit"}
MAX_CHARS = 300
MAX_AGE_DAYS = 14
TARGET_RE = re.compile(r"\b0[0-8]\b|project instructions|repository instructions", re.I)
PATHLIKE_RE = re.compile(r"[~\\]|\.[A-Za-z0-9]{1,4}\b|https?:")


def candidate_lines(text):
    in_section = False
    for n, line in enumerate(text.splitlines(), start=1):
        if line.startswith("## "):
            in_section = line.strip().lower() == "## candidates"
            continue
        if in_section and line.lstrip().startswith("- "):
            yield n, line.lstrip()[2:].strip()


def check(text, today):
    findings = []

    def f(n, msg, sec):
        findings.append(f"line {n}: {msg} ({SRC}, {sec})")

    seen = {}
    for n, body in candidate_lines(text):
        if len(body) > MAX_CHARS:
            f(n, f"{len(body)} characters; a candidate line is at most {MAX_CHARS}", "§7.2 step 4")
        parts = [p.strip() for p in body.split(" / ")]
        if len(parts) != 5:
            f(n, f"{len(parts)} fields; need date / signal / lesson / target / kind", "§7.2 step 4")
            continue
        d, signal, lesson, target, kind = parts
        try:
            dd = date.fromisoformat(d)
            age = (today - dd).days
            if age > MAX_AGE_DAYS:
                f(n, f"{age} days without an answer; delete the line (do not log it)", "§7.2 step 4")
        except ValueError:
            f(n, f"date '{d}' is not YYYY-MM-DD", "§7.2 step 4")
        if not signal:
            f(n, "empty signal", "§7.2 step 4")
        if lesson.count("→") < 2 and lesson.count("->") < 2:
            f(n, "lesson is not in 'when → what → why' form", "§7.2 step 4")
        if re.search(r"\d", lesson):
            f(n, "lesson contains numbers; keep the case in the signal column", "§7.2 step 4, §7.3")
        if PATHLIKE_RE.search(lesson):
            f(n, "lesson contains a path, file name or link; write it in general form", "§7.2 step 4, §7.3")
        if not TARGET_RE.search(target):
            f(n, f"target '{target}' does not name a method document (00-08) or project instructions", "§7.2 step 2")
        if kind.lower() not in KINDS:
            f(n, f"kind '{kind}' must be add or edit (no wholesale rewrite)", "§7.2 step 3, §7.3")
        key = lesson.lower()
        if key in seen:
            f(n, f"same lesson as line {seen[key]}; add the signal to that line instead", "§7.2 step 4")
        else:
            seen[key] = n
    return findings


def main(argv=None):
    p = argparse.ArgumentParser(description="Check an improvement-candidate note.")
    p.add_argument("note", help="candidate note (see assets/improvement_candidates_template.md)")
    p.add_argument("--today", help="reference date YYYY-MM-DD for the 14-day rule (default: today)")
    a = p.parse_args(argv)
    try:
        today = date.fromisoformat(a.today) if a.today else date.today()
    except ValueError:
        print(f"error: --today '{a.today}' is not YYYY-MM-DD", file=sys.stderr)
        return 2
    try:
        with open(a.note, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    findings = check(text, today)
    for line in findings:
        print(line)
    if not findings:
        print("ok: no findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
