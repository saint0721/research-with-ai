import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "lint_external_doc.py")
ASSETS = os.path.join(HERE, "..", "..", "assets")


def run(path, *extra):
    r = subprocess.run([sys.executable, SCRIPT, path, *extra], capture_output=True, text=True)
    return r.returncode, r.stdout


class TestLint(unittest.TestCase):
    def test_example_passes(self):
        code, out = run(os.path.join(ASSETS, "example_external_report.md"))
        self.assertEqual(code, 0, out)

    def test_internal_traces_flagged(self):
        text = (
            "# Report\n\n## Findings\n"
            "Run exp-3 with seed 7 at commit 9ab3f21 wrote outputs/a/b/metrics.json and `p_fut` from risk_head.\n"
            "See [[Wiki page]] and decision D12, sub-question Q1 [unverified].\n"
            "```\ncode\n```\n"
            "- a\n- b\n- c\n- d\n- e\n- f\n\n"
            "## Summary\n## Revision history\n"
        )
        fd, p = tempfile.mkstemp(suffix=".md")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
        try:
            code, out = run(p)
        finally:
            os.unlink(p)
        self.assertEqual(code, 1)
        for tag in ("[E1]", "[E2]", "[E3]", "[E4]", "[E5]", "[E6]", "[E7]", "[E8]", "[E9]", "[E10]", "[E11]"):
            self.assertIn(tag, out)

    def test_lab_identifiers_flagged(self):
        fd, p = tempfile.mkstemp(suffix=".md")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write("# Report\n\nViability rose on plate #4 in assay-3; data in raw/plates/viability.xlsx.\n")
        try:
            code, out = run(p)
        finally:
            os.unlink(p)
        self.assertEqual(code, 1)
        for tag in ("[E2]", "[E5]", "[E6]"):
            self.assertIn(tag, out)

    def test_allow_term(self):
        fd, p = tempfile.mkstemp(suffix=".md")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write("# Report\n\nWe compare against iPhone photos.\n")
        try:
            self.assertEqual(run(p)[0], 1)
            self.assertEqual(run(p, "--allow", "iPhone")[0], 0)
        finally:
            os.unlink(p)


if __name__ == "__main__":
    unittest.main()
