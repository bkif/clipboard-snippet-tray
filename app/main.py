"""FastAPI routes for Clipboard Snippet Tray."""

from __future__ import annotations

import os
from fastapi import FastAPI
from pydantic import BaseModel
from app.snippets import SnippetStore

store = SnippetStore(os.environ.get("TRAY_DB", ":memory:"))
app = FastAPI(title="Clipboard Snippet Tray")


class SnippetIn(BaseModel):
    title: str
    body: str
    tag: str = "general"


@app.post("/snippets")
def create_snippet(payload: SnippetIn):
    sid = store.add(payload.title, payload.body, payload.tag)
    return {"id": sid}


@app.get("/snippets")
def list_snippets(q: str = ""):
    return {"snippets": store.search(q)}
