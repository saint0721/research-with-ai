#!/usr/bin/env python3
"""Check a research record file against the record format rules.

Kinds (read from the frontmatter `type:` field, or forced with --kind):
  result     result record: the three-line restatement (what was measured, why,
             criterion), criterion fixed on or before the result date, verdict,
             result table columns (compared with, interval, n, measured/estimated,
             resources per condition), decision entries quoting the researcher.
  decisions  decision log: every numbered decision quotes the researcher;
             agent interpretations are labelled `Leader proposal` and unnumbered.
  status     status page: within 40 lines, a one-line current state, next steps.
  topic      topic page (optional wiki): frontmatter, section order,
             [confirmed]/[estimated]/[unverified] marker and a source on every
             current-state item, marker counts, one-sentence summary, no
             confidence scores, 150-line and 400-character limits, measurement
             table columns, optional --index match. `type: wiki` is accepted.

Older field names from computational projects are accepted as aliases
(`cost` for `resources`, `seeds` for `n`, `metric` for `item`).

Exit codes: 0 = no findings, 1 = findings, 2 = usage or input error.
Only reads the files given; writes nothing. Standard library only.
"""
import argparse
import re
import sys
from datetime import date

TOPIC_SECTIONS = [
    "Current state",
    "Configuration",
    "Measurements",
    "Decisions",
    "Open questions and disagreements",
    "Superseded judgments",
    "Ingested sources",
]
TOPIC_FIELDS = ["type", "as_of", "summary", "sources", "confirmed", "estimated", "unverified"]
RESULT_FIELDS = [
    "type", "date", "what_measured", "why_measured", "asked_by", "request_vs_done",
    "decision_affected", "criterion", "criterion_fixed_on", "verdict",
]
VERDICTS = {"adopted", "not adopted", "on hold", "unverified"}
# required column -> accepted names (first is the generic name)
RESULT_COLUMNS = {
    "item": ["item", "outcome", "outcome measure", "metric"],
    "value": ["value"],
    "compared with": ["compared with", "reference", "baseline", "control"],
    "interval": ["interval"],
    "n": ["n", "replicates", "sample size", "seeds"],
    "basis": ["basis"],
    "resources": ["resources", "cost"],
}
MEAS_COLUMNS = ["date", "item", "value", "condition", "source"]
TYPE_ALIASES = {"wiki": "topic", "topic": "topic", "result": "result",
                "decisions": "decisions", "decision-log": "decisions", "status": "status", "index": "status"}
MARKER_RE = re.compile(r"\[(confirmed|estimated|unverified)\]")
SOURCE_RE = re.compile(r"\(source:[^)]+\)|\]\([^)]+\)|\[\[[^\]]+\]\]|repository docs/", re.I)
CONF_SCORE_RE = re.compile(r"confidence(\s+score)?\s*[:=]?\s*\d|\d+\s*%\s*confiden", re.I)
PLACEHOLDER_RE = re.compile(r"<[^<>\n]+>")
QUOTE_RE = re.compile(r"Researcher:\s*[\"“][^\"”]+[\"”]")

REF_WIKI = "references/wiki-and-documents.md"
REF_REPORT = "references/reporting-to-the-researcher.md"
REF_ERR = "references/ai-errors-records.md"


class Findings:
    def __init__(self, path):
        self.path = path
        self.items = []

    def add(self, line, code, msg, src):
        self.items.append(f"{self.path}:{line}: [{code}] {msg} ({src})")


def split_frontmatter(lines):
    """Return (dict, body_start_index). Flat `key: value` YAML only."""
    if not lines or lines[0].strip() != "---":
        return None, 0
    fm = {}
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return fm, i + 1
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", lines[i])
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return None, 0


def parse_date(s):
    try:
        return date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def headings(lines, start, level):
    prefix = "#" * level + " "
    return [(i, l[len(prefix):].strip()) for i, l in enumerate(lines) if i >= start and l.startswith(prefix)]


def section_range(lines, start, name):
    h2 = headings(lines, start, 2)
    for k, (i, title) in enumerate(h2):
        if title.lower() == name.lower():
            hi = h2[k + 1][0] if k + 1 < len(h2) else len(lines)
            return i + 1, hi
    return None


def table_header(lines, lo, hi):
    for i in range(lo, hi):
        if lines[i].lstrip().startswith("|") and i + 1 < hi and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            cols = [c.strip().lower() for c in lines[i].strip().strip("|").split("|")]
            rows = []
            j = i + 2
            while j < hi and lines[j].lstrip().startswith("|"):
                rows.append((j, [c.strip() for c in lines[j].strip().strip("|").split("|")]))
                j += 1
            return i, cols, rows
    return None, None, []


def bullets(lines, lo, hi):
    return [i for i in range(lo, hi) if lines[i].startswith("- ")]


def check_placeholders(lines, f):
    for i, l in enumerate(lines):
        m = PLACEHOLDER_RE.search(l)
        if m and not l.lstrip().startswith("<!--"):
            f.add(i + 1, "P1", "unfilled template placeholder " + m.group(0), "copy the template and fill every field")


def check_decision_lines(lines, idxs, f):
    for i in idxs:
        l = lines[i]
        has_num = re.search(r"\bD\d+\b", l)
        leader = re.search(r"leader proposal", l, re.I)
        if has_num and leader:
            f.add(i + 1, "R6", "a leader proposal carries a decision number; it is not a decision until the researcher confirms it", REF_ERR + ", 07 §1.3")
        elif has_num and not QUOTE_RE.search(l):
            f.add(i + 1, "R6", "decision without the researcher's own words (Researcher: \"...\")", REF_ERR + ", 07 §1.3; " + REF_REPORT + ", 00 §2.3")
        elif not has_num and not leader:
            f.add(i + 1, "R6", "decision entry has neither a decision number nor a `Leader proposal` label", REF_WIKI + ", 01 §5.2")


def check_topic(lines, f, index_text=None):
    fm, body = split_frontmatter(lines)
    if fm is None:
        f.add(1, "W1", "missing frontmatter header (as-of date, summary, source count, marker counts)", REF_WIKI + ", 01 §5.2")
        fm, body = {}, 0
    for k in TOPIC_FIELDS:
        if not fm.get(k):
            f.add(1, "W1", f"frontmatter field `{k}` missing or empty", REF_WIKI + ", 01 §5.2")
    if fm.get("as_of") and not parse_date(fm["as_of"]):
        f.add(1, "W1", "as_of is not a YYYY-MM-DD date", REF_WIKI + ", 01 §5.2")
    summary = fm.get("summary", "")
    if summary and len(re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", summary.strip())) > 1:
        f.add(1, "W2", "summary is longer than one sentence; rewrite the whole sentence instead of appending", REF_WIKI + ", 01 §5.2")
    if index_text is not None and summary and summary not in index_text:
        f.add(1, "W10", "summary does not appear verbatim in the status page", REF_WIKI + ", 01 §5.2")

    h2 = headings(lines, body, 2)
    canon = [s.lower() for s in TOPIC_SECTIONS]
    last = -1
    for i, t in h2:
        if t.lower() not in canon:
            f.add(i + 1, "W3", f"section `{t}` is not in the page skeleton {TOPIC_SECTIONS}", REF_WIKI + ", 01 §5.2")
            continue
        pos = canon.index(t.lower())
        if pos < last:
            f.add(i + 1, "W3", f"section `{t}` is out of order; order is " + " -> ".join(TOPIC_SECTIONS), REF_WIKI + ", 01 §5.2")
        last = max(last, pos)
    if "current state" not in [t.lower() for _, t in h2]:
        f.add(body + 1, "W3", "no `Current state` section", REF_WIKI + ", 01 §5.2")

    counts = {"confirmed": 0, "estimated": 0, "unverified": 0}
    rng = section_range(lines, body, "Current state")
    if rng:
        lo, hi = rng
        subs = [(i, t) for i, t in headings(lines, lo, 3) if i < hi]
        for i in bullets(lines, lo, hi):
            m = MARKER_RE.findall(lines[i])
            for k in m:
                counts[k] += 1
            if not m:
                f.add(i + 1, "W4", "current-state item without a [confirmed]/[estimated]/[unverified] marker", REF_WIKI + ", 01 §5.2")
            if not SOURCE_RE.search(lines[i]):
                f.add(i + 1, "W4", "current-state item without a source reference", REF_WIKI + ", 01 §5.2")
        if subs:
            s_hi = subs[1][0] if len(subs) > 1 else hi
            n = len(bullets(lines, subs[0][0] + 1, s_hi))
            if not 2 <= n <= 3:
                f.add(subs[0][0] + 1, "W11", f"first current-state sub-section has {n} items; it should state in 2-3 items what the page covers", REF_WIKI + ", 01 §5.2")
    for k, v in counts.items():
        if fm.get(k, "").isdigit() and int(fm[k]) != v:
            f.add(1, "W5", f"frontmatter {k}={fm[k]} but the current state has {v}", REF_WIKI + ", 01 §5.2")

    for i, l in enumerate(lines):
        if CONF_SCORE_RE.search(l):
            f.add(i + 1, "W6", "confidence score used; use the three markers instead", REF_WIKI + ", 01 §5.2")
        if len(l) > 400:
            f.add(i + 1, "W8", f"line is {len(l)} characters (limit 400)", REF_WIKI + ", 01 §5.3")
    if len(lines) > 150:
        f.add(151, "W7", f"page has {len(lines)} lines (limit 150); archive old content and rewrite", REF_WIKI + ", 01 §5.2")

    mr = section_range(lines, body, "Measurements")
    if mr:
        hi_i, cols, _ = table_header(lines, *mr)
        if cols is None:
            f.add(mr[0], "W9", "Measurements section has no table", REF_WIKI + ", 01 §5.2")
        else:
            miss = [c for c in MEAS_COLUMNS if c not in cols]
            if miss:
                f.add(hi_i + 1, "W9", f"measurement table lacks columns {miss}", REF_WIKI + ", 01 §5.2")


def check_result(lines, f):
    fm, body = split_frontmatter(lines)
    if fm is None:
        f.add(1, "R1", "missing header; put what was measured, why and the criterion in the header", REF_REPORT + ", 00 §4.3")
        fm, body = {}, 0
    for k in RESULT_FIELDS:
        if not fm.get(k):
            f.add(1, "R1", f"header field `{k}` missing or empty", REF_REPORT + ", 00 §4.3")
    v = fm.get("verdict", "").lower()
    if v and v not in VERDICTS:
        f.add(1, "R2", f"verdict `{v}` is not one of {sorted(VERDICTS)}", REF_REPORT + ", 00 §4.3")
    d, c = parse_date(fm.get("date")), parse_date(fm.get("criterion_fixed_on"))
    if fm.get("date") and not d:
        f.add(1, "R3", "date is not YYYY-MM-DD", REF_REPORT + ", 00 §4.3")
    if fm.get("criterion_fixed_on") and not c:
        f.add(1, "R3", "criterion_fixed_on is not YYYY-MM-DD", REF_REPORT + ", 00 §4.3")
    if d and c and c > d:
        f.add(1, "R3", "criterion was fixed after the result date; the threshold must be fixed before the numbers", REF_REPORT + ", 00 §4.3; " + REF_REPORT + ", 00 §5")

    rr = section_range(lines, body, "Result")
    sw = section_range(lines, body, "So what changes")
    if not rr:
        f.add(body + 1, "R4", "no `Result` section", REF_REPORT + ", 00 §4.3")
    if not sw:
        f.add(body + 1, "R4", "no `So what changes` section after the result", REF_REPORT + ", 00 §4.3")
    if rr and sw and sw[0] < rr[0]:
        f.add(sw[0], "R4", "`So what changes` comes before `Result`", REF_REPORT + ", 00 §4.3")
    if rr:
        hi_i, cols, rows = table_header(lines, *rr)
        if cols is None:
            f.add(rr[0], "R5", "Result section has no comparison table", REF_REPORT + ", 00 §4.3")
        else:
            miss = [k for k, names in RESULT_COLUMNS.items() if not any(n in cols for n in names)]
            if miss:
                f.add(hi_i + 1, "R5", f"result table lacks columns {miss} (outcome, reference condition, interval, sample size, measured vs estimated, resources per condition)",
                      "references/external-documents.md, 04 §1, §3; references/fairness-costs.md, 03 §5.2")
            if "basis" in cols:
                b = cols.index("basis")
                for j, row in rows:
                    val = row[b].lower() if b < len(row) else ""
                    if val not in ("measured", "estimated"):
                        f.add(j + 1, "R5", f"basis `{val}` must be `measured` or `estimated`", "references/external-documents.md, 04 §1")

    dr = section_range(lines, body, "Decisions")
    if dr:
        check_decision_lines(lines, bullets(lines, *dr), f)


def check_decisions(lines, f):
    _, body = split_frontmatter(lines)
    idx = bullets(lines, body, len(lines))
    if not idx:
        f.add(body + 1, "R6", "decision log has no entries", REF_WIKI + ", 01 §5.2")
    check_decision_lines(lines, idx, f)


def check_status(lines, f):
    _, body = split_frontmatter(lines)
    if len(lines) > 40:
        f.add(41, "S1", f"status page has {len(lines)} lines (limit 40); move finished stages to the log", REF_WIKI + ", 01 §5.1")
    cs = section_range(lines, body, "Current state")
    if not cs:
        f.add(body + 1, "S2", "no `Current state` section", REF_WIKI + ", 01 §5.1")
    else:
        text = [l for l in lines[cs[0]:cs[1]] if l.strip()]
        if len(text) != 1:
            f.add(cs[0], "S2", f"current state should be one line, found {len(text)}", REF_WIKI + ", 01 §5.1")
    if not section_range(lines, body, "Next steps"):
        f.add(body + 1, "S3", "no `Next steps` section", REF_WIKI + ", 01 §5.1")
    rd = section_range(lines, body, "Recent decisions")
    if rd:
        check_decision_lines(lines, bullets(lines, *rd), f)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="Markdown file to check")
    ap.add_argument("--kind", choices=["result", "decisions", "status", "topic", "wiki"], help="force the kind instead of reading `type:`")
    ap.add_argument("--index", help="status page; checks a topic page summary appears in it verbatim")
    a = ap.parse_args(argv)
    try:
        with open(a.file, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        index_text = None
        if a.index:
            with open(a.index, encoding="utf-8") as fh:
                index_text = fh.read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    kind = a.kind
    if not kind:
        fm, _ = split_frontmatter(lines)
        kind = (fm or {}).get("type")
    kind = TYPE_ALIASES.get(kind)
    if not kind:
        print("error: cannot tell the kind; set `type:` (result, decisions, status, topic) in the frontmatter or pass --kind", file=sys.stderr)
        return 2
    f = Findings(a.file)
    check_placeholders(lines, f)
    {"topic": lambda: check_topic(lines, f, index_text),
     "result": lambda: check_result(lines, f),
     "decisions": lambda: check_decisions(lines, f),
     "status": lambda: check_status(lines, f)}[kind]()
    for x in f.items:
        print(x)
    if f.items:
        print(f"{len(f.items)} finding(s)")
        return 1
    print(f"OK: {a.file} passes the {kind} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
