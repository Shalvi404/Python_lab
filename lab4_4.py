
def is_pangram(word):
    word = word.lower()
    alphabet_ru = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
    alphabet_eng= set("abcdefghijklmnopqrstuvwxyz")
    for letter in word:
        if letter in alphabet_ru:
            alphabet_ru.remove(letter)
        if letter in alphabet_eng:
            alphabet_eng.remove(letter)
    if not alphabet_ru or not alphabet_eng:
        return True
    else:
        return False

def test_is_pangram():
    assert is_pangram("Съешь же ещё этих мягких французских булок, да выпей чаю") is True
    assert is_pangram("Jackdaws love my big sphinx of quartz") is True

def test_is_pangram_without1():
    assert is_pangram("Съешь же ещё этих мягких французских булк, д выпей чаю") is False
    assert is_pangram("Jackdaws lve my big sphnx of quart") is False

def test_empty_str():
    assert is_pangram("") is False

def test_special_char():
    assert is_pangram("Эй, жлоб! Где туз? Прячь юных съёмщиц в шкаф") is True
    assert is_pangram("Pack my box with 5 dozen liquor jugs — & do it quickly!") is False