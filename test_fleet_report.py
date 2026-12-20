"""Regression tests for fleet reporting."""

import pytest
from fleet_report import fleet_summary

SAMPLE = [
    {"id": "VOS-4471", "odometer": 14900, "last_service_km": 0},
    {"id": "VOS-2210", "odometer": 48400, "last_service_km": 45000},
]


def test_summary_counts_due_cars() -> None:
    """Only VOS-4471 is nearly worn, so exactly one car is due."""
    assert fleet_summary(SAMPLE)["due"] == 1


def test_summary_survives_missing_last_service_reading() -> None:
    """Missing readings count as cars, not as known wear or service flags."""
    fleet = [SAMPLE[0], {"id": "VOS-7788", "odometer": 92000}]
    summary = fleet_summary(fleet)
    assert summary["count"] == 2
    assert summary["due"] == 1
    assert summary["average_wear"] == pytest.approx(14900 / 15000 * 100)


def test_summary_keeps_fractional_wear() -> None:
    """Average wear retains the fractional percentage."""
    assert fleet_summary(SAMPLE)["average_wear"] == pytest.approx(61.0)


def test_summary_all_readings_missing_or_empty() -> None:
    """An empty or entirely unmeasured fleet has no average reading."""
    assert fleet_summary([]) == {"count": 0, "due": 0, "average_wear": 0.0}
    assert fleet_summary([{"id": "A", "odometer": 92000}]) == {
        "count": 1, "due": 0, "average_wear": 0.0
    }
