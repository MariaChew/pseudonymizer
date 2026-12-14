from fastapi import HTTPException

from ..configs.config import settings


def ensure_text_length(text: str) -> None:
    """
    Серверная проверка длины уже нормализованного текста.
    Нужна как страховка: Pydantic проверяет исходный payload,
    а здесь проверяется текст после preprocessor.normalize().
    """
    if len(text) > settings.max_text_length:
        raise HTTPException(
            status_code=422,
            detail={
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": (
                        f"Text too long: {len(text)} characters "
                        f"(max {settings.max_text_length})"
                    ),
                }
            },
        )
