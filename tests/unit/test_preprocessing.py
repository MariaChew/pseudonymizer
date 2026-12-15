from src.pseudonymizer.service.preprocessing import TextChunk, TextPreprocessor


def test_normalize_whitespaces():
    raw_text = " Иван Петров \r\n\n\n\n тел: +7 999 "
    expected = "Иван Петров \n\n тел: +7 999"
    assert TextPreprocessor.normalize(raw_text) == expected


def test_normalize_empty():
    assert TextPreprocessor.normalize(" ") == ""


# --- тесты для split_into_chunks ---

def test_split_into_chunks_empty_text():
    assert TextPreprocessor.split_into_chunks("") == []


def test_split_into_chunks_short_text_single_chunk():
    text = "Короткий текст."
    chunks = TextPreprocessor.split_into_chunks(text, max_tokens=512)

    assert len(chunks) == 1
    assert isinstance(chunks[0], TextChunk)
    assert chunks[0].text == text
    assert chunks[0].start == 0
    assert chunks[0].end == len(text)


def test_split_into_chunks_long_text_with_overlap():
    text = " ".join(f"Предложение номер {i}." for i in range(2000))
    chunks = TextPreprocessor.split_into_chunks(
        text, max_tokens=512, overlap_tokens=64
    )

    assert len(chunks) > 1
    for chunk in chunks:
        assert text[chunk.start:chunk.end] == chunk.text
        assert len(chunk.text) <= 512 * 4 + 100

    # соседние чанки перекрываются
    for i in range(len(chunks) - 1):
        assert chunks[i + 1].start < chunks[i].end


def test_split_into_chunks_covers_whole_document():
    text = ("Обычный текст без персональных данных. " * 1300)[:50_000]
    chunks = TextPreprocessor.split_into_chunks(
        text, max_tokens=512, overlap_tokens=64
    )

    assert chunks[0].start == 0
    assert chunks[-1].end == len(text)
    covered = set()
    for chunk in chunks:
        covered.update(range(chunk.start, chunk.end))
    assert len(covered) == len(text)
