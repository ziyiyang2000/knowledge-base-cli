"""Simple search functionality."""

from typing import List
from .models import Note


def search_notes(notes: List[Note], query: str) -> List[Note]:
    query = query.lower()
    results = []
    for note in notes:
        if query in note.title.lower() or query in note.content.lower():
            results.append(note)
        elif any(query in tag.lower() for tag in note.tags):
            results.append(note)
    return results
