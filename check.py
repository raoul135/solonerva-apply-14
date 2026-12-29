"""A small, rule-based evidence check for one question and two sentence forms."""
import json
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Note:
    key: str
    file: str
    version: int
    current: int
    approved: bool
    passage: str


@dataclass(frozen=True)
class Result:
    status: str
    answer: str
    citation: str = ""


def notes():
    path = Path(__file__).with_name("fixtures") / "notes.json"
    return [Note(**row) for row in json.loads(path.read_text(encoding="utf-8"))]


def assess(note: Note) -> Result:
    """The caller supplies trusted approval and revision metadata."""
    if note.approved is not True:
        return Result("Withheld", "This revision needs approval.")
    if note.version != note.current:
        return Result("Withheld", "This revision has been replaced.")

    # Keep the cited passage intact. Only the matching copy loses outer whitespace.
    passage = note.passage.strip()
    citation = f"{note.file} · v{note.version} · paragraph 1"
    volume = re.fullmatch(r"The tool checks ([1-9]\d*) orders per week\.", passage)
    if volume:
        return Result(
            "Volume only",
            f"It checks {volume[1]} orders a week. To claim time saved, measure "
            "the same work before and after.",
            citation,
        )
    timing = re.fullmatch(
        r"For the same ([1-9]\d*) orders, review took (\d+) minutes before and (\d+) minutes after\.",
        passage,
    )
    if timing:
        count, before, after = map(int, timing.groups())
        if before > after:
            return Result(
                "Supported",
                f"Review took {before - after} fewer minutes for this batch of {count} orders "
                f"({before} down to {after}).",
                citation,
            )
        return Result("No saving", "Review time did not decrease for this batch.", citation)
    return Result("Unsupported", "No comparable timing or order count found.")


if __name__ == "__main__":
    for note in notes():
        result = assess(note)
        print(f"{note.key} / {result.status}\n{result.answer}")
        if result.citation:
            print(f'[{result.citation}] "{note.passage}"')
        print()
