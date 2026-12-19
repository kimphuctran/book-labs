import unittest

from lab import evaluate, tail


class VoteTests(unittest.TestCase):
    def test_one_channel_marginal(self):
        for c in (0, 0.1, 0.8, 1):
            self.assertAlmostEqual(tail(1, 1, 0.03, c), 0.03)

    def test_independent_parallel(self):
        result = evaluate(2, 1, 0)
        self.assertAlmostEqual(result['miss_given_demand'], 0.03**2)
        self.assertAlmostEqual(result['trip_given_normal'], 1 - 0.995**2)

    def test_shared_failures_remove_voting_benefit(self):
        for k in (1, 2, 3):
            self.assertAlmostEqual(evaluate(3, k, 1)['loss_per_10000'],
                                   evaluate(1, 1, 1)['loss_per_10000'])

    def test_edges(self):
        self.assertEqual(tail(3, 2, 1, 1), 1)
        self.assertAlmostEqual(evaluate(1, 1, demand=0)['loss_per_10000'], 50)
        with self.assertRaises(ValueError):
            evaluate(2, 3)
