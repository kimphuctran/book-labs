import unittest

from lab import ALARM, evaluate


class DiagnosticTests(unittest.TestCase):
    def test_independent_likelihood_ratios_multiply(self):
        p = evaluate(copy=0)['post_b_alarm']
        self.assertAlmostEqual(p / (1 - p), 0.02 / 0.98 * (ALARM[1] / ALARM[0])**2)

    def test_perfect_copy_buys_nothing(self):
        row = evaluate(copy=1)
        self.assertAlmostEqual(row['post_b_alarm'], row['post_a'])
        self.assertIsNone(row['post_b_clear'])
        self.assertAlmostEqual(row['break_even_fee'], 0)

    def test_fresh_evidence_costs(self):
        row = evaluate(copy=0)
        # Inspect on two alarms and release after a clear second reading.
        expected = (4 * (0.98 * 0.08**2 + 0.02 * 0.90**2)
                    + 50 * 0.02 * 0.90 * 0.10) / row['alarm_rate']
        self.assertAlmostEqual(row['cost_with_b'], expected)
        self.assertGreater(row['break_even_fee'], 0)

    def test_extremes(self):
        for prior in (0, 1):
            self.assertAlmostEqual(evaluate(prior)['break_even_fee'], 0)
        for prior, copy in [(-0.2, 1), (0.2, 1.1)]:
            with self.assertRaises(ValueError):
                evaluate(prior, copy)
