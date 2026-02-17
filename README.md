# 📓 Note Taking CLI

Quick note-taking CLI with Markdown support.

## Features

- Create, list, search notes
- Markdown support
- Tags and categories
- Export to HTML/MD

## Installation

```bash
git clone https://github.com/username/notes-cli.git
cd notes-cli
pip install -r requirements.txt
```

## Usage

```bash
# Add quick note
python notes.py add "Remember to call mom"

# Add note with title
python notes.py add "Project Ideas" --content "1. AI助手\n2. 自动化工具"

# List all notes
python notes.py list

# Search notes
python notes.py search "python"

# View note
python notes.py view 1

# Delete note
python notes.py delete 1

# Export all to HTML
python notes.py export --html
```

## Options

```
add     Create note (--title, --content, --tags, --category)
list    List notes (--category, --tag)
search  Search notes
view    View note (--html)
edit    Edit note
delete  Delete note (--all)
export  Export notes (--html, --markdown)
```
