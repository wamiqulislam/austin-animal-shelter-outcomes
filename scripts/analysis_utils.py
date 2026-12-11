"""Shared loading, definitions and small statistical helpers for the focused and explanatory notebooks.

All paths are relative to the repository root, so notebooks call `load_visits(ROOT)` with ROOT = Path("..").
"""
from pathlib import Path

import numpy as np
import pandas as pd

# Last outcome timestamp in the extract; used to decide whether a visit had enough follow-up time.
DATA_END = pd.Timestamp("2025-05-05 07:22:00")
FULL_YEARS = list(range(2014, 2025))          # 2013 (Oct-Dec) and 2025 (Jan-May) are partial years
AGE_ORDER = ["Baby (under 1)", "Young (1-3)", "Adult (3-8)", "Senior (8+)"]
AGE_SHORT = {"Baby (under 1)": "Under 1", "Young (1-3)": "1-3 yrs", "Adult (3-8)": "3-8 yrs", "Senior (8+)": "8+ yrs"}
SEED = 42


def load_visits(root=Path("..")):
    """Full visit-level table (one row per intake with its matched outcome) plus analysis flags."""
    v = pd.read_csv(Path(root) / "data/processed/transformed_visits.csv",
                    parse_dates=["Intake DateTime", "Outcome DateTime"], low_memory=False)
    # Administrative breed label, any mention (covers "Pit Bull Mix", "Labrador Retriever/Pit Bull",
    # "American Pit Bull Terrier"). Not a genetic identification.
    v["Pit Bull Label"] = v["Breed"].str.contains("Pit Bull", na=False)
    # Narrower definition used in the original transformation notebook (first listed breed only).
    v["Pit Bull Primary"] = v["Breed Group"].eq("Pit Bull")
    v = v.sort_values(["Animal ID", "Intake DateTime"]).reset_index(drop=True)
    g = v.groupby("Animal ID")
    v["Next Intake"] = g["Intake DateTime"].shift(-1)
    v["Next Intake Type"] = g["Intake Type"].shift(-1)
    v["Next Outcome Group"] = g["Outcome Group"].shift(-1)
    v["Days To Next Intake"] = (v["Next Intake"] - v["Outcome DateTime"]).dt.total_seconds() / 86400
    v["Outcome Year Num"] = v["Outcome DateTime"].dt.year
    return v


def censored_quantile(stay_days, q=0.5):
    """Quantile of length of stay treating visits without an outcome as still waiting (+inf).

    Exact for a cohort whenever the quantile is shorter than the minimum follow-up time of the
    unfinished visits, which holds for the medians and 90th percentiles reported here (every intake
    up to Dec 2024 had at least ~4 months of follow-up before the data end).
    """
    x = np.sort(stay_days.fillna(np.inf).to_numpy())
    return float(np.quantile(x, q, method="inverted_cdf"))


def wilson_ci(successes, n, z=1.96):
    """95% Wilson score interval for a proportion, returned in percent."""
    if n == 0:
        return (np.nan, np.nan)
    p = successes / n
    denom = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denom
    half = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / denom
    return (100 * (centre - half), 100 * (centre + half))


def bootstrap_median_ci(values, n_boot=2000, seed=SEED):
    """Percentile bootstrap 95% CI for a median."""
    rng = np.random.default_rng(seed)
    x = np.asarray(values, dtype=float)
    meds = np.median(rng.choice(x, size=(n_boot, len(x)), replace=True), axis=1)
    return tuple(np.percentile(meds, [2.5, 97.5]))


def bootstrap_median_diff_ci(a, b, n_boot=2000, seed=SEED):
    """Percentile bootstrap 95% CI for median(a) - median(b)."""
    rng = np.random.default_rng(seed)
    a, b = np.asarray(a, float), np.asarray(b, float)
    da = np.median(rng.choice(a, size=(n_boot, len(a))), axis=1)
    db = np.median(rng.choice(b, size=(n_boot, len(b))), axis=1)
    return tuple(np.percentile(da - db, [2.5, 97.5]))


def weighted_median(x, w):
    order = np.argsort(x)
    x, w = np.asarray(x)[order], np.asarray(w)[order]
    cum = np.cumsum(w) / w.sum()
    return float(x[np.searchsorted(cum, 0.5)])


def reweight_to(target, base, keys):
    """Weights that give `target` the same joint distribution of `keys` as `base` (direct standardisation)."""
    base_share = base.groupby(keys, observed=True).size() / len(base)
    target_share = target.groupby(keys, observed=True).size() / len(target)
    w = (base_share / target_share).rename("_w")
    out = target.join(w, on=keys)
    return out["_w"].fillna(0).to_numpy()


def reentry_table(adoptions, window_days, by):
    """Share of adoptions followed by a new intake of the same animal within `window_days`.

    Only adoptions with at least `window_days` of follow-up before DATA_END are eligible.
    """
    eligible = adoptions[adoptions["Outcome DateTime"] <= DATA_END - pd.Timedelta(days=window_days)]
    back = eligible["Days To Next Intake"] <= window_days
    rows = []
    for key, idx in eligible.groupby(by, observed=True).groups.items():
        n, k = len(idx), int(back.loc[idx].sum())
        lo, hi = wilson_ci(k, n)
        rows.append({**dict(zip([by] if isinstance(by, str) else by, key if isinstance(key, tuple) else (key,))),
                     "eligible_adoptions": n, "reentered": k, "rate_pct": 100 * k / n,
                     "ci_low": lo, "ci_high": hi})
    return pd.DataFrame(rows)
