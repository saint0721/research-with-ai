#!/usr/bin/env python3
"""Check a paper ledger CSV (assets/paper_ledger.csv).

Checks: required columns; allowed values for reading_depth, relation,
closest and judged_by; an identifier and looked-up bibliographic data for
every row placed in the manuscript; closest prior work read in full text
with a stated difference; AI-judged rows placed in the manuscript (the
researcher must be asked first); duplicate identifiers.

Exit codes: 0 = no findings, 1 = findings (one per line), 2 = usage error.
The older column name doi_or_arxiv is accepted as an alias.
No network access; reads only the file given as argument.
"""
import argparse
import csv
import sys

REF_L = "references/prior-work-and-novelty.md, 01 §5.5"
REF_C = "references/prior-work-and-novelty.md, §4.2"
REF_D = "references/prior-work-and-novelty.md, §4.3"

COLUMNS = ["paper", "first_author", "year", "venue", "doi_or_preprint_id",
           "metadata_checked", "reading_depth", "relation", "closest",
           "how_we_differ", "manuscript_place", "bib_key", "judged_by", "source"]
DEPTHS = {"full text", "abstract", "summary", "title"}
ALIASES = {"doi_or_arxiv": "doi_or_preprint_id"}  # older column name
RELATIONS = {"base", "comparison", "threat", "component", "background", "concurrent"}
JUDGES = {"researcher", "ai"}


def check_rows(header, rows):
    f = []
    header = [ALIASES.get(h, h) for h in header]
    rows = [{ALIASES.get(k, k): v for k, v in r.items()} for r in rows]
    missing = [c for c in COLUMNS if c not in header]
    if missing:
        return [f"missing columns: {', '.join(missing)} ({REF_L})"]
    seen = {}
    for i, r in enumerate(rows, start=2):
        g = {k: (r.get(k) or "").strip() for k in COLUMNS}
        tag = f"row {i} '{g['paper'][:40]}'"
        if not g["paper"]:
            f.append(f"row {i}: paper is empty ({REF_L})")
        if not g["doi_or_preprint_id"]:
            f.append(f"{tag}: no DOI or preprint id; bibliographic data must be looked up by id ({REF_C})")
        else:
            key = g["doi_or_preprint_id"].lower()
            if key in seen:
                f.append(f"{tag}: duplicate id of row {seen[key]}; one row per paper ({REF_L})")
            seen[key] = i
        for k in ("first_author", "year", "venue"):
            if not g[k]:
                f.append(f"{tag}: {k} empty; match title, first author, year and venue on the original page ({REF_C})")
        if g["metadata_checked"].lower() not in {"yes", "no"}:
            f.append(f"{tag}: metadata_checked must be yes or no ({REF_C})")
        if g["reading_depth"].lower() not in DEPTHS:
            f.append(f"{tag}: reading_depth '{g['reading_depth']}' not in {sorted(DEPTHS)} ({REF_C})")
        if g["relation"].lower() not in RELATIONS:
            f.append(f"{tag}: relation '{g['relation']}' not in {sorted(RELATIONS)} ({REF_L})")
        if g["closest"].lower() not in {"yes", "no"}:
            f.append(f"{tag}: closest must be yes or no ({REF_L})")
        if g["judged_by"].lower() not in JUDGES:
            f.append(f"{tag}: judged_by must be researcher or AI ({REF_L})")
        if g["closest"].lower() == "yes":
            if g["reading_depth"].lower() != "full text":
                f.append(f"{tag}: closest prior work read at '{g['reading_depth']}'; judgment is provisional until the full text is read ({REF_C})")
            if not g["how_we_differ"]:
                f.append(f"{tag}: closest prior work without a difference sentence ({REF_D})")
        if g["manuscript_place"]:
            if g["metadata_checked"].lower() != "yes":
                f.append(f"{tag}: placed in the manuscript but bibliographic data not looked up by id ({REF_C})")
            if g["judged_by"].lower() == "ai":
                f.append(f"{tag}: AI-judged row placed in the manuscript; ask the researcher first ({REF_L})")
    return f


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ledger", help="paper ledger CSV")
    a = ap.parse_args(argv)
    try:
        with open(a.ledger, newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            header = [h.strip() for h in (reader.fieldnames or [])]
            reader.fieldnames = header
            rows = list(reader)
    except (OSError, csv.Error) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    findings = check_rows(header, rows)
    for line in findings:
        print(line)
    if not findings:
        print(f"PASS: {len(rows)} rows, no findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
