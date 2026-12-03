"""Command-line interface for LuxCalc."""

import argparse
import json
import sys

from .config import DEFAULT_PRECISION
from .engine import CalculationError, CalculatorEngine


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="LuxCalc Engineering Calculator CLI")
    parser.add_argument("expression", help="Mathematical expression to evaluate")
    parser.add_argument("--precision", type=int, default=DEFAULT_PRECISION, help="Decimal precision")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args(argv)

    engine = CalculatorEngine(precision=args.precision)
    try:
        res = engine.evaluate(args.expression)
    except CalculationError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.as_json:
        print(json.dumps({"expression": res.expression, "value": res.value, "formatted": res.formatted}))
    else:
        print(res.formatted)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
