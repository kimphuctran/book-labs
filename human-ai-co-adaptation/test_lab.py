import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from lab import simulate, score, INITIAL, CHANCE


class PracticeTests(unittest.TestCase):
    def test_constant_knowledge(self):
        for row in simulate(learning=0, decay=0, transfer=1):
            for outcome in ("delayed", "next_day", "transfer"):
                self.assertAlmostEqual(row[outcome], score(INITIAL))

    def test_equal_counts_and_order(self):
        early, late = simulate(cases=25, decay=0)[2:]
        self.assertEqual(early["guided_cases"], late["guided_cases"])
        self.assertAlmostEqual(early["next_day"], late["next_day"])
        early, late = simulate(cases=25, decay=0.02)[2:]
        self.assertLess(early["delayed"], late["delayed"])

    def test_withdrawal(self):
        for row in simulate(gap=0, transfer=0):
            self.assertEqual(row["delayed"], row["next_day"])
            self.assertEqual(row["transfer"], CHANCE)
        for row in simulate(decay=1):
            self.assertEqual(row["delayed"], CHANCE)

    def test_advice_assumption(self):
        for poor, perfect in zip(simulate(advice=0), simulate(advice=1)):
            self.assertEqual(poor["delayed"], perfect["delayed"])
            self.assertLess(poor["assisted"], perfect["assisted"])

    def test_invalid_inputs(self):
        for kwargs in ({"gap": -2}, {"cases": 1}, {"advice": 1.1},
                       {"decay": float("nan")}, {"learning": -0.5}):
            with self.assertRaises(ValueError):
                simulate(**kwargs)

    def test_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "results.csv"
            subprocess.run([sys.executable, str(Path(__file__).with_name("lab.py")),
                            "--csv", str(out)], check=True, capture_output=True)
            with out.open(encoding="utf-8") as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(len(rows), 4)
            self.assertAlmostEqual(float(rows[1]["delayed"]), simulate()[1]["delayed"])


if __name__ == "__main__":
    unittest.main()
