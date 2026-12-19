import itertools
import unittest

from lab import evaluate


class OutageTests(unittest.TestCase):
    def test_enumerate_small_chain(self):
        p, rho = 0.2, 0.7
        for k in (1, 3, 6, 7):
            exact = 0.0
            for seq in itertools.product('01', repeat=6):
                if '1' * k not in ''.join(seq):
                    continue
                mass = p if seq[0] == '1' else 1 - p
                for a, b in zip(seq, seq[1:]):
                    q = rho * int(a) + (1 - rho) * p
                    mass *= q if b == '1' else 1 - q
                exact += mass
            self.assertAlmostEqual(evaluate(p, rho, 6, k)['p_any_outage'], exact)

    def test_iid(self):
        self.assertAlmostEqual(evaluate(0.1, 0, 20, 1)['p_any_outage'], 1 - 0.9**20)
        self.assertAlmostEqual(evaluate(0.1, 0, 4, 4)['p_any_outage'], 0.1**4)

    def test_frozen_link(self):
        self.assertAlmostEqual(evaluate(0.2, 1)['p_any_outage'], 0.2)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            evaluate(window=0)
