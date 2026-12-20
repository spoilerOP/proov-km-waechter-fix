"""Print the nightly fleet health and distance report."""

from collections.abc import Sequence
from statistics import mean
from typing import TypedDict

from km_wachter import Car, wear_percent, needs_service, SERVICE_INTERVAL_KM
from config_loader import load_settings, get_setting
from log_util import log, flush_log
import fleet_utils


class FleetSummary(TypedDict):
    count: int
    due: int
    average_wear: float


def car_wear(car: Car) -> float | None:
    """Return a car's wear, or None when its last service is unknown."""
    last = car.get("last_service_km")
    if last is None:
        return None
    return wear_percent(car["odometer"] - last, SERVICE_INTERVAL_KM)


def fleet_summary(fleet: Sequence[Car]) -> FleetSummary:
    """Count all cars and average wear among cars with known readings."""
    readings = [wear for car in fleet if (wear := car_wear(car)) is not None]
    return {
        "count": len(fleet),
        "due": sum(needs_service(car) for car in fleet),
        "average_wear": mean(readings) if readings else 0.0,
    }


def print_report(fleet: Sequence[Car]) -> None:
    """Print the report, including distance in miles for the UK partner."""
    settings = load_settings()
    log(get_setting(settings, "report_title", "Nightly fleet report"))
    summary = fleet_summary(fleet)
    print(f"Fleet: {summary['count']} cars")
    print(f"Due for service: {summary['due']}")
    print(f"Average wear: {summary['average_wear']:.1f}%")
    total_km = sum(car["odometer"] for car in fleet)
    miles = fleet_utils.format_number(fleet_utils.km_to_miles(total_km))
    print(f"Fleet distance: {miles} miles")
    flush_log(get_setting(settings, "log_file", "km_wachter.log"))
