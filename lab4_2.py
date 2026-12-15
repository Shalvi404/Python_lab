import unittest

def find_common_elements(a:list, b:list):
    c=[]
    for element in a:
        if element in b and element not in c:
            c.append(element)
    return c

class test_find_commom(unittest.TestCase):
    def test_find_common_elements(self):
        self.assertEqual(find_common_elements([1,2,3], [2,3,4]), [2,3])
        self.assertEqual(find_common_elements([1,2,3], [3,4,5]), [3])

    def test_empty_result(self):
        self.assertEqual(find_common_elements([1,2,3], [4,5,6]), [])
        self.assertEqual(find_common_elements([1], [3]), [])

    def test_empty_lists(self):
        self.assertEqual(find_common_elements([], []), [])

    def test_repeating_elements(self):
        self.assertEqual(find_common_elements([1,2,3,3,4,4], [3,4,5]), [3,4])
        self.assertEqual(find_common_elements([1,2,3,3], [3,4,5]), [3])