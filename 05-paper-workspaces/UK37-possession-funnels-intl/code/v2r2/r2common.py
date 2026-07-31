"""UK-37 adversarial protocol v2, ROUND TWO: shared machinery for the five
registered attacks in attacks/ATTACK-REGISTER-R2.md.

ANALYST code. SEED=0, deterministic, no network, no new downloads.

The register fixes one shared estimand for all five attacks:

  A_b,y = arrears cases on book b in year y (headline denominator: accounts in
          arrears of at least 1.5 per cent of balance), on the SAME quarter
          convention the headline uses, which is the four-quarter mean
  P_b,y = new possessions on book b during year y, summed over four quarters
  I_b,y = P_b,y / A_b,y
  C_b   = I_b,base / I_b,term
  rho   = C_R / C_N

  base = 2009, term = latest complete calendar year (2025; verified in
  panel_meta()).

Every attack calls the SAME estimand functions on the SAME panel object, so a
synthetic positive-control panel can be passed to an attack unchanged.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

SEED = 0
NB = 2000

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(CODE / "v2"))
import v2common as V                                             # noqa: E402

ATTACKS = WS / "attacks"
INTER = ATTACKS / "v2r2_intermediate"
INTER.mkdir(parents=True, exist_ok=True)

BOOKS = ("regulated", "non_regulated")
SECTION = {"regulated": "A", "non_regulated": "B"}
BAND_ITEMS = [21, 22, 23, 24, 25]
BAND_LO = {21: 1.5, 22: 2.5, 23: 5.0, 24: 7.5, 25: 10.0}

BASE_YEAR = 2009
SURVIVES, WEAKENED, OVERTURNED = "SURVIVES", "WEAKENED", "OVERTURNED"


# ------------------------------------------------------------------ logging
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


# ------------------------------------------------------------- panel build
def mlar_panel(sheet="1.7"):
    """Two-book quarterly panel from one MLAR arrears-in-detail sheet.

    Columns are the published items, resolved by the verified label map in
    v2common.MLARSheet (which raises rather than mis-keys on layout drift).
    """
    t = V.mlar(sheet)
    out = {}
    for book, sec in SECTION.items():
        d = pd.DataFrame(index=pd.Index(t.q, name="quarter"))
        d["poss29"] = t.item(sec, 29)
        d["poss30"] = t.item(sec, 30)
        d["poss_stock31"] = t.item(sec, 31)
        d["new1"] = t.item(sec, 1)
        d["arrears5"] = t.item(sec, 5)
        d["perf12"] = t.item(sec, 12)
        d["accounts35"] = t.item(sec, 35)
        d["balances36"] = t.item(sec, 36)
        for it in BAND_ITEMS:
            d[f"b{it}"] = t.band_counts(sec, it)
        d["b26_in_possession"] = t.band_counts(sec, 26)
        finish_panel(d)
        out[book] = d
    return out


def finish_panel(d):
    """Derived denominator bases. Called on real and synthetic frames alike."""
    d["depth1.5"] = d[[f"b{it}" for it in BAND_ITEMS]].sum(axis=1)
    d["depth2.5"] = d[["b22", "b23", "b24", "b25"]].sum(axis=1)
    d["depth5"] = d[["b23", "b24", "b25"]].sum(axis=1)
    d["depth7.5"] = d[["b24", "b25"]].sum(axis=1)
    d["depth10"] = d["b25"]
    d["item5"] = d["arrears5"]
    return d


DEPTHS = ["item5", "depth1.5", "depth5", "depth7.5", "depth10", "accounts35"]
CONVS = ["Q1", "Q2", "Q3", "Q4", "mean4Q", "prevQ4"]
NUMS = ["poss29", "poss30"]


def conv_quarters(year, conv):
    if conv == "prevQ4":
        return [f"{year - 1}Q4"]
    if conv == "mean4Q":
        return [f"{year}Q{n}" for n in (1, 2, 3, 4)]
    return [f"{year}{conv}"]


def book_year(d, year, depth="item5", conv="mean4Q", num="poss29",
              drop=frozenset()):
    """(P, A) for one book-year under one cut. None if not fully observed.

    P: possessions summed over the calendar year's included quarters and
       annualised by 4/n so that dropping a quarter cannot change the units.
    A: mean of the denominator over the quarters the convention names.
    """
    yq = [f"{year}Q{n}" for n in (1, 2, 3, 4)]
    keep = [q for q in yq if q in d.index and q not in drop]
    if not keep:
        return None
    fl = d.loc[keep, num]
    if fl.isna().any():
        return None
    P = float(fl.sum()) * 4.0 / len(keep)
    dq = [q for q in conv_quarters(year, conv)
          if q in d.index and q not in drop]
    if not dq:
        return None
    den = d.loc[dq, depth]
    if den.isna().any():
        return None
    A = float(den.mean())
    if A <= 0:
        return None
    return {"P": P, "A": A, "n_q": len(keep), "n_den_q": len(dq)}


def intensity(d, year, **kw):
    v = book_year(d, year, **kw)
    return None if v is None else v["P"] / v["A"]


def compression(d, base, term, **kw):
    a, b = book_year(d, base, **kw), book_year(d, term, **kw)
    if a is None or b is None or b["P"] <= 0:
        return np.nan
    return (a["P"] / a["A"]) / (b["P"] / b["A"])


def rho_of(panel, base=BASE_YEAR, term=None, **kw):
    """rho = C_regulated / C_non_regulated under one cut."""
    term = term if term is not None else panel_meta(panel)["term"]
    cr = compression(panel["regulated"], base, term, **kw)
    cn = compression(panel["non_regulated"], base, term, **kw)
    if not np.isfinite(cr) or not np.isfinite(cn) or cn <= 0:
        return np.nan
    return cr / cn


def rho_cells(panel, base=BASE_YEAR, term=None, **kw):
    """rho plus the four (P, A) cells that produced it, for count printing."""
    term = term if term is not None else panel_meta(panel)["term"]
    c = {}
    for b in BOOKS:
        for lab, yr in (("base", base), ("term", term)):
            c[f"{b}_{lab}"] = book_year(panel[b], yr, **kw)
    if any(v is None for v in c.values()):
        return np.nan, c
    r = ((c["regulated_base"]["P"] / c["regulated_base"]["A"])
         / (c["regulated_term"]["P"] / c["regulated_term"]["A"])) / \
        ((c["non_regulated_base"]["P"] / c["non_regulated_base"]["A"])
         / (c["non_regulated_term"]["P"] / c["non_regulated_term"]["A"]))
    return float(r), c


def panel_meta(panel):
    """Observed complete years and the terminal year, read off the panel."""
    d = panel["regulated"]
    yrs = sorted({int(q[:4]) for q in d.index})
    full = []
    for y in yrs:
        yq = [f"{y}Q{n}" for n in (1, 2, 3, 4)]
        if all(q in d.index for q in yq) and \
           not any(pd.isna(panel[b].loc[yq, ["poss29", "arrears5"]]).any().any()
                   for b in BOOKS):
            full.append(y)
    return {"years_complete": full, "term": max(full),
            "quarters": list(d.index)}


# ------------------------------------------------------------- inference
def poisson_exact_ci(k, level=0.95):
    """Exact (Garwood) Poisson interval for an observed count k."""
    a = 1 - level
    lo = 0.0 if k == 0 else float(stats.chi2.ppf(a / 2, 2 * k) / 2)
    hi = float(stats.chi2.ppf(1 - a / 2, 2 * k + 2) / 2)
    return lo, hi


def rho_poisson_ci(cells, n_draws=NB, seed=SEED, level=0.95):
    """Poisson bootstrap interval for rho from the four (P, A) cells.

    Possession counts and arrears-case counts are both redrawn Poisson at
    their observed values, the convention the pipeline uses.
    """
    rng = np.random.default_rng(seed)
    keys = ["regulated_base", "regulated_term",
            "non_regulated_base", "non_regulated_term"]
    if any(cells.get(k) is None for k in keys):
        return np.nan, np.nan, np.nan
    P = {k: rng.poisson(max(cells[k]["P"], 0), n_draws).astype(float)
         for k in keys}
    A = {k: rng.poisson(max(cells[k]["A"], 0), n_draws).astype(float)
         for k in keys}
    with np.errstate(divide="ignore", invalid="ignore"):
        r = ((P[keys[0]] / A[keys[0]]) / (P[keys[1]] / A[keys[1]])) / \
            ((P[keys[2]] / A[keys[2]]) / (P[keys[3]] / A[keys[3]]))
    r = r[np.isfinite(r)]
    if len(r) == 0:
        return np.nan, np.nan, np.nan
    a = (1 - level) / 2
    return float(np.quantile(r, a)), float(np.quantile(r, 1 - a)), len(r)


def min_possession_count(cells):
    vals = [c["P"] for c in cells.values() if c is not None]
    return min(vals) if vals else np.nan


def verdict(rho, lo=None, hi=None, surv=2.20, over=1.50):
    """Mechanical read of the shared verdict scale.

    Register binding rule 2: where any cell in a reported ratio has fewer than
    50 possessions, an interval spanning the governing threshold forces the
    worse of the two adjacent verdicts. The caller supplies the interval only
    when that rule is in force.
    """
    if not np.isfinite(rho):
        return "UNDECIDABLE"
    v = SURVIVES if rho >= surv else (WEAKENED if rho >= over else OVERTURNED)
    if lo is not None and np.isfinite(lo) and np.isfinite(hi):
        if v == SURVIVES and lo < surv:
            v = WEAKENED
        if v == WEAKENED and lo < over:
            v = OVERTURNED
    return v


def worse(*vs):
    order = {SURVIVES: 2, WEAKENED: 1, OVERTURNED: 0, "UNDECIDABLE": 3}
    vs = [v for v in vs if v is not None]
    return min(vs, key=lambda v: order[v]) if vs else "UNDECIDABLE"


def hac_se(X, y, lags=4):
    """OLS with Newey-West standard errors; returns beta, se, resid."""
    XtXi = np.linalg.pinv(X.T @ X)
    beta = XtXi @ X.T @ y
    e = y - X @ beta
    n, k = X.shape
    S = (X * e[:, None]).T @ (X * e[:, None])
    for L in range(1, lags + 1):
        w = 1.0 - L / (lags + 1.0)
        G = (X[L:] * e[L:, None]).T @ (X[:-L] * e[:-L, None])
        S = S + w * (G + G.T)
    V_ = XtXi @ S @ XtXi * n / max(n - k, 1)
    return beta, np.sqrt(np.maximum(np.diag(V_), 0)), e


# --------------------------------------------------- synthetic panel builder
def synth_frame(quarters, arrears, poss, bands=None, accounts=None,
                new_cases=None):
    """Build a panel frame with the same columns the real loader produces.

    arrears, poss: arrays aligned to `quarters` (arrears = end-quarter stock,
    poss = new possessions in quarter). bands: optional (n, 5) array of band
    counts; if absent the five bands are filled proportionally so that
    depth1.5 equals the arrears stock.
    """
    n = len(quarters)
    d = pd.DataFrame(index=pd.Index(list(quarters), name="quarter"))
    d["poss29"] = np.asarray(poss, float)
    d["poss30"] = np.asarray(poss, float)
    d["poss_stock31"] = np.nan
    d["arrears5"] = np.asarray(arrears, float)
    d["new1"] = (np.asarray(new_cases, float) if new_cases is not None
                 else np.full(n, np.nan))
    d["perf12"] = np.nan
    d["accounts35"] = (np.asarray(accounts, float) if accounts is not None
                       else np.asarray(arrears, float) * 100.0)
    d["balances36"] = d["accounts35"] * 0.1
    if bands is None:
        w = np.array([0.40, 0.35, 0.12, 0.07, 0.06])
        bands = np.outer(np.asarray(arrears, float), w)
    bands = np.asarray(bands, float)
    for j, it in enumerate(BAND_ITEMS):
        d[f"b{it}"] = bands[:, j]
    d["b26_in_possession"] = 0.0
    finish_panel(d)
    return d


def qlabels(y0, y1):
    return [f"{y}Q{n}" for y in range(y0, y1 + 1) for n in (1, 2, 3, 4)]


def r2(x, n=3):
    return None if x is None or not np.isfinite(x) else round(float(x), n)
