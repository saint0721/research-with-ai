#!/usr/bin/env python3
"""Lint a document meant for external readers (result report, design description,
proposal body) for execution terms and internal traces.

Flags: inline code and code blocks, file and folder paths, code-style identifiers
(snake_case, camelCase), commit hashes, replicate or batch identifiers (seed, fold, plate, batch ID), working numbers and
experiment IDs (D12, Q1, C3, N2, run-7, assay-3, axis 1), links or mentions of internal
records (wikilinks, wiki, cards, logs, handoffs), estimate markers, change-history
sections, summary-repeating sections, and bullet lists longer than five items.

A finding is a place to review, not a verdict: rewrite it in plain words or
pass --allow TERM for a term that is legitimately part of the reader's vocabulary.

Exit codes: 0 = no findings, 1 = findings, 2 = usage or input error.
Reads only the file given; writes nothing. Standard library only.
"""
import argparse
import re
import sys

SRC = "references/external-documents.md, 06 §3"
SRC31 = "references/external-documents.md, 06 §3.1"

CHECKS = [
    ("E2", re.compile(r"\b[\w.-]+/[\w./-]*\.(?:py|r|rmd|do|sav|dta|xlsx|md|json|csv|ya?ml|txt|sh|ipynb|pt|ckpt|log|toml|conf|tex|pdf)\b"),
     "file path", SRC),
    ("E2", re.compile(r"(?<![\w/])(?:~|\.{1,2})?/?(?:[\w.-]+/){2,}[\w.-]*"), "folder path", SRC),
    ("E3", re.compile(r"\b[a-z][a-z0-9]*_[a-z0-9_]+\b"), "code-style identifier (snake_case)", SRC),
    ("E3", re.compile(r"\b[a-z]+[A-Z][A-Za-z0-9]*\b"), "code-style identifier (camelCase)", SRC),
    ("E4", re.compile(r"\b(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}\b"), "commit hash", SRC),
    ("E5", re.compile(r"\b(?:seed|fold|plate|well|batch|replicate|coder|site)s?\s*(?:id\s*)?[=:#]\s*\d+|\b(?:seed|fold)s?\s*\d+", re.I),
     "replicate or batch identifier (seed, fold, plate, batch ID)", SRC),
    ("E6", re.compile(r"\b[DQCN]\d{1,3}\b"), "working number or decision ID; call it by a name that carries the content", SRC31),
    ("E6", re.compile(r"\b(?:run|exp|trial|assay|wave)[-_]\d+\b|\b(?:run|exp)\d+\b", re.I), "run name or experiment ID", SRC),
    ("E6", re.compile(r"\baxis \d\b", re.I), "working number (axis n)", SRC31),
    ("E7", re.compile(r"\[\[[^\]]+\]\]"), "wikilink to an internal note", SRC),
    ("E7", re.compile(r"\b(?:wiki|cards?|handoffs?|internal (?:logs?|records?|notes?)|run records?)\b", re.I),
     "mention of an internal document", SRC),
    ("E8", re.compile(r"\[(?:confirmed|estimated|unverified)\]", re.I), "estimate marker", SRC),
]
HISTORY_H = re.compile(r"^#+\s*(change ?log|changes|revision history|version history|history)\b", re.I)
SUMMARY_H = re.compile(r"^#+\s*(summary|recap|in summary|tl;?dr|key takeaways)\b", re.I)
URL = re.compile(r"https?://\S+|doi:\S+", re.I)
CODE_SPAN = re.compile(r"`[^`]+`")


def strip_frontmatter(lines):
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return i + 1
    return 0


def lint(lines, allow):
    out = []
    start = strip_frontmatter(lines)
    in_fence = False
    heads = []
    run_lo, run_n = None, 0

    def close_run():
        if run_n > 5:
            out.append((run_lo + 1, "E11", f"list of {run_n} items; move lists over five items to a table and state only its conclusion", SRC31))

    for i in range(start, len(lines)):
        l = lines[i]
        if l.strip().startswith("```"):
            if not in_fence:
                out.append((i + 1, "E1", "code block", SRC))
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if re.match(r"^\s*([-*+]|\d+[.)])\s", l):
            if run_n == 0:
                run_lo = i
            run_n += 1
        elif l.strip():
            close_run()
            run_n = 0
        if l.startswith("#"):
            heads.append(i)
            if HISTORY_H.match(l):
                out.append((i + 1, "E9", "change-history section", SRC))
            if SUMMARY_H.match(l) and len(heads) > 2:
                out.append((i + 1, "E10", "section that repeats a summary", SRC))
        text = URL.sub(" ", l)
        for m in CODE_SPAN.finditer(text):
            out.append((i + 1, "E1", f"inline code {m.group(0)}", SRC))
        text = CODE_SPAN.sub(" ", text)
        seen = set()
        for code, rx, msg, src in CHECKS:
            for m in rx.finditer(text):
                tok = m.group(0)
                if tok.lower() in allow or (code, tok) in seen:
                    continue
                seen.add((code, tok))
                out.append((i + 1, code, f"{msg}: `{tok}`", src))
    close_run()
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="Markdown or text document for external readers")
    ap.add_argument("--allow", action="append", default=[], metavar="TERM",
                    help="token to accept (repeatable), e.g. a standard term that looks like an identifier")
    a = ap.parse_args(argv)
    try:
        with open(a.file, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    found = lint(lines, {t.lower() for t in a.allow})
    for ln, code, msg, src in sorted(found):
        print(f"{a.file}:{ln}: [{code}] {msg} ({src})")
    if found:
        print(f"{len(found)} finding(s)")
        return 1
    print(f"OK: {a.file} has no internal traces")
    return 0


if __name__ == "__main__":
    sys.exit(main())
