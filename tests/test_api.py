from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_generate_quiz_returns_fill_in_the_blank_questions():
    notes = "Mitochondria produce energy. The cell membrane controls transport."

    response = client.post("/generate-quiz", json={"text": notes, "num_questions": 2})

    assert response.status_code == 200
    assert response.json() == {
        "questions": [
            {"question": "_____ produce energy.", "answer": "Mitochondria"},
            {"question": "The cell membrane controls _____.", "answer": "transport"},
        ]
    }


def test_generate_quiz_rejects_empty_text():
    response = client.post("/generate-quiz", json={"text": "", "num_questions": 3})

    assert response.status_code == 400
    assert response.json() == {"detail": "Text must not be empty."}
