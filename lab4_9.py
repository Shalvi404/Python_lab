def word_frequency(text):
    if not text:
        return {}
    punctuation = ".,!?;:=-"
    result = {}
    for word in text.lower().split():
        clean_word = word.strip(punctuation)
        if clean_word in result:
            result[clean_word] += 1
        else:
            result[clean_word] = 1
    return result

def test_word_frequency():
    assert word_frequency("Кот, бегемот, обормот, кот") == {'кот':2,'бегемот':1,'обормот':1}
    assert word_frequency("Кот, бегемот, обормот, кот- кот кот. кот") == {'кот': 5, 'бегемот': 1, 'обормот': 1}

def test_upper_case():
    assert word_frequency("Cat cat") == {'cat':2}
    assert word_frequency("Cat cat CAt cAt") == {'cat': 4}

def test_special_symbol():
    assert word_frequency("cat. cat,") == {'cat':2}
    assert word_frequency("cat. cat, cat! cat?") == {'cat': 4}

def test_empty_string():
    assert word_frequency('') == {}