"""CLI entry point."""

import argparse
import sys
from .manager import NoteManager
from .search import search_notes
from .formatter import format_list


def main():
    parser = argparse.ArgumentParser(description="Knowledge Base CLI")
    sub = parser.add_subparsers(dest="cmd")

    add = sub.add_parser("add")
    add.add_argument("title")
    add.add_argument("--content", default="")
    add.add_argument("--tags", default="")
    add.add_argument("--category", default="general")

    sub.add_parser("list")

    search_p = sub.add_parser("search")
    search_p.add_argument("query")

    del_p = sub.add_parser("delete")
    del_p.add_argument("id", type=int)

    args = parser.parse_args()
    manager = NoteManager()

    if args.cmd == "add":
        tags = [t.strip() for t in args.tags.split(",") if t.strip()]
        note = manager.add_note(args.title, args.content, tags, args.category)
        print(f"Created note #{note.id}: {note.title}")

    elif args.cmd == "list":
        notes = manager.list_notes()
        print(format_list(notes))

    elif args.cmd == "search":
        results = search_notes(manager.notes, args.query)
        print(format_list(results))

    elif args.cmd == "delete":
        if manager.delete_note(args.id):
            print(f"Deleted note #{args.id}")
        else:
            print("Note not found")
            sys.exit(1)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
