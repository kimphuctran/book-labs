from itertools import combinations
import unittest
import lab


class DecisionTests(unittest.TestCase):
    def test_value_minimises_fitted_expected_cost(self):
        for k in range(len(lab.LOTS) + 1):
            costs = (lab.evaluate(lab.LOTS, names)["total_cost"]
                     for n in range(k + 1)
                     for names in combinations([a.name for a in lab.LOTS], n))
            self.assertAlmostEqual(lab.compare(k)[2]["total_cost"], min(costs))

    def test_impact_changes_priority(self):
        _, risk, value = lab.compare()
        self.assertEqual(value["inspected"], "D E G")
        self.assertGreater(value["expected_escapes"], risk["expected_escapes"])
        self.assertLess(value["total_cost"], risk["total_cost"])

    def test_spare_capacity(self):
        lots = [lab.Lot("example", 0.125, 80, 10)]
        self.assertEqual(lab.select(lots, 1, "value"), ())

    def test_stress_does_not_change_choices(self):
        normal = lab.compare()
        stressed = lab.compare(risk_factor=0)
        self.assertEqual(normal[2]["inspected"], stressed[2]["inspected"])
        self.assertEqual(stressed[0]["total_cost"], 0)

    def test_no_slots(self):
        self.assertEqual(len({r["total_cost"] for r in lab.compare(0)}), 1)
        with self.assertRaises(ValueError):
            lab.compare(-1)


if __name__ == "__main__":
    unittest.main()
