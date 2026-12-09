import os
import sys
import unittest
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))

import check_candidates as cc  # noqa: E402


class CandidateTests(unittest.TestCase):
    def test_example_asset_passes(self):
        path = os.path.join(SKILL, "assets", "example_improvement_candidates.md")
        self.assertEqual(cc.main([path, "--today", "2026-03-10"]), 0)

    def test_bad_lines_fail(self):
        text = (
            "## Candidates\n"
            "- 2026-01-01 / sig / use lr 0.01 in ~/repo/train.py / 00 §2 / rewrite\n"
            "- 2026-03-01 / sig / no arrows here / somewhere / add\n")
        findings = cc.check(text, date(2026, 3, 10))
        joined = "\n".join(findings)
        self.assertIn("days without an answer", joined)
        self.assertIn("contains numbers", joined)
        self.assertIn("must be add or edit", joined)
        self.assertIn("when → what → why", joined)
        self.assertIn("does not name a method document", joined)

    def test_too_long_line_fails(self):
        text = "## Candidates\n- 2026-03-09 / " + "x" * 300 + " / a → b → c / 00 / add\n"
        findings = cc.check(text, date(2026, 3, 10))
        self.assertTrue(any("at most 300" in x for x in findings))


if __name__ == "__main__":
    unittest.main()
