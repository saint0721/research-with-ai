import os
import subprocess
import sys
import tempfile
import unittest
import zipfile

DOCX_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def make_docx(path, paragraphs):
    """paragraphs: list of (style or None, text)."""
    body = ""
    for style, text in paragraphs:
        ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
        body += f"<w:p>{ppr}<w:r><w:t>{text}</w:t></w:r></w:p>"
    xml = f'<?xml version="1.0"?><w:document xmlns:w="{DOCX_NS}"><w:body>{body}</w:body></w:document>'
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("word/document.xml", xml)

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "lint_manuscript.py")
FIX = os.path.join(HERE, "fixtures")


def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


def run_text(text, suffix, *args):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "doc" + suffix)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return run(path, *args)


class LintManuscriptTest(unittest.TestCase):
    def test_clean_fixture_passes(self):
        r = run(os.path.join(FIX, "clean.tex"))
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_bad_fixture_reports_each_rule(self):
        r = run(os.path.join(FIX, "bad.tex"))
        self.assertEqual(r.returncode, 1)
        for rule in ["R-abbrev", "R-comment", "R-credit", "R-overclaim", "R-paraopen",
                     "R-punct", "R-compare", "R-style", "R-samestart", "R-caption", "R-figref"]:
            self.assertIn(f"[{rule}]", r.stdout, rule)

    def test_number_macro_counts_as_number(self):
        tex = "\\begin{document}\nOur model outperforms the baseline by \\gainB{} points.\n\\end{document}\n"
        r = run_text(tex, ".tex")
        self.assertNotIn("R-compare", r.stdout)

    def test_markdown_and_known_abbrev(self):
        md = "# Title\n\nOur model outperforms the baseline on RGB images.\n"
        r = run_text(md, ".md", "--known", "RGB")
        self.assertEqual(r.returncode, 1)
        self.assertIn("[R-compare]", r.stdout)
        self.assertNotIn("R-abbrev", r.stdout)

    def test_skip_and_vocab(self):
        with tempfile.TemporaryDirectory() as d:
            vocab = os.path.join(d, "v.txt")
            with open(vocab, "w") as fh:
                fh.write("delve\n")
            doc = os.path.join(d, "a.md")
            with open(doc, "w") as fh:
                fh.write("Our analysis will delve into errors.\n")
            r = run(doc, "--vocab", vocab)
            self.assertIn("[R-vocab]", r.stdout)
            r = run(doc, "--vocab", vocab, "--skip", "R-vocab")
            self.assertEqual(r.returncode, 0, r.stdout)

    def test_markdown_caption_reference(self):
        good = ("Response rates rose by 12 percentage points in the reminder arm (Table 1).\n\n"
                "Table 1: Response rate by survey arm.\n")
        self.assertEqual(run_text(good, ".md").returncode, 0)
        bad = "Response rates rose by 12 percentage points.\n\nFigure 2. Response rate by arm.\n"
        r = run_text(bad, ".md")
        self.assertIn("[R-figref]", r.stdout)

    def test_docx_clean_and_bad(self):
        with tempfile.TemporaryDirectory() as d:
            good = os.path.join(d, "good.docx")
            make_docx(good, [("Heading1", "Results"),
                             (None, "Compound X lowers viability by 6.5 points relative to the standard drug (Figure 1)."),
                             ("Caption", "Figure 1. Viability after 48 h across four biological replicates.")])
            r = run(good)
            self.assertEqual(r.returncode, 0, r.stdout)
            bad = os.path.join(d, "bad.docx")
            make_docx(bad, [(None, "In this study, the treatment clearly outperforms the control; it is optimal."),
                            ("Caption", "Table 3: Raw counts.")])
            r = run(bad)
            self.assertEqual(r.returncode, 1)
            for rule in ["R-paraopen", "R-compare", "R-punct", "R-overclaim", "R-figref"]:
                self.assertIn(f"[{rule}]", r.stdout, rule)
            self.assertIn(":para 1:", r.stdout)

    def test_usage_errors(self):
        self.assertEqual(run("/nonexistent/file.tex").returncode, 2)
        with tempfile.TemporaryDirectory() as d:
            fake = os.path.join(d, "x.docx")
            with open(fake, "w") as fh:
                fh.write("not a zip")
            self.assertEqual(run(fake).returncode, 2)
        self.assertEqual(run(os.path.join(FIX, "clean.tex"), "--skip", "R-nope").returncode, 2)


if __name__ == "__main__":
    unittest.main()
