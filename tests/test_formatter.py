"""Formatter edge cases."""

from knowledge_base.formatter import format_list, format_note
from knowledge_base.models import Note


def _note(**kwargs):
    defaults = dict(id=1, title="Title", content="", tags=[], category="general")
    defaults.update(kwargs)
    return Note(**defaults)


def test_short_content_has_no_ellipsis():
    text = format_note(_note(content="Short body"))
    assert "Short body" in text
    assert "..." not in text


def test_empty_content_omits_body_and_ellipsis():
    text = format_note(_note(content=""))
    assert "Tags: none" in text
    assert text.endswith("Tags: none")
    assert "..." not in text


def test_long_content_is_truncated_unless_full():
    content = "x" * 140
    preview = format_note(_note(content=content))
    assert preview.endswith("x" * 100 + "...")
    assert content not in preview
    full = format_note(_note(content=content), full=True)
    assert full.endswith(content)
    assert "..." not in full


def test_format_list_empty():
    assert format_list([]) == "No notes found."
