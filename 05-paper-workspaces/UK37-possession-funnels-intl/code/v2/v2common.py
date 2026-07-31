"""UK-37 adversarial protocol v2: shared loaders for the registered attacks.

ANALYST code. Everything here reads files already on disk. SEED=0.
Nothing in this module chooses a specification; the attack scripts do that
from the register.
"""

import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl")
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
ATTACKS = WS / "attacks"
INTER = ATTACKS / "v2_intermediate"
SHARED = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
              "Summer 2026 Research/05-paper-workspaces/_shared-credit-data")
FREDDIE_PARTS = SHARED / "data" / "processed" / "freddie_sample_parts"
UK16 = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
            "Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions")
MLAR_XLSX = UK16 / "data" / "raw" / "mlar-statistics-detailed-long-run.xlsx"
MOJ_CSV = UK16 / "data" / "raw" / "CSVs" / "court CSV.csv"

INTER.mkdir(parents=True, exist_ok=True)


def sha16(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


# ============================================================== CBI (Ireland)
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

_CBI_CACHE = {}


def load_cbi() -> pd.DataFrame:
    if "cbi" in _CBI_CACHE:
        return _CBI_CACHE["cbi"]
    cbi = pd.read_csv(RAW / "moa-open-data.csv", encoding="cp1252")
    cbi.columns = [c.strip() for c in cbi.columns]
    cbi["date"] = pd.to_datetime(cbi["Reporting Date"], dayfirst=True)
    cbi["quarter"] = cbi["date"].dt.to_period("Q").astype(str)
    cbi["n_accounts"] = pd.to_numeric(
        cbi["Number of Accounts"].astype(str).str.replace(",", "", regex=False)
        .str.strip(), errors="coerce")
    _CBI_CACHE["cbi"] = cbi
    return cbi


def cbi_series(cbi, row_label, formats=("PDH", "BTL"),
               entities=("Banks", "Non-Banks"),
               obs_type="Number") -> pd.Series:
    """Sum of Number-of-Accounts over the requested Entity Group x Format cells.

    Observation Type is pinned (the register names 'Number'); rows whose
    Observation Type is a restructure/cooperation split are excluded.
    """
    m = ((cbi["Row"] == row_label) & (cbi["Format"].isin(formats))
         & (cbi["Entity Group"].isin(entities))
         & (cbi["Observation Type"] == obs_type) & cbi["n_accounts"].notna())
    return cbi[m].groupby("quarter")["n_accounts"].sum(min_count=1)


def cbi_stocks(cbi, formats=("PDH", "BTL"), entities=("Banks", "Non-Banks"),
               splice="spliced") -> pd.DataFrame:
    """Quarterly severity stocks.

    splice='spliced'  : over-720 = direct bucket to 2019Q2 then 2-5 + 5-10 + >10
    splice='broken'   : over-720 = direct bucket only (series ends 2019Q2)
    """
    S = {k: cbi_series(cbi, v, formats, entities) for k, v in CBI_LBL.items()}
    gt720_new = (S["arrears_2_5"].add(S["arrears_5_10"], fill_value=np.nan)
                 .add(S["arrears_gt10"], fill_value=np.nan))
    if splice == "spliced":
        gt720 = pd.concat([S["arrears_gt720_old"].dropna(),
                           gt720_new.dropna()]).sort_index()
        gt720 = gt720[~gt720.index.duplicated(keep="first")]
    elif splice == "broken":
        gt720 = S["arrears_gt720_old"].dropna()
    else:
        raise ValueError(splice)
    gt180_new = (S["arrears_181_365"].add(S["arrears_365_730"], fill_value=np.nan)
                 .add(gt720, fill_value=np.nan))
    gt180 = pd.concat([S["arrears_gt180"].dropna(), gt180_new.dropna()]).sort_index()
    gt180 = gt180[~gt180.index.duplicated(keep="first")]
    gt365 = S["arrears_365_730"].add(gt720, fill_value=np.nan)
    out = pd.DataFrame({
        "arrears_total": S["arrears_total"],
        "b91_180": S["arrears_91_180"],
        "gt90": (S["arrears_total"] - S["arrears_le90"]),
        "gt180": gt180,
        "gt365": gt365,
        "gt720": gt720,
        "gt10y": S["arrears_gt10"],
        "in_possession": S["repo_end"],
        "legal_in_progress": S["legal_in_progress"],
        "outstanding": S["outstanding"],
    })
    return out


# ================================================================= MLAR reader
_MLAR_FOOTNOTE = re.compile(r"^\s*\((?:[a-z]|r|p)\)\s*")
_MLAR_SECTION = re.compile(r"^\s*([ABC])(\s*\(cont\.\))?\s*$")

MLAR_EXPECT = {1: "number of loan accounts", 5: "number of loan accounts",
               21: "1.5 < 2.5", 22: "2.5 < 5.0", 23: "5.0 < 7.5",
               24: "7.5 < 10", 25: "10 % or more", 26: "in possession",
               27: "total", 29: "new possessions in quarter",
               30: "possession sales in quarter",
               31: "stocks of possessions at end quarter",
               35: "loan book: number of loan accounts",
               36: "loan book: balances outstanding"}

# item numbers, table 1.33: (section -> {'btl_balances': item, 'total_balances': item})
MLAR133_BAL = {"A": {"btl": 16, "total": 24},
               "B": {"btl": 13, "total": 16},
               "C": {"btl": 13, "total": 16}}


class MLARSheet:
    """Generic (section, item) -> quarterly series reader for an MLAR sheet.

    Same rigid A/B/C x numbered-item structure as UK-16's mlar.py, generalised
    to any of the arrears-in-detail sheets (1.4 unsecuritised, 1.6 securitised,
    1.7 unsecuritised and securitised) and to 1.33 (purpose of loan).
    """

    def __init__(self, sheet, path=MLAR_XLSX, expect=None):
        self.sheet = sheet
        t = pd.read_excel(path, sheet_name=sheet, header=None)
        self.raw = t
        years = t.iloc[11].ffill()
        quarters = t.iloc[12]
        qcols, qlabels = [], []
        for j in range(t.shape[1]):
            q = quarters.iloc[j]
            if isinstance(q, str) and q.strip().startswith("Q"):
                try:
                    qlabels.append(f"{int(years.iloc[j])}{q.strip()}")
                    qcols.append(j)
                except (TypeError, ValueError):
                    pass
        self.qcols, self.q = qcols, qlabels
        self.qi = {lab: k for k, lab in enumerate(qlabels)}
        self.rowmap, self.labels = {}, {}
        section = None
        for i in range(len(t)):
            v0 = t.iloc[i, 0]
            if isinstance(v0, str) and _MLAR_SECTION.match(v0):
                section = _MLAR_SECTION.match(v0).group(1)
                continue
            if section is None:
                continue
            try:
                item = int(float(str(v0)))
            except (TypeError, ValueError):
                continue
            if not 1 <= item <= 36:
                continue
            lab = t.iloc[i, 2]
            if not isinstance(lab, str):
                continue
            key = (section, item)
            if key in self.rowmap:
                continue
            self.rowmap[key] = i
            self.labels[key] = lab.strip()
        exp = expect if expect is not None else MLAR_EXPECT
        for s in "ABC":
            for it, txt in exp.items():
                if (s, it) not in self.rowmap:
                    raise RuntimeError(f"{sheet}: missing item {(s, it)}")
                got = self.labels[(s, it)].lower()
                if txt not in got:
                    raise RuntimeError(
                        f"{sheet} label drift at {(s, it)}: expected "
                        f"'{txt}' inside '{got}'")
        self._cache = {}

    def _row_values(self, i):
        vals = np.full(len(self.qcols), np.nan)
        for k, c in enumerate(self.qcols):
            v = self.raw.iloc[i, c]
            if isinstance(v, str):
                s = v.strip()
                if s in {"-", "..", ""}:
                    continue
                stripped = _MLAR_FOOTNOTE.sub("", s).replace(",", "")
                num = pd.to_numeric(stripped, errors="coerce")
                if pd.notna(num):
                    vals[k] = float(num)
            else:
                num = pd.to_numeric(v, errors="coerce")
                if pd.notna(num):
                    vals[k] = float(num)
        return vals

    def item(self, section, number):
        key = (section, number)
        if key not in self._cache:
            self._cache[key] = pd.Series(self._row_values(self.rowmap[key]),
                                         index=self.q, name=f"{section}{number}")
        return self._cache[key]

    def band_counts(self, section, band_item):
        """Arrears cases in a severity band, as a count of loan accounts."""
        return self.item(section, band_item) / 100.0 * self.item(section, 35)

    def year_sum(self, s, year, require_full=True):
        keys = [f"{year}Q{n}" for n in (1, 2, 3, 4) if f"{year}Q{n}" in self.qi]
        if require_full and len(keys) < 4:
            return np.nan
        v = s[keys]
        return np.nan if v.isna().any() else float(v.sum())

    def year_mean(self, s, year, require_full=True):
        keys = [f"{year}Q{n}" for n in (1, 2, 3, 4) if f"{year}Q{n}" in self.qi]
        if require_full and len(keys) < 4:
            return np.nan
        v = s[keys]
        return np.nan if v.isna().any() else float(v.mean())


_MLAR_CACHE = {}


def mlar(sheet="1.7"):
    if sheet not in _MLAR_CACHE:
        exp = None
        if sheet == "1.33":
            exp = {}
        _MLAR_CACHE[sheet] = MLARSheet(sheet, expect=exp)
    return _MLAR_CACHE[sheet]


# ================================================================ MoJ (E&W)
def moj_mortgage_repossessions() -> pd.Series:
    """Annual mortgage repossessions by county-court bailiff, England and Wales."""
    df = pd.read_csv(MOJ_CSV, low_memory=False)
    m = ((df["possession_type"] == "Mortgage")
         & (df["possession_action"] == "Repossessions"))
    return df[m].groupby("Year")["value"].sum()


# ================================================================== Freddie
JUDICIAL = {"CT", "DE", "FL", "IL", "IN", "IA", "KS", "KY", "LA", "ME",
            "NJ", "NM", "NY", "ND", "OH", "OK", "PA", "SC", "SD", "VT", "WI"}
AMBIGUOUS = {"HI", "MA", "MD", "NE", "RI"}
TERRITORY = {"PR", "VI", "GU"}

_FR_CACHE = {}


def load_freddie(columns=("property_state", "ever_d180", "terminal_zb",
                          "default_period", "last_reporting",
                          "loan_sequence_number")) -> pd.DataFrame:
    key = tuple(columns)
    if key in _FR_CACHE:
        return _FR_CACHE[key]
    parts = sorted(FREDDIE_PARTS.glob("*.parquet"))
    fr = pd.concat([pd.read_parquet(p, columns=list(columns)) for p in parts],
                   ignore_index=True)
    _FR_CACHE[key] = fr
    return fr


def months_between(a, b):
    """Whole months from yyyymm integer a to yyyymm integer b."""
    return (b // 100 * 12 + b % 100) - (a // 100 * 12 + a % 100)


def ym_to_quarter(ym):
    y = ym // 100
    q = (ym % 100 - 1) // 3 + 1
    return y * 10 + q


# ================================================================= inference
def poisson_bootstrap_ratio(num_a, den_a, num_b, den_b, n_draws=2000, seed=SEED,
                            level=0.95):
    """95 per cent Poisson bootstrap interval for (num_a/den_a)/(num_b/den_b).

    Numerator and denominator counts are both redrawn Poisson at their
    observed values, as registered.
    """
    rng = np.random.default_rng(seed)
    for v in (num_a, den_a, num_b, den_b):
        if not np.isfinite(v) or v < 0:
            return float("nan"), float("nan"), float("nan")
    na = rng.poisson(num_a, n_draws).astype(float)
    da = rng.poisson(den_a, n_draws).astype(float)
    nb = rng.poisson(num_b, n_draws).astype(float)
    db = rng.poisson(den_b, n_draws).astype(float)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = (na / da) / (nb / db)
    r = r[np.isfinite(r)]
    point = (num_a / den_a) / (num_b / den_b) if num_b > 0 and den_a > 0 else float("nan")
    if len(r) == 0:
        return point, float("nan"), float("nan")
    a = (1 - level) / 2
    return float(point), float(np.quantile(r, a)), float(np.quantile(r, 1 - a))


def poisson_bootstrap_rate(num, den, n_draws=2000, seed=SEED, level=0.95):
    rng = np.random.default_rng(seed)
    n = rng.poisson(num, n_draws).astype(float)
    d = rng.poisson(den, n_draws).astype(float)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = n / d
    r = r[np.isfinite(r)]
    a = (1 - level) / 2
    return (float(num / den), float(np.quantile(r, a)), float(np.quantile(r, 1 - a)))


def frac(cond_list):
    """Fraction True, ignoring None entries."""
    v = [c for c in cond_list if c is not None]
    return (sum(1 for c in v if c) / len(v)) if v else float("nan")


class Tee:
    def __init__(self, path):
        self.f = open(path, "w")

    def __call__(self, *a):
        s = " ".join(str(x) for x in a)
        print(s)
        self.f.write(s + "\n")
        self.f.flush()

    def close(self):
        self.f.close()
