"""UK-40 shared G2 helpers: fast weighted AUC, quantile loss ratios, and a
tract-cluster bootstrap that never touches pandas inside the loop.

All functions are deterministic given SEED; the bootstrap uses
numpy.random.default_rng(seed).
"""

import numpy as np

SEED = 0
MIN_POL = 20


def wauc(score, pos, neg):
    """Weighted AUC with tie handling: P(random positive's score > random
    negative's score) + 0.5 P(equal). Pure numpy."""
    pos = np.asarray(pos, float)
    neg = np.asarray(neg, float)
    score = np.asarray(score, float)
    ok = np.isfinite(score) & ((pos > 0) | (neg > 0))
    score, pos, neg = score[ok], pos[ok], neg[ok]
    if not len(score):
        return np.nan
    u, inv = np.unique(score, return_inverse=True)
    p = np.bincount(inv, weights=pos, minlength=len(u))
    n = np.bincount(inv, weights=neg, minlength=len(u))
    neg_below = np.concatenate(([0.0], np.cumsum(n)[:-1]))
    num = (p * (neg_below + 0.5 * n)).sum()
    den = p.sum() * n.sum()
    return float(num / den) if den > 0 else np.nan


def qlr(score, expo, earned, paid, pos, q=5):
    """Exposure-weighted quantile bins of the score; per-bin loss ratio and
    claim frequency. Returns a list of dicts (bin 1 = lowest score)."""
    o = np.argsort(score, kind="mergesort")
    e, ea, pa, po = expo[o], earned[o], paid[o], pos[o]
    ce = np.cumsum(e)
    if not len(ce) or ce[-1] <= 0:
        return []
    edges = np.searchsorted(ce, np.linspace(0, ce[-1], q + 1)[1:-1], side="left")
    rows = []
    for i, idx in enumerate(np.split(np.arange(len(e)), edges)):
        se, sea, spa, spo = (e[idx].sum(), ea[idx].sum(), pa[idx].sum(),
                             po[idx].sum())
        rows.append({"bin": i + 1, "n_cells": int(len(idx)),
                     "expo": float(se), "earned": float(sea),
                     "paid": float(spa), "claims": float(spo),
                     "lr": float(spa / sea) if sea > 0 else np.nan,
                     "freq_per_1000": float(1000 * spo / se) if se > 0 else np.nan})
    return rows


def tilt(bins):
    """Q_top/Q_bottom loss-ratio ratio; None if bottom LR is 0 or missing."""
    if not bins:
        return None
    lo, hi = bins[0]["lr"], bins[-1]["lr"]
    if lo is None or not np.isfinite(lo) or lo <= 0 or not np.isfinite(hi):
        return None
    return float(hi / lo)


class CellArrays:
    """Column store for one cell panel, with a tract clustering index."""

    def __init__(self, df, cols, tract_col="tract", regime_col="regime",
                 min_pol=MIN_POL):
        d = df[df["n_pol"] >= min_pol].reset_index(drop=True)
        self.n = len(d)
        self.rr2 = (d[regime_col] == "RR2").to_numpy()
        self.leg = (d[regime_col] == "legacy").to_numpy()
        self.cols = {c: d[c].to_numpy(float) for c in cols}
        tr, inv = np.unique(d[tract_col].to_numpy(), return_inverse=True)
        order = np.argsort(inv, kind="mergesort")
        bounds = np.searchsorted(inv[order], np.arange(len(tr) + 1))
        self.tract_rows = [order[bounds[i]:bounds[i + 1]]
                           for i in range(len(tr))]
        self.n_tracts = len(tr)

    def draw_indices(self, rng):
        pick = rng.integers(0, self.n_tracts, self.n_tracts)
        return np.concatenate([self.tract_rows[t] for t in pick])


def regime_eval(ca, idx=None, score="score", pos="clm_n", neg="expo",
                expo="expo", earned="earned", paid="clm_paid", w=None, q=5):
    """AUC and tilt per regime on a CellArrays store, optionally on a bootstrap
    index and optionally with per-cell weights w (an array aligned to ca)."""
    out = {}
    for name, mask in (("RR2", ca.rr2), ("legacy", ca.leg)):
        m = mask if idx is None else mask[idx]

        def col(c):
            v = ca.cols[c] if idx is None else ca.cols[c][idx]
            return v[m]

        wt = None
        if w is not None:
            wt = (w if idx is None else w[idx])[m]
        s = col(score)
        po = col(pos) * (wt if wt is not None else 1.0)
        ne = col(neg) * (wt if wt is not None else 1.0)
        ex = col(expo) * (wt if wt is not None else 1.0)
        ea = col(earned) * (wt if wt is not None else 1.0)
        pa = col(paid) * (wt if wt is not None else 1.0)
        bins = qlr(s, ex, ea, pa, po, q=q)
        out[name] = {"auc": wauc(s, po, ne), "bins": bins, "tilt": tilt(bins),
                     "n_cells": int(m.sum()), "n_claims": float(po.sum()),
                     "expo": float(ex.sum()), "earned": float(ea.sum()),
                     "paid": float(pa.sum()),
                     "lr": float(pa.sum() / ea.sum()) if ea.sum() > 0 else np.nan}
    a, b = out["RR2"]["auc"], out["legacy"]["auc"]
    out["delta_auc"] = (a - b) if np.isfinite(a) and np.isfinite(b) else np.nan
    return out


def bootstrap_ci(ca, b=500, seed=SEED, **kw):
    """Percentile CI and SE for delta_auc, per-regime auc and tilt."""
    rng = np.random.default_rng(seed)
    keys = ("delta_auc", "auc_RR2", "auc_legacy", "tilt_RR2", "tilt_legacy")
    acc = {k: [] for k in keys}
    for _ in range(b):
        idx = ca.draw_indices(rng)
        r = regime_eval(ca, idx=idx, **kw)
        acc["delta_auc"].append(r["delta_auc"])
        for reg in ("RR2", "legacy"):
            acc[f"auc_{reg}"].append(r[reg]["auc"])
            t = r[reg]["tilt"]
            acc[f"tilt_{reg}"].append(np.nan if t is None else t)
    res = {}
    for k, v in acc.items():
        v = np.asarray(v, float)
        v = v[np.isfinite(v)]
        if len(v) > 10:
            res[k] = {"se": float(v.std(ddof=1)),
                      "p2.5": float(np.percentile(v, 2.5)),
                      "p97.5": float(np.percentile(v, 97.5)),
                      "n_finite": int(len(v))}
    return res
