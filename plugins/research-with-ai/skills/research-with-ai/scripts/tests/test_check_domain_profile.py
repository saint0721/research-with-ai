import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))

import check_domain_profile as cdp  # noqa: E402


class DomainProfileTests(unittest.TestCase):
    def test_example_passes(self):
        path = os.path.join(SKILL, "assets", "example_domain_profile.md")
        self.assertEqual(cdp.main([path]), 0)

    def test_blank_template_fails_on_every_term(self):
        path = os.path.join(SKILL, "assets", "domain_profile.md")
        with open(path, encoding="utf-8") as fh:
            findings = cdp.check(fh.read())
        self.assertEqual(len(findings), 1 + len(cdp.TERMS) + len(cdp.NORMS))

    def test_missing_row_fails(self):
        text = "Field: survey experiment\n| Generic term | Field term |\n| --- | --- |\n| replicate | respondent |\n"
        findings = cdp.check(text)
        self.assertTrue(any("'pilot' has no row" in x for x in findings))
        self.assertFalse(any("'replicate'" in x for x in findings))


if __name__ == "__main__":
    unittest.main()
