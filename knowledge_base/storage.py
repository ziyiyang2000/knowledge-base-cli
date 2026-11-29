"""JSON storage for notes."""

import json
from pathlib import Path
from typing import List
from .models import Note


class NoteStorage:
    def __init__(self, filepath: str = "notes.json"):
        self.filepath = Path(filepath)

    def load(self) -> List[Note]:
        if not self.filepath.exists():
            return []
        with open(self.filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [Note.from_dict(item) for item in data]

    def save(self, notes: List[Note]) -> None:
        data = [note.to_dict() for note in notes]
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
