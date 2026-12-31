"""Pins the calculator to the limits written in references/. Run: python3 -m unittest discover -s tests"""
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import sign_calc as c  # noqa: E402


class Zoning(unittest.TestCase):
    def test_limits(self):
        for args, total, each in [
            (("C2", 30, True), 50, None), (("C1", 30, False), 90, None), (("C1", 100, False), 150, None),
            (("C3", 80, False), 50, None), (("C5-1", 100, False), 200, None),
            (("C4", 60, True), 300, None), (("C6-2", 200, False), 500, None),
            (("C8", 100, True), 500, 500), (("C8", 100, False), 600, 750),
            (("M1", 100, True), 500, 500), (("M1", 100, False), 600, 1200), (("M1", 100, False, True), 600, 750),
            (("C6-5", 10, True), None, None),
        ]:
            with self.subTest(args=args):
                self.assertEqual(c.zoning(*args)[:2], (total, each))

    def test_refuses_what_it_cannot_answer(self):
        for args in [("R6", 30, False), ("C5", 30, False), ("C6", 30, False), ("C3", 30, True), ("C5-1", 30, True),
                     ("C2", 0, False), ("C2", -5, False), ("", 30, False)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                c.zoning(*args)


class Hanging(unittest.TestCase):
    def test_license_changes_exactly_at_the_limits(self):
        for area, weight, words in [
            (75, 25, "No sign hanger license"), (75.1, 25, "Special or Master"), (75, 25.1, "Special or Master"),
            (150, 1200, "Special or Master"), (150.1, 1200, "Master Sign Hanger only"), (150, 1200.1, "Master Sign Hanger only"),
        ]:
            with self.subTest(area=area, weight=weight):
                self.assertTrue(c.hang(area, weight)[0].startswith(words))

    def test_who_files(self):
        self.assertIn("sign hanger may file", c.hang(150, 300, 18)[1])
        for args in [(150.1, 300, 18), (150, 300.1, 18), (150, 300, 18.1), (10, 10, 0, True)]:
            with self.subTest(args=args):
                self.assertIn("design professional", c.hang(*args)[1])


class Arithmetic(unittest.TestCase):
    def test_plastic(self):
        for kind, area, allowed in [("wall", 150, 150), ("wall", 250, 200), ("wall", 5000, 1050),
                                    ("roof", 250, 175), ("roof", 5000, 575)]:
            with self.subTest(kind=kind, area=area):
                self.assertEqual(c.plastic(kind, area), allowed)

    def test_plastic_on_a_sign_lit_from_inside(self):
        for area, allowed in [(100, 100), (200, 200), (1000, 200)]:
            with self.subTest(area=area):
                self.assertEqual(c.plastic("wall", area, True), allowed)

    def test_counterweight(self):
        self.assertEqual(c.counterweight(1000, 2, 16), 500)

    def test_sling(self):
        self.assertAlmostEqual(c.sling(2000, 2, 90), 1000)
        self.assertAlmostEqual(c.sling(2000, 2, 30), 2000)

    def test_zero_or_impossible_values_are_refused(self):
        for f, args in [(c.hang, (0, 10)), (c.plastic, ("wall", 0)), (c.counterweight, (1000, 2, 0)),
                        (c.sling, (2000, 2, 0)), (c.sling, (2000, 0, 60)), (c.sling, (2000, 2, 91))]:
            with self.subTest(f=f.__name__, args=args), self.assertRaises(ValueError):
                f(*args)


class CommandLine(unittest.TestCase):
    def run_it(self, *args):
        return subprocess.run([sys.executable, str(SCRIPTS / "sign_calc.py"), *args], capture_output=True, text=True)

    def test_plastic_says_which_signs_the_answer_is_for(self):
        plain, inside = (self.run_it("plastic", "--type", "wall", "--area", "1000", *more).stdout for more in ((), ("--internally-lit",)))
        self.assertIn("575 sq ft", plain)
        self.assertIn("noncombustible", plain)
        self.assertIn("not lit from inside", plain)
        self.assertIn("200 sq ft", inside)

    def test_answers(self):
        r = self.run_it("counterweight", "--load", "1000", "--overhang", "2", "--backspan", "16", "--unit", "50")
        self.assertEqual(r.returncode, 0)
        self.assertIn("500 lb = 10 pieces", r.stdout)

    def test_says_why_it_cannot_answer(self):
        r = self.run_it("zoning", "--district", "R6", "--frontage", "30")
        self.assertEqual(r.returncode, 2)
        self.assertIn("Cannot answer", r.stderr)


if __name__ == "__main__":
    unittest.main()
