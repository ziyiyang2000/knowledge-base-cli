"""JSON storage: empty, corrupt, and atomic writes."""

import json

import pytest

from knowledge_base.models import Note
from knowledge_base.storage import NoteStorage, StorageError


def test_load_missing_file_returns_empty(tmp_path):
    storage = NoteStorage(str(tmp_path / "notes.json"))
    assert storage.load() == []


def test_load_empty_file_returns_empty(tmp_path):
    path = tmp_path / "notes.json"
    path.write_text("   \n", encoding="utf-8")
    assert NoteStorage(str(path)).load() == []


def test_load_rejects_corrupt_and_non_array_json(tmp_path):
    path = tmp_path / "notes.json"
    path.write_text("{not json", encoding="utf-8")
    with pytest.raises(StorageError, match="not valid JSON"):
        NoteStorage(str(path)).load()

    path.write_text('{"id": 1}', encoding="utf-8")
    with pytest.raises(StorageError, match="JSON array"):
        NoteStorage(str(path)).load()


def test_round_trip_and_leaves_no_temp_file(tmp_path):
    path = tmp_path / "notes.json"
    storage = NoteStorage(str(path))
    note = Note(id=1, title="Hello", content="World", tags=["a"], category="guide")
    storage.save([note])
    loaded = storage.load()
    assert len(loaded) == 1
    assert loaded[0].title == "Hello"
    assert loaded[0].tags == ["a"]
    assert json.loads(path.read_text(encoding="utf-8"))[0]["title"] == "Hello"
    assert not (tmp_path / "notes.json.tmp").exists()
