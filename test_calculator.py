import unittest
from calculator import calculate_discount

class TestCalculateDiscount(unittest.TestCase):

    def test_normal_discount(self):
        self.assertEqual(calculate_discount(100, 10), 90.0)
        self.assertEqual(calculate_discount(200, 50), 100.0)

    def test_zero_discount(self):
        self.assertEqual(calculate_discount(100, 0), 100.0)

    def test_full_discount(self):
        self.assertEqual(calculate_discount(100, 100), 0.0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_discount(-10, 10)

    def test_negative_discount(self):
        with self.assertRaises(ValueError):
            calculate_discount(100, -5)

    def test_discount_over_100(self):
        with self.assertRaises(ValueError):
            calculate_discount(100, 101)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            calculate_discount("abc", 10)

    def test_zero_price(self):
        self.assertEqual(calculate_discount(0, 10), 0.0)

if __name__ == '__main__':
    unittest.main()