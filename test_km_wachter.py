# test_km_wachter.py
import pytest

from config_loader import get_int, load_settings
from fleet_utils import km_to_miles
from km_wachter import SERVICE_INTERVAL_KM, WARN_AT_PERCENT, needs_service, wear_percent


def test_almost_due_car_is_flagged():
    # A car at 14,900 of its 15,000 km window is about 99% worn and MUST be flagged.
    assert needs_service({"id": "VOS-4471", "odometer": 14900, "last_service_km": 0}) is True


def test_missing_reading_is_not_treated_as_zero():
    # A car with NO last-service reading must not be treated as fully worn.
    assert needs_service({"id": "VOS-7788", "odometer": 92000}) is False


def test_wear_keeps_the_decimal():
    assert wear_percent(14900, 15000) == pytest.approx(99.33, abs=0.01)


@pytest.mark.parametrize("km, due", [(0, False), (11999, False), (12000, True), (15000, True)])
def test_flag_starts_at_exactly_80_percent(km, due):
    assert needs_service({"id": "X", "odometer": km, "last_service_km": 0}) is due


def test_rules_match_settings_file():
    settings = load_settings()
    assert get_int(settings, "service_interval_km", -1) == SERVICE_INTERVAL_KM == 15000
    assert get_int(settings, "warn_at_percent", -1) == WARN_AT_PERCENT == 80


def test_km_to_miles():
    assert km_to_miles(100) == pytest.approx(62.14, abs=0.01)


def test_settings_keep_equals_signs_and_report_typos(tmp_path):
    cfg = tmp_path / "s.cfg"
    cfg.write_text("report_title = a = b\nwarn_at_precent = 80\n")
    with pytest.warns(UserWarning, match="warn_at_precent"):
        assert load_settings(str(cfg)) == {"report_title": "a = b"}
