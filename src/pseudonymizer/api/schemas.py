from pydantic import BaseModel, Field
from typing import Optional, Dict

from ..configs.config import settings


class PseudonymizeRequest(BaseModel):
    text: str = Field(..., max_length=settings.max_text_length)
    mode: str = Field("mask", pattern="^(mask|tag|anonymize)$")


class EntityOut(BaseModel):
    type: str
    text: str
    start: int
    end: int
    confidence: float


class PseudonymizeResponse(BaseModel):
    pseudonymized_text: str
    entities_found: list[EntityOut] = []
    needs_human_review: bool = False
    token_map: Optional[Dict[str, str]] = None
    model_version: str
    request_id: str


class ErrorResponse(BaseModel):
    error: dict