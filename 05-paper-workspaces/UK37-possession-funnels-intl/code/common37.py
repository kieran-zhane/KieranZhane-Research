"""Shared loaders and helpers for the UK-37 G1/G2 pipeline.

Everything here is deterministic (SEED=0) and reads only files already on
disk under data/raw/ or the shared and UK-16 workspaces. All inference
helpers (Poisson exact, Wilson, Poisson-ratio) are closed-form.
"""

import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

SEED = 0

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl")
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
RESULTS = WS / "results"
SHARED = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
              "Summer 2026 Research/05-paper-workspaces/_shared-credit-data")
FREDDIE_PARTS = SHARED / "data" / "processed" / "freddie_sample_parts"
UK16 = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
            "Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions")

sys.path.insert(0, str(UK16 / "code"))


def sha16(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


# ---------------------------------------------------------------- CBI Ireland
CBI_LBL = {
    "arrears_total": "Arrears: Total mortgage accounts in arrears",
    "arrears_le90": "Arrears: Total mortgage accounts in arrears - up to 90 days",
    "arrears_91_180": "Arrears: Total mortgage accounts in arrears - 91 to 180 days",
    "arrears_181_365": "Arrears: Total mortgage accounts in arrears - 181 to 365 days",
    "arrears_365_730": "Arrears: Total mortgage accounts in arrears - 365 to 730 days (1 to 2 YRS)",
    "arrears_gt180": "Arrears: Total mortgage accounts in arrears - over 180 days",
    "arrears_gt720_old": "Arrears: Total mortgage accounts in arrears - over 720 days (2 YRS)",
    "arrears_2_5": "Arrears: Total mortgage accounts in arrears - 2 to 5 yrs",
    "arrears_5_10": "Arrears: Total mortgage accounts in arrears - 5 to 10 yrs",
    "arrears_gt10": "Arrears: Total mortgage accounts in arrears - over 10 yrs",
    "legal_in_progress": "Legal Proceedings In Progress",
    "repo_begin": "Repossessions: Residential properties in possession at beginning of quarter",
    "repo_end": "Repossessions: Residential properties in possession at end of quarter",
    "repo_on_order": "Repossessions: properties repossessed on foot of an order",
    "repo_voluntary": "Repossessions: properties voluntarily surrendered/abandoned",
    "repo_disposed": "Repossessions: properties disposed",
    "outstanding": "Outstanding Mortgages: Total mortgage loan accounts outstanding",
}


def load_cbi() -> pd.DataFrame:
    cbi = pd.read_csv(RAW / "moa-open-data.csv", encoding="cp1252")
    cbi.columns = [c.strip() for c in cbi.columns]
    cbi["date"] = pd.to_datetime(cbi["Reporting Date"], dayfirst=True)
    cbi["quarter"] = cbi["date"].dt.to_period("Q").astype(str)

    def _num(col):
        return pd.to_numeric(col.astype(str).str.replace(",", "", regex=False)
                             .str.strip(), errors="coerce")

    cbi["n_accounts"] = _num(cbi["Number of Accounts"])
    return cbi


def cbi_series(cbi: pd.DataFrame, row_label: str,
               formats=("PDH", "BTL")) -> pd.Series:
    """Sum of Number-of-Accounts across Banks+Non-Banks and given formats."""
    m = (cbi["Row"] == row_label) & (cbi["Format"].isin(formats)) \
        & cbi["n_accounts"].notna()
    return cbi[m].groupby("quarter")["n_accounts"].sum(min_count=1)


def cbi_stocks(cbi: pd.DataFrame, formats=("PDH", "BTL")) -> pd.DataFrame:
    """Quarterly severity stocks: gt90, gt180, gt720 (spliced), legal, total."""
    S = {k: cbi_series(cbi, v, formats) for k, v in CBI_LBL.items()}
    gt720_new = (S["arrears_2_5"].add(S["arrears_5_10"], fill_value=np.nan)
                 .add(S["arrears_gt10"], fill_value=np.nan))
    gt720 = pd.concat([S["arrears_gt720_old"].dropna(),
                       gt720_new.dropna()]).sort_index()
    gt720 = gt720[~gt720.index.duplicated(keep="first")]
    gt180_new = (S["arrears_181_365"].add(S["arrears_365_730"], fill_value=np.nan)
                 .add(gt720, fill_value=np.nan))
    gt180 = pd.concat([S["arrears_gt180"].dropna(),
                       gt180_new.dropna()]).sort_index()
    gt180 = gt180[~gt180.index.duplicated(keep="first")]
    out = pd.DataFrame({
        "arrears_total": S["arrears_total"],
        "gt90": (S["arrears_total"] - S["arrears_le90"]),
        "gt180": gt180,
        "gt720": gt720,
        "legal_in_progress": S["legal_in_progress"],
        "outstanding": S["outstanding"],
    })
    return out


def cbi_repo_flows(cbi: pd.DataFrame, formats=("PDH", "BTL")) -> pd.DataFrame:
    S = {k: cbi_series(cbi, CBI_LBL[k], formats)
         for k in ["repo_begin", "repo_end", "repo_on_order",
                   "repo_voluntary", "repo_disposed"]}
    return pd.DataFrame(S)


# ------------------------------------------------------------------ inference
def poisson_ci(k: float, level=0.95):
    """Exact (Garwood) two-sided CI for a Poisson count."""
    a = 1.0 - level
    lo = 0.0 if k == 0 else stats.chi2.ppf(a / 2, 2 * k) / 2
    hi = stats.chi2.ppf(1 - a / 2, 2 * (k + 1)) / 2
    return float(lo), float(hi)


def wilson(k: float, n: float, level=0.95):
    """Wilson score interval for a binomial proportion."""
    if n == 0:
        return float("nan"), float("nan")
    z = stats.norm.ppf(1 - (1 - level) / 2)
    p = k / n
    den = 1 + z * z / n
    ctr = (p + z * z / (2 * n)) / den
    hw = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return float(ctr - hw), float(ctr + hw)


def poisson_rate_ratio_ci(k1: float, e1: float, k2: float, e2: float,
                          level=0.95):
    """CI for (k1/e1)/(k2/e2) via the conditional-binomial (Wilson) method.

    Conditional on k1+k2, k1 ~ Binomial(k1+k2, p) with
    p = lam1*e1/(lam1*e1+lam2*e2). Invert a Wilson interval on p.
    """
    n = k1 + k2
    lo_p, hi_p = wilson(k1, n, level)
    ratio = (k1 / e1) / (k2 / e2) if k2 > 0 else float("inf")
    lo = (lo_p / (1 - lo_p)) * (e2 / e1) if lo_p < 1 else float("inf")
    hi = (hi_p / (1 - hi_p)) * (e2 / e1) if hi_p < 1 else float("inf")
    return float(ratio), float(lo), float(hi)


# ------------------------------------------------------------------- Freddie
# Judicial-foreclosure states per Ghent and Kudlyak (2011, RFS 24(9)),
# Table 1; the statutory pins live in 03_us_classification.py.
JUDICIAL = {"CT", "DE", "FL", "IL", "IN", "IA", "KS", "KY", "LA", "ME",
            "NJ", "NM", "NY", "ND", "OH", "OK", "PA", "SC", "SD", "VT", "WI"}
AMBIGUOUS = {"HI", "MA", "MD", "NE", "RI"}
TERRITORY = {"PR", "VI", "GU"}

FREDDIE_COLS = ["property_state", "ever_d180", "terminal_zb",
                "default_period", "last_reporting", "first_reporting",
                "orig_year"]


def load_freddie(columns=None) -> pd.DataFrame:
    parts = sorted(FREDDIE_PARTS.glob("*.parquet"))
    cols = columns or FREDDIE_COLS
    fr = pd.concat([pd.read_parquet(p, columns=cols) for p in parts],
                   ignore_index=True)
    return fr


def regime_of(st: str) -> str:
    if st in JUDICIAL:
        return "judicial"
    if st in AMBIGUOUS:
        return "ambiguous"
    if st in TERRITORY:
        return "territory"
    return "non_judicial"


def months_between(a, b):
    """Whole months from yyyymm integer a to yyyymm integer b."""
    return (b // 100 * 12 + b % 100) - (a // 100 * 12 + a % 100)
