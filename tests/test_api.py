
from fastapi.testclient import TestClient

from app.main import app


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")

        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
        assert response.json()["models_loaded"] is True


def test_predict_valid_ticket():
    with TestClient(app) as client:
        response = client.post(
            "/predict",
            json={"text": "I was charged twice for my subscription"}
        )

        assert response.status_code == 200

        data = response.json()

        assert "category" in data
        assert "priority" in data
        assert "confidence" in data
        assert 0.0 <= data["confidence"] <= 1.0


def test_predict_empty_text():
    with TestClient(app) as client:
        response = client.post(
            "/predict",
            json={"text": ""}
        )

        assert response.status_code == 422


def test_predict_whitespace_text():
    with TestClient(app) as client:
        response = client.post(
            "/predict",
            json={"text": "   "}
        )

        assert response.status_code == 422


def test_predict_batch():
    with TestClient(app) as client:
        response = client.post(
            "/predict-batch",
            json={
                "tickets": [
                    {"text": "I was charged twice"},
                    {"text": "I cannot access my account"}
                ]
            }
        )

        assert response.status_code == 200

        data = response.json()

        assert data["total"] == 2
        assert len(data["predictions"]) == 2


def test_predict_missing_text():
    with TestClient(app) as client:
        response = client.post("/predict", json={})

        assert response.status_code == 422
