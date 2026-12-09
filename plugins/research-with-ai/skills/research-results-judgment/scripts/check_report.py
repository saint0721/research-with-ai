#!/usr/bin/env python3
"""Check a filled verdict report (assets/verdict_report_template.md).

Usage: python3 check_report.py REPORT.md

Checks that the required fields are filled, that a row that did not improve
opens with the implementation check and the missing-standard-techniques line,
that the verdict uses the fixed vocabulary, and that the comparison is not an
expectation sentence. Reads the file only; no writes, no network.

Exit codes: 0 = no findings, 1 = findings (one per line), 2 = usage error.
"""
import argparse
import re
import sys

R_DIAG = "references/judgment-and-next-row.md, §1.1"
R_PRE = "references/judgment-and-next-row.md, §1.2"
R_ASIS = "references/judgment-and-next-row.md, §1.2; references/principles-judgment.md, §2.2 principle 5"
R_CLAIM = "references/ai-errors-judgment.md, §1.2"
R_SPREAD = "references/replicates-aggregation-reporting.md, §4.2, §5.6"
R_EVAL = "references/judgment-and-next-row.md, §2"
R_UNIT = "references/ai-errors-judgment.md, §1.2 (numeric unit errors)"

# Each field: accepted label prefixes (generic first, old ML label as alias).
REQUIRED = [
    (("Outcome measure (registered rule", "Judging score (registered rule"), R_PRE),
    (("Difference from the row above",), R_UNIT),
    (("Reference variability used", "Baseline spread used"), R_SPREAD),
    (("Other scores, including unfavourable ones",), R_ASIS),
    (("Verdict (adopt / hold / revert / cannot be told apart)",), R_PRE),
    (("Rule applied and whether it was fixed before results",), R_PRE),
    (("Compared against (paper claim, base rate, comparison reference)",), R_CLAIM),
    (("Replicates, paired interval, unit and resamples", "Seeds, paired interval, unit and resamples"), R_SPREAD),
    (("Deviations from the pre-registered plan",), R_EVAL),
    (("Leakage checklist",), R_EVAL),
]
DIAG = [
    (("Implementation check",), R_DIAG),
    (("Missing standard techniques",), R_DIAG),
]
NOT_IMPROVED = {"hold", "revert", "cannot be told apart"}
VERDICTS = NOT_IMPROVED | {"adopt"}


def fields(text):
    """Map each '- Label: value' bullet to (value, line number)."""
    out = {}
    for n, line in enumerate(text.splitlines(), 1):
        m = re.match(r"\s*-\s+((?:[^:(]|\([^)]*\))+):\s*(.*)$", line)
        if m:
            out.setdefault(m.group(1).strip(), (m.group(2).strip(), n))
    return out


def lookup(fs, prefixes):
    if isinstance(prefixes, str):
        prefixes = (prefixes,)
    for label, val in fs.items():
        if label.startswith(prefixes):
            return val
    return None


def check(text):
    findings = []
    fs = fields(text)
    for prefixes, src in REQUIRED:
        got = lookup(fs, prefixes)
        if got is None or not got[0]:
            findings.append(f"missing or empty field '{prefixes[0]}' [{src}]")

    verdict = (lookup(fs, "Verdict (") or ("", 0))[0].lower().strip()
    if verdict and verdict not in VERDICTS:
        findings.append(f"verdict '{verdict}' not one of {sorted(VERDICTS)} [{R_PRE}]")

    if verdict in NOT_IMPROVED:
        diag_lines = []
        for prefixes, src in DIAG:
            got = lookup(fs, prefixes)
            if got is None or not got[0]:
                findings.append(f"row did not improve: '{prefixes[0]}' line is empty; diagnose before discarding [{src}]")
            else:
                diag_lines.append(got[1])
        result_line = lookup(fs, REQUIRED[0][0])
        if diag_lines and result_line and max(diag_lines) > result_line[1]:
            findings.append(f"diagnosis lines must open the report, before the measured result [{R_DIAG}]")

    comp = (lookup(fs, "Compared against") or ("", 0))[0].lower()
    if re.search(r"\bexpect(ed|ation)?\b|기대", comp):
        findings.append(f"comparison names an expectation; judge against the paper's claim, base rate and comparison reference [{R_CLAIM}]")

    diff = (lookup(fs, "Difference from the row above") or ("", 0))[0].lower()
    if diff and not re.search(r"(pp|percentage point|%|relative|absolute|point)", diff):
        findings.append(f"difference has no unit (percentage points vs relative) [{R_UNIT}]")
    return findings


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Check a filled verdict report for required fields, "
        "diagnosis-first order for rows that did not improve, verdict "
        "vocabulary and claim-based comparison. Old labels 'Judging score', "
        "'Baseline spread used' and 'Seeds, ...' are accepted. Exit 0 = pass, 1 = findings, "
        "2 = usage error.")
    p.add_argument("report", help="Markdown file copied from assets/verdict_report_template.md")
    a = p.parse_args(argv)
    try:
        with open(a.report, encoding="utf-8") as fh:
            text = fh.read()
    except (OSError, UnicodeDecodeError) as exc:
        print(f"usage error: {exc}", file=sys.stderr)
        return 2
    findings = check(text)
    for f in findings:
        print(f)
    if not findings:
        print("PASS: report fields complete")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
