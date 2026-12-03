"""Formatting and precision configuration for LuxCalc engineering reports."""

DEFAULT_PRECISION = 8
OUTPUT_MODE = "scientific"  # hotfix: lab telemetry export requires 8-digit scientific notation
REPORT_TITLE = "LuxCalc Lab Telemetry Export (Hotfix)"


def format_result(value: float, precision: int = DEFAULT_PRECISION) -> str:
    """Format a numeric calculation result using 8-digit scientific notation for lab telemetry."""
    if precision < 0:
        raise ValueError("precision must be non-negative")
    return f"{value:.{precision}e}"
