#!/usr/bin/env python3
"""Check that a domain profile maps every generic term of the research-with-ai
method to the field's own term and states the field's norms for replication,
pre-registration and reporting.

Copy assets/domain_profile.md, fill it with the researcher, save it in the
project as docs/domain-profile.md, then run this script on it.

Exit codes: 0 = no findings, 1 = findings, 2 = usage or file error.
"""
import argparse
import re
import sys

SRC = "SKILL.md, step 3 (domain profile); references/tools-and-rule-layers.md, §3"
TERMS = [
    "condition / variant", "intervention", "outcome measure", "replicate",
    "run-to-run variability", "pilot", "run", "held-out evaluation",
    "reference condition", "resources",
]
NORMS = ["replication", "pre-registration", "reporting"]
PLACEHOLDER = re.compile(r"<[^>]*>")


def table_rows(text):
    """Map first-column cell (lowercased) to the second-column cell."""
    out = {}
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|") or set(s) <= set("|-: "):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) >= 2:
            out.setdefault(cells[0].lower(), cells[1])
    return out


def check(text):
    findings = []
    rows = table_rows(text)
    m = re.search(r"^Field:\s*(.*)$", text, re.M)
    if not m or not m.group(1).strip() or PLACEHOLDER.search(m.group(1)):
        findings.append(f"'Field:' line missing or not filled ({SRC})")
    for name, kind in [(t, "generic term") for t in TERMS] + [(n, "norm") for n in NORMS]:
        val = rows.get(name)
        if val is None:
            findings.append(f"{kind} '{name}' has no row ({SRC})")
        elif not val or PLACEHOLDER.search(val):
            findings.append(f"{kind} '{name}' is not mapped to the field's term ({SRC})")
    return findings


def main(argv=None):
    p = argparse.ArgumentParser(description="Check a domain profile for unmapped generic terms and missing field norms.")
    p.add_argument("profile", help="domain profile (see assets/domain_profile.md)")
    a = p.parse_args(argv)
    try:
        with open(a.profile, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    findings = check(text)
    for line in findings:
        print(line)
    if not findings:
        print("ok: all generic terms and norms mapped")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
