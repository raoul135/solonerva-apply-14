from dataclasses import replace
from unittest import TestCase

from check import assess, notes


class EvidenceTests(TestCase):
    def setUp(self):
        self.notes = {note.key: note for note in notes()}

    def test_volume_is_useful_without_proving_savings(self):
        result = assess(self.notes["volume"])
        self.assertEqual(result.status, "Volume only")
        self.assertIn("24 orders a week", result.answer)
        self.assertIn("before and after", result.answer)
        self.assertEqual(result.citation, "Dispatch log · v2 · paragraph 1")

    def test_measurement_scoped_to_one_batch(self):
        result = assess(self.notes["timed"])
        self.assertEqual(result.status, "Supported")
        self.assertIn("35 fewer minutes for this batch of 24", result.answer)
        self.assertIn("Timing study", result.citation)

    def test_no_matching_evidence(self):
        result = assess(self.notes["unrelated"])
        self.assertEqual(result.status, "Unsupported")
        self.assertFalse(result.citation)

    def test_ineligible_revision_never_cited(self):
        for key in ("draft", "superseded"):
            with self.subTest(key=key):
                result = assess(self.notes[key])
                self.assertEqual(result.status, "Withheld")
                self.assertFalse(result.citation)
                self.assertNotIn("minutes", result.answer)

    def test_no_saving_if_review_takes_as_long_or_longer(self):
        for after in ("95", "120"):
            note = self.notes["timed"]
            self.assertEqual(assess(replace(note, passage=note.passage.replace("60", after))).status,
                             "No saving")

    def test_rejects_negated_claim(self):
        note = self.notes["timed"]
        self.assertEqual(assess(replace(note, passage="False. " + note.passage)).status, "Unsupported")

    def test_counts_come_from_the_note(self):
        note = self.notes["volume"]
        self.assertIn("37 orders", assess(replace(note, passage=note.passage.replace("24", "37"))).answer)
