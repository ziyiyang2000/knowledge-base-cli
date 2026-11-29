"""Output formatting helpers."""

from typing import List
from .models import Note


def format_note(note: Note) -> str:
    tags = ", ".join(note.tags) if note.tags else "none"
    return f"#{note.id} [{note.category}] {note.title}\nTags: {tags}\n{note.content[:100]}..."


def format_list(notes: List[Note]) -> str:
    if not notes:
        return "No notes found."
    return "\n".join(format_note(n) for n in notes)
