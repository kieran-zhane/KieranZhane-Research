"""Constructions, cases and screening panel used by run_measurement.py."""

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(CODE / "v2r3"))
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import r2common as R                                             # noqa: E402
import meascore as M                                             # noqa: E402
import panels as P                                               # noqa: E402
import syn as S                                                  # noqa: E402
import atk_a as A                                                # noqa: E402

ATTACKS = WS / "attacks"
STRAT = WS.parent.parent / "00-strategy"


# ------------------------------------------------------------------- helpers
def flat_panel(spec, y0=2009, y1=2025, seed=0, noise=True):
    """Two-book panel with constant within-year stocks and flows, so that
    every published convention returns the same rho."""
    quarters = R.qlabels(y0, y1)
    rng = np.random.default_rng(seed)
    out = {}
    for b, (A0, i0, ratio) in spec.items():
        A_, P_ = [], []
        for q in quarters:
            y = int(q[:4])
            f = ratio ** ((y - y0) / (y1 - y0))
            A_.append(A0)
            P_.append(A0 * i0 * f / 4.0)
        P_ = np.array(P_, float)
        if noise:
            P_ = rng.poisson(P_).astype(float)
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = P_
        f_["den"] = np.array(A_, float)
        out[b] = f_
    return out


def geom_panel(rho_full, y0=2009, y1=2025, A0=200000.0, i0=0.05, seed=0):
    """Contrast spread uniformly in time: the ratio of the two books'
    intensities falls at a constant rate."""
    quarters = R.qlabels(y0, y1)
    rng = np.random.default_rng(seed)
    n = len(quarters)
    j = np.arange(n, dtype=float)
    g = np.log(rho_full) / (n - 1)
    out = {}
    for b, sgn in (("regulated", -1.0), ("non_regulated", 0.0)):
        i = i0 * np.exp(sgn * g * j)
        m = A0 * i / 4.0
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = rng.poisson(m).astype(float)
        f_["den"] = np.full(n, A0)
        out[b] = f_
    return out


def step_panel(step_from, step_to, size, y0=2009, y1=2025, A0=4_000_000.0,
               i0=0.05, seed=0):
    """Fat panel whose contrast is concentrated between two quarters."""
    quarters = R.qlabels(y0, y1)
    rng = np.random.default_rng(seed)
    qi = np.array([M.qidx(q) for q in quarters], float)
    a, b_ = M.qidx(step_from), M.qidx(step_to)
    frac = np.clip((qi - a) / max(b_ - a, 1), 0.0, 1.0)
    out = {}
    for bk, use in (("regulated", True), ("non_regulated", False)):
        i = i0 * (np.exp(-size * frac) if use else np.ones(len(quarters)))
        m = A0 * i / 4.0
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = rng.poisson(m).astype(float)
        f_["den"] = np.full(len(quarters), A0)
        out[bk] = f_
    return out


def decline_panel(y0=1996, y1=2035, A0=4_000_000.0, i_start=0.02,
                  i_end=0.00002, seed=0):
    """Smooth monotone log-linear decline: a log-linear screening fit is
    correctly specified, so phi_screen is near 1, while the first and last
    complete published years sit far outside the adjudicating window."""
    quarters = R.qlabels(y0, y1)
    n = len(quarters)
    j = np.arange(n, dtype=float)
    rng = np.random.default_rng(seed)
    out = {}
    for b in ("regulated", "non_regulated"):
        i = i_start * (i_end / i_start) ** (j / (n - 1))
        m = A0 * i / 4.0
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = rng.poisson(m).astype(float)
        f_["den"] = np.full(n, A0)
        out[b] = f_
    return out


def flat_screen_panel(y0=2000, y1=2030, A0=200000.0, i0=0.008, seed=0):
    quarters = R.qlabels(y0, y1)
    rng = np.random.default_rng(seed)
    out = {}
    for b in ("regulated", "non_regulated"):
        m = np.full(len(quarters), A0 * i0 / 4.0)
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = rng.poisson(m).astype(float)
        f_["den"] = np.full(len(quarters), A0)
        out[b] = f_
    return out


def nonlinear_trend_panel(y0=2009, y1=2015, A0=200000.0, seed=0):
    """Strong deterministic non-linear trend with pure Poisson noise."""
    quarters = R.qlabels(y0, y1)
    n = len(quarters)
    j = np.arange(n, dtype=float)
    rng = np.random.default_rng(seed)
    out = {}
    for b in ("regulated", "non_regulated"):
        i = 0.05 * np.exp(-3.0 * (j / (n - 1)) ** 2)
        m = A0 * i / 4.0
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = rng.poisson(m).astype(float)
        f_["den"] = np.full(n, A0)
        out[b] = f_
    return out


def bridge_only_panel(rho=5.70, y0=2009, y1=2025, A0=2_000_000.0, i0=0.02,
                      seed=0):
    """The entire contrast lives inside the bridge."""
    quarters = R.qlabels(y0, y1)
    rng = np.random.default_rng(seed)
    qi = np.array([M.qidx(q) for q in quarters], float)
    a, b_ = M.qidx("2016Q1"), M.qidx("2017Q4")
    frac = np.clip((qi - a) / (b_ - a), 0.0, 1.0)
    out = {}
    for bk, use in (("regulated", True), ("non_regulated", False)):
        i = i0 * (np.exp(-np.log(rho) * frac) if use else np.ones(len(qi)))
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = rng.poisson(A0 * i / 4.0).astype(float)
        f_["den"] = np.full(len(qi), A0)
        out[bk] = f_
    return out


# -------------------------------------------------------- notes sheet cells
def workbook_text_cells(path, min_len=25, keyword=True):
    KW = ["report", "revis", "included in", "moved", "category", "sale",
          "correction", "improvement"]
    xl = pd.ExcelFile(path)
    cells = []
    for sh in xl.sheet_names:
        t = pd.read_excel(path, sheet_name=sh, header=None)
        for i in range(len(t)):
            for j in range(t.shape[1]):
                v = t.iloc[i, j]
                if not isinstance(v, str):
                    continue
                s = v.strip()
                if len(s) < min_len:
                    continue
                if keyword and not any(w in s.lower() for w in KW):
                    continue
                cells.append({"sheet": sh, "row": int(i), "col": int(j),
                              "text": s})
    return cells


def notes_rows(path):
    t = pd.read_excel(path, sheet_name="Notes", header=None)
    out = []
    for i in range(len(t)):
        for j in range(t.shape[1]):
            v = t.iloc[i, j]
            if isinstance(v, str) and v.strip():
                out.append({"row": int(i), "text": v.strip()})
    return out


def quarter_convention_evidence(path, label="2016Q1"):
    """Establish the workbook's quarter labelling convention mechanically."""
    xl = pd.ExcelFile(path)
    pats = {"quarter_ending": re.compile(r"quarter\s+end", re.I),
            "quarter_beginning": re.compile(r"quarter\s+begin", re.I),
            "period_ending": re.compile(r"period\s+end", re.I),
            "financial_year": re.compile(r"financial year|fiscal", re.I),
            "month_beside_quarter": re.compile(
                r"(january|february|march|april|may|june|july|august|"
                r"september|october|november|december)\w*\s+20\d\d", re.I)}
    hits = {k: [] for k in pats}
    for sh in xl.sheet_names:
        t = pd.read_excel(path, sheet_name=sh, header=None)
        for i in range(len(t)):
            for j in range(t.shape[1]):
                v = t.iloc[i, j]
                if not isinstance(v, str):
                    continue
                for k, p in pats.items():
                    if p.search(v):
                        hits[k].append({"sheet": sh, "row": int(i),
                                        "text": v.strip()[:160]})
    decisive = bool(hits["quarter_ending"] or hits["quarter_beginning"]
                    or hits["financial_year"])
    y, n = int(label[:4]), int(label[-1])
    lo = pd.Timestamp(year=y, month=3 * (n - 1) + 1, day=1)
    hi = (lo + pd.offsets.QuarterEnd(0))
    return {"established": decisive, "pattern_hits": hits,
            "assumed_convention": ("calendar quarters: YYYYQn is the n-th "
                                   "calendar quarter of YYYY"),
            "interval_for_asserted_quarter": [str(lo.date()), str(hi.date())]}


# ---------------------------------------------------------- screening panel
def screening_series(include_finer=True):
    """Every published possession or foreclosure count series on disk."""
    out = []

    def add(name, publisher, s, grain="national"):
        s = pd.Series(s).dropna()
        s = s[s > 0]
        if len(s) >= 12:
            out.append({"name": name, "publisher": publisher, "grain": grain,
                        "series": s})

    fr = R.mlar_panel("1.7")
    for book, lab in (("regulated", "regulated"),
                      ("non_regulated", "non-regulated")):
        add(f"EW possessions, {lab} book", "FCA and Bank of England",
            fr[book]["poss29"])
    for act in ("Claims", "Orders", "Warrants", "Repossessions"):
        add(f"EW mortgage {act.lower()}", "Ministry of Justice",
            P.moj_series(act))
    ie = P.ie_raw()
    for row, lab in ((P.IE_NUM_ROWS[0], "repossessions on foot of an order"),
                     (P.IE_NUM_ROWS[1], "voluntary surrenders")):
        add(f"IE {lab}", "Central Bank of Ireland", P.ie_series([row]))
    for b in ("Banks", "Non-Banks"):
        add(f"IE repossessions, {b}", "Central Bank of Ireland",
            P.ie_series(P.IE_NUM_ROWS, entities=(b,)))
    try:
        eh = P.cgpj_sheet("Ej. Hipot. presentados TSJ ")
        add("ES ejecuciones hipotecarias presentadas",
            "Consejo General del Poder Judicial", eh["TOTAL"])
        lz = P.cgpj_sheet("Lanzamientos practic. total TSJ")
        add("ES lanzamientos practicados",
            "Consejo General del Poder Judicial", lz["TOTAL"])
    except Exception as exc:                                     # noqa: BLE001
        out.append({"name": "ES load error", "publisher": "CGPJ",
                    "grain": "national", "series": pd.Series(dtype=float),
                    "error": str(exc)})
        out = [o for o in out if "error" not in o]
    add("ES ejecuciones iniciadas, vivienda principal",
        "Instituto Nacional de Estadistica", P.ine_series())
    if include_finer:
        df = P.moj_frame()
        m = ((df["possession_type"] == "Mortgage")
             & (df["possession_action"] == "Repossessions"))
        g = df[m].groupby(["court", "quarter"])["value"].sum()
        for court in sorted({c for c, _ in g.index}):
            add(f"EW mortgage repossessions, {court}", "Ministry of Justice",
                g.loc[court], grain="court")
        try:
            eh = P.cgpj_sheet("Ej. Hipot. presentados TSJ ")
            for k, v in eh.items():
                if k.upper() == "TOTAL":
                    continue
                add(f"ES ejecuciones presentadas, {k}",
                    "Consejo General del Poder Judicial", v, grain="TSJ")
        except Exception:                                        # noqa: BLE001
            pass
        for b in ("Banks", "Non-Banks"):
            for f in ("PDH", "BTL"):
                add(f"IE repossessions, {b} {f}", "Central Bank of Ireland",
                    P.ie_series(P.IE_NUM_ROWS, entities=(b,), formats=(f,)),
                    grain="format")
    return out


def screen_row(rec, with_grid=True):
    s = rec["series"]
    h = M.h_screen(s)
    row = {"name": rec["name"], "publisher": rec["publisher"],
           "grain": rec["grain"], "n_quarters": h.get("n_quarters"),
           "phi_screen": h.get("phi_screen"),
           "H_screen_at_phi_screen": h.get("H_screen_at_phi_screen"),
           "predicted_width_floor": h.get("predicted_width_floor"),
           "event_floor_pass": h.get("event_floor_pass"),
           "min_endpoint_year_total": h.get("min_endpoint_year_total"),
           "status": h.get("status")}
    if with_grid and h.get("status") == "computed":
        pan = {"a": pd.DataFrame({"num": s.values,
                                  "den": np.full(len(s), 1.0)},
                                 index=s.index)}
        qs = list(s.index)
        g = M.phi_grid(pan, qs, [])
        row["phi_min_grid"] = g["min"]
        row["phi_min_cell"] = g["argmin"]
        row["phi_max_grid"] = g["max"]
        if g["min"] and h.get("phi_max_screen"):
            row["H_screen_at_phi_min_grid"] = M.rnd(
                h["phi_max_screen"] / g["min"], 6)
        else:
            row["H_screen_at_phi_min_grid"] = None
    else:
        row["phi_min_grid"] = None
        row["phi_max_grid"] = None
        row["H_screen_at_phi_min_grid"] = None
    row["columns_carry"] = ("H_screen_at_phi_screen is evaluated at "
                            "phi_screen; H_screen_at_phi_min_grid is the same "
                            "headroom evaluated at phi_min_grid. They are two "
                            "statistics and never interchangeable.")
    return row


def poisson_screen_series(n=10, seed=0):
    rng = np.random.default_rng(seed)
    out = []
    for i in range(n):
        q = R.qlabels(2005, 2025)
        t = np.arange(len(q), dtype=float)
        seas = np.array([1.15, 0.9, 1.0, 0.95])[[int(x[-1]) - 1 for x in q]]
        mu = 3000.0 * np.exp(-0.012 * t) * seas
        out.append({"name": f"pure Poisson {i}", "publisher": "synthetic",
                    "grain": "national",
                    "series": pd.Series(rng.poisson(mu).astype(float),
                                        index=q)})
    return out


def nb_screen_series(phis, seed=0):
    rng = np.random.default_rng(seed)
    out = []
    for i, p in enumerate(phis):
        q = R.qlabels(2005, 2025)
        t = np.arange(len(q), dtype=float)
        mu = 3000.0 * np.exp(-0.012 * t)
        vals = np.array([M.nb_draws(m, p, 1, rng)[0] for m in mu])
        out.append({"name": f"NB({p}) {i}", "publisher": "synthetic",
                    "grain": "national",
                    "series": pd.Series(vals, index=q)})
    return out
