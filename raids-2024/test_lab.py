import unittest

from lab import audit, evaluate


class CalibrationTests(unittest.TestCase):
    def test_pooled_cancellation(self):
        a, b, all_sites = evaluate()
        self.assertAlmostEqual(a['signed_gap'], 0.08)
        self.assertAlmostEqual(b['signed_gap'], -0.08)
        self.assertAlmostEqual(all_sites['ece'], 0)
        self.assertAlmostEqual(all_sites['brier'], 0.17)

    def test_shifted_mix(self):
        a, b, pooled = evaluate(75, 10)
        self.assertAlmostEqual(pooled['ece'], 0.05)
        self.assertAlmostEqual(pooled['brier'], 0.75 * a['brier'] + 0.25 * b['brier'])
        self.assertEqual(pooled['events'], a['events'] + b['events'])

    def test_brier_on_individual_labels(self):
        result = audit([(0.25, 4, 1)])
        self.assertAlmostEqual(result['brier'], (0.75**2 + 3 * 0.25**2) / 4)

    def test_guardrails(self):
        with self.assertRaises(ValueError):
            evaluate(50, 11)
        with self.assertRaises(ValueError):
            audit([(0.5, 10, 7), (0.5, 10, 3)])
