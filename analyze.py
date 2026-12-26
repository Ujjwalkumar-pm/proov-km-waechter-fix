"""What predicts a breakdown: km since service matters most, then daily km and load, i.e. hard use.
Total mileage and age do not: their averages are almost the same in both groups, so they are left out.

The score ranks these 120 cars against each other. It is not a breakdown probability, and it was
built and checked on the same cars, so test it on new data before relying on it.
"""

from pathlib import Path

import pandas as pd

from km_wachter import SERVICE_INTERVAL_KM, WARN_AT_PERCENT

HISTORY_FILE = Path(__file__).with_name("fleet_history.csv")
FACTORS = ["odometer_km", "age_years", "km_since_service", "avg_daily_km", "load_factor"]
WARN_KM = SERVICE_INTERVAL_KM * WARN_AT_PERCENT / 100  # where the 80% rule starts to flag
MIN_GAP = 0.3  # below this many standard deviations, a column does not separate the groups


def compare_groups(df: pd.DataFrame) -> pd.DataFrame:
    """Compare both groups per column. gap = difference in means, in pooled standard deviations."""
    broke = df.loc[df["broke_down"] == 1, FACTORS]
    fine = df.loc[df["broke_down"] == 0, FACTORS]
    pooled_std = ((broke.var() + fine.var()) / 2) ** 0.5
    table = pd.DataFrame({"broke_down": broke.mean(), "kept_going": fine.mean()})
    table["gap"] = (table["broke_down"] - table["kept_going"]) / pooled_std
    return table.sort_values("gap", ascending=False)


def risk_scores(df: pd.DataFrame, gaps: pd.Series) -> pd.Series:
    """Score each car 0-100: every useful column scaled to 0-1, weighted by its gap."""
    weights = gaps[gaps >= MIN_GAP]
    values = df[weights.index]
    scaled = (values - values.min()) / (values.max() - values.min())
    return (scaled * weights / weights.sum()).sum(axis=1) * 100


def main() -> None:
    """Print the group comparison, the ranking and how well the ranking fits the history."""
    df = pd.read_csv(HISTORY_FILE)
    table = compare_groups(df)
    print("Which columns separate the cars that broke down?")
    print(table.round(2).to_string())

    df["risk"] = risk_scores(df, table["gap"]).round(1)
    ranked = df.sort_values("risk", ascending=False)
    print("\nCars by risk, highest first:")
    columns = ["car_id", "risk", "km_since_service", "avg_daily_km", "load_factor", "broke_down"]
    print(ranked[columns].to_string(index=False))

    total = int(df["broke_down"].sum())
    due = df["km_since_service"] >= WARN_KM
    n = int(due.sum())
    print(f"\n{total} of {len(df)} cars broke down.")
    print(f"80% rule: flags {n} cars, {int(df.loc[due, 'broke_down'].sum())} of them broke down.")
    print(f"Top {n} by risk score: {int(ranked.head(n)['broke_down'].sum())} of them broke down.")

    early = ranked[ranked["km_since_service"] < WARN_KM]  # the 80% rule is silent here
    print(f"Cars the 80% rule misses: {len(early)}, {int(early['broke_down'].sum())} broke down.")
    print(f"Top 20 of those by risk score: {int(early.head(20)['broke_down'].sum())} broke down.")


if __name__ == "__main__":
    main()
