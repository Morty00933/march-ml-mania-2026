import unittest

from calibration import adjust, brier


class Calibration(unittest.TestCase):
    def test_scale(self):
        self.assertAlmostEqual(adjust(0.8), 0.8)
        self.assertGreater(adjust(0.8, 0.85), 0.8)
        self.assertLess(adjust(0.8, 1.4), 0.8)
        self.assertAlmostEqual(adjust(0.8, 0.75) + adjust(0.2, 0.75), 1)
        self.assertEqual(adjust(1, 0.85, 0.02, 0.98), 0.98)
        self.assertEqual(adjust(0, 0.85, 0.02, 0.98), 0.02)

    def test_score(self):
        self.assertAlmostEqual(brier([0.8, 0.6], [0, 1]), 0.4)
        self.assertAlmostEqual(brier([0.8, 0.6, 0.3], [1, 1, 0]), 0.29 / 3)

    def test_reject_invalid(self):
        for args in [([], []), ([0.3], [1, 0]), ([1.2], [1]), ([0.2], [2])]:
            self.assertRaises(ValueError, brier, *args)
        self.assertRaises(ValueError, adjust, 0.7, 0)
        self.assertRaises(ValueError, adjust, float("nan"))
