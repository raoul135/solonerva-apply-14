from html import escape
from pathlib import Path
from check import notes, assess


def cases():
    labels = {"volume": "Order count", "timed": "Timed batch", "unrelated": "Release diary",
              "draft": "Draft", "superseded": "Old revision"}
    for note in notes():
        result = assess(note)
        heading = result.citation or f"{note.file} · v{note.version}"
        visible = note.passage if result.status != "Withheld" else "Passage withheld"
        yield labels[note.key], heading, escape(visible), result.status, result.answer


def build():
    """Render the checked cases without an HTTP server or any remote assets."""
    buttons = []
    panels = []
    for i, (label, heading, body, status, explanation) in enumerate(cases()):
        buttons.append(
            f'<button type="button" aria-pressed="{str(i == 0).lower()}" '
            f'aria-controls="case-{i}">{escape(label)}</button>'
        )
        hidden = " hidden" if i else ""
        panels.append(
            f'<section id="case-{i}"{hidden}>'
            f'<div><small>{escape(heading)}</small><blockquote>{body}</blockquote></div>'
            f'<div><small>Check result</small><h2>{escape(status)}</h2>'
            f'<p>{escape(explanation)}</p></div></section>'
        )
    template = Path(__file__).with_name("layout.html").read_text(encoding="utf-8")
    page = template.replace("@buttons", "\n".join(buttons)).replace("@panels", "\n".join(panels))
    Path(__file__).with_name("demo.html").write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build()
