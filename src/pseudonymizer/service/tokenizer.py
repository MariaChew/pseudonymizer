from typing import List, Dict, Optional


class Tokenizer:
    def __init__(self, mode: str = "mask"):
        self.mode = mode
        self._counters: Dict[str, int] = {}
        self._token_map: Dict[str, str] = {}

    def _next_token(self, entity_type: str) -> str:
        self._counters[entity_type] = self._counters.get(entity_type, 0) + 1
        idx = self._counters[entity_type]
        if self.mode == "mask":
            return f"[{entity_type}_{idx}]"
        elif self.mode == "tag":
            return f"<{entity_type}_{idx}>"
        else:
            return f"[[{entity_type}_{idx}]]"

    def apply(self, text: str, entities: List[dict]) -> tuple[str, Optional[Dict[str, str]]]:
        sorted_ents = sorted(entities, key=lambda e: e["start"], reverse=True)
        result = text
        for ent in sorted_ents:
            token = self._next_token(ent["type"])
            self._token_map[token] = ent["text"]
            result = result[: ent["start"]] + token + result[ent["end"] :]
        return result, self._token_map or None
