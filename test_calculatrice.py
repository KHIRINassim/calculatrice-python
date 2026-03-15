"""
Tests unitaires pour la calculatrice.
"""

import unittest
from calculatrice import additionner, soustraire, multiplier, diviser


class TestCalculatrice(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(additionner(3, 4), 7)
        self.assertEqual(additionner(-1, 1), 0)
        self.assertEqual(additionner(0, 0), 0)

    def test_soustraction(self):
        self.assertEqual(soustraire(10, 3), 7)
        self.assertEqual(soustraire(0, 5), -5)

    def test_multiplication(self):
        self.assertEqual(multiplier(3, 4), 12)
        self.assertEqual(multiplier(-2, 5), -10)
        self.assertEqual(multiplier(0, 99), 0)

    def test_division(self):
        self.assertEqual(diviser(10, 2), 5)
        self.assertAlmostEqual(diviser(1, 3), 0.3333, places=3)

    def test_division_par_zero(self):
        with self.assertRaises(ValueError):
            diviser(5, 0)


if __name__ == "__main__":
    unittest.main()
