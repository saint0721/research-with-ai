import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))

import check_run_record as crr  # noqa: E402


def read(name):
    with open(os.path.join(SKILL, "assets", name), encoding="utf-8") as f:
        return f.read()


def training():
    return read("example_run_record_training.md")


def assay():
    return read("example_run_record_assay.md")


def old_ml_names(text):
    """Rewrite generic field names back to the old ML names (alias check)."""
    back = {new: old for old, new in crr.ALIASES.items()}
    lines = []
    for line in text.splitlines():
        m = crr.FIELD_RE.match(line)
        if m and m.group(1) == "computational":
            continue
        if m and m.group(1) in back:
            val = m.group(2)
            if m.group(1) == "replicate":
                val = val.replace("seed ", "")
            line = f"- {back[m.group(1)]}: {val}"
        lines.append(line)
    return "\n".join(lines)


def run_on(text):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "r.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return crr.main([p])


class TestRunRecord(unittest.TestCase):
    def test_training_example_passes(self):
        self.assertEqual(crr.check(crr.parse(training())), [])

    def test_assay_example_passes(self):
        self.assertEqual(crr.check(crr.parse(assay())), [])

    def test_old_ml_field_names_pass(self):
        t = old_ml_names(training())
        self.assertIn("- smoke_passed: yes", t)
        self.assertEqual(crr.check(crr.parse(t)), [])

    def test_pilot_not_passed_is_flagged(self):
        t = assay().replace("- pilot_passed: yes", "- pilot_passed: no")
        self.assertTrue(any("without a passed pilot" in f for f in crr.check(crr.parse(t))))

    def test_pilot_after_start_is_flagged(self):
        t = training().replace("- pilot_time: 2026-01-05T10:20", "- pilot_time: 2026-01-05T11:00")
        self.assertTrue(any("pilot_time is after start_time" in f for f in crr.check(crr.parse(t))))

    def test_two_settings_changed_flagged(self):
        t = assay().replace(
            "- settings_diff: serum_starvation_hours",
            "- settings_diff: serum_starvation_hours, drug_dose",
        )
        self.assertTrue(any("in 2 places" in f for f in crr.check(crr.parse(t))))

    def test_computational_rules_only_for_computational(self):
        t = training().replace("setsid nohup bash", "bash")
        self.assertTrue(any("not detached" in f for f in crr.check(crr.parse(t))))
        self.assertFalse(any(f.startswith("computational:") for f in crr.check(crr.parse(assay()))))

    def test_missing_version_and_exit_codes(self):
        t = assay().replace("- version: viability protocol v1.3", "- version: <version>")
        self.assertEqual(run_on(t), 1)
        self.assertEqual(run_on(assay()), 0)
        self.assertEqual(run_on("no fields here\n"), 2)


if __name__ == "__main__":
    unittest.main()
