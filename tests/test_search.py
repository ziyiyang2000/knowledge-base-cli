"""Search matches title, content, and tags, case-insensitively."""

from knowledge_base.models import Note
from knowledge_base.search import search_notes


NOTES = [
    Note(id=1, title="Open Source Guide", content="Start with docs.", tags=["guide"]),
    Note(id=2, title="Shopping", content="Buy milk", tags=["todo", "OpenSource"]),
    Note(id=3, title="Unrelated", content="Nothing here", tags=["misc"]),
    Note(id=4, title="CI notes", content="See the pre-commit hook.", tags=["dev"]),
]


def test_search_title_content_and_tags():
    assert [n.id for n in search_notes(NOTES, "open source")] == [1, 2]
    assert [n.id for n in search_notes(NOTES, "MILK")] == [2]
    assert [n.id for n in search_notes(NOTES, "GUIDE")] == [1]
    assert search_notes(NOTES, "missing") == []


def test_search_ignores_spaces_and_punctuation():
    assert [n.id for n in search_notes(NOTES, "precommit")] == [4]
    assert [n.id for n in search_notes(NOTES, "open-source")] == [1, 2]
