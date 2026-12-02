import unittest
from solution import rectangle_area

class RectangleTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(rectangle_area(5, 4), 20)

    def test_square(self):
        self.assertEqual(rectangle_area(7, 7), 49)

    def test_zero(self):
        with self.assertRaises(ValueError):
            rectangle_area(0, 5)

    def test_negative(self):
        with self.assertRaises(ValueError):
            rectangle_area(-3, 4)

    def test_float(self):
        self.assertAlmostEqual(rectangle_area(2.5, 4), 10.0)

if __name__ == "__main__":
    unittest.main()