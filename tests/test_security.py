import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.cache import get_cached
from app.database import Base, get_db
from app.main import app
from app.models import User

# A throwaway database, so tests never touch app.db
engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestSession = sessionmaker(bind=engine)


def override_get_db():
    with TestSession() as db:
        yield db


@pytest.fixture
def client():
    Base.metadata.create_all(engine)
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    Base.metadata.drop_all(engine)


def login(client, email):
    body = {"email": email, "password": "password123"}
    client.post("/auth/register", json=body)
    token = client.post("/auth/login", json=body).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_password_is_hashed(client):
    login(client, "a@example.com")
    with TestSession() as db:
        user = db.scalar(select(User))
    assert user.password_hash.startswith("$argon2")


def test_token_required(client):
    assert client.get("/conversations").status_code == 401


def test_user_b_cannot_access_user_a_data(client):
    a = login(client, "a@example.com")
    b = login(client, "b@example.com")
    cid = client.post("/conversations", json={"title": "Private"}, headers=a).json()["id"]
    url = f"/conversations/{cid}/messages"
    client.post(url, json={"message": "Secret"}, headers=a)

    assert client.get(url, headers=b).status_code == 404
    assert client.post(url, json={"message": "Hack"}, headers=b).status_code == 404
    assert client.get("/conversations", headers=b).json() == []
    assert len(client.get(url, headers=a).json()) == 2  # A's data is unchanged


def test_quiz_is_cached(client):
    client.post("/quiz", json={"topic": "Caching", "num_questions": 2})
    assert get_cached(("Caching", 2)) is not None