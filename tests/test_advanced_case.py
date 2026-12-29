"""Fictional, pre-labelled passages illustrate the join after retrieval."""
from dataclasses import dataclass, replace
from unittest import TestCase


@dataclass(frozen=True)
class Passage:
    document: str
    revision: int
    section: str
    position: int
    text: str
    approved: bool = True


def citations(heading, detail, current):
    if not all(p.approved and (p.document, p.revision) == current for p in (heading, detail)):
        return ()
    if not heading.section or heading.section != detail.section:
        return ()
    if detail.position != heading.position + 1:
        return ()
    return tuple((p.document, p.revision, p.position, p.text) for p in (heading, detail))


class LinkedPassages(TestCase):
    def setUp(self):
        self.current = ("sample", 2)
        self.heading = Passage("sample", 2, "X", 7, "Project-X")
        self.detail = Passage("sample", 2, "X", 8, "Built six connected n8n workflows.")

    def test_keep_both_citations_in_order(self):
        refs = citations(self.heading, self.detail, self.current)
        self.assertEqual([r[2] for r in refs], [7, 8])
        self.assertEqual([r[3] for r in refs], [self.heading.text, self.detail.text])

    def test_same_text_in_wrong_context(self):
        for change in (dict(document="other"), dict(revision=1), dict(section="Y"),
                       dict(position=12), dict(approved=False)):
            with self.subTest(change=change):
                self.assertFalse(citations(self.heading, replace(self.detail, **change), self.current))

    def test_matching_pair_can_still_be_outdated(self):
        self.assertFalse(citations(self.heading, self.detail, ("sample", 3)))

    def test_held_heading_excludes_the_pair(self):
        self.assertFalse(citations(replace(self.heading, approved=False), self.detail, self.current))
