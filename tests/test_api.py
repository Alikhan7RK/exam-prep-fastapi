"""Tests for the API endpoints."""

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_returns_ok() -> None:
    """The health check reports ok."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_generate_quiz_returns_fill_in_the_blank_questions() -> None:
    """Each sentence becomes a question with its longest word blanked."""
    notes = "Mitochondria produce energy. The cell membrane controls transport."

    response = client.post("/generate-quiz", json={"text": notes, "num_questions": 2})

    assert response.status_code == 200
    assert response.json() == {
        "questions": [
            {"question": "_____ produce energy.", "answer": "Mitochondria"},
            {"question": "The cell membrane controls _____.", "answer": "transport"},
        ]
    }


def test_generate_quiz_rejects_empty_text() -> None:
    """Empty notes are rejected with a clear error."""
    response = client.post("/generate-quiz", json={"text": "", "num_questions": 3})

    assert response.status_code == 400
    assert response.json() == {"detail": "Text must not be empty."}
