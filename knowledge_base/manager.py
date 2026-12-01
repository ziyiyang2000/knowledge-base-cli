"""Core note management."""

from typing import List, Optional
from .models import Note
from .storage import NoteStorage


class NoteManager:
    def __init__(self, storage: Optional[NoteStorage] = None):
        self.storage = storage or NoteStorage()
        self.notes: List[Note] = self.storage.load()

    def _next_id(self) -> int:
        return max((n.id for n in self.notes), default=0) + 1

    def add_note(self, title: str, content: str = "", tags: Optional[List[str]] = None,
                 category: str = "general") -> Note:
        note = Note(
            id=self._next_id(),
            title=title,
            content=content,
            tags=tags or [],
            category=category,
        )
        self.notes.append(note)
        self.storage.save(self.notes)
        return note

    def get_note(self, note_id: int) -> Optional[Note]:
        for note in self.notes:
            if note.id == note_id:
                return note
        return None

    def list_notes(self, tag: Optional[str] = None,
                   category: Optional[str] = None) -> List[Note]:
        notes = self.notes
        if tag:
            notes = [n for n in notes if tag in n.tags]
        if category:
            notes = [n for n in notes if n.category == category]
        return notes

    def delete_note(self, note_id: int) -> bool:
        before = len(self.notes)
        self.notes = [n for n in self.notes if n.id != note_id]
        if len(self.notes) < before:
            self.storage.save(self.notes)
            return True
        return False
