"""Formatting and precision configuration for LuxCalc engineering reports."""

DEFAULT_PRECISION = 4
OUTPUT_MODE = "grouped_fixed"
REPORT_TITLE = "LuxCalc Scientific & Engineering Report v2"


def format_result(value: float, precision: int = DEFAULT_PRECISION) -> str:
    """Format a numeric calculation result using the configured precision."""
    if precision < 0:
        raise ValueError("precision must be non-negative")
    return f"{value:,.{precision}f}"
