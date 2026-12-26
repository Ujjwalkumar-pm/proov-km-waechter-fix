"""Print the nightly fleet-health summary for Vossberg Mobility."""

from typing import Any

from config_loader import load_settings
from fleet_utils import km_to_miles
from km_wachter import SERVICE_INTERVAL_KM, Car, km_since_service, needs_service, wear_percent
from log_util import flush_log, log


def car_wear(car: Car) -> float | None:
    """Return a car's wear in percent, or None if it has no last-service reading."""
    km = km_since_service(car)
    if km is None:
        return None
    return wear_percent(km, SERVICE_INTERVAL_KM)


def fleet_summary(fleet: list[Car]) -> dict[str, Any]:
    """Count the fleet, the cars due and the cars without a reading, and average the known wear.

    Cars without a reading are left out of the average: counting them as 0% would make the
    fleet look healthier than it is.
    """
    wears = [wear for car in fleet if (wear := car_wear(car)) is not None]
    return {
        "count": len(fleet),
        "due": sum(needs_service(car) for car in fleet),
        "no_reading": len(fleet) - len(wears),
        "average_wear": sum(wears) / len(wears) if wears else 0.0,
    }


def print_report(fleet: list[Car]) -> None:
    """Print the nightly report and append the log lines to the log file."""
    settings = load_settings()
    log(settings.get("report_title", "Nightly fleet report"))
    summary = fleet_summary(fleet)
    print(f"Fleet: {summary['count']} cars")
    print(f"Due for service: {summary['due']}")
    print(f"No service reading, check by hand: {summary['no_reading']}")
    print(f"Average wear: {summary['average_wear']:.1f}%")
    # The partner garage in England has wanted the distance in miles since 2015.
    total_km = sum(car["odometer"] for car in fleet)
    print(f"Fleet distance: {km_to_miles(total_km):.1f} miles")
    flush_log(settings.get("log_file", "km_wachter.log"))
