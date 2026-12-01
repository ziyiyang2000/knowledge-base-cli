"""Output formatting helpers."""

from typing import List

from .models import Note


def format_note(note: Note, *, full: bool = False) -> str:
    tags = ", ".join(note.tags) if note.tags else "none"
    lines = [f"#{note.id} [{note.category}] {note.title}", f"Tags: {tags}"]
    content = note.content or ""
    if content:
        if full or len(content) <= 100:
            lines.append(content)
        else:
            lines.append(content[:100] + "...")
    return "\n".join(lines)


def format_list(notes: List[Note]) -> str:
    if not notes:
        return "No notes found."
    return "\n".join(format_note(n) for n in notes)
