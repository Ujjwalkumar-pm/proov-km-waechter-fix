"""KM-Waechter decides when a Vossberg Mobility car needs a service."""

from typing import Any

# These two rules also live in settings.cfg. test_km_wachter.py checks that they stay identical.
SERVICE_INTERVAL_KM = 15000
WARN_AT_PERCENT = 80

Car = dict[str, Any]


def wear_percent(km_since_service: float, interval: float) -> float:
    """Return how much of the service interval is used up, in percent (can exceed 100)."""
    return km_since_service / interval * 100


def km_since_service(car: Car) -> float | None:
    """Return the km driven since the last service, or None if that reading is missing."""
    last = car.get("last_service_km")
    if last is None:
        return None
    return car["odometer"] - last


def needs_service(car: Car) -> bool:
    """Return True once a car reaches the warning level.

    A car without a last-service reading is not flagged, because its wear is unknown.
    fleet_report counts those cars separately so that they stay visible.
    """
    km = km_since_service(car)
    if km is None:
        return False
    return wear_percent(km, SERVICE_INTERVAL_KM) >= WARN_AT_PERCENT


def check_fleet(fleet: list[Car]) -> list[str]:
    """Print every car that is due for service and return their ids."""
    flagged = []
    for car in fleet:
        if needs_service(car):
            flagged.append(car["id"])
            print(f"SERVICE DUE: {car['id']}")
    return flagged
