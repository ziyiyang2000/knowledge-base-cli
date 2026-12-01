"""Simple search functionality."""

from typing import List

from .models import Note


def _compact(text: str) -> str:
    """Lowercased text with spaces and punctuation removed."""
    return "".join(ch for ch in text.lower() if ch.isalnum())


def search_notes(notes: List[Note], query: str) -> List[Note]:
    raw = query.lower()
    compact = _compact(query)
    results = []
    for note in notes:
        fields = [note.title, note.content, *note.tags]
        if any(raw in field.lower() for field in fields):
            results.append(note)
        elif compact and any(compact in _compact(field) for field in fields):
            results.append(note)
    return results
