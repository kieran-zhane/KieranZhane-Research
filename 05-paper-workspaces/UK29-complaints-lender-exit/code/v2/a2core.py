"""A2 core: the size-matched placebo null.

Pseudo-exiters are drawn from the SAME lagged (tau-5) within-period percentile
bin as the real exiter, distinct per draw, with the risk set rebuilt exactly
as the real one is (later rows of the pseudo-exiter dropped).
"""

import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a1core as A  # noqa: E402
import v2lib as V  # noqa: E402

LAG = 5
NDRAW = 2000


class Base:
    def __init__(self, cc):
        self.cc = cc
        self.z = cc["z"].to_numpy(float)
        self.pctl = cc["pctl"].to_numpy(float)
        self.per = cc["pidx"].to_numpy(int)
        self.nk = cc["nk"].to_numpy()
        self.n = len(cc)
        firms = {}
        for i, f in enumerate(self.nk):
            firms.setdefault(f, []).append(i)
        self.firm_rows = {f: np.asarray(sorted(v, key=lambda r: self.per[r]))
                          for f, v in firms.items()}
        self.pos = np.zeros(self.n, int)   # position within firm history
        self.frow = np.empty(self.n, object)
        for f, rr in self.firm_rows.items():
            for j, r in enumerate(rr):
                self.pos[r] = j
        self.periods = sorted(set(self.per.tolist()))
        self.rows_in_period = {t: np.where(self.per == t)[0]
                               for t in self.periods}

    def lagged_pctl_row(self, r):
        """Percentile LAG returns earlier in the row's own firm history;
        the earliest observed percentile if the firm has fewer."""
        f = self.nk[r]
        rr = self.firm_rows[f]
        j = self.pos[r]
        k = j - LAG
        return self.pctl[rr[k]] if k >= 0 else self.pctl[rr[0]], k >= 0

    def back(self, r, h):
        """Row h returns before r in its own firm history, or None."""
        f = self.nk[r]
        rr = self.firm_rows[f]
        j = self.pos[r]
        return int(rr[j - h]) if j - h >= 0 else None


def build_bins(B, lag_override=None):
    """Per period: decile bins of the lagged percentile over active firms
    (quintiles where the period has fewer than 50 active firms)."""
    bins, widths = {}, {}
    for t in B.periods:
        rows = B.rows_in_period[t]
        lp = np.array([(lag_override[B.nk[r]] if lag_override is not None
                        else B.lagged_pctl_row(r)[0]) for r in rows])
        nb = 10 if len(rows) >= 50 else 5
        qs = np.quantile(lp, np.linspace(0, 1, nb + 1))
        qs[0], qs[-1] = -np.inf, np.inf
        edges = np.unique(qs)
        code = np.searchsorted(edges, lp, side="right") - 1
        code = np.clip(code, 0, len(edges) - 2)
        bins[t] = {int(r): int(c) for r, c in zip(rows, code)}
        widths[t] = {"nbins": int(len(edges) - 1), "active": int(len(rows)),
                     "edges": [float(x) for x in edges[1:-1]]}
    return bins, widths


def draw_pseudo(B, ev_rows, bins, rng, stats):
    """One matched draw: a distinct firm per event, same period, same bin."""
    used = set()
    out = []
    for r in ev_rows:
        t = B.per[r]
        want = bins[t][int(r)]
        rows = B.rows_in_period[t]
        cand = [int(x) for x in rows
                if B.nk[x] not in used and bins[t][int(x)] == want]
        widened = 0
        w = 1
        while len(cand) < 3 and w <= 10:
            cand = [int(x) for x in rows if B.nk[x] not in used
                    and abs(bins[t][int(x)] - want) <= w]
            widened = w
            w += 1
        if not cand:
            cand = [int(x) for x in rows if B.nk[x] not in used]
        if not cand:
            return None
        if widened:
            stats["widened"] += 1
        pick = int(cand[int(rng.integers(0, len(cand)))])
        used.add(B.nk[pick])
        out.append(pick)
    return out


def fit_h0_riskset(B, ev_rows):
    """Headline convention: risk set = all rows minus the pseudo-exiters'
    post-event rows; events at ev_rows; exiters' earlier rows stay controls."""
    drop = np.zeros(B.n, bool)
    for r in ev_rows:
        f = B.nk[r]
        rr = B.firm_rows[f]
        drop[rr[B.pos[r] + 1:]] = True
    m = ~drop
    y = np.zeros(B.n)
    y[list(ev_rows)] = 1.0
    z = B.z[m]
    yy = y[m]
    a, b, ok = A._newton(z, yy)
    auc = within_period_auc(B, np.asarray(ev_rows), m, exclude_cases=True)
    return (float(np.exp(b)) if ok and np.isfinite(b) else np.nan), auc


def fit_h_casecontrol(B, ev_rows, h):
    """Case-control convention: cases h returns back, controls all rows of
    firms that are not pseudo-exiters."""
    cases = []
    for r in ev_rows:
        c = B.back(r, h)
        if c is not None:
            cases.append(c)
    if len(cases) < 4:
        return np.nan, np.nan, 0
    exf = {B.nk[r] for r in ev_rows}
    m = np.array([f not in exf for f in B.nk])
    z = np.concatenate([B.z[m], B.z[cases]])
    y = np.zeros(len(z))
    y[m.sum():] = 1.0
    a, b, ok = A._newton(z, y)
    auc = within_period_auc(B, np.asarray(cases), m, exclude_cases=False)
    return (float(np.exp(b)) if ok and np.isfinite(b) else np.nan), auc, \
        len(cases)


def within_period_auc(B, cases, ctrl_mask, exclude_cases):
    ctrl = ctrl_mask.copy()
    if exclude_cases:
        ctrl[cases] = False
    wins = ties = 0.0
    tot = 0
    for t in np.unique(B.per[cases]):
        cz = np.sort(B.z[ctrl & (B.per == t)])
        if not len(cz):
            continue
        for x in B.z[cases[B.per[cases] == t]]:
            lo = np.searchsorted(cz, x, "left")
            hi = np.searchsorted(cz, x, "right")
            wins += lo
            ties += hi - lo
            tot += len(cz)
    return (wins + 0.5 * ties) / tot if tot else np.nan


def run_null(B, ev_rows, bins, seed, ndraw=NDRAW):
    rng = np.random.default_rng(seed)
    stats = {"widened": 0}
    or0 = np.full(ndraw, np.nan)
    or4 = np.full(ndraw, np.nan)
    au0 = np.full(ndraw, np.nan)
    au4 = np.full(ndraw, np.nan)
    for d in range(ndraw):
        ps = draw_pseudo(B, ev_rows, bins, rng, stats)
        if ps is None:
            continue
        o0, a0 = fit_h0_riskset(B, ps)
        o4, a4, _ = fit_h_casecontrol(B, ps, 4)
        or0[d], au0[d] = o0, a0
        or4[d], au4[d] = o4, a4
    return or0, or4, au0, au4, stats


def addone(r, n):
    return (r + 1.0) / (n + 1.0)


def verdict(null_med, p, floor):
    """Register A2 falsification condition."""
    if null_med >= floor or p > 0.05:
        return "OVERTURNED"
    if (1.50 <= null_med < floor) or (0.005 < p <= 0.05):
        return "WEAKENED"
    return "SURVIVES"
