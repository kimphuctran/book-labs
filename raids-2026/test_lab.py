import itertools
import unittest

from lab import Batch, allocate, evaluate


class DeferralTests(unittest.TestCase):
    def test_optimal_small_queue(self):
        batches = (Batch('a', 2, 0.3, 0.1, 3), Batch('b', 3, 0.1, 0.05, 20),
                   Batch('c', 1, 0.2, 0.3, 2))
        fee = 0.1
        for k in range(7):
            plan = allocate(batches, k, fee, 'benefit')
            best = max(sum(n * b.benefit(fee) for b, n in zip(batches, counts))
                       for counts in itertools.product(range(3), range(4), range(2))
                       if sum(counts) <= k)
            actual = sum(plan[b.name] * b.benefit(fee) for b in batches)
            self.assertAlmostEqual(actual, best)

    def test_cost_and_accuracy_disagree(self):
        baseline, uncertain, benefit = evaluate()
        self.assertLess(uncertain['expected_errors'], benefit['expected_errors'])
        self.assertLess(benefit['expected_cost'], uncertain['expected_cost'])
        self.assertAlmostEqual(benefit['saving'], 42)

    def test_zero_and_excess_capacity(self):
        self.assertTrue(all(abs(r['saving']) < 1e-10 for r in evaluate(0)))
        self.assertEqual(evaluate(100)[-1]['used'], 62)
        self.assertEqual(evaluate(100, 2)[-1]['used'], 0)

    def test_invalid_budget(self):
        with self.assertRaises(ValueError):
            evaluate(-1)
