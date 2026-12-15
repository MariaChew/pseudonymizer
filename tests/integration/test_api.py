from unittest.mock import MagicMock

from fastapi.testclient import TestClient

from src.pseudonymizer.api.app import app
from src.pseudonymizer.service.model import NERModel
from src.pseudonymizer.service.preprocessing import TextPreprocessor


def test_anonymize_long_document_via_api(monkeypatch):
    """POST /v1/anonymize принимает документ до 50 000 символов."""
    model = NERModel.__new__(NERModel)
    model.pipe = MagicMock(return_value=[
        {"entity_group": "EMAIL", "word": "ivan@example.com",
         "start": 0, "end": 16, "score": 0.99}
    ])

    monkeypatch.setattr("src.pseudonymizer.api.app.model", model)
    client = TestClient(app)

    body = "Обычный текст. " * 2500
    text = (body + " ivan@example.com")[:50_000]

    response = client.post("/v1/anonymize", json={
        "text": text,
        "mode": "mask",
    })

    assert response.status_code == 200
    data = response.json()
    assert data["pseudonymized_text"] is not None
    types = {e["type"] for e in data["entities_found"]}
    assert "EMAIL" in types
    assert "ivan@example.com" not in data["pseudonymized_text"]


def test_anonymize_over_max_length_rejected(monkeypatch):
    model = NERModel.__new__(NERModel)
    model.pipe = MagicMock(return_value=[])
    monkeypatch.setattr("src.pseudonymizer.api.app.model", model)

    client = TestClient(app)
    response = client.post("/v1/anonymize", json={
        "text": "а" * 50_001,
        "mode": "mask",
    })

    assert response.status_code == 422
