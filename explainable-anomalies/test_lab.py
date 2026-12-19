import unittest
import lab


class ExplanationTests(unittest.TestCase):
    def test_additivity(self):
        for row in lab.compare():
            self.assertAlmostEqual(row["score"], row["temp_points"] + row["vib_points"])

    def test_loading(self):
        heavy = lab.READINGS[1]
        self.assertTrue(lab.explain(heavy, adjusted=False)["alert"])
        self.assertFalse(lab.explain(heavy)["alert"])

    def test_feature_replacement(self):
        r = lab.READINGS[4]
        s = lab.explain(r)
        neutral = lab.Reading(r.label, r.load, lab.baseline(r.load)[0], r.vibration)
        self.assertAlmostEqual(s["score"] - lab.explain(neutral)["score"], s["temp_points"])

    def test_direction_kept(self):
        cold = lab.explain(lab.READINGS[-1])
        self.assertTrue(cold["alert"])
        self.assertLess(cold["temp_z"], 0)

    def test_inclusive_threshold(self):
        self.assertTrue(lab.explain(lab.Reading("edge", .5, 61, 1.6))["alert"])

    def test_invalid_load(self):
        with self.assertRaises(ValueError):
            lab.baseline(2)


if __name__ == "__main__":
    unittest.main()
