"""Synthetic regression data only. Run with Python -B from this directory."""
import tempfile
import unittest
from pathlib import Path
from analyze_tactics import load_summary

class MatchTest(unittest.TestCase):
    def read(self, data):
        with tempfile.TemporaryDirectory() as base:
            path = Path(base) / "matches.csv"
            path.write_text("gf,ga,xg_for,xg_against,shots_for,shots_against" + data, encoding="utf-8-sig")
            return load_summary(path, "test")

    def test_weight_by_time_and_shots(self):
        r = self.read(",minutes,ga_70_90,shots_faced_inside_box\n1,1,1,1,5,7,90,1,4\n2,0,3,1,15,10,120,0,3\n")
        self.assertAlmostEqual(r.xgd_per90, 2 * 90 / 210)
        self.assertAlmostEqual(r.xg_per_shot_for, .2)
        self.assertEqual(r.box_per90, 3)
        self.assertEqual(r.late_ga_per_game, .5)

    def test_unknown_not_zero(self):
        r = self.read("\n0,0,0,0,0,0\n")
        self.assertIsNone(r.xg_per_shot_for)
        self.assertIsNone(r.late_ga_per_game)
        self.assertIsNone(r.box_per90)
        self.assertTrue(r.assumed_minutes)

    def test_incomplete_coverage(self):
        r = self.read(",ga_70_90,shots_faced_inside_box\n1,0,1,0,3,0,0,0\n1,1,1,1,4,3,,\n")
        self.assertIsNone(r.late_ga_per_game)
        self.assertIsNone(r.box_per90)

    def test_invalid(self):
        for row in ("0,0,0,0,0,0,0,0,0", "1,1,nan,0,1,0,90,0,0", "1,0,1,0,2,0,90,1,0", "0,1,0,1,2,2,90,1,3"):
            with self.subTest(row=row), self.assertRaises(ValueError):
                self.read(",minutes,ga_70_90,shots_faced_inside_box\n" + row)

    def test_legacy_fixture(self):
        r = load_summary(Path(__file__).with_name("synthetic_fixture_control_20m.csv"), "fixture")
        self.assertEqual(r.matches, 20)
        self.assertAlmostEqual(r.xgd_per_game, r.xgd_per90)

if __name__ == "__main__":
    unittest.main()
