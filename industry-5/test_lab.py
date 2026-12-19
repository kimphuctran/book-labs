import unittest
import lab


class ScheduleTests(unittest.TestCase):
    def test_due_date_order(self):
        r = lab.score(lab.JOBS)
        self.assertEqual((r["switches"], r["finish"], r["tardiness"], r["heavy_pairs"]),
                         (3, 16, 0, 2))

    def test_best_per_pair_count(self):
        costs = {r["heavy_pairs"]: r["tardiness"] for r in lab.frontier()}
        self.assertEqual(costs, {0: 4, 1: 1, 2: 0})

    def test_preference_and_ties(self):
        for weight, pairs in [(0, 2), (1, 1), (2, 1), (3, 0), (6, 0)]:
            self.assertEqual(lab.frontier(penalty=weight)[0]["heavy_pairs"], pairs)

    def test_single_job(self):
        result = lab.frontier(lab.JOBS[:1])[0]
        self.assertEqual(result["objective"], 0)
        self.assertEqual(result["finish"], 2)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            lab.frontier(penalty=-1)
        with self.assertRaises(ValueError):
            lab.frontier(lab.JOBS * 2)


if __name__ == "__main__":
    unittest.main()
