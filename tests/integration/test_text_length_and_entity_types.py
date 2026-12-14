import pytest
from pydantic import ValidationError
from fastapi import HTTPException
from unittest.mock import MagicMock

from src.pseudonymizer.api.schemas import PseudonymizeRequest
from src.pseudonymizer.api.validation import ensure_text_length
from src.pseudonymizer.service.model import NERModel
from src.pseudonymizer.configs.config import settings

MAX_LEN = settings.max_text_length  # после правки config.py == 1_000


def test_schema_accepts_max_length():
    req = PseudonymizeRequest(text="a" * MAX_LEN)
    assert len(req.text) == MAX_LEN


def test_schema_rejects_over_max_length():
    with pytest.raises(ValidationError) as exc_info:
        PseudonymizeRequest(text="a" * (MAX_LEN + 1))

    assert "String should have at most" in str(exc_info.value)


def test_ensure_text_length_accepts_max_length():
    ensure_text_length("a" * MAX_LEN)  # не должно бросать исключение


def test_ensure_text_length_rejects_over_max_length():
    with pytest.raises(HTTPException) as exc_info:
        ensure_text_length("a" * (MAX_LEN + 1))

    assert exc_info.value.status_code == 422
    assert exc_info.value.detail["error"]["code"] == "VALIDATION_ERROR"


def test_model_predict_uses_real_entity_group_first_name():
    """
    Модель возвращает метки FIRST_NAME, LAST_NAME, MIDDLE_NAME, PASSPORT и т.д.,
    а не общий PERSON.
    """
    model = NERModel.__new__(NERModel)  # обходим тяжёлую инициализацию pipeline
    fake_pipe = MagicMock(
        return_value=[
            {
                "entity_group": "FIRST_NAME",
                "word": "Иван",
                "start": 0,
                "end": 4,
                "score": 0.99,
            }
        ]
    )
    model.pipe = fake_pipe

    result = model.predict("Иван")

    fake_pipe.assert_called_once_with("Иван", truncation=True, max_length=512)
    assert result == [
        {
            "type": "FIRST_NAME",
            "text": "Иван",
            "start": 0,
            "end": 4,
            "confidence": 0.99,
        }
    ]


def test_model_predict_uses_real_entity_group_passport():
    model = NERModel.__new__(NERModel)
    fake_pipe = MagicMock(
        return_value=[
            {
                "entity_group": "PASSPORT",
                "word": "45 11 123456",
                "start": 0,
                "end": 12,
                "score": 0.95,
            }
        ]
    )
    model.pipe = fake_pipe

    result = model.predict("45 11 123456")

    assert result[0]["type"] == "PASSPORT"
    assert result[0]["text"] == "45 11 123456"
