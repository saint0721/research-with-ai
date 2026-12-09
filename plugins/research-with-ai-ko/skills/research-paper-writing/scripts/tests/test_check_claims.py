import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "check_claims.py")
ASSETS = os.path.join(HERE, "..", "..", "assets")
HEADER = ("claim_id,claim_text,claim_type,wording,kind,evidence_type,evidence_location,scope,evaluation_set,"
          "interval_low,interval_high,number_placeholder,report_value,manuscript_value,citation_status,"
          "manuscript_location,status\n")


def run(path):
    return subprocess.run([sys.executable, SCRIPT, path], capture_output=True, text=True)


def run_rows(rows):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "m.csv")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(HEADER + rows)
        return run(path)


class CheckClaimsTest(unittest.TestCase):
    def test_example_passes(self):
        r = run(os.path.join(ASSETS, "example_claim_evidence_matrix.csv"))
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_assay_example_passes(self):
        r = run(os.path.join(ASSETS, "example_claim_evidence_matrix_assay.csv"))
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_old_ml_column_names_still_pass(self):
        r = run(os.path.join(HERE, "fixtures", "old_ml_columns.csv"))
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_empty_template_fails(self):
        r = run(os.path.join(ASSETS, "claim_evidence_matrix.csv"))
        self.assertEqual(r.returncode, 1)
        self.assertIn("[C-empty]", r.stdout)

    def test_outperforms_with_interval_crossing_zero(self):
        r = run_rows("C1,x,main_comparison,outperforms,measured,measurement,t.md,s,held_out,-0.2,1.0,\\g,1,1,na,S5,keep\n")
        self.assertEqual(r.returncode, 1)
        self.assertIn("[C-outperforms]", r.stdout)

    def test_split_macro_value_and_citation(self):
        rows = ("C1,x,component_test,comparable,measured,measurement,t.md,s,held_out,,,,1.2,1.3,na,S5,keep\n"
                "C2,y,background,states,measured,citation,paper,s,na,,,,,,UNVERIFIED,S1,keep\n")
        r = run_rows(rows)
        for rule in ["C-evalset", "C-placeholder", "C-value", "C-citation"]:
            self.assertIn(f"[{rule}]", r.stdout, rule)

    def test_missing_column_is_usage_error(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "m.csv")
            with open(path, "w") as fh:
                fh.write("claim_id,claim_text\nC1,x\n")
            self.assertEqual(run(path).returncode, 2)


if __name__ == "__main__":
    unittest.main()
