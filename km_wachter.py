"""Determine maintenance status using the existing service rules."""

from collections.abc import Iterable
from typing import NotRequired, TypedDict

SERVICE_INTERVAL_KM = 15000
WARN_AT_PERCENT = 80


class Car(TypedDict):
    id: str
    odometer: int
    last_service_km: NotRequired[int | None]


def wear_percent(km_since_service: float, interval: float) -> float:
    """Calculate the percentage of a service interval used."""
    return km_since_service / interval * 100


def needs_service(car: Car) -> bool:
    """Flag cars at the threshold only when a service reading is known."""
    last = car.get("last_service_km")
    if last is None:
        return False
    return wear_percent(car["odometer"] - last, SERVICE_INTERVAL_KM) >= WARN_AT_PERCENT


def check_fleet(fleet: Iterable[Car]) -> list[str]:
    """Print and return the IDs of cars due for maintenance."""
    flagged = []
    for car in fleet:
        if needs_service(car):
            flagged.append(car["id"])
            print(f"SERVICE DUE: {car['id']}")
    return flagged
