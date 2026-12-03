"""Core calculation engine (v0.1 broken legacy draft).

Known defects in this initial commit:
1. Syntax error in divide validation (cannot even import/run).
2. Naive left-to-right split ignores operator precedence and parentheses.
3. No unary negative number support.
4. No safe expression validation.
"""

from dataclasses import dataclass
from .config import DEFAULT_PRECISION, format_result


class CalculationError(ValueError):
    """Raised when an expression is invalid or mathematically undefined."""


@dataclass
class CalculationResult:
    expression: str
    value: float
    formatted: str


class CalculatorEngine:
    """Legacy prototype calculator engine (currently broken)."""

    def __init__(self, precision: int = DEFAULT_PRECISION) -> None:
        self.precision = precision

    def evaluate(self, expression: str) -> CalculationResult:
        if not expression or not expression.strip():
            raise CalculationError("Expression cannot be empty")

        # BUG 1: Intentional syntax error (missing closing parenthesis) so v0.1 cannot run at all.
        tokens = expression.strip().split(
        if len(tokens) == 1:
            val = float(tokens[0])
            return CalculationResult(expression=expression, value=val, formatted=format_result(val, self.precision))

        # BUG 2: Completely ignores operator precedence, parentheses, unary minus, and division-by-zero checks.
        result = float(tokens[0])
        idx = 1
        while idx < len(tokens) - 1:
            op = tokens[idx]
            rhs = float(tokens[idx + 1])
            if op == "+":
                result = result + rhs
            elif op == "-":
                result = result - rhs
            elif op == "*":
                result = result * rhs
            elif op == "/":
                result = result / rhs
            idx += 2

        return CalculationResult(
            expression=expression,
            value=result,
            formatted=format_result(result, self.precision),
        )
