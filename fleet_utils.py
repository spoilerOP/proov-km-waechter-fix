"""Helpers for the nightly report's distance and display formatting."""

MILES_PER_KM = 0.621371


def km_to_miles(km: float) -> float:
    """Convert kilometres to statute miles."""
    return km * MILES_PER_KM


def format_number(value: float) -> str:
    """Format a number to one decimal place."""
    return f"{value:.1f}"
