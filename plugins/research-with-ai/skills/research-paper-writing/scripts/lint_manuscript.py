#!/usr/bin/env python3
"""Lint a manuscript (Word .docx, Markdown/plain text, or LaTeX) for writing
rules that can be checked mechanically. Works for any research field.

Usage:
    python3 scripts/lint_manuscript.py manuscript.docx
    python3 scripts/lint_manuscript.py draft.md --known ANOVA,DNA --vocab vocab.txt
    python3 scripts/lint_manuscript.py paper/main.tex --skip R-samestart,R-style

Locations are line numbers for .md/.txt/.tex and paragraph numbers for .docx.
In Markdown and Word, captions are paragraphs that start with "Figure N." or
"Table N:"; references are mentions such as "Figure 2" or "Table 1".

Every finding is a place to review, not an automatic verdict: the agent reads
the sentence and fixes it or records why it stays. Style flags (R-style,
R-vocab) mark words only; replace a word only when a more specific one exists.

Rules (ID -> source):
  R-compare   comparative word in a sentence with no number (digit, LaTeX macro)
              (references/writing.md, §1; references/mock-review-and-verification.md, §2)
  R-overclaim "prove"/"optimal" need rigorous grounds (references/writing.md, §3)
  R-credit    credit given away to prior work: "we follow/adopt", "follows X"
              (references/writing.md, §4.1)
  R-punct     semicolon or colon in body text (references/writing.md, §4.1)
  R-paraopen  paragraph opens with a preposition, adverbial, demonstrative or
              quantifier (references/writing.md, §4.1)
  R-samestart neighbouring sentences begin with the same word (references/writing.md, §4.1)
  R-style     LLM structural habits: "rather than", "not X but Y", -ing tail
              clause, em dash, layered hedging (references/writing.md, §4.5)
  R-vocab     word from a --vocab list (references/writing.md, §4.5)
  R-abbrev    abbreviation not spelled out at first use (references/writing.md, §3, §7)
  R-figref    figure/table never referenced in the text (references/writing.md, §4.2)
  R-caption   figure/table/image without a caption (references/writing.md, §4.2)
  R-comment   LaTeX comment after text on the same line (references/writing.md, §6)

Exit codes: 0 = no findings, 1 = findings, 2 = usage error. Writes nothing.
"""
import argparse
import bisect
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "references/writing.md"
MR = "references/mock-review-and-verification.md"
SOURCES = {
    "R-compare": f"{W}, §1; {MR}, §2",
    "R-overclaim": f"{W}, §3",
    "R-credit": f"{W}, §4.1",
    "R-punct": f"{W}, §4.1",
    "R-paraopen": f"{W}, §4.1",
    "R-samestart": f"{W}, §4.1",
    "R-style": f"{W}, §4.5",
    "R-vocab": f"{W}, §4.5",
    "R-abbrev": f"{W}, §3, §7",
    "R-figref": f"{W}, §4.2",
    "R-caption": f"{W}, §4.2",
    "R-comment": f"{W}, §6",
}

FORMAT_MACROS = {
    "emph", "textbf", "textit", "texttt", "textsc", "textrm", "textsf", "underline",
    "section", "subsection", "subsubsection", "paragraph", "subparagraph", "chapter",
    "caption", "footnote", "item", "title", "author", "mbox", "hbox", "text",
    "noindent", "centering", "small", "footnotesize", "large", "Large", "normalsize",
    "vspace", "hspace", "medskip", "smallskip", "bigskip", "newline", "par",
    "maketitle", "appendix", "clearpage", "newpage", "ldots", "dots", "etc",
}
DROP_ARG_MACROS = r"(?:label|ref|cref|Cref|autoref|eqref|pageref|url|href|includegraphics|input|include|bibliography|bibliographystyle|usepackage|documentclass|begin|end|vspace|hspace)"
CITE_MACROS = r"(?:cite|citep|citet|citealp|citeauthor|parencite|textcite)"
BLANK_ENVS = ["equation", "equation*", "align", "align*", "gather", "gather*",
              "multline", "multline*", "tabular", "tabular*", "tabularx", "math",
              "displaymath", "verbatim", "lstlisting", "algorithmic", "algorithm",
              "eqnarray", "eqnarray*"]

COMPARE_RE = re.compile(r"\b(outperform\w*|surpass\w*|superior to|better than|beats?|beating|exceeds?|exceeding)\b", re.I)
OVERCLAIM_RE = re.compile(r"\b(prove[sdn]?|proving|optimal(?:ly)?)\b", re.I)
CREDIT_RE = re.compile(
    r"\b(we (?:follow|adopt|replace)\b|(?:follows?|following|adopts?|adopting|adopted|replaces?)\s+(?:\[CIT\]|[A-Z][a-zA-Z-]+ et al\.?)|deliberately small and simple)")
PUNCT_RE = re.compile(r";|:(?=\s)")
STYLE_PATTERNS = [
    (re.compile(r"\brather than\b", re.I), "contrast 'rather than'; keep only if there is an actual object of comparison"),
    (re.compile(r"\bnot\s+(?:only\s+)?[\w-]+(?:\s+[\w-]+){0,5},?\s+but\b", re.I), "'not X but Y' contrast; state the claim directly"),
    (re.compile(r",\s+(highlighting|underscoring|showcasing|emphasi[sz]ing|demonstrating|reflecting|illustrating|signal+ing|paving|revealing|ensuring)\b", re.I), "-ing tail clause appending significance"),
    (re.compile(r"\u2014|(?<!-)---(?!-)"), "em dash joining sentences"),
]
HEDGES = re.compile(r"\b(may|might|could|potentially|possibly|perhaps|likely|arguably|somewhat|appears? to|seems? to)\b", re.I)
PARA_OPENERS = {
    "in", "on", "at", "for", "with", "from", "by", "to", "through", "across", "under",
    "over", "after", "before", "during", "since", "as", "within", "using", "here",
    "there", "thus", "therefore", "however", "moreover", "furthermore", "additionally",
    "finally", "then", "next", "also", "first", "second", "third", "overall", "notably",
    "this", "these", "that", "those", "such", "each", "every",
}
CAPTION_RE = re.compile(r"^\s*[*_]*\s*(Figure|Fig\.|Table)\s+([A-Z]?\d+)[*_]*\s*[.:|\-\u2013\u2014]\s*[*_]*\s*")
FIGREF_RE = re.compile(r"\b(Figures?|Figs?\.|Tables?)\s*~?\s*([A-Z]?\d+)")
ROMAN = re.compile(r"^(?=[IVXLC]+$)M*(C[MD]|D?C{0,3})(X[CL]|L?X{0,3})(I[XV]|V?I{0,3})$")
ABBREV_RE = re.compile(r"\b([A-Z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*?)(s?)\b")


def blank(text, start, end):
    """Replace text[start:end] with spaces, keeping newlines (line numbers stay)."""
    seg = text[start:end]
    return text[:start] + re.sub(r"[^\n]", " ", seg) + text[end:]


def blank_regex(text, pattern, flags=0):
    for m in reversed(list(re.finditer(pattern, text, flags))):
        text = blank(text, m.start(), m.end())
    return text


def strip_tex(raw):
    """Return (body_text, findings) with comments, preamble, math and tables blanked."""
    findings = []
    lines = raw.split("\n")
    out = []
    for n, line in enumerate(lines, start=1):
        m = re.search(r"(?<!\\)%", line)
        if m:
            if line[:m.start()].strip():
                findings.append((n, "R-comment", "comment after text on the same line; put comments on their own line"))
            line = line[:m.start()]
        out.append(line)
    text = "\n".join(out)
    bd = text.find("\\begin{document}")
    if bd >= 0:
        text = blank(text, 0, bd)
    ed = text.find("\\end{document}")
    if ed >= 0:
        text = blank(text, ed, len(text))
    for env in BLANK_ENVS:
        e = re.escape(env)
        text = blank_regex(text, r"\\begin\{" + e + r"\}.*?\\end\{" + e + r"\}", re.S)
    text = blank_regex(text, r"\\\[.*?\\\]", re.S)
    text = blank_regex(text, r"\$\$.*?\$\$", re.S)
    text = blank_regex(text, r"(?<!\\)\$.*?(?<!\\)\$", re.S)
    return text, findings


def clean_line(line):
    """Turn a LaTeX line into plain prose: cites -> [CIT], refs dropped,
    format macros unwrapped, other macros (number macros) -> 0."""
    line = re.sub(r"\\" + CITE_MACROS + r"\*?(\[[^\]]*\])*\{[^}]*\}", "[CIT]", line)
    line = re.sub(r"\\" + DROP_ARG_MACROS + r"\*?(\[[^\]]*\])*(\{[^}]*\})*", " ", line)
    line = line.replace("~", " ").replace("\\%", "%").replace("\\&", "&")

    def repl(m):
        if m.group(1) in FORMAT_MACROS:
            # unwrap formatting: keep the argument text
            return " ".join(re.findall(r"\{([^{}]*)\}", m.group(0))) or " "
        return "0"  # any other macro is treated as a number macro
    line = re.sub(r"\\([A-Za-z]+)\*?(?:\{[^{}]*\})*", repl, line)
    line = line.replace("{", "").replace("}", "")
    return line


def strip_md(raw):
    text = blank_regex(raw, r"```.*?```", re.S)
    text = blank_regex(text, r"`[^`\n]*`")
    text = blank_regex(text, r"\$\$.*?\$\$", re.S)
    text = blank_regex(text, r"(?<!\\)\$[^$\n]*\$")
    text = blank_regex(text, r"^---\n.*?\n---\n", re.S)  # front matter
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return text


WNS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def read_docx(path):
    """Return the document body as text: one paragraph per line, blank line between.
    Headings get '# ' and table cells '| ' so they are skipped as structure."""
    with zipfile.ZipFile(path) as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    body = root.find(WNS + "body")
    out = []

    def para_text(p):
        return "".join(t.text or "" for t in p.iter() if t.tag in (WNS + "t", WNS + "tab"))

    for el in list(body) if body is not None else []:
        if el.tag == WNS + "p":
            style = el.find(f"{WNS}pPr/{WNS}pStyle")
            sval = style.get(WNS + "val", "") if style is not None else ""
            text = para_text(el).strip()
            if "heading" in sval.lower() or sval.lower() == "title":
                text = "# " + text if text else ""
            elif not text and el.find(f".//{WNS}drawing") is not None:
                text = "![]()"
            out.append(text)
        elif el.tag == WNS + "tbl":
            out.append("| table")
        out.append("")
    return "\n".join(out)


def is_structural(raw_line, is_tex):
    s = raw_line.strip()
    if not s:
        return True
    if is_tex:
        return s.startswith("\\") and not re.match(r"\\(emph|textbf|textit)\{", s)
    return s.startswith(("#", "|", ">", "!", "- ", "* ", "<")) or re.match(r"^\d+\.\s", s) is not None


def lint(raw, is_tex=True, known=(), vocab=(), skip=()):
    findings = []
    if is_tex:
        body, f = strip_tex(raw)
        findings.extend(f)
    else:
        body = strip_md(raw)
    raw_lines = raw.split("\n")
    body_lines = body.split("\n")
    prose_lines = []
    captions = []  # (line, kind 'fig'/'tab', number) for Markdown/plain/Word
    for idx, line in enumerate(body_lines):
        rl = raw_lines[idx] if idx < len(raw_lines) else ""
        if is_tex:
            # keep caption text; drop other structural lines
            s = rl.strip()
            if s.startswith("\\caption"):
                captions.append((idx + 1, "", ""))
                prose_lines.append(clean_line(line))
            elif is_structural(rl, True):
                prose_lines.append("")
            else:
                prose_lines.append(clean_line(line))
        else:
            cap = CAPTION_RE.match(line)
            if cap:
                captions.append((idx + 1, cap.group(1).lower().rstrip("s.")[:3], cap.group(2)))
                line = line[cap.end():]
            prose_lines.append("" if is_structural(rl, False) else line)

    # paragraphs: runs of non-empty prose lines
    paragraphs = []
    cur = []
    for n, line in enumerate(prose_lines, start=1):
        if line.strip():
            cur.append((n, line))
        elif cur:
            paragraphs.append(cur)
            cur = []
    if cur:
        paragraphs.append(cur)

    sentences = []  # (line, text)
    for para in paragraphs:
        text = " ".join(l for _, l in para)
        starts = []
        pos = 0
        for _, l in para:
            starts.append(pos)
            pos += len(l) + 1
        first_line = para[0][0]
        word = re.match(r"\s*([A-Za-z]+)", text)
        if word and word.group(1).lower() in PARA_OPENERS:
            findings.append((first_line, "R-paraopen", f"paragraph opens with '{word.group(1)}'; open with the claim as a noun-phrase subject"))
        # sentence ends at . ! ? followed by whitespace and a capital (keeps "e.g. the", "Fig. 3")
        cuts = [0] + [m.end() for m in re.finditer(r"[.!?]+(?=\s+[A-Z])", text)] + [len(text)]
        for a, b in zip(cuts, cuts[1:]):
            seg = text[a:b]
            s = seg.strip()
            if not s:
                continue
            offset = a + len(seg) - len(seg.lstrip())
            k = bisect.bisect_right(starts, offset) - 1
            sentences.append((para[k][0], s))

    for line, s in sentences:
        cm = COMPARE_RE.search(s)
        if cm and not re.search(r"\d", s):
            findings.append((line, "R-compare", f"'{cm.group(0)}' with no number; give the value, the reference condition compared and the paired interval, or weaken"))
        om = OVERCLAIM_RE.search(s)
        if om:
            findings.append((line, "R-overclaim", f"'{om.group(0)}' needs rigorous grounds"))
        crm = CREDIT_RE.search(s)
        if crm:
            findings.append((line, "R-credit", f"'{crm.group(0)}' gives credit to prior work; write the part as our design and state the difference"))
        if PUNCT_RE.search(s):
            findings.append((line, "R-punct", "semicolon or colon in body; use a connective or split the sentence"))
        for pat, msg in STYLE_PATTERNS:
            if pat.search(s):
                findings.append((line, "R-style", msg))
        if len(HEDGES.findall(s)) >= 2:
            findings.append((line, "R-style", "layered hedging (two or more hedges in one sentence)"))
        for w in vocab:
            if re.search(r"\b" + re.escape(w) + r"\b", s, re.I):
                findings.append((line, "R-vocab", f"flagged word '{w}'; replace only if a more specific word exists"))

    caption_lines = {c[0] for c in captions}
    prev = None
    for line, s in sentences:
        if line in caption_lines:  # captions are not part of the running text
            prev = None
            continue
        m = re.match(r"\W*([A-Za-z]+)", s)
        w = m.group(1).lower() if m else None
        if w and w == prev:
            findings.append((line, "R-samestart", f"neighbouring sentences both begin with '{m.group(1)}'"))
        prev = w

    # abbreviations: first occurrence must be spelled out "Full Name (ABC)" or "ABC (full name)"
    known = set(known)
    plain = "\n".join(prose_lines)
    line_starts = [0] + [m.end() for m in re.finditer(r"\n", plain)]
    seen = set()
    for m in ABBREV_RE.finditer(plain):
        tok = m.group(1)
        if tok in seen or tok in known or ROMAN.match(tok) or tok == "CIT":
            continue
        if sum(1 for c in tok if c.isupper()) < 2:
            continue
        seen.add(tok)
        before = plain[max(0, m.start() - 1):m.start()]
        after = plain[m.end():m.end() + 2]
        if before == "(" or after.startswith(" (") or after.startswith("("):
            continue
        line = bisect.bisect_right(line_starts, m.start())
        findings.append((line, "R-abbrev", f"abbreviation '{tok}' not spelled out at first use"))

    if is_tex:
        nocomment = "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in raw_lines)
        refs = set()
        for m in re.finditer(r"\\(?:ref|cref|Cref|autoref|pageref|subref)\*?\{([^}]*)\}", nocomment):
            refs.update(x.strip() for x in m.group(1).split(","))
        for m in re.finditer(r"\\begin\{(figure\*?|table\*?)\}(.*?)\\end\{\1\}", nocomment, re.S):
            line = nocomment.count("\n", 0, m.start()) + 1
            content = m.group(2)
            if "\\caption" not in content:
                findings.append((line, "R-caption", f"{m.group(1)} without a caption"))
            labels = re.findall(r"\\label\{([^}]*)\}", content)
            if not labels:
                findings.append((line, "R-figref", f"{m.group(1)} has no label, so the text cannot refer to it by number"))
            for lab in labels:
                if lab not in refs:
                    findings.append((line, "R-figref", f"label '{lab}' is never referenced in the text"))

    if not is_tex:
        cited = set()
        for n, line in enumerate(body_lines, start=1):
            if any(c[0] == n for c in captions):
                continue
            for m in FIGREF_RE.finditer(line):
                cited.add((m.group(1).lower().rstrip("s.")[:3], m.group(2)))
        for n, kind, num in captions:
            if (kind, num) not in cited:
                name = "Figure" if kind == "fig" else "Table"
                findings.append((n, "R-figref", f"{name} {num} is never referenced in the text"))
        for n, line in enumerate(raw_lines, start=1):
            if re.search(r"!\[\s*\]\(", line):
                nxt = " ".join(raw_lines[n:n + 2])
                if not CAPTION_RE.search(nxt.strip()):
                    findings.append((n, "R-caption", "image without caption text"))

    findings = [f for f in findings if f[1] not in skip]
    findings.sort(key=lambda f: (f[0], f[1]))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Lint a .docx, .md/.txt or .tex manuscript for mechanically checkable writing rules.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Rules (ID -> source):", 1)[1])
    parser.add_argument("manuscript", help=".docx, .md, .txt or .tex file")
    parser.add_argument("--known", default="", help="comma-separated abbreviations that need no definition (e.g. DNA,ANOVA)")
    parser.add_argument("--vocab", help="file with one flagged word per line (latest public excess-vocabulary list)")
    parser.add_argument("--skip", default="", help="comma-separated rule IDs to skip")
    parser.add_argument("--format", choices=["docx", "md", "tex"], help="override detection by extension (.docx; .tex; anything else is read as Markdown/plain text)")
    args = parser.parse_args(argv)
    skip = {s.strip() for s in args.skip.split(",") if s.strip()}
    bad = skip - set(SOURCES)
    if bad:
        print(f"unknown rule IDs in --skip: {sorted(bad)}", file=sys.stderr)
        return 2
    name = args.manuscript.lower()
    fmt = args.format or ("docx" if name.endswith(".docx") else "tex" if name.endswith(".tex") else "md")
    try:
        if fmt == "docx":
            raw = read_docx(args.manuscript)
        else:
            with open(args.manuscript, encoding="utf-8") as fh:
                raw = fh.read()
        vocab = []
        if args.vocab:
            with open(args.vocab, encoding="utf-8") as fh:
                vocab = [w.strip() for w in fh if w.strip() and not w.startswith("#")]
    except (OSError, KeyError, zipfile.BadZipFile, ET.ParseError, UnicodeDecodeError) as exc:
        print(f"cannot read file: {exc}", file=sys.stderr)
        return 2
    known = [k.strip() for k in args.known.split(",") if k.strip()]
    findings = lint(raw, is_tex=(fmt == "tex"), known=known, vocab=vocab, skip=skip)
    for line, rule, msg in findings:
        loc = f"para {(line + 1) // 2}" if fmt == "docx" else str(line)
        print(f"{args.manuscript}:{loc}: [{rule}] {msg} ({SOURCES[rule]})")
    if not findings:
        print(f"{args.manuscript}: no findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
