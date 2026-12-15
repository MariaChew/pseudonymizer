import re
from dataclasses import dataclass
from typing import List


@dataclass
class TextChunk:
    text: str
    start: int  # глобальный char-offset начала чанка в исходном тексте
    end: int    # глобальный char-offset конца (exclusive)


class TextPreprocessor:
    @staticmethod
    def normalize(text: str) -> str:
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()

    @staticmethod
    def split_into_chunks(
        text: str,
        max_tokens: int = 512,
        overlap_tokens: int = 64,
        tokenizer=None,
    ) -> List[TextChunk]:
        if not text:
            return []
        if tokenizer is None:
            return TextPreprocessor._split_by_chars(
                text, max_tokens * 4, overlap_tokens * 4
            )
        return TextPreprocessor._split_by_tokenizer(
            text, tokenizer, max_tokens, overlap_tokens
        )

    @staticmethod
    def _split_by_chars(text: str, max_chars: int, overlap_chars: int) -> List[TextChunk]:
        chunks: List[TextChunk] = []
        start = 0
        n = len(text)
        while start < n:
            end = min(start + max_chars, n)
            # Сдвигаем конец к границе предложения, если это не рвёт чанк пополам
            if end < n:
                boundary = text.rfind(".", start, end)
                if boundary == -1:
                    boundary = text.rfind("\n", start, end)
                if boundary != -1 and boundary > start + max_chars // 2:
                    end = boundary + 1
            chunks.append(TextChunk(text=text[start:end], start=start, end=end))
            if end == n:
                break
            start = max(start + 1, end - overlap_chars)
        return chunks

    @staticmethod
    def _split_by_tokenizer(text, tokenizer, max_tokens, overlap_tokens) -> List[TextChunk]:
        enc = tokenizer(
            text,
            return_offsets_mapping=True,
            add_special_tokens=False,
        )
        offsets = enc["offset_mapping"]  # [(char_start, char_end), ...]
        chunks: List[TextChunk] = []
        total = len(offsets)
        start_idx = 0
        while start_idx < total:
            end_idx = min(start_idx + max_tokens, total)
            char_start = offsets[start_idx][0]
            char_end = offsets[end_idx - 1][1]
            chunks.append(
                TextChunk(text=text[char_start:char_end], start=char_start, end=char_end)
            )
            if end_idx == total:
                break
            start_idx = max(start_idx + 1, end_idx - overlap_tokens)
        return chunks
