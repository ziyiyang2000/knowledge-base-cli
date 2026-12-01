"""CLI entry point."""

import argparse
import sys

from .formatter import format_list, format_note
from .manager import NoteManager
from .search import search_notes
from .storage import StorageError


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Knowledge Base CLI")
    sub = parser.add_subparsers(dest="cmd")

    add = sub.add_parser("add", help="Create a note")
    add.add_argument("title")
    add.add_argument("--content", default="")
    add.add_argument("--tags", default="", help="Comma-separated tags")
    add.add_argument("--category", default="general")

    list_p = sub.add_parser("list", help="List notes")
    list_p.add_argument("--tag", default=None, help="Only notes with this tag")
    list_p.add_argument("--category", default=None, help="Only notes in this category")

    show_p = sub.add_parser("show", help="Print a note in full")
    show_p.add_argument("id", type=int)

    search_p = sub.add_parser("search", help="Search titles, content, and tags")
    search_p.add_argument("query")

    del_p = sub.add_parser("delete", help="Delete a note by id")
    del_p.add_argument("id", type=int)

    args = parser.parse_args(argv)

    try:
        manager = NoteManager()
    except StorageError as exc:
        print(exc, file=sys.stderr)
        return 1

    if args.cmd == "add":
        tags = [t.strip() for t in args.tags.split(",") if t.strip()]
        note = manager.add_note(args.title, args.content, tags, args.category)
        print(f"Created note #{note.id}: {note.title}")

    elif args.cmd == "list":
        notes = manager.list_notes(tag=args.tag, category=args.category)
        print(format_list(notes))

    elif args.cmd == "show":
        note = manager.get_note(args.id)
        if not note:
            print("Note not found")
            return 1
        print(format_note(note, full=True))

    elif args.cmd == "search":
        results = search_notes(manager.notes, args.query)
        print(format_list(results))

    elif args.cmd == "delete":
        if manager.delete_note(args.id):
            print(f"Deleted note #{args.id}")
        else:
            print("Note not found")
            return 1

    else:
        parser.print_help()
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
