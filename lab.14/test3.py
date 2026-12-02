import unittest
from solution import check_brackets

class BracketTests(unittest.TestCase):
    def test_correct(self):
        self.assertTrue(check_brackets("(())"))

    def test_empty(self):
        self.assertTrue(check_brackets(""))

    def test_wrong_order(self):
        self.assertFalse(check_brackets(")("))

    def test_unbalanced(self):
        self.assertFalse(check_brackets("(()"))

    def test_nested(self):
        self.assertTrue(check_brackets("((())())"))

if __name__ == "__main__":
    unittest.main()