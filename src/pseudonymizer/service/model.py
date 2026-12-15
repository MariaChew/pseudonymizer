from typing import List, Dict

from transformers import pipeline

from ..configs.config import settings
from .preprocessing import TextChunk


class NERModel:
    def __init__(self):
        self.pipe = pipeline(
            "token-classification",
            model=settings.model_name_or_path,
            aggregation_strategy="simple",
            device=-1,
        )

    def predict(self, text: str) -> List[Dict]:
        """Одиночный короткий текст (<=512 токенов)."""
        raw = self.pipe(text, truncation=True, max_length=512)
        return [
            {
                "type": e["entity_group"],
                "text": e["word"],
                "start": int(e["start"]),
                "end": int(e["end"]),
                "confidence": float(e["score"]),
            }
            for e in raw
        ]

    def predict_chunks(self, chunks: List[TextChunk]) -> List[Dict]:
        """
        Прогоняет каждый чанк через модель, переводит локальные смещения
        в глобальные (через chunk.start) и склеивает дубли/разрывы на
        границах перекрытия.
        """
        all_entities: List[Dict] = []
        for chunk in chunks:
            if not chunk.text:
                continue
            raw = self.pipe(
                chunk.text,
                truncation=True,
                max_length=512,
            )
            for e in raw:
                all_entities.append({
                    "type": e["entity_group"],
                    "text": e["word"],
                    "start": int(e["start"]) + chunk.start,
                    "end": int(e["end"]) + chunk.start,
                    "confidence": float(e["score"]),
                })
        return self._merge_entities(all_entities, chunks)

    def _merge_entities(
        self, entities: List[Dict], chunks: List[TextChunk]
    ) -> List[Dict]:
        """
        Склеивает сущности одного типа, чьи спаны пересекаются/касаются.
        Это покрывает оба кейса:
          * дубли из перекрывающихся чанков (один и тот же спан);
          * сущность, разорванную на стыке двух чанков (один чанк видит
            префикс, другой — полный вариант).
        """
        if not entities:
            return []

        entities.sort(key=lambda e: (e["start"], -e["end"]))
        merged: List[Dict] = [entities[0]]

        for ent in entities[1:]:
            prev = merged[-1]
            same_type = ent["type"] == prev["type"]
            overlapping = ent["start"] < prev["end"] or (
                ent["start"] == prev["start"] and ent["end"] > prev["end"]
            )
            if same_type and overlapping:
                new_start = min(prev["start"], ent["start"])
                new_end = max(prev["end"], ent["end"])
                merged[-1] = {
                    "type": prev["type"],
                    "text": self._slice_text(chunks, new_start, new_end),
                    "start": new_start,
                    "end": new_end,
                    "confidence": max(prev["confidence"], ent["confidence"]),
                }
            else:
                merged.append(ent)
        return merged

    @staticmethod
    def _slice_text(chunks: List[TextChunk], start: int, end: int) -> str:
        """
        Возвращает текст исходного документа на интервале [start, end),
        восстанавливая его из чанков. Сначала ищем чанк, полностью
        покрывающий интервал; иначе — склеиваем покрытие из нескольких.
        """
        for c in chunks:
            if c.start <= start and end <= c.end:
                return c.text[start - c.start: end - c.start]
        parts: List[str] = []
        for c in chunks:
            if c.end <= start or c.start >= end:
                continue
            s = max(0, start - c.start)
            e = min(len(c.text), end - c.start)
            parts.append(c.text[s:e])
        return "".join(parts)
