import unittest
from solution import grade

class GradeTests(unittest.TestCase):
    def test_a(self):
        self.assertEqual(grade(95), "A")

    def test_b(self):
        self.assertEqual(grade(80), "B")

    def test_c(self):
        self.assertEqual(grade(60), "C")

    def test_f(self):
        self.assertEqual(grade(40), "F")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            grade(101)

if __name__ == "__main__":
    unittest.main()