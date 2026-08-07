"""UK-8 adversarial protocol v2: shared machinery for the registered attacks.

Builds the DERIVED CANDIDATE SPACE named in attacks/ATTACK-REGISTER-V2.md
(Part 4) by reflecting over the dimensions the paper's own pipeline varies,
reusing the paper's own count definitions, mappings, baselines, margins,
weighting and rate denominator as coded in code/02_clean.py, code/03_analysis.py
and code/03b_redteam.py.

Nothing here adjudicates. It produces outcome vectors and rank statistics.
"""
import itertools
import json
import os

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PROC = os.path.join(ROOT, "data", "processed")

SEED = 0

# ------------------------------------------------------------------ calendar
ALL_Q = [f"{y}Q{q}" for y in range(2016, 2027) for q in range(1, 5)]
BASE_Q = ["2019Q1", "2019Q2", "2019Q3", "2019Q4"]
PRE_Q = [f"{y}Q{q}" for y in range(2016, 2020) for q in range(1, 5)]
EXCLUDE_SECTIONS = {"T", "U", "V", "O"}


def qindex(q):
    return (int(q[:4]) - 2016) * 4 + (int(q[-1]) - 1)


def qrange(start, end):
    return [q for q in ALL_Q if start <= q <= end]


# ------------------------------------------------------- registered dimensions
ARMS = ["early_action_pp", "late_action_pp", "no_additional_action_pp"]
COUNT_DEFS = {"official": "n_official", "broad": "n_all"}
MARGINS = {"all": None, "cvl_only": "n_cvl",
           "compulsory_only": "n_compulsory", "administration_only": "n_admin"}
BASELINES = ["flat2019", "seasonal2019", "avg2018_19", "avg2017_19",
             "lin_trend_drop", "lin_trend_maxexcess", "poisson_trend"]
WIN_STARTS = ["2021Q3", "2022Q2", "2022Q3"]
WIN_ENDS = ["2023Q4", "2024Q4", "2025Q4"]
WEIGHTINGS = ["unweighted", "exposure_weighted"]
DENOMINATORS = ["counts", "rates_per_active_company"]

# the paper's own mapping perturbation grid (code/03b_redteam.py section 5)
FOOD = {"C10-12": [10, 11, 12], "C10-11": [10, 11], "C10": [10]}
EXTR = {"B05-09": [5, 6, 7, 8, 9], "B05-08": [5, 6, 7, 8], "B06+B09": [6, 9]}
OTHM = {"C13-33 ex19": [x for x in range(13, 34) if x != 19],
        "C13-32 ex19": [x for x in range(13, 33) if x != 19]}
CROP = {"A01": None, "A01 ex 01.6/01.7": [16, 17]}
BASE_MAPPING = ("C10-12", "B05-09", "C13-33 ex19", "A01")

SECTORS = [
    "Manufacturing (coke and petrol)",
    "Gas, steam, electricity and AC supply",
    "Petrol and gas extraction, mining and quarrying",
    "Manufacturing (other)",
    "Manufacturing (food)",
    "Crop and animal production",
    "Forestry and fishing",
]

# the paper's own compulsory-margin restriction (code/03_analysis.py: the
# procedure was suppressed by CIGA and only settles from 2023Q1)
COMPULSORY_FIRST_Q = "2023Q1"


# ------------------------------------------------------------------- loading
def load():
    d = {}
    d["gp"] = pd.read_csv(os.path.join(PROC, "insolvency_group_quarter.csv"))
    d["chart"] = pd.read_csv(os.path.join(PROC, "cbes_chart44_sectoral.csv"))
    d["act"] = pd.read_csv(os.path.join(PROC, "active_companies_division_year.csv"))
    d["sec"] = pd.read_csv(os.path.join(PROC, "insolvency_section_quarter.csv"))
    d["inten"] = pd.read_csv(os.path.join(PROC, "energy_intensity_section.csv"))
    with open(os.path.join(PROC, "v2_chart44_classes.json")) as fh:
        d["classes"] = json.load(fh)
    return d


# ------------------------------------------------- exact Spearman null tables
_NULL = {}


def null_dist(n):
    if n not in _NULL:
        base = np.arange(n, dtype=float)
        rows = np.array(list(itertools.permutations(range(n))), dtype=float)
        bc = base - base.mean()
        rc = rows - rows.mean(axis=1, keepdims=True)
        _NULL[n] = ((rc * bc).sum(axis=1)
                    / np.sqrt((rc ** 2).sum(axis=1) * (bc ** 2).sum()))
    return _NULL[n]


def exact_p(rho, n):
    """Exact two-sided permutation p for a Spearman rho on n distinct ranks."""
    if not np.isfinite(rho) or n < 3 or n > 8:
        return float("nan")
    nd = null_dist(n)
    return float((np.abs(nd) >= abs(rho) - 1e-12).mean())


def spearman(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    if len(x) < 3:
        return float("nan")
    r = stats.spearmanr(x, y).statistic
    return float(r)


def wcorr_ranks(x, y, w):
    """Weighted Pearson on ranks, exactly as code/03b_redteam.py::wcorr."""
    rx = stats.rankdata(x)
    ry = stats.rankdata(y)
    w = np.asarray(w, float)
    mx, my = np.average(rx, weights=w), np.average(ry, weights=w)
    cov = np.average((rx - mx) * (ry - my), weights=w)
    vx = np.average((rx - mx) ** 2, weights=w)
    vy = np.average((ry - my) ** 2, weights=w)
    if vx <= 0 or vy <= 0:
        return float("nan")
    return float(cov / np.sqrt(vx * vy))


# --------------------------------------------------------- mapped count panels
def division_panels(gp):
    """quarter x division count matrices for each count column, plus the
    crop-exclusion variant (division 1 net of 3-digit groups 016/017)."""
    g = gp[~gp["section"].isin(EXCLUDE_SECTIONS)].dropna(subset=["division"]).copy()
    g["division"] = g["division"].astype(int)
    g["group3"] = pd.to_numeric(g["group3"], errors="coerce")
    cols = ["n_official", "n_all", "n_cvl", "n_compulsory", "n_admin"]
    out = {}
    for c in cols:
        out[c] = (g.pivot_table(index="quarter", columns="division", values=c,
                                aggfunc="sum", fill_value=0)
                   .reindex(index=ALL_Q).fillna(0.0))
    crop = {}
    ge = g[~((g["division"] == 1) & (g["group3"].isin([16, 17])))]
    for c in cols:
        crop[c] = (ge[ge["division"] == 1].groupby("quarter")[c].sum()
                   .reindex(ALL_Q).fillna(0.0))
    return out, crop


def mapped_series(divpan, crop, mapping, col):
    """quarter x sector count matrix under one of the 36 mappings."""
    food, extr, othm, cropv = mapping
    P = divpan[col]

    def s(divs):
        have = [d for d in divs if d in P.columns]
        return P[have].sum(axis=1) if have else pd.Series(0.0, index=P.index)

    data = {
        "Manufacturing (coke and petrol)": s([19]),
        "Gas, steam, electricity and AC supply": s([35]),
        "Petrol and gas extraction, mining and quarrying": s(EXTR[extr]),
        "Manufacturing (other)": s(OTHM[othm]),
        "Manufacturing (food)": s(FOOD[food]),
        "Crop and animal production": (s([1]) if CROP[cropv] is None else crop[col]),
        "Forestry and fishing": s([2, 3]),
    }
    return pd.DataFrame(data).reindex(columns=SECTORS)


def active_by_sector(act, mapping):
    food, extr, othm, cropv = mapping
    piv = act.pivot_table(index="year", columns="division",
                          values="active_companies", aggfunc="sum")

    def s(divs):
        have = [d for d in divs if d in piv.columns]
        return piv[have].sum(axis=1)

    return pd.DataFrame({
        "Manufacturing (coke and petrol)": s([19]),
        "Gas, steam, electricity and AC supply": s([35]),
        "Petrol and gas extraction, mining and quarrying": s(EXTR[extr]),
        "Manufacturing (other)": s(OTHM[othm]),
        "Manufacturing (food)": s(FOOD[food]),
        "Crop and animal production": s([1]),
        "Forestry and fishing": s([2, 3]),
    })


# ---------------------------------------------------------------- trend fits
def trend_fits(series):
    """Per-sector linear and Poisson log-linear fits on 2016Q1-2019Q4."""
    t = np.array([qindex(q) for q in PRE_Q], float)
    fits = {}
    for s in series.columns:
        y = series.loc[PRE_Q, s].to_numpy(float)
        b, a = np.polyfit(t, y, 1)
        try:
            pm = sm.GLM(y, sm.add_constant(t),
                        family=sm.families.Poisson()).fit()
            pa, pb = float(pm.params[0]), float(pm.params[1])
        except Exception:
            pa, pb = float("nan"), float("nan")
        fits[s] = (float(a), float(b), pa, pb)
    return fits


# ------------------------------------------- fast numpy view of a count panel
QPOS = {q: i for i, q in enumerate(ALL_Q)}


class Panel:
    """Numpy view of one quarter x sector count matrix plus its baseline fits."""

    def __init__(self, series):
        self.A = series.reindex(index=ALL_Q, columns=SECTORS).fillna(0.0).to_numpy(float)
        self.mean19 = self.A[[QPOS[q] for q in BASE_Q]].mean(axis=0)
        self.q19 = {q[-2:]: self.A[QPOS[q]] for q in BASE_Q}
        qs = [f"{y}Q{i}" for y in (2018, 2019) for i in range(1, 5)]
        self.mean1819 = self.A[[QPOS[q] for q in qs]].mean(axis=0)
        qs = [f"{y}Q{i}" for y in (2017, 2018, 2019) for i in range(1, 5)]
        self.mean1719 = self.A[[QPOS[q] for q in qs]].mean(axis=0)
        t = np.array([qindex(q) for q in PRE_Q], float)
        idx = [QPOS[q] for q in PRE_Q]
        self.lin_a = np.zeros(len(SECTORS))
        self.lin_b = np.zeros(len(SECTORS))
        self.poi_a = np.full(len(SECTORS), np.nan)
        self.poi_b = np.full(len(SECTORS), np.nan)
        for j in range(len(SECTORS)):
            y = self.A[idx, j]
            b, a = np.polyfit(t, y, 1)
            self.lin_a[j], self.lin_b[j] = a, b
            try:
                pm = sm.GLM(y, sm.add_constant(t),
                            family=sm.families.Poisson()).fit()
                self.poi_a[j], self.poi_b[j] = float(pm.params[0]), float(pm.params[1])
            except Exception:
                pass

    def window_actual(self, widx):
        return self.A[widx].sum(axis=0)

    def expected_vec(self, window, widx, baseline, act19=None, actw=None):
        n = len(window)
        if baseline == "flat2019":
            if act19 is not None:
                with np.errstate(divide="ignore", invalid="ignore"):
                    rate = self.A[[QPOS[q] for q in BASE_Q]].sum(axis=0) / act19
                return np.array([(rate * actw).sum(axis=0)]).ravel()
            return self.mean19 * n
        if baseline == "seasonal2019":
            out = np.zeros(len(SECTORS))
            for q in window:
                out += self.q19[q[-2:]]
            return out
        if baseline == "avg2018_19":
            return self.mean1819 * n
        if baseline == "avg2017_19":
            return self.mean1719 * n
        tw = np.array([qindex(q) for q in window], float)
        if baseline in ("lin_trend_drop", "lin_trend_maxexcess"):
            return (self.lin_a[None, :] + tw[:, None] * self.lin_b[None, :]).sum(axis=0)
        if baseline == "poisson_trend":
            return np.exp(self.poi_a[None, :] + tw[:, None] * self.poi_b[None, :]).sum(axis=0)
        raise ValueError(baseline)


def pct_excess_vec(panel, window, widx, baseline, act19=None, actw=None):
    e = panel.expected_vec(window, widx, baseline, act19, actw)
    a = panel.window_actual(widx)
    with np.errstate(divide="ignore", invalid="ignore"):
        pct = 100.0 * (a - e) / e
    keep = np.isfinite(e) & (e > 0) & np.isfinite(pct)
    if baseline == "lin_trend_maxexcess" and keep.any() and not keep.all():
        pct = np.where(keep, pct, pct[keep].max() + 1e6)
        keep = np.ones_like(keep)
    return pct, keep


def fast_spearman(xr, y):
    yr = stats.rankdata(y)
    xc = xr - xr.mean()
    yc = yr - yr.mean()
    d = np.sqrt((xc ** 2).sum() * (yc ** 2).sum())
    return float("nan") if d <= 0 else float((xc * yc).sum() / d)


def fast_wcorr(xr, y, w):
    yr = stats.rankdata(y)
    mx, my = np.average(xr, weights=w), np.average(yr, weights=w)
    cov = np.average((xr - mx) * (yr - my), weights=w)
    vx = np.average((xr - mx) ** 2, weights=w)
    vy = np.average((yr - my) ** 2, weights=w)
    return float("nan") if vx <= 0 or vy <= 0 else float(cov / np.sqrt(vx * vy))


# ------------------------------------------------------------ expected counts
def expected(series, fits, sector, window, baseline, active=None):
    y = series[sector]
    n = len(window)
    if baseline == "flat2019":
        if active is not None:
            a19 = float(active.loc[2019, sector])
            if a19 <= 0:
                return float("nan")
            rate = float(y.loc[BASE_Q].sum()) / a19
            return float(sum(rate * float(active.loc[int(q[:4]), sector]) / 4.0
                             for q in window))
        return float(y.loc[BASE_Q].mean()) * n
    if baseline == "seasonal2019":
        q19 = {q[-2:]: float(y.loc[q]) for q in BASE_Q}
        return float(sum(q19[q[-2:]] for q in window))
    if baseline == "avg2018_19":
        qs = [f"{yy}Q{i}" for yy in (2018, 2019) for i in range(1, 5)]
        return float(y.loc[qs].mean()) * n
    if baseline == "avg2017_19":
        qs = [f"{yy}Q{i}" for yy in (2017, 2018, 2019) for i in range(1, 5)]
        return float(y.loc[qs].mean()) * n
    a, b, pa, pb = fits[sector]
    tw = np.array([qindex(q) for q in window], float)
    if baseline in ("lin_trend_drop", "lin_trend_maxexcess"):
        return float((a + b * tw).sum())
    if baseline == "poisson_trend":
        if not np.isfinite(pa):
            return float("nan")
        return float(np.exp(pa + pb * tw).sum())
    raise ValueError(baseline)


def outcome_vector(series, fits, window, baseline, active=None):
    """% excess by sector; degenerate sectors handled as the pipeline does."""
    exp, act = {}, {}
    for s in SECTORS:
        e = expected(series, fits, s, window, baseline, active)
        exp[s] = e
        act[s] = float(series.loc[window, s].sum())
    pct, keep = {}, []
    for s in SECTORS:
        e = exp[s]
        if not np.isfinite(e) or e <= 0:
            continue
        pct[s] = 100.0 * (act[s] - e) / e
        keep.append(s)
    if baseline == "lin_trend_maxexcess" and len(keep) < len(SECTORS):
        if not keep:
            return {}, []
        mx = max(pct.values()) + 1e6
        for s in SECTORS:
            if s not in pct:
                pct[s] = mx
        keep = list(SECTORS)
    return pct, keep


# ------------------------------------------------------------------ the grid
def build_grid(data, verbose=True, subsets=None):
    """Enumerate the derived candidate space and return a tidy DataFrame.

    `subsets` optionally adds, for each cell, the rho restricted to a named
    subset of sectors (used by A2 for the printed risk-channel classes).
    """
    divpan, crop = division_panels(data["gp"])
    chart = data["chart"].set_index("cbes_sector").reindex(SECTORS)
    pred = {arm: chart[arm].to_numpy(float) for arm in ARMS}
    wts = chart["exposure_share_pct"].to_numpy(float)
    sub_idx = {}
    if subsets:
        for name, secs in subsets.items():
            sub_idx[name] = np.array([SECTORS.index(s) for s in secs])
    rows = []
    nominal = 0
    for mapping in itertools.product(FOOD, EXTR, OTHM, CROP):
        act_s = active_by_sector(data["act"], mapping).reindex(columns=SECTORS)
        act19 = act_s.loc[2019].to_numpy(float)
        max_act_year = int(act_s.index.max())
        cache = {}
        for cdef, ccol in COUNT_DEFS.items():
            for margin, mcol in MARGINS.items():
                col = ccol if margin == "all" else mcol
                defined_margin = (margin == "all") or (cdef == "official")
                if col not in cache:
                    cache[col] = Panel(mapped_series(divpan, crop, mapping, col))
                panel = cache[col]
                for ws, we in itertools.product(WIN_STARTS, WIN_ENDS):
                    win = qrange(ws, we)
                    if margin == "compulsory_only":
                        win = [q for q in win if q >= COMPULSORY_FIRST_Q]
                    widx = [QPOS[q] for q in win]
                    for baseline in BASELINES:
                        for den in DENOMINATORS:
                            nominal += len(ARMS) * len(WEIGHTINGS)
                            defined = defined_margin and len(win) >= 4
                            if den == "rates_per_active_company":
                                # the ONS denominator exists only for 2016-2024
                                # and only the flat-2019 rate is constructed by
                                # the paper's own pipeline
                                defined = (defined and baseline == "flat2019"
                                           and int(we[:4]) <= max_act_year)
                            if not defined:
                                continue
                            if den == "rates_per_active_company":
                                # 2026-08-07 envelope-check fix: pass the
                                # quarter x sector exposure MATRIX, as
                                # Panel.expected_vec is written to consume.
                                # The previous .sum(axis=0) collapsed the
                                # sector dimension, so expected became the
                                # all-sector aggregate broadcast over every
                                # sector; 03b_redteam.py section 6 (Table 6)
                                # is and was correct, the grid's rates cells
                                # were not. See attacks/ENVELOPE-CHECK.md.
                                actw = np.array([act_s.loc[int(q[:4])].to_numpy(float)
                                                 for q in win]) / 4.0
                                pct, keep = pct_excess_vec(panel, win, widx,
                                                           baseline, act19, actw)
                            else:
                                pct, keep = pct_excess_vec(panel, win, widx, baseline)
                            if keep.sum() < 3:
                                continue
                            y = pct[keep]
                            w = wts[keep]
                            base = dict(food=mapping[0], extraction=mapping[1],
                                        other_manuf=mapping[2], crop=mapping[3],
                                        count_def=cdef, margin=margin,
                                        win_start=ws, win_end=we,
                                        baseline=baseline, denominator=den)
                            for arm in ARMS:
                                xr = stats.rankdata(pred[arm][keep])
                                for wt in WEIGHTINGS:
                                    r = (fast_spearman(xr, y) if wt == "unweighted"
                                         else fast_wcorr(xr, y, w))
                                    if not np.isfinite(r):
                                        continue
                                    rec = dict(base, arm=arm, weighting=wt,
                                               n=int(keep.sum()), rho=r)
                                    for name, ix in sub_idx.items():
                                        sel = ix[keep[ix]]
                                        if len(sel) >= 3:
                                            rec[f"rho_{name}"] = fast_spearman(
                                                stats.rankdata(pred[arm][sel]),
                                                pct[sel])
                                        elif len(sel) == 2:
                                            rec[f"rho_{name}"] = float(
                                                np.sign((pred[arm][sel[1]] - pred[arm][sel[0]])
                                                        * (pct[sel[1]] - pct[sel[0]])))
                                        else:
                                            rec[f"rho_{name}"] = float("nan")
                                    rows.append(rec)
    g = pd.DataFrame(rows)
    g["exact_p"] = [exact_p(r, n) for r, n in zip(g["rho"], g["n"])]
    if verbose:
        print(f"derived grid: {nominal:,} nominal cells, {len(g):,} defined "
              f"(rho computable), {nominal - len(g):,} undefined")
    return g, nominal


HEADLINE = dict(food="C10-12", extraction="B05-09", other_manuf="C13-33 ex19",
                crop="A01", count_def="official", margin="all",
                win_start="2021Q3", win_end="2024Q4", baseline="flat2019",
                denominator="counts", weighting="unweighted")


def headline_row(grid, arm):
    q = grid
    for k, v in HEADLINE.items():
        q = q[q[k] == v]
    q = q[q["arm"] == arm]
    return q
