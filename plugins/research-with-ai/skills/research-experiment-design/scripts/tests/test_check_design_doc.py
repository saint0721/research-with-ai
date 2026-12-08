import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "check_design_doc.py")
ASSETS = os.path.join(HERE, "..", "..", "assets")
EXAMPLE = os.path.join(ASSETS, "example_design_document.md")
SURVEY = os.path.join(ASSETS, "example_design_document_survey.md")
TEMPLATE = os.path.join(ASSETS, "design_document_template.md")
LEGACY = os.path.join(HERE, "fixtures", "legacy_ml_field_names.md")

sys.path.insert(0, os.path.join(HERE, ".."))
import check_design_doc as cdd  # noqa: E402


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def run(path, *extra):
    return subprocess.run([sys.executable, SCRIPT, path, *extra], capture_output=True, text=True)


class TestPass(unittest.TestCase):
    def test_ml_example_passes(self):
        r = run(EXAMPLE, "--before-code")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_survey_example_passes(self):
        r = run(SURVEY, "--before-code")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_old_ml_field_names_still_pass(self):
        r = run(LEGACY, "--before-code")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_na_with_reason_passes(self):
        t = read(SURVEY).replace(
            "## 6. Mechanism path\n- Reminder text -> return to the survey link -> completion; logged as link clicks after each reminder.",
            "## 6. Mechanism path\nNot applicable — descriptive analysis without an intervention path.")
        self.assertEqual(cdd.check(t), [])


class TestFail(unittest.TestCase):
    def test_unfilled_template_fails(self):
        r = run(TEMPLATE)
        self.assertEqual(r.returncode, 1)
        self.assertIn("unfilled placeholder", r.stdout)

    def test_missing_file_is_usage_error(self):
        self.assertEqual(run("/nonexistent/design.md").returncode, 2)

    def test_two_factors_in_one_condition(self):
        t = read(SURVEY).replace("| reminder wording |", "| reminder wording, reminder timing |")
        self.assertTrue(any("one change per condition" in f for f in cdd.check(t)))

    def test_mixed_replicates(self):
        t = read(SURVEY).replace("| reminder wording | batches A,B,C |", "| reminder wording | batches D,E,F |")
        self.assertTrue(any("different replicates" in f for f in cdd.check(t)))

    def test_mixed_seeds_legacy_names(self):
        t = read(LEGACY).replace("| loss.conf_weight | 0,1,2 |", "| loss.conf_weight | 3,4,5 |")
        self.assertTrue(any("different replicates" in f for f in cdd.check(t)))

    def test_rule_fixed_after_results(self):
        t = read(SURVEY).replace("- Results first seen: none", "- Results first seen: 2026-04-01")
        self.assertTrue(any("after results were seen" in f for f in cdd.check(t)))

    def test_ceiling_below_threshold(self):
        t = read(SURVEY).replace("- Gain if all fixed: 20", "- Gain if all fixed: 5") \
                        .replace("- Ceiling: 6", "- Ceiling: 1.5")
        self.assertTrue(any("close without measuring" in f for f in cdd.check(t)))

    def test_deleted_section_and_bare_na(self):
        t = read(SURVEY).replace(
            "## 6. Mechanism path\n- Reminder text -> return to the survey link -> completion; logged as link clicks after each reminder.",
            "## 6. Mechanism path\nNot applicable")
        t = t.replace("## 17. Difference from past failed conditions", "## 17. Something else")
        f = cdd.check(t)
        self.assertTrue(any("without a reason" in x for x in f))
        self.assertTrue(any("missing section: 'difference from past failed conditions'" in x for x in f))

    def test_build_gate_and_info_map(self):
        t = read(SURVEY).replace("- Status: read by researcher", "- Status: draft") \
                        .replace("- Consecutive blocked candidates: 0", "- Consecutive blocked candidates: 3")
        f = cdd.check(t, before_code=True)
        self.assertTrue(any("build gate" in x for x in f))
        self.assertTrue(any("information-source map" in x for x in f))

    def test_gap_not_larger_than_variability(self):
        t = read(SURVEY).replace("- Upper bound: 52.0", "- Upper bound: 39.0")
        self.assertTrue(any("remaining gap" in f for f in cdd.check(t)))

    def test_unmatched_replicates_key(self):
        t = read(SURVEY).replace("| Replicates | batches A,B,C | yes |", "| Replicates | batches A,B,C | no |")
        self.assertTrue(any("replicates" in f and "not matched" in f for f in cdd.check(t)))

    def test_computational_budget_needs_cap(self):
        t = read(EXAMPLE).replace("- Max step cap: 40000\n", "")
        self.assertTrue(any("step cap" in f for f in cdd.check(t)))

    def test_file_roundtrip_fail(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "broken.md")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(read(SURVEY).replace("- Rejection condition:", "- Note:"))
            r = run(p)
            self.assertEqual(r.returncode, 1)
            self.assertIn("Rejection condition", r.stdout)


if __name__ == "__main__":
    unittest.main()
