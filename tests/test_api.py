from fastapi.testclient import TestClient  # uses httpx to send requests

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["version"] == "0.1.0"
    assert "timestamp" in data


def test_chat_valid():
    response = client.post("/chat", json={"message": "What is a diode?"})
    assert response.status_code == 200
    assert "answer" in response.json()


def test_chat_blank_message():
    response = client.post("/chat", json={"message": "    "})
    assert response.status_code == 422


def test_quiz_valid():
    response = client.post("/quiz", json={"topic": "Diodes", "num_questions": 3})
    assert response.status_code == 200
    assert len(response.json()["questions"]) == 3


def test_quiz_too_many_questions():
    response = client.post("/quiz", json={"topic": "Diodes", "num_questions": 50})
    assert response.status_code == 422


def test_summarise_valid():
    text = "A diode allows current in one direction. It has an anode. It is used in rectifiers."
    response = client.post("/summarise", json={"text": text, "max_bullets": 2})
    assert response.status_code == 200
    assert response.json()["bullet_count"] == 2