#!/usr/bin/env python3
"""Check a filled claim-evidence matrix (CSV) for mechanically verifiable rules.

Usage:
    python3 scripts/check_claims.py assets/example_claim_evidence_matrix.csv

Exit codes: 0 = no findings, 1 = findings, 2 = usage error.
Each finding is printed on one line with the rule source in parentheses.
Reads only the given file; writes nothing.
"""
import argparse
import csv
import sys

REQUIRED = ["claim_id", "claim_text", "claim_type", "wording", "kind",
            "evidence_type", "evidence_location", "scope", "status"]
COLUMNS = REQUIRED + ["evaluation_set", "interval_low", "interval_high", "number_placeholder",
                      "report_value", "manuscript_value", "citation_status",
                      "manuscript_location"]
# Older ML-worded files still pass: column and value aliases.
COLUMN_ALIASES = {"split": "evaluation_set", "number_macro": "number_placeholder"}
VALUE_ALIASES = {
    "evaluation_set": {"val": "development", "validation": "development", "test": "held_out"},
    "claim_type": {"ablation": "component_test"},
}
ENUMS = {
    "claim_type": {"main_comparison", "component_test", "analysis", "background", "limitation"},
    "wording": {"outperforms", "comparable", "may", "states"},
    "kind": {"measured", "inferred", "estimated"},
    "evidence_type": {"measurement", "figure", "citation"},
    "evaluation_set": {"development", "held_out", "both", "na", ""},
    "citation_status": {"verified", "UNVERIFIED", "na", ""},
    "status": {"keep", "weaken", "withdraw", "fill_gap"},
}
SRC_CLAIM = "references/writing.md, §1"
SRC_SPLIT = "references/writing.md, §5.1"
SRC_NUM = "references/mock-review-and-verification.md, §2"
SRC_CITE = "references/mock-review-and-verification.md, §2.1"


def to_float(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def normalize(row):
    out = {}
    for key, val in row.items():
        if key is None:
            continue
        key = COLUMN_ALIASES.get(key.strip(), key.strip())
        val = (val or "").strip()
        out[key] = VALUE_ALIASES.get(key, {}).get(val, val)
    return out


def check_rows(rows):
    rows = [normalize(r) for r in rows]
    findings = []
    seen = set()
    if not rows:
        findings.append((0, "C-empty", "no claim rows; list every claim the text makes", SRC_CLAIM))
    for i, row in enumerate(rows, start=2):  # header is line 1
        get = lambda k: (row.get(k) or "").strip()
        cid = get("claim_id") or f"line{i}"
        for key in REQUIRED:
            if not get(key):
                findings.append((i, "C-required", f"{cid}: '{key}' is empty; a claim without evidence and scope is left out", SRC_CLAIM))
        for key, allowed in ENUMS.items():
            val = get(key)
            if val and val not in allowed:
                findings.append((i, "C-enum", f"{cid}: '{key}'='{val}' not in {sorted(a for a in allowed if a)}", SRC_CLAIM))
        if get("claim_id"):
            if cid in seen:
                findings.append((i, "C-dup", f"{cid}: duplicate claim_id", SRC_CLAIM))
            seen.add(cid)

        status = get("status")
        active = status in ("keep", "")
        if get("wording") == "outperforms" and active:
            lo, hi = to_float(get("interval_low")), to_float(get("interval_high"))
            if lo is None or hi is None:
                findings.append((i, "C-outperforms", f"{cid}: 'outperforms' needs a paired interval (interval_low, interval_high)", SRC_NUM))
            elif lo <= 0:
                findings.append((i, "C-outperforms", f"{cid}: paired interval [{lo}, {hi}] does not exclude 0; weaken to 'comparable' or withdraw", SRC_NUM))

        ctype, eset = get("claim_type"), get("evaluation_set")
        if ctype == "main_comparison" and eset not in ("held_out", "both"):
            findings.append((i, "C-evalset", f"{cid}: the final comparison is reported on the held-out evaluation (evaluation_set='{eset}')", SRC_SPLIT))
        if ctype == "component_test" and eset not in ("development", "both"):
            findings.append((i, "C-evalset", f"{cid}: component tests and design choices are made on development data, not the held-out evaluation (evaluation_set='{eset}')", SRC_SPLIT))

        if get("evidence_type") == "measurement" and not get("number_placeholder"):
            findings.append((i, "C-placeholder", f"{cid}: measured number has no placeholder (macro, field or linked cell) checked against the result report", SRC_NUM))
        rv, mv = get("report_value"), get("manuscript_value")
        if rv and mv:
            fr, fm = to_float(rv), to_float(mv)
            same = (fr == fm) if (fr is not None and fm is not None) else (rv == mv)
            if not same:
                findings.append((i, "C-value", f"{cid}: manuscript value {mv} != result report value {rv}", SRC_NUM))

        if get("evidence_type") == "citation":
            cs = get("citation_status")
            if cs not in ("verified", "UNVERIFIED"):
                findings.append((i, "C-citation", f"{cid}: citation support not checked; set 'verified' or 'UNVERIFIED' after retrieving the source passage", SRC_CITE))
            elif cs == "UNVERIFIED" and active:
                findings.append((i, "C-citation", f"{cid}: claim kept on an UNVERIFIED citation; retrieve the passage or change the claim", SRC_CITE))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check a claim-evidence matrix CSV (columns: " + ", ".join(COLUMNS)
        + "). Old column names 'split' (val/test) and 'number_macro', and claim_type 'ablation', are accepted.",
        epilog="Exit 0 = pass, 1 = findings, 2 = usage error.")
    parser.add_argument("csv_file", help="filled claim-evidence matrix CSV")
    args = parser.parse_args(argv)
    try:
        with open(args.csv_file, newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            header = reader.fieldnames or []
            header = [COLUMN_ALIASES.get(h.strip(), h.strip()) for h in header]
            missing = [c for c in REQUIRED if c not in header]
            if missing:
                print(f"{args.csv_file}: missing columns {missing}", file=sys.stderr)
                return 2
            rows = list(reader)
    except OSError as exc:
        print(f"cannot read {args.csv_file}: {exc}", file=sys.stderr)
        return 2
    findings = check_rows(rows)
    for line, rule, msg, src in findings:
        print(f"{args.csv_file}:{line}: [{rule}] {msg} ({src})")
    if not findings:
        print(f"{args.csv_file}: {len(rows)} claims, no findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
