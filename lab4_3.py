import unittest


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True

class test_is_prime(unittest.TestCase):
    def test_is_prime(self):
        self.assertTrue(is_prime(5))
        self.assertTrue(is_prime(101))
        self.assertTrue(is_prime(23))

    def test_negative(self):
        self.assertFalse(is_prime(-1))
        self.assertFalse(is_prime(-2))

    def test_0_and_1(self):
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

    def test_big_numbers(self):
        self.assertTrue(is_prime(1129))
        self.assertTrue(is_prime(1103))

    def test_complex_numbers(self):
        self.assertFalse(is_prime(10))
        self.assertFalse(is_prime(102))