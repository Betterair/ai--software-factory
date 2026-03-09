import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text

from app.db.session import SessionLocal
from app.main import app
from app.models import User


@pytest.fixture(scope="function")
def client() -> TestClient:
    db = SessionLocal()
    try:
        db.execute(
            text(
                """
                TRUNCATE TABLE
                  pipeline_events,
                  pipeline_entries,
                  leads,
                  pipeline_stages,
                  customers,
                  users
                RESTART IDENTITY CASCADE
                """
            )
        )
        db.commit()

        user = User(
            email="owner@betterair.test",
            full_name="Owner",
            hashed_password="test-hash",
            role="admin",
        )
        db.add(user)
        db.commit()
    finally:
        db.close()

    with TestClient(app) as c:
        yield c
