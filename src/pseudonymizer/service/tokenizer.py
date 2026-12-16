from typing import List, Dict, Optional, Tuple


class Tokenizer:
    def __init__(self, mode: str = "mask"):
        if mode not in ("mask", "tag", "anonymize"):
            raise ValueError(f"Unsupported mode: {mode}")
        self.mode = mode
        self._counters: Dict[str, int] = {}
        self._token_map: Dict[str, str] = {}
        self._value_to_token: Dict[Tuple[str, str], str] = {}

    def _format_token(self, entity_type: str, idx: int) -> str:
        if self.mode == "mask":
            return f"[{entity_type}_{idx}]"
        if self.mode == "tag":
            return f"<{entity_type}_{idx}>"
        return f"[[{entity_type}_{idx}]]"

    def _get_token(self, entity_type: str, value: str) -> str:
        key = (entity_type, value)
        if key in self._value_to_token:
            return self._value_to_token[key]

        self._counters[entity_type] = self._counters.get(entity_type, 0) + 1
        idx = self._counters[entity_type]
        token = self._format_token(entity_type, idx)

        self._value_to_token[key] = token
        self._token_map[token] = value
        return token

    def apply(
        self, text: str, entities: List[dict]
    ) -> Tuple[str, Optional[Dict[str, str]]]:
        # Карта соответствий живёт в рамках одного вызова apply()
        self._counters.clear()
        self._token_map.clear()
        self._value_to_token.clear()

        if not entities:
            return text, None

        # Нумеруем слева направо, чтобы индексы были предсказуемыми
        ordered = sorted(entities, key=lambda e: (e["start"], e["end"]))

        replacements: List[Tuple[int, int, str]] = []
        for ent in ordered:
            value = ent.get("text")
            if value is None:
                value = text[ent["start"]:ent["end"]]
            token = self._get_token(ent["type"], value)
            replacements.append((ent["start"], ent["end"], token))

        # Заменяем справа налево, чтобы не сбить координаты
        result = text
        for start, end, token in sorted(
            replacements, key=lambda r: r[0], reverse=True
        ):
            result = result[:start] + token + result[end:]

        return result, self._token_map or None
