from unittest.mock import MagicMock

import pytest

from src.pseudonymizer.service.model import NERModel
from src.pseudonymizer.service.preprocessing import TextPreprocessor


@pytest.mark.slow
def test_model_initialization():
    """Тест проверяет, что пайплайн загружается (требует интернет при 1-м запуске)"""
    model = NERModel()
    assert model.pipe is not None
    result = model.predict("Меня зовут Иван, мой телефон 89991234567")
    assert isinstance(result, list)


# --- тесты для predict_chunks ---

def test_predict_chunks_empty_chunks():
    model = NERModel.__new__(NERModel)
    assert model.predict_chunks([]) == []


def test_predict_chunks_entities_with_global_offsets():
    model = NERModel.__new__(NERModel)
    model.pipe = MagicMock(return_value=[
        {"entity_group": "EMAIL", "word": "ivan@example.com",
         "start": 0, "end": 16, "score": 0.99}
    ])

    text = "Обычный текст. " * 10 + "ivan@example.com"
    chunks = TextPreprocessor.split_into_chunks(
        text, max_tokens=512, overlap_tokens=64
    )
    entities = model.predict_chunks(chunks)

    email = [e for e in entities if e["type"] == "EMAIL"]
    assert len(email) == 1
    assert text[email[0]["start"]:email[0]["end"]] == "ivan@example.com"


def test_predict_chunks_entity_on_boundary_merged():
    model = NERModel.__new__(NERModel)

    def fake_pipe(chunk_text, truncation=True, max_length=512):
        # эмулируем разрыв сущности на стыке: один чанк видит "Иван Пет",
        # другой — "Иван Петров"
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

    # подбираем длину так, чтобы "Иван Петров" попал на границу чанков
    prefix = "а" * 2040
    text = prefix + "Иван Петров" + " б" * 100
    chunks = TextPreprocessor.split_into_chunks(
        text, max_tokens=512, overlap_tokens=64
    )
    entities = model.predict_chunks(chunks)

    per = [e for e in entities if e["type"] == "PER"]
    assert len(per) == 1
    assert text[per[0]["start"]:per[0]["end"]] == "Иван Петров"


def test_predict_chunks_pii_at_end_of_50000_chars():
    model = NERModel.__new__(NERModel)
    model.pipe = MagicMock(return_value=[
        {"entity_group": "EMAIL", "word": "ivan@example.com",
         "start": 0, "end": 16, "score": 0.99}
    ])

    body = "Обычный текст без сущностей. " * 1600
    text = (body + " ivan@example.com")[:50_000]
    chunks = TextPreprocessor.split_into_chunks(
        text, max_tokens=512, overlap_tokens=64
    )
    entities = model.predict_chunks(chunks)

    emails = [e for e in entities if e["type"] == "EMAIL"]
    assert len(emails) == 1
    assert text[emails[0]["start"]:emails[0]["end"]] == "ivan@example.com"
