"""UK-16 protocol v2 shared machinery.

Panel abstraction so that every registered attack runs UNCHANGED on the real
MLAR table 1.7 and on the synthetic control panels demanded by the register.
Reuses the paper's own reader (code/mlar.py) for the real data.

House rules: public data only, SEED=0, deterministic, no pip installs.
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions")
sys.path.insert(0, str(WS / "code"))
import mlar  # noqa: E402  the paper's own reader

SEED = 0
REF = 2009
ADJ_YEARS = (2023, 2024, 2025)          # comparison years, from the SPEC
POOL = (2023, 2024, 2025)
SECS = ("A", "B")

# derived power floors, taken unchanged from the register
EVENT_FLOOR = 25
DENOM_FLOOR = 500
SE_FLOOR = 0.20
BOUND_RATIO_FLOOR = 2.20


def qlist(q0="2007Q1", q1="2026Q1"):
    y0, n0 = int(q0[:4]), int(q0[-1])
    y1, n1 = int(q1[:4]), int(q1[-1])
    out = []
    y, n = y0, n0
    while (y, n) <= (y1, n1):
        out.append(f"{y}Q{n}")
        n += 1
        if n == 5:
            n, y = 1, y + 1
    return out


class Panel:
    """Quarterly two-section panel: possessions, arrears stock, inflow, loans."""

    def __init__(self, q, poss, stock, inflow, loans):
        self.q = list(q)
        self.qi = {lab: i for i, lab in enumerate(self.q)}
        self.poss = {s: np.asarray(poss[s], float) for s in SECS}
        self.stock = {s: np.asarray(stock[s], float) for s in SECS}
        self.inflow = {s: np.asarray(inflow[s], float) for s in SECS}
        self.loans = {s: np.asarray(loans[s], float) for s in SECS}

    # ---------------------------------------------------------- accessors
    def sec(self, name, s):
        return getattr(self, name)[s] if s in SECS else (
            getattr(self, name)["A"] + getattr(self, name)["B"])

    def year_sum(self, name, s, Y):
        idx = [self.qi[f"{Y}Q{n}"] for n in (1, 2, 3, 4) if f"{Y}Q{n}" in self.qi]
        if len(idx) < 4:
            return np.nan
        return float(self.sec(name, s)[idx].sum())

    def q2_stock(self, s, Y):
        return float(self.sec("stock", s)[self.qi[f"{Y}Q2"]])

    def window(self, Y, w, l):
        """Indices of the w quarters ending l quarters before Y Q4."""
        end = self.qi[f"{Y}Q4"] - l
        start = end - w + 1
        if start < 0 or end >= len(self.q):
            return None
        return (start, end)

    def window_inflow(self, s, Y, w, l):
        win = self.window(Y, w, l)
        if win is None:
            return np.nan
        return float(self.sec("inflow", s)[win[0]:win[1] + 1].sum())

    # ------------------------------------------------------------ ratios
    def C_flow(self, s, y0, y1, w=4, l=0):
        """Flow-matched compression factor, segment s, base y0 against y1."""
        f0 = self.window_inflow(s, y0, w, l)
        f1 = self.window_inflow(s, y1, w, l)
        p0 = self.year_sum("poss", s, y0)
        p1 = self.year_sum("poss", s, y1)
        if not np.isfinite(f0) or not np.isfinite(f1) or p1 <= 0:
            return np.nan
        return (p0 / f0) / (p1 / f1)

    def C_flow_pooled(self, s, y0, years, w=4, l=0):
        f0 = self.window_inflow(s, y0, w, l)
        p0 = self.year_sum("poss", s, y0)
        fp = sum(self.window_inflow(s, y, w, l) for y in years)
        pp = sum(self.year_sum("poss", s, y) for y in years)
        if not np.isfinite(f0) or not np.isfinite(fp) or pp <= 0:
            return np.nan
        return (p0 / f0) / (pp / fp)

    def C_stock(self, s, y0, y1):
        r0 = self.year_sum("poss", s, y0) / self.q2_stock(s, y0)
        r1 = self.year_sum("poss", s, y1) / self.q2_stock(s, y1)
        return r0 / r1

    def rho(self, y0, y1, w=4, l=0):
        return self.C_flow("A", y0, y1, w, l) / self.C_flow("B", y0, y1, w, l)

    def rho_pooled(self, y0, years, w=4, l=0):
        return (self.C_flow_pooled("A", y0, years, w, l)
                / self.C_flow_pooled("B", y0, years, w, l))

    def attacked_aggregate(self, y0, y1, w=4, l=0):
        """Fully attacked aggregate factor: within-segment flow rates,
        inflow-mix standardised, least favourable of the two mix bases.
        Identical algebra to code/04_attack.py and code/9x_redteam_fixes.py."""
        f0 = {s: self.window_inflow(s, y0, w, l) for s in SECS}
        fy = {s: self.window_inflow(s, y1, w, l) for s in SECS}
        if not all(np.isfinite(v) and v > 0 for v in list(f0.values()) + list(fy.values())):
            return np.nan
        sh0 = {s: f0[s] / (f0["A"] + f0["B"]) for s in SECS}
        shy = {s: fy[s] / (fy["A"] + fy["B"]) for s in SECS}
        r0 = {s: self.year_sum("poss", s, y0) / f0[s] for s in SECS}
        rY = {s: self.year_sum("poss", s, y1) / fy[s] for s in SECS}
        at09 = (sum(sh0[s] * r0[s] for s in SECS)
                / sum(sh0[s] * rY[s] for s in SECS))
        atY = (sum(shy[s] * r0[s] for s in SECS)
               / sum(shy[s] * rY[s] for s in SECS))
        return float(min(at09, atY))


def load_real():
    m = mlar.load()
    q = list(m.q)
    poss = {s: m.item(s, 29).values.astype(float) for s in SECS}
    stock = {s: m.item(s, 5).values.astype(float) for s in SECS}
    inflow = {s: m.item(s, 1).values.astype(float) for s in SECS}
    loans = {s: m.item(s, 35).values.astype(float) for s in SECS}
    pstock = {s: m.item(s, 31).values.astype(float) for s in SECS}
    p = Panel(q, poss, stock, inflow, loans)
    p.poss_stock = pstock
    return p


# =============================================== documentation-first parse
DATE_RE = re.compile(
    r"((?:19|20)\d{2})\s*Q([1-4])|Q([1-4])\s*((?:19|20)\d{2})|"
    r"(January|February|March|April|May|June|July|August|September|October|"
    r"November|December)\s+((?:19|20)\d{2})|((?:19|20)\d{2})", re.I)
CHANGE_TOKENS = ("regulated", "non-regulated", "section", "reclassif",
                 "included", "reporting category", "2nd charge",
                 "second charge", "possession", "arrears", "basis",
                 "directive", "mcob")
MONTHQ = {"january": 1, "february": 1, "march": 1, "april": 2, "may": 2,
          "june": 2, "july": 3, "august": 3, "september": 3, "october": 4,
          "november": 4, "december": 4}


def _quarters_in(text):
    out = []
    for mm in DATE_RE.finditer(text):
        g = mm.groups()
        if g[0] and g[1]:
            out.append(f"{g[0]}Q{g[1]}")
        elif g[2] and g[3]:
            out.append(f"{g[3]}Q{g[2]}")
        elif g[4] and g[5]:
            out.append(f"{g[5]}Q{MONTHQ[g[4].lower()]}")
        elif g[6]:
            out.append(f"{g[6]}Q1")          # bare year, first quarter
    return out


def parse_notes(paths, count_sheets=("Notes", "1.6", "1.7")):
    """Documentation-first discovery of documented change quarters.

    Returns (D_all, D_counts, rows). No hand-written date list anywhere:
    every quarter is read out of the publisher's own note rows.
    """
    rows = []
    for path in paths:
        xl = pd.ExcelFile(path)
        for sh in xl.sheet_names:
            t = pd.read_excel(xl, sheet_name=sh, header=None)
            for i in range(len(t)):
                for j in range(t.shape[1]):
                    v = t.iloc[i, j]
                    if not isinstance(v, str):
                        continue
                    txt = v.strip()
                    if len(txt) < 25:
                        continue
                    low = txt.lower()
                    if not any(tok in low for tok in CHANGE_TOKENS):
                        continue
                    qs = _quarters_in(txt)
                    if not qs:
                        continue
                    rows.append({"file": Path(path).name, "sheet": sh,
                                 "row": int(i), "quarters": sorted(set(qs)),
                                 "text": txt[:240]})
    span = set(qlist())
    D_all, D_counts = set(), set()
    for r in rows:
        for q in r["quarters"]:
            if q in span:
                D_all.add(q)
                if r["sheet"] in count_sheets:
                    D_counts.add(q)
    return sorted(D_all), sorted(D_counts), rows


def label_stable_windows(D, q0="2007Q1", q1="2026Q1"):
    """Partition the span at the elements of D; inside each window return the
    earliest and latest complete calendar years containing no element of D."""
    qs = qlist(q0, q1)
    cuts = sorted(i for i, lab in enumerate(qs) if lab in set(D))
    bounds, start = [], 0
    for c in cuts:
        if c > start:
            bounds.append((start, c - 1))
        start = c
    bounds.append((start, len(qs) - 1))
    wins = []
    for a, b in bounds:
        years = []
        for Y in range(int(qs[a][:4]), int(qs[b][:4]) + 1):
            need = [f"{Y}Q{n}" for n in (1, 2, 3, 4)]
            if all(x in qs[a:b + 1] for x in need) and not any(x in set(D) for x in need):
                years.append(Y)
        wins.append({"from": qs[a], "to": qs[b],
                     "years": years,
                     "y0": years[0] if years else None,
                     "y1": years[-1] if years else None})
    return wins


# =========================================================== dispersion
def quasi_poisson_phi(panel, s, quarters):
    """Pearson chi-square over residual df for quarterly possession counts on
    year effects with offset log(arrears stock)."""
    idx = [panel.qi[q] for q in quarters if q in panel.qi]
    y = panel.sec("poss", s)[idx]
    off = panel.sec("stock", s)[idx]
    yrs = np.array([int(panel.q[i][:4]) for i in idx])
    ok = np.isfinite(y) & np.isfinite(off) & (off > 0)
    y, off, yrs = y[ok], off[ok], yrs[ok]
    if len(y) < 3:
        return np.nan
    mu = np.empty_like(y)
    for Y in np.unique(yrs):
        m = yrs == Y
        mu[m] = off[m] * (y[m].sum() / off[m].sum())
    df = max(len(y) - len(np.unique(yrs)), 1)
    mu = np.where(mu <= 0, 1e-9, mu)
    return float(((y - mu) ** 2 / mu).sum() / df)
