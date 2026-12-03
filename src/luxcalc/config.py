"""Formatting and precision configuration for LuxCalc engineering reports."""

DEFAULT_PRECISION = 4
OUTPUT_MODE = "fixed"  # supported: "fixed"
REPORT_TITLE = "LuxCalc Engineering Report"


def format_result(value: float, precision: int = DEFAULT_PRECISION) -> str:
    """Format a numeric calculation result using the configured precision."""
    if precision < 0:
        raise ValueError("precision must be non-negative")
    return f"{value:.{precision}f}"
