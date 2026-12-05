from src.pseudonymizer.service.preprocessing import TextPreprocessor

def test_normalize_whitespaces():
    raw_text = "  Иван   Петров \r\n\n\n\n тел: +7 999 "
    expected = "Иван Петров \n\n тел: +7 999"
    assert TextPreprocessor.normalize(raw_text) == expected

def test_normalize_empty():
    assert TextPreprocessor.normalize("   ") == ""
