"""CLI wiring: show, filters, and corrupt storage."""

import os
from pathlib import Path

from knowledge_base.cli import main


def _run(tmp_path, argv, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return main(argv)


def test_add_list_show_and_filters(tmp_path, monkeypatch, capsys):
    assert _run(tmp_path, [
        "add", "First note",
        "--content", "x" * 140,
        "--tags", "python,cli",
        "--category", "guide",
    ], monkeypatch) == 0
    assert "Created note #1" in capsys.readouterr().out

    _run(tmp_path, [
        "add", "Second", "--content", "short", "--tags", "rust", "--category", "log",
    ], monkeypatch)
    capsys.readouterr()

    assert _run(tmp_path, ["list"], monkeypatch) == 0
    listed = capsys.readouterr().out
    assert listed.count("...") == 1
    assert "x" * 140 not in listed
    assert "short" in listed
    assert "..." not in listed.split("Second")[-1]

    assert _run(tmp_path, ["show", "1"], monkeypatch) == 0
    shown = capsys.readouterr().out
    assert "x" * 140 in shown
    assert "..." not in shown

    assert _run(tmp_path, ["list", "--tag", "python"], monkeypatch) == 0
    tagged = capsys.readouterr().out
    assert "First note" in tagged
    assert "Second" not in tagged

    assert _run(tmp_path, ["list", "--category", "log"], monkeypatch) == 0
    categorised = capsys.readouterr().out
    assert "Second" in categorised
    assert "First note" not in categorised

    assert _run(tmp_path, ["show", "99"], monkeypatch) == 1
    assert "Note not found" in capsys.readouterr().out


def test_corrupt_notes_file_exits_with_error(tmp_path, monkeypatch, capsys):
    (tmp_path / "notes.json").write_text("{bad", encoding="utf-8")
    assert _run(tmp_path, ["list"], monkeypatch) == 1
    err = capsys.readouterr().err
    assert "not valid JSON" in err
