"""Note manager: ids, filters, and delete."""

from knowledge_base.manager import NoteManager
from knowledge_base.storage import NoteStorage


def _manager(tmp_path):
    return NoteManager(NoteStorage(str(tmp_path / "notes.json")))


def test_add_assigns_incremental_ids_and_persists(tmp_path):
    manager = _manager(tmp_path)
    first = manager.add_note("One", "a", ["x"], "general")
    second = manager.add_note("Two", "b", ["y"], "guide")
    assert first.id == 1
    assert second.id == 2
    reloaded = _manager(tmp_path)
    assert [n.title for n in reloaded.list_notes()] == ["One", "Two"]


def test_list_filters_by_tag_and_category(tmp_path):
    manager = _manager(tmp_path)
    manager.add_note("A", tags=["python"], category="guide")
    manager.add_note("B", tags=["python", "cli"], category="log")
    manager.add_note("C", tags=["rust"], category="guide")
    assert [n.title for n in manager.list_notes(tag="python")] == ["A", "B"]
    assert [n.title for n in manager.list_notes(category="guide")] == ["A", "C"]
    assert [n.title for n in manager.list_notes(tag="python", category="guide")] == ["A"]


def test_get_and_delete(tmp_path):
    manager = _manager(tmp_path)
    manager.add_note("Keep")
    manager.add_note("Drop")
    assert manager.get_note(2).title == "Drop"
    assert manager.delete_note(2) is True
    assert manager.get_note(2) is None
    assert manager.delete_note(2) is False
    assert [n.id for n in manager.list_notes()] == [1]
