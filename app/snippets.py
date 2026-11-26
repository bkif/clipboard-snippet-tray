"""SQLite snippet store with tags and usage counter."""

from __future__ import annotations

import sqlite3
from typing import Any, Dict, List


class SnippetStore:
    def __init__(self, db_path: str = "tray.db") -> None:
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS snippets (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, body TEXT, tag TEXT, uses INTEGER DEFAULT 0)"
        )
        self.conn.commit()

    def add(self, title: str, body: str, tag: str = "general") -> int:
        cur = self.conn.execute(
            "INSERT INTO snippets (title, body, tag) VALUES (?, ?, ?)",
            (title, body, tag),
        )
        self.conn.commit()
        return int(cur.lastrowid or 0)

    def search(self, q: str = "") -> List[Dict[str, Any]]:
        like = f"%{q}%"
        rows = self.conn.execute(
            "SELECT id, title, body, tag, uses FROM snippets WHERE title LIKE ? OR body LIKE ? OR tag LIKE ?",
            (like, like, like),
        ).fetchall()
        return [
            {"id": r[0], "title": r[1], "body": r[2], "tag": r[3], "uses": r[4]}
            for r in rows
        ]
