import csv
import io
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))

import check_flow_record as cfr  # noqa: E402


def rows_of(text):
    return list(csv.DictReader(io.StringIO(text)))


HEADER = ",".join(cfr.COLUMNS) + "\n"


class FlowRecordTests(unittest.TestCase):
    def test_example_asset_passes(self):
        path = os.path.join(SKILL, "assets", "example_flow_record.csv")
        self.assertEqual(cfr.main([path]), 0)

    def test_ml_example_with_old_field_names_passes(self):
        path = os.path.join(SKILL, "assets", "example_flow_record_ml.csv")
        self.assertEqual(cfr.main([path]), 0)

    def test_development_without_judgment_rules_fails(self):
        text = HEADER + (
            "2026-01-01,development-and-training,enter,design done,yes,design doc,"
            "start training,D1,researcher,go,,,,,,\n")
        findings, _ = cfr.check(rows_of(text))
        self.assertTrue(any("judgment criteria" in x for x in findings))

    def test_ai_decided_direction_change_without_form_fails(self):
        text = HEADER + (
            "2026-01-01,direction-review,direction-change,,,,switch method,,ai,,"
            "try-something,,,,1,\n")
        findings, notes = cfr.check(rows_of(text))
        joined = "\n".join(findings)
        self.assertIn("researcher's decision", joined)
        self.assertIn("not one of the defined forms", joined)
        self.assertIn("without grounds", joined)
        self.assertNotIn("how many completed runs", joined)  # 1 run is stated; no count blocks the move

    def test_direction_change_without_row_count_fails(self):
        text = HEADER + (
            "2026-01-01,direction-review,direction-change,,,,close it,D9,researcher,ok,"
            "close-direction,stall,m,c,,trained-rows\n")
        findings, _ = cfr.check(rows_of(text))
        self.assertTrue(any("how many completed runs" in x for x in findings))

    def test_test_stage_twice_fails(self):
        row = ("2026-01-0{d},freeze-and-test,enter,system frozen,yes,freeze record,"
               "open test,D{d},researcher,ok,,,,,,\n")
        text = HEADER + (
            "2026-01-01,question-and-judgment,enter,c,yes,prereg,fix rules,D0,researcher,ok,,,,,,\n"
            + row.format(d=2) + row.format(d=3))
        findings, _ = cfr.check(rows_of(text))
        self.assertTrue(any("more than once" in x for x in findings))


if __name__ == "__main__":
    unittest.main()
