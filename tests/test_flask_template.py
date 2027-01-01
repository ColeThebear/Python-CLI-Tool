import sqlite3
import sys

import pytest
from typer.testing import CliRunner

from clitool.cli import app as cli_app

USER = {"username": "ada", "password": "correct horse"}


@pytest.fixture
def client(tmp_path, monkeypatch):
    """A client for a freshly scaffolded Flask project."""
    monkeypatch.chdir(tmp_path)
    assert CliRunner().invoke(cli_app, ["scaffold-flask", "site"]).exit_code == 0

    monkeypatch.syspath_prepend(str(tmp_path / "site"))
    monkeypatch.setenv("SECRET_KEY", "test")
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "users.db"))
    for name in [m for m in sys.modules if m == "app" or m.split(".")[0] == "auth"]:
        monkeypatch.delitem(sys.modules, name)

    from app import create_app

    flask_app = create_app()
    flask_app.config["WTF_CSRF_ENABLED"] = False
    return flask_app.test_client()


def test_pages_and_stylesheet_load(client):
    for url in ("/login", "/register", "/static/styles.css"):
        assert client.get(url).status_code == 200
    assert b"/static/styles.css" in client.get("/login").data


def test_dashboard_requires_login(client):
    assert client.get("/dashboard").location == "/login"


def test_register_then_login(client):
    assert client.post("/register", data=USER).location == "/login"
    assert client.post("/login", data=USER).location == "/dashboard"
    assert b"Welcome, ada" in client.get("/dashboard").data


@pytest.mark.parametrize(
    "credentials", [{**USER, "password": "wrong"}, {**USER, "username": "nobody"}]
)
def test_bad_credentials_are_rejected(client, credentials):
    client.post("/register", data=USER)
    assert b"Incorrect username or password" in client.post("/login", data=credentials).data
    assert client.get("/dashboard").location == "/login"


def test_duplicate_username_keeps_original_password(client):
    client.post("/register", data=USER)
    response = client.post("/register", data={**USER, "password": "other"})
    assert b"already taken" in response.data
    assert client.post("/login", data=USER).location == "/dashboard"


def test_password_is_not_stored_in_plain_text(client, tmp_path):
    client.post("/register", data=USER)
    conn = sqlite3.connect(tmp_path / "users.db")
    stored = conn.execute("SELECT password_hash FROM users").fetchone()[0]
    conn.close()
    assert USER["password"] not in stored
