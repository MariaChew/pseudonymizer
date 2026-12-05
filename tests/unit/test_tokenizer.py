from src.pseudonymizer.service.tokenizer import Tokenizer

def test_tokenizer_mask_mode():
    text = "Привет, Иван!"
    entities = [{"type": "PERSON", "text": "Иван", "start": 8, "end": 12, "confidence": 0.9}]
    
    tokenizer = Tokenizer(mode="mask")
    result_text, token_map = tokenizer.apply(text, entities)
    
    assert result_text == "Привет, [PERSON_1]!"
    assert token_map == {"[PERSON_1]": "Иван"}

def test_tokenizer_multiple_entities():
    text = "Иван, тел. +79991234567"
    entities = [
        {"type": "PERSON", "text": "Иван", "start": 0, "end": 4, "confidence": 0.9},
        {"type": "PHONE", "text": "+79991234567", "start": 11, "end": 23, "confidence": 0.95}
    ]
    
    tokenizer = Tokenizer(mode="tag")
    result_text, _ = tokenizer.apply(text, entities)
    
    assert result_text == "<PERSON_1>, тел. <PHONE_1>"
