#!/usr/bin/env python3
"""Check a ladder-table CSV against the result-judgment rules.

Usage: python3 check_ladder.py LADDER.csv

Columns are those of assets/ladder_table_template.csv; old ML names
(seeds, reported_seed, seed_spread, metric_name, metric_value) are accepted.
The script reads the file only; it writes nothing and makes no network calls.

Exit codes: 0 = no findings, 1 = findings (one per line), 2 = usage or
input error.
"""
import argparse
import csv
import sys
from datetime import datetime

REQUIRED = [
    "row_id", "parent_row", "change", "change_type", "rule_id",
    "rule_registered_at", "result_seen_at", "outcome_measure", "replicates",
    "reported_replicate", "outcome_value", "variability", "paired_ci_low", "margin",
    "verdict", "result_label", "threshold_changed_after_result",
    "would_pass_original", "diagnosis",
]
# Old (ML) column names accepted so earlier tables still pass.
ALIASES = {
    "seeds": "replicates",
    "reported_seed": "reported_replicate",
    "seed_spread": "variability",
    "metric_name": "outcome_measure",
    "metric_value": "outcome_value",
}
SINGLE_LABELS = {"1-seed result", "single-replicate result"}
VERDICTS = {"adopt", "hold", "revert", "cannot be told apart", "reference"}
CHANGE_TYPES = {"baseline", "add", "remove", "rerun"}
BUNDLE_MARKERS = [" + ", ";", " and ", " & "]
EPS = 1e-12

R_ONE = "references/replicates-aggregation-reporting.md, §7.1; references/principles-judgment.md, §2.2 principle 6"
R_PRE = "references/judgment-and-next-row.md, §1.2"
R_SEED = "references/judgment-and-next-row.md, §1.2 (cherry-picking scope); references/replicates-aggregation-reporting.md, §4.2, §7.1"
R_BAND = "references/replicates-aggregation-reporting.md, §4.2; references/judgment-and-next-row.md, §1.2"
R_FINAL = "references/judgment-and-next-row.md, §1.2"
R_METRIC = "references/principles-judgment.md, §2.2 principle 5; references/replicates-aggregation-reporting.md, §5.6"
R_DIAG = "references/judgment-and-next-row.md, §1.1"


def num(value):
    value = (value or "").strip()
    if not value:
        return None
    return float(value)


def when(value):
    value = (value or "").strip()
    if not value:
        return None
    return datetime.fromisoformat(value)


def repset(value):
    return frozenset(s.strip() for s in (value or "").split("|") if s.strip())


def check(rows):
    findings = []
    by_id = {}

    def add(row_id, msg, src):
        findings.append(f"{row_id}: {msg} [{src}]")

    for r in rows:
        rid = r["row_id"].strip()
        if not rid:
            add("?", "row without row_id", R_ONE)
            continue
        if rid in by_id:
            add(rid, "duplicate row_id", R_ONE)
        by_id[rid] = r

    roots = [r for r in rows if not r["parent_row"].strip()]
    root_spread = None
    if roots:
        root_spread = num(roots[0]["variability"])
        if root_spread is None:
            add(roots[0]["row_id"], "reference row has no measured variability; measure it by repeating the reference condition before judging single-replicate rows", R_BAND)

    rule_metric = {}
    reported = set()
    for r in rows:
        rid = r["row_id"].strip()
        if not rid:
            continue
        parent_id = r["parent_row"].strip()
        parent = by_id.get(parent_id) if parent_id else None
        ctype = r["change_type"].strip()
        verdict = r["verdict"].strip()
        reps = repset(r["replicates"])

        if parent_id and parent is None:
            add(rid, f"parent_row '{parent_id}' not in table", R_ONE)
        if ctype not in CHANGE_TYPES:
            add(rid, f"change_type '{ctype}' not one of {sorted(CHANGE_TYPES)}", R_ONE)
        if verdict not in VERDICTS:
            add(rid, f"verdict '{verdict}' not one of {sorted(VERDICTS)}", R_FINAL)

        change = r["change"].strip()
        if not change:
            add(rid, "change is empty", R_ONE)
        elif ctype in {"add", "remove"} and any(m in f" {change} " for m in BUNDLE_MARKERS):
            add(rid, f"change '{change}' looks like several changes; split into one row per change", R_ONE)

        # Rule fixed before results.
        if not r["rule_id"].strip():
            add(rid, "no rule_id: the judging rule must be registered before results", R_PRE)
        try:
            reg, seen = when(r["rule_registered_at"]), when(r["result_seen_at"])
        except ValueError as exc:
            add(rid, f"bad date ({exc}); use ISO 8601", R_PRE)
            reg = seen = None
        if reg is None or seen is None:
            add(rid, "rule_registered_at and result_seen_at are both required", R_PRE)
        elif reg > seen:
            add(rid, "judging rule recorded after this row's result was seen; it may apply only from the next row", R_PRE)
        changed = r["threshold_changed_after_result"].strip().lower()
        if changed == "yes" and not r["would_pass_original"].strip():
            add(rid, "threshold changed after part of the results: record would_pass_original (yes/no)", R_PRE)

        # One judging score per rule.
        metric = r["outcome_measure"].strip()
        rule = r["rule_id"].strip()
        if rule:
            first = rule_metric.setdefault(rule, (metric, rid))
            if first[0] != metric:
                add(rid, f"outcome measure '{metric}' differs from '{first[0]}' ({first[1]}) under the same rule {rule}; a measure change must be applied to every row and past judgments recomputed", R_METRIC)

        # Same replicates as the row above; one representative replicate for every row.
        if not reps:
            add(rid, "replicates empty", R_SEED)
        if parent is not None and ctype != "rerun" and reps != repset(parent["replicates"]):
            add(rid, f"replicates {sorted(reps)} differ from parent {parent_id} {sorted(repset(parent['replicates']))}; compare rows on the same replicate set", R_SEED)
        rep = r["reported_replicate"].strip()
        if rep:
            reported.add(rep)
            if rep not in reps:
                add(rid, f"reported_replicate {rep} not among the row's replicates", R_SEED)

        # Verdict against the noise band or the final-adoption rule.
        if parent is None or verdict == "reference" or ctype == "rerun":
            continue
        value, pval = num(r["outcome_value"]), num(parent["outcome_value"])
        if value is None or pval is None:
            add(rid, "outcome_value missing for this row or its parent", R_BAND)
            continue
        diff = value - pval
        if len(reps) <= 1:
            if root_spread is None:
                continue
            inside = abs(diff) <= root_spread + EPS
            if inside and verdict != "cannot be told apart":
                add(rid, f"difference {diff:+.4g} is inside the reference variability +/-{root_spread:g}: verdict must be 'cannot be told apart', not '{verdict}'", R_BAND)
            if not inside and verdict == "cannot be told apart":
                add(rid, f"difference {diff:+.4g} is outside the reference variability +/-{root_spread:g}; 'cannot be told apart' does not apply", R_BAND)
        else:
            lo = num(r["paired_ci_low"])
            if verdict == "adopt" and lo is None:
                add(rid, "multi-replicate adoption needs paired_ci_low", R_FINAL)
            elif lo is not None and ctype == "add":
                single = root_spread
                if verdict == "adopt" and lo <= 0:
                    add(rid, f"adopted with paired-interval lower bound {lo:g} <= 0", R_FINAL)
                if verdict == "adopt" and single is not None and diff + EPS < 2 * single:
                    add(rid, f"adopted with difference {diff:+.4g} < 2 x single-replicate variability ({2 * single:g})", R_FINAL)
                if lo <= 0 and r["result_label"].strip() not in SINGLE_LABELS:
                    add(rid, "paired-interval lower bound does not exceed 0: result_label must be '1-seed result' (single-replicate result)", R_FINAL)
            elif lo is not None and ctype == "remove" and verdict == "adopt":
                margin = num(r["margin"])
                if margin is None:
                    add(rid, "removal row needs the pre-set margin", R_FINAL)
                elif lo <= -margin:
                    add(rid, f"removal adopted with lower bound {lo:g} <= -margin ({-margin:g})", R_FINAL)

        if verdict == "revert" and not r["diagnosis"].strip():
            add(rid, "reverted without diagnosis (implementation check, then missing standard techniques)", R_DIAG)

    if len(reported) > 1:
        add("table", f"different representative replicates across rows {sorted(reported)}: report every row with one replicate (no best replicate, site or subgroup per row)", R_SEED)
    return findings


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Check a ladder-table CSV: one change per row, judging rule "
        "fixed before results, same replicate set as the row above, 'cannot be "
        "told apart' inside the reference variability, final-adoption "
        "thresholds, one representative replicate. Old column names seeds, "
        "reported_seed, seed_spread, metric_name, metric_value are accepted. Exit 0 = pass, 1 = findings, 2 = usage error.")
    p.add_argument("csv", help="ladder table CSV (columns of assets/ladder_table_template.csv)")
    a = p.parse_args(argv)
    try:
        with open(a.csv, newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            reader.fieldnames = [ALIASES.get(c.strip(), c.strip()) for c in (reader.fieldnames or [])]
            missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
            if missing:
                print(f"usage error: missing columns {missing}", file=sys.stderr)
                return 2
            rows = [{k: (v or "") for k, v in row.items()} for row in reader]
    except (OSError, UnicodeDecodeError, csv.Error) as exc:
        print(f"usage error: {exc}", file=sys.stderr)
        return 2
    if not rows:
        print("usage error: table has no rows", file=sys.stderr)
        return 2
    try:
        findings = check(rows)
    except ValueError as exc:
        print(f"usage error: non-numeric value ({exc})", file=sys.stderr)
        return 2
    for f in findings:
        print(f)
    if not findings:
        print(f"PASS: {len(rows)} rows checked")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
