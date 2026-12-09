#!/usr/bin/env python3
"""Check a filled research question card (assets/research_question_card.md).

Checks the rules that can be verified mechanically: required sections and
fields, 2-4 axes each with a falsification condition, out-of-scope items,
a judging rule fixed before results were seen, claim scope for small samples,
the task definition for a new task, benchmark or coding scheme, closest prior work read in full text
(otherwise novelty must be marked provisional), a three-way novelty judgment
per intervention, a claim built on a measured failure, and a fallback.

Exit codes: 0 = no findings, 1 = findings (one per line), 2 = usage error.
Older ML-worded names (data_split, metric, prompts, control_experiments,
usable_data, "DOI or arXiv", "Module") are accepted as aliases.
No network access; reads only the file given as argument.
"""
import argparse
import datetime as dt
import re
import sys

REF_Q = "references/questions-and-judgment-rules.md, §3"
REF_T = "references/topic-and-method-derivation.md"
REF_P = "references/prior-work-and-novelty.md"
REF_PR = "references/principles-and-direction-change.md, §2.1"
REF_E = "references/ai-errors-topic.md, §1.1"

REQUIRED_SECTIONS = [
    "Question", "Records checked", "Axes", "Out of scope", "Judging rule",
    "Rejection condition", "Task definition", "Closest prior work",
    "Novelty", "Fallback",
]
JUDGING_FIELDS = [
    "fixed_on", "results_seen_on", "held_out_data", "threshold",
    "evaluation_target", "outcome_measure", "samples_per_condition",
    "claim_scope", "approved_sentence",
]
# Older (ML-worded) field names still accepted.
FIELD_ALIASES = {
    "data_split": "held_out_data",
    "metric": "outcome_measure",
    "prompts": "instruments_or_prompts",
    "control_experiments": "controls",
    "usable_data": "usable_data_and_resources",
}
HEADER_ALIASES = {
    "doi or arxiv": "doi or preprint id",
    "module": "intervention",
}
NOVELTY_VALUES = {"new mechanism", "new combination of known parts", "not claimable"}
TASK_FIELDS = ["ground_truth_criterion", "label_layers", "excluded_cases",
               "existing_data_usable"]


def is_empty(value):
    v = (value or "").strip()
    return (not v) or v.startswith("<") or v.upper() in {"TODO", "TBD", "?", "-"}


def split_sections(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    sections, current = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            current = m.group(1).strip()
            sections[current] = []
        elif current is not None:
            sections[current].append(line)
    return sections


def fields(lines):
    out = {}
    for line in lines:
        m = re.match(r"^\s*-\s*([a-z_]+)\s*:\s*(.*)$", line)
        if m:
            out[FIELD_ALIASES.get(m.group(1), m.group(1))] = m.group(2).strip()
    return out


def bullets(lines):
    return [l.strip()[1:].strip() for l in lines if l.strip().startswith("-")]


def table_rows(lines):
    rows = [l.strip() for l in lines if l.strip().startswith("|")]
    parsed = []
    for r in rows:
        cells = [c.strip() for c in r.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
            continue
        parsed.append(cells)
    if not parsed:
        return [], []
    header = [HEADER_ALIASES.get(h.lower(), h.lower()) for h in parsed[0]]
    return header, [dict(zip(header, r)) for r in parsed[1:]]


def parse_date(value):
    m = re.search(r"\d{4}-\d{2}-\d{2}", value or "")
    if not m:
        return None
    try:
        return dt.date.fromisoformat(m.group(0))
    except ValueError:
        return None


def check(text):
    f = []
    s = split_sections(text)
    for name in REQUIRED_SECTIONS:
        if name not in s:
            f.append(f"missing section '## {name}' (assets/research_question_card.md)")
    q = fields(s.get("Question", []))
    if "Question" in s:
        if is_empty(q.get("question")):
            f.append(f"question: research question sentence is empty ({REF_T}, §2.1)")
        if not q.get("researcher_confirmed", "").lower().startswith("yes"):
            f.append(f"researcher_confirmed: question sentence not confirmed by the researcher before measuring ({REF_T}, §2.1)")
        for k in ("research_character", "usable_data_and_resources"):
            if is_empty(q.get(k)):
                f.append(f"{k}: confirm with the researcher or state as an assumption before choosing venues ({REF_T}, §1)")
        if is_empty(q.get("venue_fit_criteria")):
            f.append(f"venue_fit_criteria: fit criteria must be agreed with the researcher ({REF_T}, §1)")
        ps = q.get("proof_status", "none").lower()
        if ps and not is_empty(ps) and ps.split()[0] not in {"none", "conjecture", "checked"}:
            f.append(f"proof_status: must be none / conjecture / checked; an unchecked AI proof is a conjecture ({REF_E})")
    r = fields(s.get("Records checked", []))
    if "Records checked" in s:
        if not r.get("own_earlier_work_checked", "").lower().startswith("yes"):
            f.append(f"own_earlier_work_checked: check own and lab earlier work before calling it new ({REF_T}, §1)")
        if not r.get("closed_directions_checked", "").lower().startswith("yes"):
            f.append(f"closed_directions_checked: check log, decisions and rejection list before proposing ({REF_PR}, principle 4)")
    if "Axes" in s:
        header, rows = table_rows(s["Axes"])
        rows = [x for x in rows if not is_empty(x.get("axis"))]
        if not 2 <= len(rows) <= 4:
            f.append(f"Axes: {len(rows)} axes; split the question into 2-4 axes ({REF_Q})")
        for x in rows:
            if is_empty(x.get("falsification condition")):
                f.append(f"Axes {x.get('axis')}: no falsification condition ({REF_Q})")
    if "Out of scope" in s and not [b for b in bullets(s["Out of scope"]) if not is_empty(b)]:
        f.append(f"Out of scope: write what the question does not cover ({REF_Q})")
    j = fields(s.get("Judging rule", []))
    if "Judging rule" in s:
        for k in JUDGING_FIELDS:
            if is_empty(j.get(k)):
                f.append(f"{k}: must be fixed before results ({REF_Q})")
        fixed = parse_date(j.get("fixed_on"))
        seen = parse_date(j.get("results_seen_on"))
        if j.get("fixed_on") and not is_empty(j.get("fixed_on")) and fixed is None:
            f.append(f"fixed_on: not a YYYY-MM-DD date ({REF_Q})")
        if fixed and seen and fixed >= seen:
            f.append(f"fixed_on {fixed} is not before results_seen_on {seen}: rule recorded after results; a new rule is a new plan ({REF_Q})")
        m = re.search(r"\d+", j.get("samples_per_condition", ""))
        scope = j.get("claim_scope", "").lower()
        if m and int(m.group(0)) < 30 and "case report" not in scope:
            f.append(f"claim_scope: samples_per_condition {m.group(0)} < 30, lower claim scope to 'case report' before results ({REF_Q})")
    if "Rejection condition" in s and not [b for b in bullets(s["Rejection condition"]) if not is_empty(b)]:
        f.append(f"Rejection condition: write the result that rejects the hypothesis ({REF_T}, §1)")
    t = fields(s.get("Task definition", []))
    if "Task definition" in s:
        if is_empty(t.get("new_task_or_benchmark")):
            f.append(f"new_task_or_benchmark: state yes or no ({REF_Q})")
        elif t["new_task_or_benchmark"].lower().startswith("yes"):
            for k in TASK_FIELDS:
                if is_empty(t.get(k)) or t[k].lower() == "n/a":
                    f.append(f"{k}: required for a new task, benchmark or coding scheme ({REF_Q})")
    nov = fields(s.get("Novelty", []))
    provisional = nov.get("novelty_status", "").lower().startswith("provisional")
    if "Closest prior work" in s:
        _, rows = table_rows(s["Closest prior work"])
        rows = [x for x in rows if not is_empty(x.get("paper"))]
        if not rows:
            f.append(f"Closest prior work: no row; never judge closeness from memory ({REF_P}, §4.2)")
        for x in rows:
            name = x.get("paper", "?")[:40]
            if is_empty(x.get("doi or preprint id")):
                f.append(f"Closest prior work '{name}': no DOI or preprint id to match the original page ({REF_P}, §4.2)")
            if is_empty(x.get("how we differ")):
                f.append(f"Closest prior work '{name}': difference not stated ({REF_P}, §4.3)")
            depth = x.get("reading depth", "").lower()
            if depth != "full text":
                if not provisional:
                    f.append(f"Closest prior work '{name}': read at '{depth or 'unknown'}', so novelty_status must be provisional ({REF_P}, §4.2)")
            elif is_empty(x.get("sections read")):
                f.append(f"Closest prior work '{name}': record which sections were read ({REF_P}, §4.2)")
    if "Novelty" in s:
        if is_empty(nov.get("novelty_status")):
            f.append(f"novelty_status: final or provisional ({REF_P}, §4.2)")
        for k, why in (("measured_failure", "build the contribution on a failure confirmed by measurement"),
                       ("claim_sentence", "write the single most defensible claim sentence"),
                       ("controls", "write the controls the claim needs")):
            if is_empty(nov.get(k)):
                f.append(f"{k}: {why} ({REF_P}, §5.1)")
        _, rows = table_rows(s["Novelty"])
        rows = [x for x in rows if not is_empty(x.get("intervention"))]
        if not rows:
            f.append(f"Novelty: judge each intervention ({REF_P}, §5.1)")
        for x in rows:
            if x.get("judgment", "").lower() not in NOVELTY_VALUES:
                f.append(f"Novelty intervention '{x.get('intervention')}': judgment must be one of {sorted(NOVELTY_VALUES)} ({REF_P}, §5.1)")
    if "Fallback" in s and not [b for b in bullets(s["Fallback"]) if not is_empty(b)]:
        f.append(f"Fallback: write what will be submitted if the method fails ({REF_P}, §5.3)")
    return f


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("card", help="filled research question card (Markdown)")
    a = ap.parse_args(argv)
    try:
        with open(a.card, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    findings = check(text)
    for line in findings:
        print(line)
    if not findings:
        print("PASS: no findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
