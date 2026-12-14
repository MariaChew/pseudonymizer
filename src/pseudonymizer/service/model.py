from transformers import pipeline

from ..configs.config import settings


class NERModel:
    def __init__(self):
        self.pipe = pipeline(
            "token-classification",
            model=settings.model_name_or_path,
            aggregation_strategy="simple",
            device=-1,  # -1 для CPU, 0 для первой GPU
        )

    def predict(self, text: str) -> list[dict]:
        # Явно фиксируем truncation/max_length, чтобы поведение не зависело
        # от значений по умолчанию в transformers.
        raw = self.pipe(text, truncation=True, max_length=512)

        entities = []
        for e in raw:
            entities.append(
                {
                    "type": e["entity_group"],
                    "text": e["word"],
                    "start": e["start"],
                    "end": e["end"],
                    "confidence": float(e["score"]),
                }
            )

        return entities
