"""UK-22 (E2) The Zombie Queue - shared helpers.

Deterministic, no network, no wall-clock dependence. SEED=0 everywhere.
The register snapshot date (2026-07-17) is the fixed "as at" date used for every
age and duration calculation, so reruns reproduce byte-identically.
"""
from __future__ import annotations

import os
import re

import numpy as np
import pandas as pd

SEED = 0
AS_AT = pd.Timestamp("2026-07-17")  # TEC current-register snapshot date

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.abspath(os.path.join(HERE, ".."))
RAW = os.path.join(WS, "data", "raw")
PROC = os.path.join(WS, "data", "processed")
RESULTS = os.path.join(WS, "results")
SHARED = os.path.abspath(
    os.path.join(WS, "..", "_shared-infrastructure", "data", "processed")
)
CH_PARQUET = os.path.join(SHARED, "companies_basic.parquet")
GAZETTE_PARQUET = os.path.join(SHARED, "gazette_events_linked.parquet")
ACCOUNTS_PARQUET = os.path.join(SHARED, "accounts_may2026.parquet")

for _d in (PROC, RESULTS):
    os.makedirs(_d, exist_ok=True)

# TEC snapshots on disk, oldest first. The last file is the current register.
TEC_SNAPSHOTS = [
    ("2023-02-14", "tec_snapshot_2023-02-14.csv"),
    ("2023-12-08", "tec_snapshot_2023-12-08.csv"),
    ("2024-06-01", "tec_snapshot_2024-06-01.csv"),
    ("2024-10-02", "tec_snapshot_2024-10-02.csv"),
    ("2024-12-25", "tec_snapshot_2024-12-25.csv"),
    ("2025-07-24", "tec_snapshot_2025-07-24.csv"),
    ("2026-07-17", "tec-register-17-july-2026.csv"),
]

REPD_VINTAGES = [
    ("2021-09", "repd-september-2021.csv"),
    ("2025-Q3", "REPD_Publication_Q3_2025.csv"),
    ("2026-Q1", "REPD_publication_Q1_2026.csv"),
]

# ---------------------------------------------------------------------------
# Name normalisation (identical rule to code/00_stage0.py so Stage-0 numbers
# reconcile). Conservative exact-normalised join: a LOWER bound on match rate.
# ---------------------------------------------------------------------------
_SUFFIX = {
    "LTD": "LIMITED", "LIMITED": "LIMITED", "PLC": "PLC", "LLP": "LLP",
    "LLC": "LLC", "CIC": "CIC", "LP": "LP",
}


def norm_series(s: pd.Series) -> pd.Series:
    t = s.astype("string").str.upper()
    t = t.str.replace("&", " AND ", regex=False)
    t = t.str.replace(r"[^A-Z0-9 ]+", " ", regex=True)
    t = t.str.replace(r"\s+", " ", regex=True).str.strip()
    for a, b in _SUFFIX.items():
        t = t.str.replace(rf"\b{a}\b", b, regex=True)
    t = t.str.replace(r"\s+", " ", regex=True).str.strip()
    return t.replace({"": pd.NA, "NAN": pd.NA})


def addr_key(df: pd.DataFrame) -> pd.Series:
    a1 = (df["address_line1"].astype("string").str.upper()
          .str.replace(r"[^A-Z0-9 ]+", " ", regex=True)
          .str.replace(r"\s+", " ", regex=True).str.strip())
    pc = (df["postcode"].astype("string").str.upper()
          .str.replace(" ", "", regex=False))
    k = a1 + "|" + pc
    return k.where(a1.notna() & pc.notna() & (a1 != "") & (pc != ""), pd.NA)


# ---------------------------------------------------------------------------
# Balance-sheet substance taxonomy (Companies House accounts_category).
# Tier A "no substance"  : the company has filed nothing, or has filed dormant
#                          accounts (by statute, no significant accounting
#                          transaction in the period).
# Tier B "minimal"       : micro-entity / total-exemption-small filings. The
#                          micro-entity thresholds are turnover <= GBP 632k,
#                          balance-sheet total <= GBP 316k, <= 10 employees.
# Tier C "substantive"   : full, small, medium, group, subsidiary-guarantee and
#                          total-exemption-full filings.
# THIN = Tier A + Tier B.
# ---------------------------------------------------------------------------
TIER_A = {"NO ACCOUNTS FILED", "DORMANT"}
TIER_B = {"MICRO ENTITY", "TOTAL EXEMPTION SMALL"}
THIN = TIER_A | TIER_B
# Accounts categories that evidence a capitalised or group-embedded filer.
BIG_ACCOUNTS = {"FULL", "GROUP", "MEDIUM", "AUDITED ABRIDGED"}


def substance_tier(cat: pd.Series) -> pd.Series:
    out = pd.Series("C_substantive", index=cat.index, dtype="object")
    out[cat.isin(TIER_B)] = "B_minimal"
    out[cat.isin(TIER_A)] = "A_none"
    out[cat.isna()] = "Z_unmatched"
    return out


def wilson(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    """Wilson score interval for a binomial proportion."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def cluster_bootstrap_share(values: np.ndarray, flags: np.ndarray,
                            clusters: np.ndarray, n_rep: int = 2000,
                            seed: int = SEED) -> tuple[float, float, float]:
    """Capacity-weighted share, resampled by developer cluster.

    Returns (mean, p2.5, p97.5) of the bootstrap distribution. Clustering on the
    developer is the right unit: one entity can hold many queue positions, so
    project-level resampling would understate the concentration risk.
    """
    rng = np.random.default_rng(seed)
    uniq, inv = np.unique(clusters, return_inverse=True)
    order = np.argsort(inv, kind="stable")
    inv_s = inv[order]
    v_s = values[order]
    f_s = flags[order]
    starts = np.searchsorted(inv_s, np.arange(len(uniq)), side="left")
    ends = np.searchsorted(inv_s, np.arange(len(uniq)), side="right")
    num = np.array([f_s[a:b].astype(float).dot(v_s[a:b]) for a, b in zip(starts, ends)])
    den = np.array([v_s[a:b].sum() for a, b in zip(starts, ends)])
    n = len(uniq)
    draws = rng.integers(0, n, size=(n_rep, n))
    bn = num[draws].sum(axis=1)
    bd = den[draws].sum(axis=1)
    sh = np.where(bd > 0, bn / bd, np.nan)
    return (float(np.nanmean(sh)), float(np.nanpercentile(sh, 2.5)),
            float(np.nanpercentile(sh, 97.5)))


def parse_uk_date(s: pd.Series) -> pd.Series:
    return pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")


def jprint(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)
