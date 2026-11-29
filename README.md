# Knowledge Base CLI 📚

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

A modular command-line tool for organizing personal notes, ideas, and knowledge with tags, search, and categories.

## Features
- Create, edit, list, and delete notes
- Tag-based organization
- Full-text search across notes
- Local JSON storage
- Category support
- Clean modular architecture

## Structure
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
└── ...
```

## Usage
```bash
python -m knowledge_base.cli add "How to contribute to open source" --tags "opensource,guide"
python -m knowledge_base.cli search "open source"
python -m knowledge_base.cli list --tag opensource
```

MIT License © Ziyi Yang
