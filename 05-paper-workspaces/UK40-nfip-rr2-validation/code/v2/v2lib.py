"""UK-40 protocol-v2 shared helpers.

The AUC estimator, the tract-cluster bootstrap and the >=20-contract floor are
inherited unchanged from code/g2lib.py so every v2 number is computed by the
same code path as the reported ones. Added here: exposure-weighted average
ranks with ties averaged, the quantile transform back onto an observed score
distribution, the rank-blend injection used by ATT-1 to ATT-4 controls, and a
bisection solver for a target statistic.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from g2lib import wauc  # noqa: E402

SEED = 0
MIN_POL = 20
B = 500
WS = Path(__file__).resolve().parents[2]
PROC = WS / "data" / "processed" / "g1"
PROC_V2 = WS / "data" / "processed" / "v2"
RESULTS = WS / "results"


# ----------------------------------------------------------------- ranks
def ew_rank(v, w):
    """Exposure-weighted average rank in [0, 1], ties averaged."""
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    uniq, inv = np.unique(v, return_inverse=True)
    gw = np.bincount(inv, weights=w, minlength=len(uniq))
    below = np.concatenate(([0.0], np.cumsum(gw)[:-1]))
    tot = gw.sum()
    if tot <= 0:
        return np.full(len(v), 0.5)
    return ((below + 0.5 * gw) / tot)[inv]


def ew_quantile_map(u, s, w):
    """Map u in [0, 1] onto the exposure-weighted quantile function of s."""
    s = np.asarray(s, float)
    w = np.asarray(w, float)
    o = np.argsort(s, kind="mergesort")
    ss, ws = s[o], w[o]
    cw = np.cumsum(ws)
    tot = cw[-1]
    if tot <= 0:
        return np.asarray(u, float)
    q = (cw - 0.5 * ws) / tot
    return np.interp(np.asarray(u, float), q, ss)


def rank_blend(score, rate, expo, lam, rng=None, tie_jitter=False):
    """s(lam) = quantile_transform((1 - |lam|) rank(score) + |lam| rank(target)),
    target = rate for lam >= 0 and the reversed rate rank for lam < 0.  The
    quantile transform maps back onto the observed distribution of `score`, so
    the score's marginal distribution is unchanged."""
    rs = ew_rank(score, expo)
    rt = ew_rank(rate, expo)
    if tie_jitter and rng is not None:
        rt = rt + 1e-9 * rng.random(len(rt))
        rt = ew_rank(rt, expo)
    a = abs(float(lam))
    tgt = rt if lam >= 0 else (1.0 - rt)
    blend = (1.0 - a) * rs + a * tgt
    return ew_quantile_map(ew_rank(blend, expo), score, expo)


def rank_replace(target, score, expo, rng=None, tie_jitter=False):
    """Replace the score by `target`, rank-transformed onto the observed score
    distribution.  With tie_jitter, ties in `target` are broken at random."""
    t = np.asarray(target, float)
    if tie_jitter and rng is not None:
        t = t + 1e-12 * rng.random(len(t))
    return ew_quantile_map(ew_rank(t, expo), score, expo)


def bisect(f, target, lo, hi, tol=0.002, it=60):
    """Solve f(x) = target on [lo, hi] assuming f increasing.  Returns
    (x, f(x), converged)."""
    flo, fhi = f(lo), f(hi)
    if not (min(flo, fhi) - tol <= target <= max(flo, fhi) + tol):
        best = lo if abs(flo - target) < abs(fhi - target) else hi
        return best, f(best), False
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if abs(fm - target) <= tol:
            return mid, fm, True
        if (fm < target) == (flo < fhi):
            lo, flo = mid, fm
        else:
            hi, fhi = mid, fm
    mid = 0.5 * (lo + hi)
    return mid, f(mid), abs(f(mid) - target) <= tol


# ----------------------------------------------------------------- panel
class Panel:
    """Column store for a tract-by-regime cell panel with a cluster index.
    Mirrors g2lib.CellArrays; the score is held as a mutable array so an
    injection can be applied without rebuilding the store."""

    def __init__(self, df, min_pol=MIN_POL, cluster="tract",
                 pos="clm_n", paid="clm_paid"):
        d = df[df["n_pol"] >= min_pol].reset_index(drop=True)
        self.df = d
        self.n = len(d)
        self.rr2 = (d["regime"].astype(str) == "RR2").to_numpy()
        self.leg = (d["regime"].astype(str) == "legacy").to_numpy()
        self.score = d["score"].to_numpy(float)
        self.score0 = self.score.copy()
        self.expo = d["expo"].to_numpy(float)
        self.earned = d["earned"].to_numpy(float)
        self.pos = d[pos].to_numpy(float)
        self.paid = d[paid].to_numpy(float)
        self.state = d["state"].astype(str).to_numpy()
        self.clus = d[cluster].astype(str).to_numpy()
        tr, inv = np.unique(self.clus, return_inverse=True)
        order = np.argsort(inv, kind="mergesort")
        bounds = np.searchsorted(inv[order], np.arange(len(tr) + 1))
        self.n_clusters = len(tr)
        # flat cluster index: identical draws to g2lib.CellArrays.draw_indices
        # (same rng call, same row order) but without a Python-level concat.
        self.flat = order
        self.cstart = bounds[:-1]
        self.clen = np.diff(bounds)

    def set_pos(self, arr):
        self.pos = np.asarray(arr, float)

    def auc(self, mask, idx=None, score=None):
        s = self.score if score is None else score
        m = mask if idx is None else mask[idx]
        if idx is None:
            return wauc(s[m], self.pos[m], self.expo[m])
        return wauc(s[idx][m], self.pos[idx][m], self.expo[idx][m])

    def delta(self, idx=None, score=None):
        a = self.auc(self.rr2, idx, score)
        b = self.auc(self.leg, idx, score)
        return (a - b) if np.isfinite(a) and np.isfinite(b) else np.nan

    def draw(self, rng):
        pick = rng.integers(0, self.n_clusters, self.n_clusters)
        lens = self.clen[pick]
        tot = int(lens.sum())
        off = np.repeat(np.cumsum(lens) - lens, lens)
        pos = np.arange(tot) - off + np.repeat(self.cstart[pick], lens)
        return self.flat[pos]

    def boot_delta(self, b=B, seed=SEED, score=None):
        rng = np.random.default_rng(seed)
        v = np.empty(b)
        for i in range(b):
            v[i] = self.delta(idx=self.draw(rng), score=score)
        v = v[np.isfinite(v)]
        return {"lo": float(np.percentile(v, 2.5)),
                "hi": float(np.percentile(v, 97.5)),
                "se": float(v.std(ddof=1)), "n": int(len(v))}


def load_w1():
    return pd.read_parquet(PROC / "panel_w1.parquet")


def excludes_zero(ci):
    return bool(ci["lo"] > 0 or ci["hi"] < 0)


def verdict3(value, overturn_pred, survive_pred):
    if overturn_pred(value):
        return "OVERTURNED"
    if survive_pred(value):
        return "SURVIVES"
    return "WEAKENED"
