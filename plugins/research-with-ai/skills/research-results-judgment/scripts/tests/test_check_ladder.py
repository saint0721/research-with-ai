import csv
import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))

import check_ladder  # noqa: E402

EXAMPLE = os.path.join(SKILL, "assets", "example_ladder_table.csv")
ASSAY = os.path.join(SKILL, "assets", "example_ladder_table_assay.csv")


def load():
    with open(EXAMPLE, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def row(rows, rid):
    return next(r for r in rows if r["row_id"] == rid)


class CheckLadderTest(unittest.TestCase):
    def run_rows(self, rows):
        return check_ladder.check(rows)

    def test_example_passes(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(check_ladder.main([EXAMPLE]), 0)
        self.assertIn("PASS", buf.getvalue())

    def test_assay_example_passes(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(check_ladder.main([ASSAY]), 0)

    def test_old_ml_column_names_accepted(self):
        with open(EXAMPLE, encoding="utf-8") as fh:
            header, rest = fh.read().split("\n", 1)
        for new, old in [("replicates", "seeds"), ("reported_replicate", "reported_seed"),
                         ("variability", "seed_spread"), ("outcome_measure", "metric_name"),
                         ("outcome_value", "metric_value")]:
            header = header.replace(new, old)
        self.assertIn("seed_spread", header)
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "old.csv")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(header + "\n" + rest)
            with redirect_stdout(io.StringIO()):
                self.assertEqual(check_ladder.main([p]), 0)

    def test_assay_best_plate_per_row(self):
        with open(ASSAY, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        r = row(rows, "A2")
        r["replicates"] = "plate3"
        r["reported_replicate"] = "plate3"
        out = self.run_rows(rows)
        self.assertTrue(any("different representative replicates" in f for f in out), out)

    def test_rule_after_result(self):
        rows = load()
        row(rows, "R2")["rule_registered_at"] = "2026-01-13"
        out = self.run_rows(rows)
        self.assertTrue(any("R2" in f and "after this row's result" in f for f in out), out)

    def test_inside_band_must_be_cannot_tell(self):
        rows = load()
        row(rows, "R1")["verdict"] = "adopt"
        out = self.run_rows(rows)
        self.assertTrue(any("R1" in f and "cannot be told apart" in f for f in out), out)

    def test_mixed_seeds_and_best_seed_per_row(self):
        rows = load()
        r = row(rows, "R2")
        r["replicates"] = "2"
        r["reported_replicate"] = "2"
        out = self.run_rows(rows)
        self.assertTrue(any("differ from parent" in f for f in out), out)
        self.assertTrue(any("different representative replicates" in f for f in out), out)

    def test_bundled_change(self):
        rows = load()
        row(rows, "R1")["change"] = "add edge loss + new scheduler"
        out = self.run_rows(rows)
        self.assertTrue(any("several changes" in f for f in out), out)

    def test_final_adoption_thresholds(self):
        rows = load()
        r = row(rows, "R4")
        r["paired_ci_low"] = "-0.1"
        r["outcome_value"] = "71.30"
        out = self.run_rows(rows)
        self.assertTrue(any("lower bound" in f and "<= 0" in f for f in out), out)
        self.assertTrue(any("2 x single-replicate variability" in f for f in out), out)
        self.assertTrue(any("1-seed result" in f for f in out), out)

    def test_metric_changed_under_same_rule(self):
        rows = load()
        row(rows, "R3")["outcome_measure"] = "test_mIoU"
        out = self.run_rows(rows)
        self.assertTrue(any("same rule" in f for f in out), out)

    def test_revert_without_diagnosis(self):
        rows = load()
        row(rows, "R3")["diagnosis"] = ""
        out = self.run_rows(rows)
        self.assertTrue(any("without diagnosis" in f for f in out), out)

    def test_missing_column_is_usage_error(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "bad.csv")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write("row_id,change\nR0,baseline\n")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(check_ladder.main([p]), 2)


if __name__ == "__main__":
    unittest.main()
