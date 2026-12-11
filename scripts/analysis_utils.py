"""Functions used by the focused_analysis and explanatory notebooks.

The notebooks call load_visits(ROOT) with ROOT = Path("..").
"""
from pathlib import Path

import numpy as np
import pandas as pd

# last outcome in the data, needed to check if an animal had enough time to come back
DATA_END = pd.Timestamp("2025-05-05 07:22:00")
FULL_YEARS = list(range(2014, 2025))          # 2013 and 2025 are not full years
AGE_ORDER = ["Baby (under 1)", "Young (1-3)", "Adult (3-8)", "Senior (8+)"]
AGE_SHORT = {"Baby (under 1)": "Under 1", "Young (1-3)": "1-3 yrs", "Adult (3-8)": "3-8 yrs", "Senior (8+)": "8+ yrs"}
SEED = 42


def load_visits(root=Path("..")):
    """Load the table of visits and add the columns we need for the analysis."""
    v = pd.read_csv(Path(root) / "data/processed/transformed_visits.csv",
                    parse_dates=["Intake DateTime", "Outcome DateTime"], low_memory=False)
    # Pit Bull anywhere in the breed text, for example "Pit Bull Mix" or "Labrador Retriever/Pit Bull"
    v["Pit Bull Label"] = v["Breed"].str.contains("Pit Bull", na=False)
    # only when Pit Bull is the first breed, like in the transformation notebook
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
    """Quantile of the stay where visits without an outcome count as still waiting (infinity).

    This works as long as the result is shorter than the time we could follow the unfinished visits.
    All animals that arrived up to December 2024 have at least 4 months, which is enough here.
    """
    x = np.sort(stay_days.fillna(np.inf).to_numpy())
    return float(np.quantile(x, q, method="inverted_cdf"))


def wilson_ci(successes, n, z=1.96):
    """95% Wilson interval for a share, in percent."""
    if n == 0:
        return (np.nan, np.nan)
    p = successes / n
    denom = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denom
    half = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / denom
    return (100 * (centre - half), 100 * (centre + half))


def bootstrap_median_ci(values, n_boot=2000, seed=SEED):
    """95% bootstrap interval for a median."""
    rng = np.random.default_rng(seed)
    x = np.asarray(values, dtype=float)
    meds = np.median(rng.choice(x, size=(n_boot, len(x)), replace=True), axis=1)
    return tuple(np.percentile(meds, [2.5, 97.5]))


def bootstrap_median_diff_ci(a, b, n_boot=2000, seed=SEED):
    """95% bootstrap interval for the difference of two medians (a - b)."""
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
    """Weights that give target the same mix of keys as base (direct standardisation)."""
    base_share = base.groupby(keys, observed=True).size() / len(base)
    target_share = target.groupby(keys, observed=True).size() / len(target)
    w = (base_share / target_share).rename("_w")
    out = target.join(w, on=keys)
    return out["_w"].fillna(0).to_numpy()


def reentry_table(adoptions, window_days, by):
    """Percent of adoptions where the same animal has a new intake within window_days.

    Only counts adoptions that happened at least window_days before the end of the data.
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
