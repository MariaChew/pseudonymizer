import pytest
from src.pseudonymizer.service.model import NERModel

@pytest.mark.slow
def test_model_initialization():
    """Тест проверяет, что пайплайн загружается (требует интернет при 1-м запуске)"""
    model = NERModel()
    assert model.pipe is not None
    
    # Быстрый тест на реальном инференсе (ожидаем найти сущности)
    result = model.predict("Меня зовут Иван, мой телефон 89991234567")
    assert isinstance(result, list)
