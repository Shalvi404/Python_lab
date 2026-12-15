import unittest

def compress_string(word:str):
    if word == "":
        return word
    word_unique = set(word)
    result = ''
    if len(word_unique) == len(word):
        return word
    else:
        for i in word_unique:
            result += f"{i}"
            result += f"{word.count(i)}"
    return result

class test_compress_string(unittest.TestCase):
    def test_compress_string(self):
        self.assertEqual(compress_string("abc"), "abc")
        self.assertEqual(compress_string("abcd"), "abcd")

    def test_empty(self):
        self.assertEqual(compress_string(""), "")

    def test_1_symbol(self):
        self.assertEqual(compress_string("a"), "a")
        self.assertEqual(compress_string("b"), "b")

    def test_compress_string2(self):
        self.assertEqual(compress_string("aaaaaabbbbbbbccc"), "a6b7c3")
        self.assertEqual(compress_string("aabbcc"), "a2b2c2")