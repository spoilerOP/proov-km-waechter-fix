"""Rank cars by breakdown risk using their observed history.

Distance since last service, daily driving and load factor separate the outcome groups.
Total odometer mileage and age have nearly equal group means, so they are excluded.
"""

from pathlib import Path

import pandas as pd

HISTORY_FILE = Path(__file__).with_name("fleet_history.csv")
FEATURES = ["odometer_km", "age_years", "km_since_service", "avg_daily_km", "load_factor"]
RISK_FACTORS = ["km_since_service", "avg_daily_km", "load_factor"]


def compare_groups(history: pd.DataFrame) -> pd.DataFrame:
    """Compare predictor means and gaps relative to their overall spread."""
    means = history.groupby("broke_down")[FEATURES].mean().T
    means.columns = ["kept_going", "broke_down"]
    means["gap"] = means["broke_down"] - means["kept_going"]
    means["standardized_gap"] = means["gap"] / history[FEATURES].std().replace(0, float("nan"))
    return means


def rank_cars(history: pd.DataFrame, comparison: pd.DataFrame) -> pd.DataFrame:
    """Calculate a relative 0–100 risk index, not a breakdown probability."""
    values = history[RISK_FACTORS]
    ranges = (values.max() - values.min()).replace(0, 1)
    scaled = (values - values.min()) / ranges
    gaps = comparison.loc[RISK_FACTORS, "standardized_gap"].abs()
    weights = gaps / gaps.sum()
    ranked = history[["car_id", *RISK_FACTORS]].copy()
    ranked["risk_score"] = scaled.mul(weights).sum(axis=1).mul(100).clip(0, 100)
    return ranked.sort_values(["risk_score", "car_id"], ascending=[False, True])


def main() -> None:
    """Show the data comparison, highest-risk cars and complete ranking."""
    history = pd.read_csv(HISTORY_FILE)
    comparison = compare_groups(history)
    print(f"Cars: {len(history)}; breakdowns: {int(history['broke_down'].sum())}")
    print("\nGroup comparison (car_id is an identifier; broke_down is the outcome):")
    print(comparison.round(3).to_string())
    print("\nSelected factors: distance since service, daily kilometres, load factor.")
    ranked = rank_cars(history, comparison)
    print("\nTop 10 cars by relative risk (0–100, not a probability):")
    print(ranked.head(10).to_string(index=False, float_format=lambda value: f"{value:.2f}"))
    print("\nRemaining cars, highest risk first:")
    print(ranked.iloc[10:].to_string(index=False, float_format=lambda value: f"{value:.2f}"))


if __name__ == "__main__":
    main()
