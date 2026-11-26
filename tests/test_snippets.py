"""Tests for Clipboard Snippet Tray."""

from fastapi.testclient import TestClient
from app.snippets import SnippetStore
import app.main as main_mod


def test_create_and_search_snippets(tmp_path) -> None:
    main_mod.store = SnippetStore(str(tmp_path / "tray.db"))
    client = TestClient(main_mod.app)
    res = client.post("/snippets", json={"title": "Docker", "body": "docker ps", "tag": "cli"})
    assert res.status_code == 200
    items = client.get("/snippets?q=docker").json()["snippets"]
    assert len(items) == 1
    assert items[0]["tag"] == "cli"
