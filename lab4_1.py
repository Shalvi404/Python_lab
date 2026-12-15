import unittest

def letter_count(word):
    vowels = set("аеёиоуыэюяaeiouy")
    word = word.lower()
    count=0
    for letter in word:
        if letter in vowels:
            count+=1
    return count

class TestCointer(unittest.TestCase):
    def test_empty_str(self):
        self.assertEqual(letter_count(""), 0)

    def test_no_vowels(self):
        self.assertEqual(letter_count("str"), 0)
        self.assertEqual(letter_count("bcdfg"), 0)

    def test_up_register(self):
        self.assertEqual(letter_count("AcbDoeY"), 4)
        self.assertEqual(letter_count("HelLO"), 2)

    def test_contains_digits(self):
        self.assertEqual(letter_count("123"), 0)
        self.assertEqual(letter_count("123advb"), 1)
        self.assertEqual(letter_count("123aeod"), 3)

    def test_contains_separators(self):
        self.assertEqual(letter_count("a,b/c"), 1)
        self.assertEqual(letter_count("a,b,cef,f"), 2)