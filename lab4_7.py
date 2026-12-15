def is_strong_password(password):
    if len(password) < 8:
        return False
    if not any(ch.isupper() for ch in password):
        return False
    if not any(ch.islower() for ch in password):
        return False
    if not any(ch.isdigit() for ch in password):
        return False
    special_symbols = "!?@#$%^&*"
    if not any(ch in special_symbols for ch in password):
        return False
    return True

def test_is_strong_password():
    assert is_strong_password("Afwffw31!") == True
    assert is_strong_password("fwfWfWwf@123f") == True

def test_len():
    assert is_strong_password("s!2fF") == False
    assert is_strong_password("affwfawf!2F") == True

def test_any_upper():
    assert is_strong_password("adwfafsaf1@awfaw") == False
    assert is_strong_password("dsfdwfw!D2fafaf") == True

def test_any_lower():
    assert is_strong_password("ADWFFWFWWDWAS!1D") == False
    assert is_strong_password("AFEFWDWDWFWfF!1") == True

def test_any_digit():
    assert is_strong_password("aDfawf@afwa") == False
    assert is_strong_password("fwfawfaDfaf12!") == True

def test_any_special_symbol():
    assert is_strong_password("a1Adadafaf") == False
    assert is_strong_password("a1Adadafaf!") == True