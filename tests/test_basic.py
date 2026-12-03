"""Baseline unit tests for LuxCalc v1 (currently failing against broken v0.1 code)."""

import unittest

from luxcalc import CalculationError, CalculatorEngine


class TestBasicCalculator(unittest.TestCase):
    def setUp(self) -> None:
        self.calc = CalculatorEngine()

    def test_four_operations(self) -> None:
        self.assertAlmostEqual(self.calc.evaluate("12 + 8").value, 20.0)
        self.assertAlmostEqual(self.calc.evaluate("15 - 4.5").value, 10.5)
        self.assertAlmostEqual(self.calc.evaluate("6 * 7").value, 42.0)
        self.assertAlmostEqual(self.calc.evaluate("9 / 4").value, 2.25)

    def test_operator_precedence_and_parentheses(self) -> None:
        self.assertAlmostEqual(self.calc.evaluate("2 + 3 * 4").value, 14.0)
        self.assertAlmostEqual(self.calc.evaluate("(2 + 3) * 4").value, 20.0)
        self.assertAlmostEqual(self.calc.evaluate("100 / (2 + 3) + 6 * 2").value, 32.0)

    def test_unary_operators_and_compact_spacing(self) -> None:
        self.assertAlmostEqual(self.calc.evaluate("-5+2.5*2").value, 0.0)
        self.assertAlmostEqual(self.calc.evaluate("-(3+4)*2").value, -14.0)

    def test_division_by_zero_raises(self) -> None:
        with self.assertRaises(CalculationError):
            self.calc.evaluate("10 / (5 - 5)")

    def test_invalid_or_unsafe_expression_raises(self) -> None:
        for bad in ["", "   ", "2 + * 3", "(1 + 2", "__import__('os').system('id')"]:
            with self.subTest(expr=bad):
                with self.assertRaises(CalculationError):
                    self.calc.evaluate(bad)

    def test_formatted_output_precision(self) -> None:
        res = self.calc.evaluate("1 / 3")
        self.assertEqual(res.formatted, "0.3333")


if __name__ == "__main__":
    unittest.main()
