#!/usr/bin/env python3
"""Check a research-flow record (CSV) against the stage-movement and
direction-change rules of the research-with-ai method.

Each row is one flow event: entering a stage, staying, going back, or a
direction change. Copy assets/flow_record_template.csv and fill it.

Exit codes: 0 = no findings, 1 = findings, 2 = usage or file error.
Generic field names are used (completed_runs, reference-condition ...); the
older ML names (trained_rows, baseline, development-and-training,
freeze-and-test, trained-rows) are accepted as aliases.
"""
import argparse
import csv
import sys
from datetime import date

SRC = "references/principles-and-flow.md"

STAGES = [
    "preparation", "topic", "method-derivation", "question-and-judgment",
    "prior-work-and-gap", "reference-condition", "design",
    "development-and-runs", "judgment", "direction-review",
    "freeze-and-holdout", "manuscript-and-verification",
]
STAGE_ALIASES = {
    "baseline": "reference-condition",
    "development-and-training": "development-and-runs",
    "freeze-and-test": "freeze-and-holdout",
}
COLUMN_ALIASES = {"trained_rows": "completed_runs"}
CLOSED_ALIASES = {"trained-rows": "completed-runs"}
FORM_ALIASES = {"replace-baseline": "replace-reference"}
MOVES = {"enter", "stay", "back", "direction-change"}
CHANGE_FORMS = {
    "redefine-problem", "replace-reference", "close-direction", "narrow-claim",
    "change-question", "branch-study", "tool-reuse",
}
DECIDERS = {"researcher", "delegated"}
CLOSED_ON = {"completed-runs", "pre-measurement"}
REQUIRED = ["date", "stage", "move", "decision", "decided_by"]
COLUMNS = [
    "date", "stage", "move", "entry_criterion", "entry_criterion_met",
    "outputs", "decision", "decision_id", "decided_by", "researcher_words",
    "change_form", "trigger", "grounds", "conditions", "completed_runs",
    "closed_on",
]


def check(rows):
    findings, notes = [], []
    prev_date = None
    judgment_rules_fixed = False
    test_openings = 0

    def f(n, msg, sec):
        findings.append(f"row {n}: {msg} ({SRC}, {sec})")

    for n, r in enumerate(rows, start=2):  # row 1 is the header
        r = {COLUMN_ALIASES.get(k, k): v for k, v in r.items()}
        g = {k: (r.get(k) or "").strip() for k in COLUMNS}
        g["stage"] = STAGE_ALIASES.get(g["stage"], g["stage"])
        g["closed_on"] = CLOSED_ALIASES.get(g["closed_on"], g["closed_on"])
        for k in REQUIRED:
            if not g[k]:
                f(n, f"missing required field '{k}'", "§3.4")
        try:
            d = date.fromisoformat(g["date"]) if g["date"] else None
        except ValueError:
            d = None
            f(n, f"date '{g['date']}' is not YYYY-MM-DD", "§3.4")
        if d and prev_date and d < prev_date:
            f(n, "date earlier than the previous row; record events in order", "§3.4")
        if d:
            prev_date = d

        stage, move = g["stage"], g["move"]
        if stage and stage not in STAGES:
            f(n, f"unknown stage '{stage}'; use one of the 12 stages", "§3.1")
        if move and move not in MOVES:
            f(n, f"unknown move '{move}'; use enter|stay|back|direction-change", "§3.2")

        # Who decided (principle 1, approval scope).
        dec = g["decided_by"]
        if dec and dec not in DECIDERS:
            f(n, f"decided_by '{dec}': stage moves and direction changes are the researcher's decision", "§2.1 #1, §2.4")
        if dec == "researcher" and (not g["decision_id"] or not g["researcher_words"]):
            f(n, "researcher decision without its number and the researcher's words", "§2.3 #13")
        if dec == "delegated" and not g["grounds"]:
            f(n, "delegated decision without recorded grounds", "§2.1 #1")

        # Moving to a stage needs documented, confirmed outputs.
        if move == "enter":
            if g["entry_criterion_met"].lower() != "yes":
                f(n, "entering a stage before its entry criterion is met", "§3.2")
            if not g["entry_criterion"]:
                f(n, "entering a stage without stating the entry criterion", "§3.2")
            if not g["outputs"]:
                f(n, "entering a stage without documented outputs", "§3.2")
            if stage in ("design", "development-and-runs") and not judgment_rules_fixed:
                f(n, "design or development of an intervention started without fixed judgment criteria", "§3.2")
            if stage == "freeze-and-holdout":
                test_openings += 1
                if test_openings > 1:
                    f(n, "held-out evaluation entered more than once; open held-out data only once after freezing", "§3.2")
            if stage == "question-and-judgment" and g["entry_criterion_met"].lower() == "yes":
                judgment_rules_fixed = True
        if stage == "question-and-judgment" and move != "enter" and g["outputs"]:
            judgment_rules_fixed = True

        # Direction changes take one defined form with trigger and grounds.
        if move == "direction-change":
            form = FORM_ALIASES.get(g["change_form"], g["change_form"])
            if form not in CHANGE_FORMS:
                f(n, f"direction change form '{form}' is not one of the defined forms", "§3.3")
            if not g["trigger"]:
                f(n, "direction change without its trigger", "§3.3")
            if not g["grounds"]:
                f(n, "direction change without grounds (measurements)", "§2.2 #11, §3.4")
            if not g["conditions"]:
                f(n, "direction change without the conditions at the time (reference condition, data split, replicates, rule)", "§2.2 #11, §2.1 #4")
            if form == "close-direction" and g["closed_on"] not in CLOSED_ON:
                f(n, "closed direction must say whether it was closed on completed runs or by pre-measurement", "§2.2 #11")
            try:
                tr = int(g["completed_runs"]) if g["completed_runs"] else None
            except ValueError:
                tr = None
                f(n, f"completed_runs '{g['completed_runs']}' is not an integer", "§3.2")
            if g["closed_on"] != "pre-measurement" and tr is None:
                f(n, "direction change must state how many completed runs the direction has "
                     "(shown to the researcher; no count blocks the move)", "§3.2, §2.2 #11")
    return findings, notes


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Check a research-flow record CSV (stage, entry criterion, "
                    "decision, date, who decided, direction-change form).")
    p.add_argument("csv_file", help="flow record CSV (see assets/flow_record_template.csv)")
    a = p.parse_args(argv)
    try:
        with open(a.csv_file, newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            header = reader.fieldnames or []
            rows = list(reader)
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    header = [COLUMN_ALIASES.get(c, c) for c in header]
    missing = [c for c in COLUMNS if c not in header]
    if missing:
        print(f"error: missing columns: {', '.join(missing)}", file=sys.stderr)
        return 2
    findings, notes = check(rows)
    for line in findings + notes:
        print(line)
    if not findings:
        print(f"ok: {len(rows)} rows, no findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
