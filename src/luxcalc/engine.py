"""Safe arithmetic expression parsing and calculation."""

import ast
import keyword
import math
import operator
from collections.abc import Callable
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
    ast.Pow: math.pow,
}
_UNARY_OPERATORS = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _calculate(
    node: ast.AST, names: dict[str, float],
    functions: dict[str, Callable[[float], float]],
) -> float:
    """Interpret only the explicitly supported arithmetic syntax."""
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        value = float(node.value)
    elif isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        value = _BINARY_OPERATORS[type(node.op)](
            _calculate(node.left, names, functions), _calculate(node.right, names, functions)
        )
    elif isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        value = _UNARY_OPERATORS[type(node.op)](_calculate(node.operand, names, functions))
    elif isinstance(node, ast.Name) and node.id in names:
        value = names[node.id]
    elif (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
          and node.func.id in functions and len(node.args) == 1
          and not node.keywords):
        value = functions[node.func.id](_calculate(node.args[0], names, functions))
    else:
        raise CalculationError("Unsupported expression syntax")
    if not math.isfinite(value):
        raise CalculationError("Result is outside the finite numeric range")
    return value


def _factorial(value: float) -> float:
    if value < 0 or not value.is_integer():
        raise CalculationError("Factorial requires a non-negative integer")
    if value > 170:
        raise CalculationError("Factorial exceeds the finite numeric range")
    return float(math.factorial(int(value)))


class CalculatorEngine:
    """Calculate arithmetic using an AST whitelist without executing code."""

    def __init__(self, precision: int = DEFAULT_PRECISION, angle_mode: str = "rad") -> None:
        if angle_mode not in ("rad", "deg"):
            raise CalculationError("angle_mode must be rad or deg")
        if type(precision) is not int or precision < 0:
            raise CalculationError("precision must be a non-negative integer")
        self.precision = precision
        self.angle_mode = angle_mode
        self.history: list[CalculationResult] = []
        self._variables: dict[str, float] = {}
        self._functions = {
            "sqrt": math.sqrt, "log": math.log, "log10": math.log10,
            "exp": math.exp, "fact": _factorial,
        }
        for name in ("sin", "cos", "tan"):
            self._functions[name] = self._trig(getattr(math, name))

    def _trig(self, function: Callable[[float], float]) -> Callable[[float], float]:
        return lambda value: function(math.radians(value) if self.angle_mode == "deg" else value)

    def set_var(self, name: str, value: float) -> None:
        """Register a finite numeric value without shadowing built-ins."""
        if (not isinstance(name, str) or not name.isidentifier()
                or keyword.iskeyword(name) or name.startswith("_")
                or name in {"pi", "e"} or name in self._functions):
            raise CalculationError("Invalid or reserved variable name")
        if type(value) not in (int, float):
            raise CalculationError("Variable value must be a finite real number")
        try:
            numeric = float(value)
        except (ValueError, OverflowError) as exc:
            raise CalculationError("Variable value exceeds numeric range") from exc
        if not math.isfinite(numeric):
            raise CalculationError("Variable value must be finite")
        self._variables[name] = numeric

    def evaluate(self, expression: str) -> CalculationResult:
        if not isinstance(expression, str) or not expression.strip():
            raise CalculationError("Expression cannot be empty")
        try:
            tree = ast.parse(expression.strip().replace("^", "**"), mode="eval")
            value = _calculate(tree.body, {"pi": math.pi, "e": math.e, **self._variables}, self._functions)
        except CalculationError:
            raise
        except ZeroDivisionError as exc:
            raise CalculationError("Division by zero") from exc
        except (SyntaxError, ValueError, OverflowError, RecursionError) as exc:
            raise CalculationError("Invalid expression or numeric range") from exc

        result = CalculationResult(
            expression=expression,
            value=value,
            formatted=format_result(value, self.precision),
        )

        self.history.append(result)
        return result
