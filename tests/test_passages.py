from dataclasses import replace
from html import unescape
from unittest import TestCase
from unittest.mock import patch

from check import assess, notes
from render import cases


class PassageTests(TestCase):
    def setUp(self):
        self.by_key = {note.key: note for note in notes()}

    def test_trailing_space_preserves_batch_result(self):
        note = self.by_key["timed"]
        padded = replace(note, passage=note.passage + " ")
        result = assess(padded)
        self.assertEqual(result.status, "Supported")
        self.assertEqual(result.citation, "Timing study · v1 · paragraph 1")
        self.assertIn("35 fewer minutes for this batch of 24 orders", result.answer)
        self.assertNotIn("week", result.answer)

    def test_outer_whitespace_leaves_both_originals_and_citations_intact(self):
        for key in ("volume", "timed"):
            note = self.by_key[key]
            for padding in (" ", "\n", "\t", "\r\n  ", "\u00a0"):
                with self.subTest(key=key, padding=padding):
                    raw = padding + note.passage + padding
                    padded = replace(note, passage=raw)
                    self.assertEqual(assess(padded), assess(note))
                    with patch("render.notes", return_value=[padded]):
                        _, citation, rendered, _, _ = next(cases())
                    self.assertEqual(citation, assess(note).citation)
                    self.assertEqual(unescape(rendered), raw)
                    self.assertEqual(padded.passage, raw)

    def test_inner_edits_and_extra_context_are_not_discarded(self):
        text = self.by_key["timed"].passage
        for passage in ("No. " + text, text + "\nRetracted.", text.replace("95", "9 5"),
                        text.replace("orders,", "orders,\n"), " \r\n "):
            with self.subTest(passage=passage):
                result = assess(replace(self.by_key["timed"], passage=passage))
                self.assertEqual(result.status, "Unsupported")
                self.assertFalse(result.citation)

    def test_unapproved_or_stale_text_is_never_used_or_rendered(self):
        for key in ("draft", "superseded"):
            note = self.by_key[key]
            padded = replace(note, passage="\n" + note.passage + " ")
            with self.subTest(key=key), patch("render.notes", return_value=[padded]):
                self.assertFalse(assess(padded).citation)
                _, _, body, status, _ = next(cases())
                self.assertEqual((body, status), ("Passage withheld", "Withheld"))

    def test_eligibility_checked_before_reading_the_passage(self):
        class Unreadable(str):
            def strip(self):
                raise AssertionError("Ineligible passage was accessed")

        for key in ("draft", "superseded"):
            with self.subTest(key=key):
                note = replace(self.by_key[key], passage=Unreadable("private"))
                self.assertEqual(assess(note).status, "Withheld")

    def test_no_benefit_from_equal_or_longer_timed_batch(self):
        note = self.by_key["timed"]
        for after in ("95", "105"):
            padded = replace(note, passage="\n" + note.passage.replace("60", after) + " ")
            self.assertEqual(assess(padded).status, "No saving")
