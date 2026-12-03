"""Safe arithmetic expression parsing and calculation."""

import ast
import math
import operator
from dataclasses import dataclass

from .config import DEFAULT_PRECISION, format_result


class CalculationError(ValueError):
    """Raised when an expression is invalid or mathematically undefined."""


@dataclass
class CalculationResult:
    expression: str
    value: float
    formatted: str


_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}
_UNARY_OPERATORS = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _calculate(node: ast.AST) -> float:
    """Interpret only the explicitly supported arithmetic syntax."""
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        value = float(node.value)
    elif isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        value = _BINARY_OPERATORS[type(node.op)](
            _calculate(node.left), _calculate(node.right)
        )
    elif isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        value = _UNARY_OPERATORS[type(node.op)](_calculate(node.operand))
    else:
        raise CalculationError("Unsupported expression syntax")
    if not math.isfinite(value):
        raise CalculationError("Result is outside the finite numeric range")
    return value


class CalculatorEngine:
    """Calculate arithmetic using an AST whitelist without executing code."""

    def __init__(self, precision: int = DEFAULT_PRECISION) -> None:
        self.precision = precision

    def evaluate(self, expression: str) -> CalculationResult:
        if not isinstance(expression, str) or not expression.strip():
            raise CalculationError("Expression cannot be empty")
        try:
            tree = ast.parse(expression.strip(), mode="eval")
            value = _calculate(tree.body)
        except ZeroDivisionError as exc:
            raise CalculationError("Division by zero") from exc
        except (SyntaxError, ValueError, OverflowError, RecursionError) as exc:
            raise CalculationError("Invalid expression or numeric range") from exc

        return CalculationResult(
            expression=expression,
            value=value,
            formatted=format_result(value, self.precision),
        )
