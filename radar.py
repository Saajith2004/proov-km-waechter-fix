# radar.py
"""Breakdown Radar: rank cars by breakdown risk, learned from fleet_history.csv.

Only the columns that really separate broken-down cars from the rest are used
(km since last service, and usage = daily km + load factor). Total mileage and age
are measured too, but carry no signal in this data, so they get no weight.
"""

import numpy as np
import pandas as pd

from km_wachter import needs_service, wear_percent, SERVICE_INTERVAL_KM

HISTORY_FILE = "fleet_history.csv"
FACTORS = ["odometer_km", "age_years", "km_since_service", "avg_daily_km", "load_factor"]
USAGE = ["avg_daily_km", "load_factor"]   # strongly linked (r = 0.88): one signal, not two


def load_history(path: str = HISTORY_FILE) -> pd.DataFrame:
    """Load the labelled fleet history (one row per car, broke_down = 1 or 0)."""
    return pd.read_csv(path)


def factor_report(df: pd.DataFrame) -> pd.DataFrame:
    """Compare broke-down and healthy cars column by column, strongest factor first.

    'effect' is the group difference in standard deviations; near 0 means no signal.
    """
    rows = []
    for col in FACTORS:
        broke = df.loc[df["broke_down"] == 1, col].mean()
        fine = df.loc[df["broke_down"] == 0, col].mean()
        rows.append({
            "factor": col,
            "broke_down_avg": broke,
            "healthy_avg": fine,
            "effect": (broke - fine) / df[col].std(),
            "correlation": df[col].corr(df["broke_down"]),
        })
    return pd.DataFrame(rows).sort_values("effect", key=abs, ascending=False, ignore_index=True)


def _percentile(values: pd.Series, reference: pd.Series) -> pd.Series:
    """Share of the reference cars that 'values' is at or above (0 to 1)."""
    ref = np.sort(reference.to_numpy())
    return pd.Series(np.searchsorted(ref, values.to_numpy(), side="right") / len(ref), index=values.index)


def fit_weights(df: pd.DataFrame) -> dict:
    """Weight each signal by how strongly it tracks breakdowns in the history."""
    usage = np.mean([df[c].corr(df["broke_down"]) for c in USAGE])
    return {"km_since_service": df["km_since_service"].corr(df["broke_down"]), "usage": usage}


def risk_scores(cars: pd.DataFrame, history: pd.DataFrame) -> pd.Series:
    """Risk 0-100 for each car: its standing versus the history on the signals that matter."""
    w = fit_weights(history)
    km = _percentile(cars["km_since_service"], history["km_since_service"])
    usage = np.mean([_percentile(cars[c], history[c]) for c in USAGE], axis=0)
    score = (w["km_since_service"] * km + w["usage"] * usage) / (w["km_since_service"] + w["usage"])
    return (100 * score).round(0)


def ranked_fleet(history: pd.DataFrame) -> pd.DataFrame:
    """Every car with its rule verdict (real km_wachter code) and Radar risk, riskiest first."""
    out = history.copy()
    out["wear_pct"] = [wear_percent(k, SERVICE_INTERVAL_KM) for k in out["km_since_service"]]
    out["rule_flag"] = [
        needs_service({"id": r.car_id, "odometer": r.odometer_km,
                       "last_service_km": r.odometer_km - r.km_since_service})
        for r in out.itertuples()
    ]
    out["risk"] = risk_scores(out, history)
    return out.sort_values(["risk", "wear_pct"], ascending=False, ignore_index=True)
