# test_fleet_report.py
import pytest

from fleet_report import fleet_summary

SAMPLE = [
    {"id": "VOS-4471", "odometer": 14900, "last_service_km": 0},
    {"id": "VOS-2210", "odometer": 48400, "last_service_km": 45000},
]
NO_READING = {"id": "VOS-7788", "odometer": 92000}


def test_summary_counts_due_cars():
    # Only VOS-4471 is nearly worn, so exactly one car is due.
    assert fleet_summary(SAMPLE)["due"] == 1


def test_missing_reading_does_not_crash_the_report():
    # The car is counted and reported, but it must not pull the average down.
    summary = fleet_summary([*SAMPLE, NO_READING])
    assert summary["count"] == 3
    assert summary["due"] == 1
    assert summary["no_reading"] == 1
    assert summary["average_wear"] == fleet_summary(SAMPLE)["average_wear"]


def test_average_wear_keeps_the_decimal():
    # (99.33 + 22.67) / 2
    assert fleet_summary(SAMPLE)["average_wear"] == pytest.approx(61.0)


@pytest.mark.parametrize("fleet", [[], [NO_READING]])
def test_no_usable_readings_gives_zero_average(fleet):
    assert fleet_summary(fleet)["average_wear"] == 0.0
