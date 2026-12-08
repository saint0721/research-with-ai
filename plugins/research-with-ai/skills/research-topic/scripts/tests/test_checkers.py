import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(SKILL, "scripts"))

import check_paper_ledger as ledger  # noqa: E402
import check_question_card as card  # noqa: E402


def read(name):
    with open(os.path.join(SKILL, "assets", name), encoding="utf-8") as fh:
        return fh.read()


class QuestionCardTests(unittest.TestCase):
    def setUp(self):
        self.example = read("example_research_question_card_ml.md")
        self.survey = read("example_research_question_card_survey.md")

    def test_examples_pass(self):
        self.assertEqual(card.check(self.example), [])
        self.assertEqual(card.check(self.survey), [])

    def test_old_ml_field_names_still_pass(self):
        old = (self.example.replace("held_out_data:", "data_split:")
               .replace("outcome_measure:", "metric:")
               .replace("instruments_or_prompts:", "prompts:")
               .replace("- controls:", "- control_experiments:")
               .replace("usable_data_and_resources:", "usable_data:")
               .replace("| DOI or preprint id |", "| DOI or arXiv |")
               .replace("| Intervention |", "| Module |"))
        self.assertEqual(card.check(old), [])

    def test_survey_small_sample_and_rule_after_results(self):
        text = (self.survey.replace("samples_per_condition: 400", "samples_per_condition: 12")
                .replace("results_seen_on: none", "results_seen_on: 2026-04-12"))
        found = card.check(text)
        self.assertTrue(any("case report" in x for x in found))
        self.assertTrue(any("not before results_seen_on" in x for x in found))

    def test_blank_template_fails(self):
        self.assertTrue(card.check(read("research_question_card.md")))

    def test_rule_fixed_after_results(self):
        text = self.example.replace("fixed_on: 2026-03-03", "fixed_on: 2026-03-25")
        self.assertTrue(any("not before results_seen_on" in x for x in card.check(text)))

    def test_small_sample_needs_case_report(self):
        text = self.example.replace("samples_per_condition: 42", "samples_per_condition: 12")
        self.assertTrue(any("case report" in x for x in card.check(text)))

    def test_abstract_reading_requires_provisional(self):
        text = self.example.replace("| full text |", "| abstract |")
        self.assertTrue(any("provisional" in x for x in card.check(text)))
        text = text.replace("novelty_status: final", "novelty_status: provisional")
        self.assertEqual(card.check(text), [])

    def test_bad_novelty_label_and_one_axis(self):
        text = self.example.replace("| new combination of known parts |", "| novel |")
        text = text.replace("| A2 |", "| |").replace("| A3 |", "| |")
        found = card.check(text)
        self.assertTrue(any("judgment must be one of" in x for x in found))
        self.assertTrue(any("2-4 axes" in x for x in found))


HEADER = ledger.COLUMNS


def row(**kw):
    base = dict(paper="P", first_author="A", year="2024", venue="V",
                doi_or_preprint_id="arXiv:1", metadata_checked="yes",
                reading_depth="full text", relation="threat", closest="yes",
                how_we_differ="d", manuscript_place="2.2", bib_key="k",
                judged_by="researcher", source="s")
    base.update(kw)
    return base


class LedgerTests(unittest.TestCase):
    def test_example_passes(self):
        import csv
        with open(os.path.join(SKILL, "assets", "example_paper_ledger.csv"), newline="", encoding="utf-8") as fh:
            r = csv.DictReader(fh)
            self.assertEqual(ledger.check_rows(r.fieldnames, list(r)), [])

    def test_good_row_passes(self):
        self.assertEqual(ledger.check_rows(HEADER, [row()]), [])

    def test_closest_abstract_and_ai_in_manuscript(self):
        found = ledger.check_rows(HEADER, [row(reading_depth="abstract", judged_by="AI")])
        self.assertTrue(any("provisional" in x for x in found))
        self.assertTrue(any("ask the researcher" in x for x in found))

    def test_old_column_name_accepted(self):
        old_header = ["doi_or_arxiv" if c == "doi_or_preprint_id" else c for c in HEADER]
        r = row()
        r["doi_or_arxiv"] = r.pop("doi_or_preprint_id")
        self.assertEqual(ledger.check_rows(old_header, [r]), [])

    def test_duplicate_and_missing_column(self):
        found = ledger.check_rows(HEADER, [row(), row(paper="Q")])
        self.assertTrue(any("duplicate" in x for x in found))
        self.assertTrue(ledger.check_rows(HEADER[:-1], [row()]))


if __name__ == "__main__":
    unittest.main()
