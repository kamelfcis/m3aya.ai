import os
from pathlib import Path
from uuid import uuid4

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url

from app.main import create_app
from app.settings import REVISIONS, Settings

ROOT = Path(__file__).resolve().parents[1]
BASE = "/api/v1"
LOGIN = {"email": "student@example.com", "password": "test-pass-123"}


@pytest.fixture
def database_url(tmp_path, monkeypatch):
    postgres_url = os.getenv("MA3AYA_TEST_POSTGRES_URL")
    if postgres_url is None and os.getenv("MA3AYA_TEST_POSTGRES") == "1":
        postgres_url = Settings.from_env().database_url
    if postgres_url is None:
        url = f"sqlite:///{tmp_path / 'test.db'}"
        monkeypatch.setenv("DATABASE_URL", url)
        yield url
        return

    # A unique PostgreSQL schema keeps test writes isolated from the application data.
    schema = f"test_{uuid4().hex}"
    admin = create_engine(postgres_url)
    with admin.begin() as conn:
        conn.execute(text(f'CREATE SCHEMA "{schema}"'))
    url = make_url(postgres_url).update_query_dict({"options": f"-csearch_path={schema}"})
    url = url.render_as_string(hide_password=False)
    monkeypatch.setenv("DATABASE_URL", url)
    try:
        yield url
    finally:
        with admin.begin() as conn:
            conn.execute(text(f'DROP SCHEMA "{schema}" CASCADE'))
        admin.dispose()


def start_client(database_url, release):
    config = Config(str(ROOT / "alembic.ini"))
    command.upgrade(config, REVISIONS[release])
    app = create_app(Settings(release, database_url, "test-jwt-secret-at-least-32-characters", []))
    return TestClient(app)


def request(client, method, path, status=200, **kwargs):
    response = client.request(method, BASE + path, **kwargs)
    assert response.status_code == status, response.text
    return response.json() if response.content else None


def sign_in(client, email=LOGIN["email"]):
    login = {**LOGIN, "email": email}
    request(client, "POST", "/auth/register", 201, json={**login, "name": "Student"})
    tokens = request(client, "POST", "/auth/login", json=login)
    headers = {"Authorization": f"Bearer {tokens['access_token']}"}
    return headers, tokens



def test_auth_rotation_logout_and_duplicate_email(database_url):
    with start_client(database_url, 1) as client:
        headers, tokens = sign_in(client)
        request(client, "POST", "/auth/register", 409, json={**LOGIN, "name": "Duplicate"})
        request(client, "POST", "/auth/login", 401, json={**LOGIN, "password": "incorrect"})
        request(client, "GET", "/auth/me", 401,
                headers={"Authorization": f"Bearer {tokens['refresh_token']}"})
        new_tokens = request(client, "POST", "/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
        request(client, "POST", "/auth/refresh", 401, json={"refresh_token": tokens["refresh_token"]})
        request(client, "POST", "/auth/logout", 204, headers=headers)
        request(client, "GET", "/auth/me", 401,
                headers={"Authorization": f"Bearer {new_tokens['access_token']}"})
        request(client, "POST", "/auth/refresh", 401, json={"refresh_token": new_tokens["refresh_token"]})
