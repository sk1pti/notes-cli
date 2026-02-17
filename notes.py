#!/usr/bin/env python3
"""Notes CLI - Quick note-taking with Markdown support."""

import json
import os
import re
from datetime import datetime
from pathlib import Path

DB_FILE = "notes.json"

def load_notes() -> list:
    """Load notes from file."""
    if os.path.exists(DB_FILE):
        with open(DB_FILE) as f:
            return json.load(f)
    return []

def save_notes(notes: list):
    """Save notes to file."""
    with open(DB_FILE, 'w') as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)

def add_note(title: str, content: str = None, tags: list = None, category: str = None):
    """Add new note."""
    notes = load_notes()
    note = {
        "id": len(notes) + 1,
        "title": title,
        "content": content or "",
        "tags": tags or [],
        "category": category or "general",
        "created": datetime.now().isoformat(),
        "updated": datetime.now().isoformat()
    }
    notes.insert(0, note)
    save_notes(notes)
    print(f"✅ Added note: {title}")

def list_notes(category: str = None, tag: str = None):
    """List notes."""
    notes = load_notes()
    
    if not notes:
        print("\n📓 No notes yet!")
        return
    
    if category:
        notes = [n for n in notes if n["category"] == category]
    if tag:
        notes = [n for n in notes if tag in n["tags"]]
    
    print(f"\n📓 Notes ({len(notes)}):")
    print("-" * 40)
    for n in notes:
        tags = f" [{', '.join(n['tags'])}]" if n['tags'] else ""
        cat = f" ({n['category']})" if n['category'] != 'general' else ""
        print(f"  {n['id']}. {n['title']}{tags}{cat}")
        if n['content']:
            preview = n['content'][:50].replace('\n', ' ')
            print(f"     {preview}...")

def search_notes(query: str):
    """Search notes."""
    notes = load_notes()
    results = [n for n in notes if query.lower() in n['title'].lower() or 
               query.lower() in n['content'].lower()]
    
    if not results:
        print(f"\n🔍 No results for: {query}")
        return
    
    print(f"\n🔍 Results for '{query}':")
    for n in results:
        print(f"  {n['id']}. {n['title']}")

def view_note(note_id: int, as_html: bool = False):
    """View note."""
    notes = load_notes()
    for n in notes:
        if n["id"] == note_id:
            if as_html:
                print(f"<h1>{n['title']}</h1>")
                print(f"<p><em>{n['created'][:10]} | {n['category']}</em></p>")
                print(f"<pre>{n['content']}</pre>")
            else:
                print(f"\n📓 {n['title']}")
                print(f"   Created: {n['created'][:10]} | Category: {n['category']}")
                print("-" * 40)
                print(n['content'] or "(No content)")
            return
    print(f"❌ Note not found: {note_id}")

def delete_note(note_id: int):
    """Delete note."""
    notes = load_notes()
    notes = [n for n in notes if n["id"] != note_id]
    save_notes(notes)
    print(f"🗑️  Deleted note {note_id}")

def export_notes(format_: str = "markdown"):
    """Export notes."""
    notes = load_notes()
    if format_ == "html":
        html = "<html><body style='font-family:monospace;background:#0d1117;color:#c9d1d9;padding:20px;'>"
        for n in notes:
            html += f"<h2>{n['title']}</h2>"
            html += f"<p><em>{n['created'][:10]}</em></p>"
            html += f"<pre style='background:#161b22;padding:10px;'>{n['content']}</pre>"
        html += "</body></html>"
        with open("notes_export.html", 'w') as f:
            f.write(html)
        print("✅ Exported to notes_export.html")
    else:
        md = ""
        for n in notes:
            md += f"# {n['title']}\n\n"
            md += f"*Created: {n['created'][:10]}*\n\n"
            md += f"{n['content']}\n\n---\n\n"
        with open("notes_export.md", 'w') as f:
            f.write(md)
        print("✅ Exported to notes_export.md")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Notes CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    add_parser = subparsers.add_parser("add", help="Add note")
    add_parser.add_argument("title", help="Note title")
    add_parser.add_argument("--content", "-c", help="Note content")
    add_parser.add_argument("--tags", nargs="+", help="Tags")
    add_parser.add_argument("--category", help="Category")
    
    list_parser = subparsers.add_parser("list", help="List notes")
    list_parser.add_argument("--category", help="Filter by category")
    list_parser.add_argument("--tag", help="Filter by tag")
    
    subparsers.add_parser("search", help="Search notes").add_argument("query", help="Search query")
    
    view_parser = subparsers.add_parser("view", help="View note")
    view_parser.add_argument("id", type=int, help="Note ID")
    view_parser.add_argument("--html", action="store_true", help="View as HTML")
    
    subparsers.add_parser("delete", help="Delete note").add_argument("id", type=int, help="Note ID")
    
    export_parser = subparsers.add_parser("export", help="Export notes")
    export_parser.add_argument("--html", action="store_true", dest="format_", help="Export as HTML")
    
    args = parser.parse_args()
    
    if args.command == "add":
        add_note(args.title, args.content, args.tags, args.category)
    elif args.command == "list":
        list_notes(args.category, args.tag)
    elif args.command == "search":
        search_notes(args.query)
    elif args.command == "view":
        view_note(args.id, args.html)
    elif args.command == "delete":
        delete_note(args.id)
    elif args.command == "export":
        export_notes("html" if args.format_ else "markdown")
