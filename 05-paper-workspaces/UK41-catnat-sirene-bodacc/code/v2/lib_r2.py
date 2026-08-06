"""UK-41 adversarial protocol v2, ROUND 2: shared machinery for attacks A7 to A10.

Adds row-level resampling (SIREN cluster and two-way Poisson multiplier) to the
frozen commune-cluster bootstrap of lib_v2, which is left untouched so that
scheme (a) reproduces the frozen interval exactly. SEED=0, deterministic.
"""

import sys
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_v2 import (Panel, V2OUT, REPS, N_AGE, N_SIZE, N_SECTION, arm, boot,  # noqa: E402,F401
                    cohort_communes, control_communes, lut_of, pct_ci)
from uk41_lib import PANEL, PROC, win_days, point_estimate  # noqa: E402,F401

SEED = 0
NCELL = N_SECTION * N_AGE * N_SIZE  # 352


def sirens():
    return pq.read_table(PANEL / "universe.parquet", columns=["siren"]) \
        .column("siren").to_numpy().astype(np.int64)


def cells_of(p, expo_codes, mask, age):
    size = p.size_lut[expo_codes[mask]]
    return (((p.section[mask].astype(np.int64) * N_AGE + age[mask].astype(np.int64))
             * N_SIZE) + size.astype(np.int64)).astype(np.int32)


def excess_cells(n1, e1, n0, e0):
    cov = (n1 > 0) & (n0 > 0)
    if not cov.any():
        return float("nan")
    N1 = n1[cov].sum()
    if N1 <= 0:
        return float("nan")
    p1 = e1[cov].sum() / N1
    p0 = float(np.sum((n1[cov] / N1) * (e0[cov] / n0[cov])))
    return float((p1 - p0) * 1000.0)


class RowArm:
    """One arm as rows, sorted by SIREN so the cluster weight expands with repeat.

    y_cols: dict name -> boolean outcome per row (before sorting).
    """

    def __init__(self, p, expo_codes, lut, mask, age, siren, y_cols):
        cell = cells_of(p, expo_codes, mask, age)
        sr = siren[mask]
        cc = expo_codes[mask]
        order = np.argsort(sr, kind="stable")
        self.cell = cell[order]
        self.siren = sr[order]
        self.commune_code = cc[order]
        self.y = {k: v[mask][order] for k, v in y_cols.items()}
        self.n_rows = int(self.cell.size)
        self.u_siren, inv = np.unique(self.siren, return_inverse=True)
        self.sid = inv.astype(np.int64)
        self.n_siren = int(self.u_siren.size)
        self.counts = np.bincount(self.sid, minlength=self.n_siren).astype(np.float64)
        # event row indices per outcome (sparse)
        self.ev = {k: np.nonzero(v)[0] for k, v in self.y.items()}
        self.ev_cell = {k: self.cell[i] for k, i in self.ev.items()}
        self.ev_sid = {k: self.sid[i] for k, i in self.ev.items()}
        self.ev_comm = {k: self.commune_code[i] for k, i in self.ev.items()}

    def agg(self, wrow, key):
        n = np.bincount(self.cell, weights=wrow, minlength=NCELL)
        e = np.bincount(self.ev_cell[key], weights=wrow[self.ev[key]], minlength=NCELL)
        return n, e

    def w_siren(self, w):
        return np.repeat(w, self.counts.astype(np.int64))


def boot_siren(exp, ctls, keys, reps=REPS, seed=SEED):
    """SIREN-cluster bootstrap. ctls: list of RowArm. Returns dict (ci, key) -> vec."""
    rng = np.random.default_rng(seed)
    out = np.empty((reps, len(ctls) * len(keys)))
    for b in range(reps):
        we = np.bincount(rng.integers(0, exp.n_siren, exp.n_siren),
                         minlength=exp.n_siren).astype(np.float64)
        wer = exp.w_siren(we)
        ea = {k: exp.agg(wer, k) for k in keys}
        wcs = []
        for c in ctls:
            wc = np.bincount(rng.integers(0, c.n_siren, c.n_siren),
                             minlength=c.n_siren).astype(np.float64)
            wcs.append(c.w_siren(wc))
        j = 0
        for ci, c in enumerate(ctls):
            for k in keys:
                n1, e1 = ea[k]
                n0, e0 = c.agg(wcs[ci], k)
                out[b, j] = excess_cells(n1, e1, n0, e0)
                j += 1
    return out


def boot_twoway(exp, ctls, keys, nv, n_siren_global, gid_exp, gid_ctls,
                reps=REPS, seed=SEED):
    """Two-way Poisson(1) multiplier over commune and SIREN, shared across arms."""
    rng = np.random.default_rng(seed)
    out = np.empty((reps, len(ctls) * len(keys)))
    for b in range(reps):
        wc = rng.poisson(1.0, size=nv + 1).astype(np.float64)
        ws = rng.poisson(1.0, size=n_siren_global).astype(np.float64)
        wer = wc[exp.commune_code] * ws[gid_exp]
        j = 0
        for ci, c in enumerate(ctls):
            wcr = wc[c.commune_code] * ws[gid_ctls[ci]]
            for k in keys:
                n1, e1 = exp.agg(wer, k)
                n0, e0 = c.agg(wcr, k)
                out[b, j] = excess_cells(n1, e1, n0, e0)
                j += 1
    return out


def ci_of(vec):
    return [float(np.nanpercentile(vec, 2.5)), float(np.nanpercentile(vec, 97.5))]
