"""Scientific v2 behavior and security tests."""
import json
import math
import subprocess
import sys
import unittest
from luxcalc import (CalculationError, CalculatorEngine, DEFAULT_PRECISION,
                     OUTPUT_MODE, REPORT_TITLE, format_result)


class TestScientific(unittest.TestCase):
    def test_functions(self):
        calc = CalculatorEngine()
        for expr, expected in {
            'sin(pi/2)': 1, 'cos(pi)': -1, 'tan(pi/4)': 1,
            'sqrt(81)': 9, 'log(e)': 1, 'log10(1000)': 3,
            'exp(0)': 1, 'exp(1)': math.e, 'fact(0)': 1,
            'fact(5)': 120, 'sqrt(fact(4)+1)': 5,
            'pi+e': math.pi+math.e,
        }.items():
            with self.subTest(expr=expr):
                self.assertAlmostEqual(calc.evaluate(expr).value, expected)

    def test_angles(self):
        calc = CalculatorEngine(angle_mode='deg')
        for expr, expected in {'sin(90)': 1, 'cos(180)': -1, 'tan(45)': 1}.items():
            self.assertAlmostEqual(calc.evaluate(expr).value, expected)
        self.assertAlmostEqual(CalculatorEngine().evaluate('sin(1)').value, math.sin(1))
        with self.assertRaises(CalculationError):
            CalculatorEngine(angle_mode='grad')

    def test_powers(self):
        for expr, expected in {'2^3': 8, '2**3': 8, '2^3^2': 512,
                               '2**3**2': 512, '-2^2': -4, '(-2)^2': 4,
                               '2^-2': .25, '2+3^2*4': 38, '9**0.5': 3}.items():
            with self.subTest(expr=expr):
                self.assertEqual(CalculatorEngine().evaluate(expr).value, expected)

    def test_errors(self):
        calc = CalculatorEngine()
        for expr in ['sqrt(-1)', 'log(0)', 'log(-1)', 'log10(0)',
                     'fact(-1)', 'fact(1.5)', 'fact(171)', 'fact(1e308)',
                     'exp(1000)', '(-1)**0.5', '0**-1', '10**1000',
                     'sin(1e309)', 'unknown', 'sin()', 'sin(1,2)',
                     'sin(x=1)', 'math.sin(1)', 'sin.__call__(1)',
                     'sin(*[1])', '__import__("os")', 'pi[0]', 'True']:
            with self.subTest(expr=expr), self.assertRaises(CalculationError):
                calc.evaluate(expr)
        self.assertEqual(calc.history, [])

    def test_variables_history(self):
        calc = CalculatorEngine(angle_mode='deg')
        calc.set_var('x', 30)
        first = calc.evaluate('sin(x)')
        calc.set_var('x', 4)
        second = calc.evaluate('x^2')
        self.assertAlmostEqual(first.value, .5)
        self.assertEqual(second.value, 16)
        self.assertEqual(calc.history, [first, second])
        self.assertEqual(first.expression, 'sin(x)')
        other = CalculatorEngine()
        self.assertEqual(other.history, [])
        with self.assertRaises(CalculationError):
            other.evaluate('x')
        for name in ['pi', 'e', 'sin', 'fact', 'bad name', '1x', '__x', 'for', '']:
            with self.subTest(name=name), self.assertRaises(CalculationError):
                calc.set_var(name, 1)
        for value in [True, '1', None, math.inf, math.nan, 10**1000]:
            with self.subTest(value=repr(value)), self.assertRaises(CalculationError):
                calc.set_var('x', value)
        self.assertEqual(calc.evaluate('x').value, 4)

    def test_format(self):
        self.assertEqual(DEFAULT_PRECISION, 4)
        self.assertEqual(OUTPUT_MODE, 'grouped_fixed')
        self.assertEqual(REPORT_TITLE, 'LuxCalc Scientific & Engineering Report v2')
        for value, expected in [(1234.5, '1,234.5000'), (.3333, '0.3333'),
                                (-1234567.5, '-1,234,567.5000'), (0, '0.0000')]:
            self.assertEqual(format_result(value), expected)
        self.assertEqual(CalculatorEngine().evaluate('1234.5').formatted, '1,234.5000')
        self.assertEqual(format_result(1234.5, 2), '1,234.50')
        with self.assertRaises(ValueError):
            format_result(1, -1)

    def test_cli(self):
        for args, code, expected in [
            (['--angle-mode', 'deg', 'sin(90)'], 0, '1.0000\n'),
            (['--json', '1234.5'], 0, None),
            (['sqrt(-1)'], 1, ''),
            (['--angle-mode', 'grad', '1'], 2, ''),
            (['--precision', '-1', '1'], 1, ''),
        ]:
            with self.subTest(args=args):
                result = subprocess.run([sys.executable, '-m', 'luxcalc.cli', *args],
                                        capture_output=True, text=True, check=False)
                self.assertEqual(result.returncode, code, result.stderr)
                if expected is None:
                    self.assertEqual(json.loads(result.stdout)['formatted'], '1,234.5000')
                else:
                    self.assertEqual(result.stdout, expected)
                self.assertNotIn('Traceback', result.stderr)
