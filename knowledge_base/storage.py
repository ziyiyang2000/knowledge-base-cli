"""JSON storage for notes."""

import json
from pathlib import Path
from typing import List

from .models import Note


class StorageError(Exception):
    """Raised when the notes file exists but cannot be read."""


class NoteStorage:
    def __init__(self, filepath: str = "notes.json"):
        self.filepath = Path(filepath)

    def load(self) -> List[Note]:
        if not self.filepath.exists():
            return []
        try:
            text = self.filepath.read_text(encoding="utf-8").strip()
        except OSError as exc:
            raise StorageError(f"Cannot read {self.filepath}: {exc}") from exc
        if not text:
            return []
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise StorageError(
                f"Notes file {self.filepath} is not valid JSON: {exc.msg}"
            ) from exc
        if not isinstance(data, list):
            raise StorageError(f"Notes file {self.filepath} must contain a JSON array")
        return [Note.from_dict(item) for item in data]

    def save(self, notes: List[Note]) -> None:
        data = [note.to_dict() for note in notes]
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = self.filepath.with_name(self.filepath.name + ".tmp")
        tmp_path.write_text(
            json.dumps(data, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        tmp_path.replace(self.filepath)
