import pytest
from pydantic import ValidationError
from fastapi import HTTPException
from unittest.mock import MagicMock

from src.pseudonymizer.api.schemas import PseudonymizeRequest
from src.pseudonymizer.api.validation import ensure_text_length
from src.pseudonymizer.service.model import NERModel
from src.pseudonymizer.service.preprocessing import TextPreprocessor
from src.pseudonymizer.configs.config import settings

MAX_LEN = settings.max_text_length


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

def test_anonymize_long_document_pii_at_end():
    """Проверяет, что ПДн в конце документа на 50 000 символов находятся."""
    model = NERModel.__new__(NERModel)
    model.pipe = MagicMock(return_value=[
        {"entity_group": "EMAIL", "word": "ivan@example.com",
         "start": 0, "end": 16, "score": 0.99}
    ])

    body = "Обычный текст без персональных данных. " * 1600
    text = (body + " ivan@example.com")[:50_000]

    chunks = TextPreprocessor.split_into_chunks(
        text, max_tokens=512, overlap_tokens=64
    )
    entities = model.predict_chunks(chunks)

    emails = [e for e in entities if e["type"] == "EMAIL"]
    assert len(emails) == 1
    assert text[emails[0]["start"]:emails[0]["end"]] == "ivan@example.com"


def test_anonymize_long_document_entity_on_boundary():
    """Сущность на границе чанков не дублируется и склеивается."""
    model = NERModel.__new__(NERModel)

    def fake_pipe(chunk_text, truncation=True, max_length=512):
        if "Иван Петров" in chunk_text:
            idx = chunk_text.find("Иван Петров")
            return [{"entity_group": "PER", "word": "Иван Петров",
                     "start": idx, "end": idx + 11, "score": 0.99}]
        if "Иван Пет" in chunk_text:
            idx = chunk_text.find("Иван Пет")
            return [{"entity_group": "PER", "word": "Иван Пет",
                     "start": idx, "end": idx + 8, "score": 0.95}]
        return []

    model.pipe = fake_pipe

    prefix = "а" * 2040
    text = prefix + "Иван Петров" + " б" * 100
    chunks = TextPreprocessor.split_into_chunks(
        text, max_tokens=512, overlap_tokens=64
    )
    entities = model.predict_chunks(chunks)

    per = [e for e in entities if e["type"] == "PER"]
    assert len(per) == 1
    assert per[0]["start"] == 2040
    assert per[0]["end"] == 2051
    assert text[per[0]["start"]:per[0]["end"]] == "Иван Петров"
