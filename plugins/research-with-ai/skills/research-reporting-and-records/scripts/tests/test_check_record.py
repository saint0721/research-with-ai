import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "check_record.py")
ASSETS = os.path.join(HERE, "..", "..", "assets")


def run(path, *extra):
    r = subprocess.run([sys.executable, SCRIPT, path, *extra], capture_output=True, text=True)
    return r.returncode, r.stdout


def write_tmp(text):
    fd, p = tempfile.mkstemp(suffix=".md")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(text)
    return p


class TestWiki(unittest.TestCase):
    def test_example_passes(self):
        code, out = run(os.path.join(ASSETS, "example_topic_page_ml.md"))
        self.assertEqual(code, 0, out)

    def test_missing_marker_and_order(self):
        p = write_tmp("""---
type: wiki
as_of: 2026-03-14
summary: "First sentence. Second sentence."
sources: 1
confirmed: 1
estimated: 0
unverified: 0
---
## Measurements
| date | item | value |
| --- | --- | --- |
## Current state
- A judgment with no marker and no source
- Another one [confirmed] (source: result.md)
- Model is 80 % confident
""")
        try:
            code, out = run(p)
        finally:
            os.unlink(p)
        self.assertEqual(code, 1)
        for tag in ("[W2]", "[W3]", "[W4]", "[W6]", "[W9]"):
            self.assertIn(tag, out)

    def test_index_mismatch(self):
        idx = write_tmp("| Boundary loss | a different summary |\n")
        try:
            code, out = run(os.path.join(ASSETS, "example_topic_page_ml.md"), "--index", idx)
        finally:
            os.unlink(idx)
        self.assertEqual(code, 1)
        self.assertIn("[W10]", out)


class TestResult(unittest.TestCase):
    def test_example_passes(self):
        code, out = run(os.path.join(ASSETS, "example_result_record.md"))
        self.assertEqual(code, 0, out)

    def test_ml_aliases_pass(self):
        # old computational column names (metric, seeds, cost) are accepted
        code, out = run(os.path.join(ASSETS, "example_result_record_ml.md"))
        self.assertEqual(code, 0, out)

    def test_missing_resources_column(self):
        with open(os.path.join(ASSETS, "example_result_record.md"), encoding="utf-8") as fh:
            text = fh.read().replace("| resources |", "| notes |")
        p = write_tmp(text)
        try:
            code, out = run(p)
        finally:
            os.unlink(p)
        self.assertEqual(code, 1)
        self.assertIn("resources", out)

    def test_criterion_after_result_and_unquoted_decision(self):
        with open(os.path.join(ASSETS, "example_result_record.md"), encoding="utf-8") as fh:
            text = fh.read()
        text = text.replace("criterion_fixed_on: 2026-04-02", "criterion_fixed_on: 2026-06-01")
        text = text.replace('Researcher: "Send it to everyone in wave 3, and report rural separately."', "the leader thinks it is fine.")
        p = write_tmp(text)
        try:
            code, out = run(p)
        finally:
            os.unlink(p)
        self.assertEqual(code, 1)
        self.assertIn("[R3]", out)
        self.assertIn("[R6]", out)

    def test_template_unfilled(self):
        code, out = run(os.path.join(ASSETS, "result_record_template.md"))
        self.assertEqual(code, 1)
        self.assertIn("[P1]", out)

    def test_usage_error(self):
        p = write_tmp("no frontmatter\n")
        try:
            code, _ = run(p)
        finally:
            os.unlink(p)
        self.assertEqual(code, 2)


class TestStatusAndDecisions(unittest.TestCase):
    def test_examples_pass(self):
        for name in ("example_status_page.md", "example_decision_log.md"):
            code, out = run(os.path.join(ASSETS, name))
            self.assertEqual(code, 0, out)

    def test_status_too_long_and_no_next_steps(self):
        p = write_tmp("---\ntype: status\n---\n## Current state\nline one\nline two\n" + "filler\n" * 40)
        try:
            code, out = run(p)
        finally:
            os.unlink(p)
        self.assertEqual(code, 1)
        for tag in ("[S1]", "[S2]", "[S3]"):
            self.assertIn(tag, out)

    def test_numbered_leader_proposal(self):
        p = write_tmp("---\ntype: decisions\n---\n- D4 (2026-01-01): Leader proposal: drop site B.\n- D5 (2026-01-02): use 3 coders.\n")
        try:
            code, out = run(p)
        finally:
            os.unlink(p)
        self.assertEqual(code, 1)
        self.assertEqual(out.count("[R6]"), 2)


if __name__ == "__main__":
    unittest.main()
