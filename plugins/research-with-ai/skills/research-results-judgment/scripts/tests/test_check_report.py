import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))

import check_report  # noqa: E402


def read(name):
    with open(os.path.join(SKILL, "assets", name), encoding="utf-8") as fh:
        return fh.read()


class CheckReportTest(unittest.TestCase):
    def test_example_passes(self):
        self.assertEqual(check_report.check(read("example_verdict_report.md")), [])

    def test_empty_template_fails(self):
        out = check_report.check(read("verdict_report_template.md"))
        self.assertTrue(any("Other scores, including unfavourable ones" in f for f in out), out)
        self.assertTrue(any("Leakage checklist" in f for f in out), out)

    def test_revert_without_diagnosis(self):
        text = read("example_verdict_report.md").replace(
            "- Implementation check (was the intervention delivered as designed): starvation medium logged on all 96 wells; timing within 30 min of protocol",
            "- Implementation check (was the intervention delivered as designed):")
        out = check_report.check(text)
        self.assertTrue(any("Implementation check" in f for f in out), out)

    def test_expectation_comparison(self):
        text = read("example_verdict_report.md").replace(
            "claim that synchronising the cell cycle raises viability over A2",
            "the expected +2 pp from the proposal")
        out = check_report.check(text)
        self.assertTrue(any("expectation" in f for f in out), out)

    def test_difference_without_unit(self):
        text = read("example_verdict_report.md").replace("-4.7 pp vs A2 (85.1 %)", "-4.7 vs A2")
        out = check_report.check(text)
        self.assertTrue(any("no unit" in f for f in out), out)

    def test_old_ml_labels_accepted(self):
        text = read("example_verdict_report.md")
        text = text.replace("- Outcome measure (registered rule P1)", "- Judging score (registered rule P1)")
        text = text.replace("- Reference variability used (run-to-run, from repeats of the reference condition)", "- Baseline spread used")
        text = text.replace("- Replicates, paired interval", "- Seeds, paired interval")
        self.assertIn("Judging score", text)
        self.assertEqual(check_report.check(text), [])


if __name__ == "__main__":
    unittest.main()
