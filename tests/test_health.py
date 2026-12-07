from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.db import get_session
from app.main import app


@pytest.fixture
def client() -> Iterator[TestClient]:
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_health(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_db(client: TestClient) -> None:
    """Needs Postgres running: docker compose up -d --wait"""
    response = client.get("/health/db")
    assert response.status_code == 200


def test_health_db_unavailable(client: TestClient) -> None:
    # Port 1 refuses connections.
    engine = create_engine("postgresql+psycopg://x:x@127.0.0.1:1/x")

    def broken_session() -> Iterator[Session]:
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = broken_session
    assert client.get("/health/db").status_code == 503
