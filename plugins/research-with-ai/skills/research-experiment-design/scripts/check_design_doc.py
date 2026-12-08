#!/usr/bin/env python3
"""Check a filled design document against the mechanically checkable design rules.

The document follows assets/design_document_template.md: `## <Section>` headings
(optional leading number), `- Field: value` lines, and Markdown tables for the
conditions to compare and the matched conditions and resources. Generic field
names are used (replicates, reference condition, pilot ...); the older ML names
(seeds, baseline, smoke, rows ...) are accepted as aliases.

Exit codes: 0 = no findings, 1 = findings printed (one per line), 2 = usage error.
Reads only the file given; writes nothing.
"""
import argparse
import re
import sys

SRC_TEMPLATE = "references/design-dialogue-and-validity.md §1.6"
SRC_ONE_CHANGE = "references/next-row-and-premeasurement.md 03 §7.1; references/principles-experiments.md §2.2 principle 6"

# canonical section -> may it be "not applicable" (with a reason)?
SECTIONS = {
    "premise measurement results": True,
    "constraints to keep": False,
    "research question and problem": False,
    "candidates and decision": True,
    "what is borrowed": True,
    "equations or mechanism": True,
    "mechanism path": True,
    "implementation and switch": True,
    "hypothesis and rejection condition": False,
    "conditions to compare": True,
    "matched conditions and resources": True,
    "reproducibility": True,
    "judging rule": False,
    "benefit and role": True,
    "scientific validity review": False,
    "measurement and loss review": True,
    "same-result check and pilot gate": True,
    "difference from past failed conditions": True,
    "researcher questions": True,
    "decision": False,
    "what to do right after passing": False,
}

# old (ML) heading -> canonical heading
SECTION_ALIASES = {
    "premise check results": "premise measurement results",
    "equations": "equations or mechanism",
    "gradient path": "mechanism path",
    "code location and switch": "implementation and switch",
    "rows to compare": "conditions to compare",
    "comparison conditions": "matched conditions and resources",
    "loss and equation review": "measurement and loss review",
    "same-result check and smoke gate": "same-result check and pilot gate",
    "difference from past failed rows": "difference from past failed conditions",
}

# old (ML) field name -> canonical field name
FIELD_ALIASES = {
    "training budget t": "budget",
    "base": "reference condition",
    "baseline spread": "run-to-run variability",
    "commit": "protocol version",
    "lock file": "environment or materials record",
    "data manifest": "data or sample manifest",
    "random streams": "randomization",
    "baseline runs": "reference runs",
}

# required matched keys: label -> substrings accepted in the Key column
MATCHED_KEYS = {
    "base (ML: base model)": ("base", "reference"),
    "split or allocation": ("split", "allocation"),
    "unit size (ML: batch)": ("unit size", "batch"),
    "total budget (ML: optimizer updates)": ("budget", "optimizer updates", "exposure"),
    "evaluation / outcome measure": ("evaluation", "outcome measure"),
    "replicates (ML: seeds)": ("replicate", "seed"),
}

REPRO_FIELDS = [
    "protocol version", "environment or materials record", "data or sample manifest",
    "configuration", "randomization", "reference runs",
]

DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
NUM = re.compile(r"[-+]?\d+(?:\.\d+)?")
PLACEHOLDER = re.compile(r"<[^<>\n]{0,300}>|\bTODO\b|\bTBD\b")
NA = re.compile(r"^\s*(?:-\s*)?not applicable\b(.*)$", re.I | re.S)
NONE_WORDS = ("none", "-", "—", "baseline", "reference", "none (baseline)", "none (reference)")


def norm_heading(text):
    text = re.sub(r"^\s*\d+(?:\.\d+)*\.?\s*", "", text)
    text = re.sub(r"\s*\(.*\)\s*$", "", text)
    key = text.strip().lower()
    return SECTION_ALIASES.get(key, key)


def split_sections(lines):
    header, sections, cur = [], [], None
    for line in lines:
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m and not line.startswith("###"):
            cur = (norm_heading(m.group(1)), [])
            sections.append(cur)
        elif cur is None:
            header.append(line)
        else:
            cur[1].append(line)
    return header, sections


def fields(body):
    out = {}
    for line in body:
        m = re.match(r"^\s*[-*]\s*([^:|]{1,60}?):\s*(.*)$", line)
        if m:
            k = m.group(1).strip().lower()
            out.setdefault(FIELD_ALIASES.get(k, k), m.group(2).strip())
    return out


def table(body):
    rows = [l.strip() for l in body if l.strip().startswith("|")]
    if len(rows) < 2:
        return [], []
    cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
    head = [c.lower() for c in cells[0]]
    data = [c for c in cells[1:] if not all(re.fullmatch(r":?-{2,}:?", x or "--") for x in c)]
    return head, data


def col(head, *names):
    for i, h in enumerate(head):
        if any(n in h for n in names):
            return i
    return None


def first_num(s):
    m = NUM.search(s or "")
    return float(m.group()) if m else None


def is_na(body):
    text = "\n".join(l for l in body if l.strip()).strip()
    m = NA.match(text)
    if not m:
        return None
    return re.sub(r"^[\s:;,\-–—(]+", "", m.group(1)).strip()


def check(text, before_code=False):
    f = []
    add = lambda msg, src: f.append(f"{msg} ({src})")
    header, sections = split_sections(text.splitlines())
    hfields = fields(header)
    by_key = {}
    for key, body in sections:
        by_key.setdefault(key, body)

    # 1. required sections, order, not-applicable reasons, placeholders
    for key in SECTIONS:
        if key not in by_key:
            add(f"missing section: '{key}' (keep every section; write 'not applicable' and why)", SRC_TEMPLATE)
    if sections and sections[0][0] != "premise measurement results":
        add("premise measurement results must be the first section", SRC_TEMPLATE)
    na = {}
    for key, body in sections:
        reason = is_na(body)
        if reason is not None:
            na[key] = True
            if key in SECTIONS and not SECTIONS[key]:
                add(f"section '{key}' cannot be 'not applicable'", SRC_TEMPLATE)
            elif len(reason.split()) < 3:
                add(f"section '{key}' says 'not applicable' without a reason", SRC_TEMPLATE)
        elif not any(l.strip() for l in body):
            add(f"section '{key}' is empty", SRC_TEMPLATE)
        for l in body:
            if PLACEHOLDER.search(l):
                add(f"unfilled placeholder in '{key}': {l.strip()[:60]}", SRC_TEMPLATE)
                break

    if re.search(r"resources are idle|idle (gpu|resources|instruments)", text, re.I):
        add("'resources are idle' is not a reason for a candidate or experiment",
            "references/design-dialogue-and-validity.md §1.3")

    # 2. status gate
    status = hfields.get("status", "").lower()
    if not status:
        add("header has no 'Status:' line", SRC_TEMPLATE)
    if before_code and status != "read by researcher":
        add(f"build gate: Status is '{status or 'missing'}', must be 'read by researcher' before anything is built or run",
            SRC_TEMPLATE)

    # 3. research question confirmed
    if "research question and problem" in by_key:
        rq = fields(by_key["research question and problem"])
        if not rq.get("research question"):
            add("no 'Research question:' line", "references/design-dialogue-and-validity.md §1.1")
        if not rq.get("confirmed by researcher"):
            add("research question not confirmed by the researcher",
                "references/problem-to-method.md §2.1; references/design-dialogue-and-validity.md §1.1-1.2")

    # 4. candidates: 2-4 numbered, exactly one recommendation
    body = by_key.get("candidates and decision")
    if body is not None and not na.get("candidates and decision"):
        src = "references/design-dialogue-and-validity.md §1.3"
        n = sum(1 for l in body if re.match(r"^\s*\d+\.\s", l))
        if not 2 <= n <= 4:
            add(f"{n} numbered candidates; give 2-4", src)
        recs = [l for l in body if re.match(r"^\s*[-*]?\s*recommendation\s*:", l, re.I)]
        if len(recs) != 1:
            add(f"{len(recs)} 'Recommendation:' lines; give exactly one", src)

    # 5. information-source map after >= 3 blocked candidates
    src = "references/next-row-and-premeasurement.md §1.3"
    blocked = first_num(hfields.get("consecutive blocked candidates", ""))
    if blocked is None:
        add("header has no 'Consecutive blocked candidates:' number", src)
    elif blocked >= 3:
        m = by_key.get("information-source map")
        if m is None or is_na(m) is not None or not any(l.strip() for l in m):
            add(f"{int(blocked)} candidates blocked in a row: write the information-source map first", src)

    # 6. premise check: ceiling and necessary-condition wording
    body = by_key.get("premise measurement results")
    if body is not None and not na.get("premise measurement results"):
        p = fields(body)
        src = SRC_TEMPLATE
        share, gain = first_num(p.get("reachable error share")), first_num(p.get("gain if all fixed"))
        ceil, thr = first_num(p.get("ceiling")), first_num(p.get("adoption threshold"))
        if None in (share, gain, ceil, thr):
            add("premise: need numeric 'Reachable error share', 'Gain if all fixed', 'Ceiling', 'Adoption threshold'", src)
        else:
            if abs(share * gain - ceil) > 1e-6 + 0.01 * abs(share * gain):
                add(f"premise: Ceiling {ceil} != share x gain = {share * gain:g}", src)
            if ceil < thr and "close" not in p.get("ceiling decision", "").lower():
                add(f"premise: ceiling {ceil} < adoption threshold {thr}; close without measuring", src)
        if not DATE.search(p.get("criteria fixed on", "")):
            add("premise: 'Criteria fixed on:' needs a date (criteria before results)",
                "references/principles-experiments.md §2.2 principle 5")
        if "necessary condition" not in "\n".join(body).lower():
            add("premise: state that passing is only a necessary condition (checks without a full run only stop a direction)",
                "references/next-row-and-premeasurement.md §1.4")

    # 7. hypothesis and rejection condition
    if "hypothesis and rejection condition" in by_key:
        h = fields(by_key["hypothesis and rejection condition"])
        for k in ("hypothesis", "rejection condition"):
            if not h.get(k):
                add(f"no '{k.capitalize()}:' line", "references/design-dialogue-and-validity.md §2 falsifiability")

    # 8. conditions: one factor per condition, same replicates
    body = by_key.get("conditions to compare")
    if body is not None and not na.get("conditions to compare"):
        head, data = table(body)
        ki = col(head, "factors changed", "keys changed")
        si = col(head, "replicate", "seed")
        if ki is None or si is None or not data:
            add("conditions table needs columns 'Factors changed' and 'Replicates' and at least one condition", SRC_ONE_CHANGE)
        else:
            reps = set()
            for i, r in enumerate(data):
                keys = r[ki] if ki < len(r) else ""
                parts = [k for k in re.split(r",|;|\+|\band\b", keys) if k.strip()]
                if i == 0:
                    if keys.strip().lower() not in NONE_WORDS:
                        add(f"condition '{r[0]}': the first condition is the reference; 'Factors changed' should be 'none'", SRC_ONE_CHANGE)
                elif len(parts) != 1:
                    add(f"condition '{r[0]}': changes {len(parts)} factors ({keys or 'empty'}); one change per condition", SRC_ONE_CHANGE)
                reps.add(re.sub(r"\s+", "", r[si] if si < len(r) else ""))
            if len(reps) > 1:
                add(f"conditions use different replicates {sorted(reps)}; compare conditions on the same replicates",
                    "references/reproducibility-and-fairness.md §4.2, §5.6")

    # 9. matched conditions and resources, budget, base gap
    body = by_key.get("matched conditions and resources")
    if body is not None and not na.get("matched conditions and resources"):
        head, data = table(body)
        c = fields(body)
        ki, vi, mi = col(head, "key", "condition or resource"), col(head, "value"), col(head, "matched")
        src = "references/reproducibility-and-fairness.md §5.1-5.2"
        if None in (ki, vi, mi):
            add("matched-conditions table needs columns 'Key', 'Value', 'Matched'", src)
        else:
            rows = [r for r in data if ki < len(r)]
            for label, subs in MATCHED_KEYS.items():
                r = next((r for r in rows if any(s in r[ki].lower() for s in subs)), None)
                if r is None:
                    add(f"matched key '{label}' missing", src)
                    continue
                if vi >= len(r) or not r[vi]:
                    add(f"matched key '{label}' has no value", src)
                if mi >= len(r) or r[mi].lower() not in ("yes", "y", "matched"):
                    add(f"matched key '{label}' not matched across methods", src)
        if not c.get("not matched"):
            add("no 'Not matched:' line (state method-specific devices left unmatched)",
                "references/reproducibility-and-fairness.md §5.2")
        bsrc = "references/reproducibility-and-fairness.md §5.3"
        budget = c.get("budget", "")
        if "measured" not in budget.lower():
            add("'Budget:' must come from the new method's measured amount, not the reference's documentation", bsrc)
        if re.search(r"epoch|step", budget, re.I):
            for k in ("epochs", "max step cap"):
                if first_num(c.get(k)) is None:
                    add(f"computational budget: no numeric '{k.capitalize()}:' (state both epochs and step cap)", bsrc)
        lo, base, up, spread = (first_num(c.get(k)) for k in
                                ("lower bound", "reference condition", "upper bound", "run-to-run variability"))
        gsrc = "references/reproducibility-and-fairness.md §5.5"
        if None in (lo, base, up, spread):
            add("need numeric 'Lower bound', 'Reference condition', 'Upper bound', 'Run-to-run variability' under the same conditions", gsrc)
        elif up - base <= abs(spread):
            add(f"remaining gap {up - base:g} is not larger than run-to-run variability {abs(spread):g}; reset conditions before fixing the base", gsrc)

    # 10. reproducibility fields
    body = by_key.get("reproducibility")
    if body is not None and not na.get("reproducibility"):
        r = fields(body)
        for k in REPRO_FIELDS:
            if not r.get(k):
                add(f"reproducibility: no '{k}' entry", "references/reproducibility-and-fairness.md §4.1-4.2")

    # 11. judging rule fixed before results
    if "judging rule" in by_key:
        j = fields(by_key["judging rule"])
        src = "references/principles-experiments.md §2.2 principle 5"
        if not j.get("rule"):
            add("no 'Rule:' line in judging rule", src)
        fixed = DATE.search(j.get("fixed on", ""))
        seen = j.get("results first seen", "")
        if not fixed:
            add("judging rule: 'Fixed on:' needs a date", src)
        if not seen:
            add("judging rule: 'Results first seen:' missing (date or 'none')", src)
        elif fixed and DATE.search(seen) and DATE.search(seen).group() < fixed.group():
            add(f"judging rule fixed on {fixed.group()} after results were seen on {DATE.search(seen).group()}", src)

    return f


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Check a design document for required sections and mechanically checkable design rules "
                    "(one change per condition, same replicates, matched conditions and resources, judging rule "
                    "fixed before results, premise ceiling). Old ML field names are accepted. "
                    "Exit 0 = pass, 1 = findings, 2 = usage error.")
    ap.add_argument("design", help="path to the filled design document (Markdown)")
    ap.add_argument("--before-code", action="store_true",
                    help="also require 'Status: read by researcher' (gate before anything is built or run)")
    args = ap.parse_args(argv)
    try:
        with open(args.design, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        print(f"error: cannot read {args.design}: {e}", file=sys.stderr)
        return 2
    findings = check(text, before_code=args.before_code)
    for line in findings:
        print(line)
    if not findings:
        print("PASS: no findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
