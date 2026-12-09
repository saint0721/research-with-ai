import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))

import check_worker_brief as cwb  # noqa: E402


def read(name):
    with open(os.path.join(SKILL, "assets", name), encoding="utf-8") as f:
        return f.read()


class TestWorkerBrief(unittest.TestCase):
    def test_example_passes(self):
        self.assertEqual(cwb.check(read("example_worker_brief.md")), [])

    def test_unfilled_template_fails(self):
        self.assertTrue(cwb.check(read("worker_brief_template.md")))

    def test_waiting_step_and_missing_end_marker(self):
        t = read("example_worker_brief.md").replace(
            "5. Write the handoff and mark the task completed.",
            "5. Wait until it finishes, then report.",
        )
        out = cwb.check(t)
        self.assertTrue(any("waiting step" in f for f in out))
        self.assertTrue(any("end marker" in f for f in out))

    def test_reference_to_other_brief(self):
        t = read("example_worker_brief.md").replace(
            "- The adopted reference condition r2-ema-teacher, seed 42.",
            "- Same as the other brief.",
        )
        self.assertTrue(any("another brief" in f for f in cwb.check(t)))

    def test_relative_path_flagged(self):
        t = read("example_worker_brief.md").replace(
            "- Working folder: /home/user/project", "- Working folder: ../project"
        )
        self.assertTrue(any("relative path" in f for f in cwb.check(t)))

    def test_old_section_names_pass(self):
        t = read("example_worker_brief.md").replace(
            "## Paths, resources, tools", "## Paths, hardware, models"
        ).replace("- Resources: 1 GPU", "- Hardware: 1 GPU")
        self.assertEqual(cwb.check(t), [])


if __name__ == "__main__":
    unittest.main()
