# Knowledge Base CLI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)
[![CI](https://github.com/ziyiyang2000/knowledge-base-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/ziyiyang2000/knowledge-base-cli/actions/workflows/ci.yml)

A modular command-line tool for organizing personal notes with tags, categories, and search. Notes are stored locally as JSON.

## Features

- Add, list, show, search, and delete notes
- Tags and categories, including filtered lists (`--tag`, `--category`)
- Search across titles, content, and tags (case-insensitive; spaces and punctuation are ignored)
- Local JSON storage with atomic writes and a clear error if the file is corrupt
- Modular package layout (`models`, `storage`, `manager`, `search`, `cli`)

## Installation

```bash
git clone https://github.com/ziyiyang2000/knowledge-base-cli.git
cd knowledge-base-cli
pip install -e .
```

This provides a `kb` command. You can also run the module directly: `python -m knowledge_base.cli`.

## Usage

```bash
kb add "How to contribute to open source" --content "Start with documentation." --tags "opensource,guide" --category guide
kb list
kb list --tag guide
kb list --category guide
kb show 1
kb search "open source"
kb delete 1
```

`kb list` shortens long note bodies to 100 characters. Use `kb show <id>` to print the full content.

Notes are saved to `notes.json` in the current working directory.

## Tests

```bash
pip install -e ".[dev]"
pytest
```

## Project structure

```
knowledge_base/
├── __init__.py
├── models.py
├── storage.py
├── manager.py
├── search.py
├── cli.py
└── formatter.py
tests/
├── test_storage.py
├── test_manager.py
├── test_search.py
├── test_formatter.py
└── test_cli.py
```

## License

MIT License © Ziyi Yang
