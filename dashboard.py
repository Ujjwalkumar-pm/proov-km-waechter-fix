"""Build dashboard.html: which cars should the workshop pull in first?

Uses the real rule from km_wachter.py and the real score from analyze.py. The cars come from
fleet_history.csv, so this is a demo on past data and not a live fleet.
Run: python dashboard.py, then open dashboard.html in a browser.
"""

import json
from pathlib import Path

import pandas as pd

from analyze import HISTORY_FILE, WARN_KM, compare_groups, risk_scores
from km_wachter import SERVICE_INTERVAL_KM, needs_service, wear_percent

HERE = Path(__file__).parent


def build_rows() -> list[dict]:
    """Return one record per car: wear, risk, days until the 80% rule flags it, and the outcome."""
    df = pd.read_csv(HISTORY_FILE)
    df["risk"] = risk_scores(df, compare_groups(df)["gap"])
    rows = []
    for car in df.sort_values("risk", ascending=False).itertuples():
        reading = {"odometer": car.odometer_km, "last_service_km": car.odometer_km - car.km_since_service}
        rows.append({
            "id": car.car_id,
            "risk": round(car.risk, 1),
            "wear": round(wear_percent(car.km_since_service, SERVICE_INTERVAL_KM), 1),
            "due": needs_service(reading),
            "days": max(0, round((WARN_KM - car.km_since_service) / car.avg_daily_km)),
            "daily": car.avg_daily_km,
            "load": car.load_factor,
            "broke": bool(car.broke_down),
        })
    return rows


def main() -> None:
    """Fill the page template with the fleet data."""
    page = (HERE / "dashboard_template.html").read_text(encoding="utf-8")
    page = page.replace("__ROWS__", json.dumps(build_rows()))
    (HERE / "dashboard.html").write_text(page, encoding="utf-8")
    print("Wrote dashboard.html")


if __name__ == "__main__":
    main()
