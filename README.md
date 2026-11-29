# Knowledge Base CLI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

A modular command-line tool for organizing personal notes with tags, categories, and search. Notes are stored locally as JSON.

## Features

- Add, list, search, and delete notes
- Tags and categories
- Search across titles, content, and tags
- Local JSON storage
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
kb search "open source"
kb delete 1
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
```

## License

MIT License © Ziyi Yang
