import math
import unittest
import lab


class ChartTests(unittest.TestCase):
    def test_persistent_deviation(self):
        self.assertEqual(lab.run_lengths([1.5] * 5), (None, 5))

    def test_reset_and_spike(self):
        self.assertEqual(lab.run_lengths([2, 2, -4, 3, 3]), (4, 5))
        self.assertEqual(lab.run_lengths([2.78]), (1, None))

    def test_censoring_and_seed(self):
        result = lab.simulate(-100, 5, 3)
        self.assertEqual(result, lab.simulate(-100, 5, 3))
        self.assertTrue(all(r["censored"] == 5 and r["mean_capped"] == 3 for r in result))

    def test_shewhart_matches_truncated_geometric(self):
        row = lab.simulate(2.5, trials=3000, horizon=8)[0]
        p = math.erfc((2.78 - 2.5) / math.sqrt(2)) / 2
        expected = (1 - (1 - p) ** 8) / p
        self.assertAlmostEqual(row["mean_capped"], expected, delta=0.12)

    def test_invalid_trial_count(self):
        with self.assertRaises(ValueError):
            lab.simulate(1, trials=1)


if __name__ == "__main__":
    unittest.main()
