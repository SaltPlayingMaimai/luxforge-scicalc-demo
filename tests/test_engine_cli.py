"""Arithmetic and command-line regression tests."""
import json
import subprocess
import sys
import unittest

from luxcalc import CalculationError, CalculatorEngine


class TestRegression(unittest.TestCase):
    def test_arithmetic(self):
        for expression, expected in {
            "((2+3)*(4-(1+1)))/2": 5.0, "8/4/2": 1.0,
            "10-3-2": 5.0, "+2*-(-3)": 6.0, "--2 + +-3": -1.0,
            "1--2": 3.0, ".5+1.25": 1.75, "  2 +\t3  ": 5.0,
        }.items():
            with self.subTest(expression=expression):
                result = CalculatorEngine(precision=2).evaluate(expression)
                self.assertEqual(result.value, expected)
                self.assertEqual(result.expression, expression)
                self.assertEqual(result.formatted, f"{expected:.2f}")

    def test_invalid(self):
        for expression in [
            "1/0", "1/-0.0", "1+", "()", "1 2", "2(3)", "1)",
            "2**3", "3//2", "3%2", "1<<2", "True", "None", "'1'",
            "[1]", "(1,2)", "1<2", "1 if True else 2", "abs(1)",
            "().__class__", "__import__('os').system('id')", "x=1", "1;2",
            "1e309", "1e308*10", "(" * 300 + "1" + ")" * 300, None, 12,
        ]:
            with self.subTest(expression=expression):
                with self.assertRaises(CalculationError):
                    CalculatorEngine().evaluate(expression)


class TestCLI(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "luxcalc.cli", *args],
            capture_output=True, text=True, check=False,
        )

    def test_plain_output(self):
        result = self.run_cli("2+3*4")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "14.0000\n")
        self.assertEqual(result.stderr, "")

    def test_json_precision_and_negative_expression(self):
        result = self.run_cli("--json", "--precision", "2", "--", "-(3+4)*2")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {
            "expression": "-(3+4)*2", "value": -14.0, "formatted": "-14.00",
        })

    def test_invalid_input(self):
        for expression in ("", "1/0", "2+*3", "__import__('os')"):
            with self.subTest(expression=expression):
                result = self.run_cli(expression)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, "")
                self.assertIn("Error:", result.stderr)
                self.assertNotIn("Traceback", result.stderr)
