"""Vectorised absorbed-OLS machinery for the v2 sweeps and Monte Carlos.

One `Cell` fixes a design (rows, treatment, controls, fixed effects, weights)
and can then estimate any number of outcome vectors on it at once. Verified
against `_common.hdfe` in 00_estimator_check.py and again inside each attack.
"""
import numpy as np
from scipy import sparse, stats


def _indicator(inv, n_lv, w):
    n = len(inv)
    return sparse.csr_matrix((w, (inv, np.arange(n))), shape=(n_lv, n))


def absorb_many(M, groups, w=None, tol=1e-10, maxit=5000):
    """Alternating projections on every column of M at once (weighted)."""
    n = M.shape[0]
    w = np.ones(n) if w is None else w
    ops = []
    for inv, n_lv in groups:
        A = _indicator(inv, n_lv, w)
        cnt = np.asarray(A @ np.ones(n)).ravel()
        cnt[cnt == 0] = 1.0
        ops.append((A, cnt, inv))
    for _ in range(maxit):
        M0 = M.copy()
        for A, cnt, inv in ops:
            sums = A @ M
            M -= (sums / cnt[:, None])[inv]
        if np.max(np.abs(M - M0)) < tol:
            break
    return M


def n_components(codes):
    offsets, total = [], 0
    for inv, n_lv in codes:
        offsets.append(total)
        total += n_lv
    parent = np.arange(total)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for i in range(len(codes[0][0])):
        first = codes[0][0][i] + offsets[0]
        for j in range(1, len(codes)):
            ra, rb = find(first), find(codes[j][0][i] + offsets[j])
            if ra != rb:
                parent[rb] = ra
    return len({find(v) for v in range(total)})


class Cell:
    """A fixed design: absorbs FE and controls once, estimates many outcomes."""

    def __init__(self, df, xcol, ctrl_cols, fe_cols, cluster="la_code",
                 weight_col=None, x_values=None):
        d = df
        self.n = len(d)
        self.w = (d[weight_col].to_numpy(float) if weight_col else
                  np.ones(self.n))
        self.codes = []
        for f in fe_cols:
            _, inv = np.unique(d[f].astype(str).to_numpy(), return_inverse=True)
            self.codes.append((inv, int(inv.max() + 1)))
        self.n_comp = n_components(self.codes)
        self.n_absorbed = sum(nl for _, nl in self.codes) - self.n_comp
        _, self.cl = np.unique(d[cluster].astype(str).to_numpy(),
                               return_inverse=True)
        self.G = int(self.cl.max() + 1)
        x = (d[xcol].to_numpy(float) if x_values is None else x_values)
        Cm = (d[ctrl_cols].to_numpy(float) if ctrl_cols
              else np.zeros((self.n, 0)))
        M = absorb_many(np.column_stack([x, Cm]).copy(), self.codes, self.w)
        xr, Cr = M[:, 0].copy(), M[:, 1:]
        if Cr.shape[1]:
            WC = Cr * self.w[:, None]
            proj = np.linalg.pinv(Cr.T @ WC) @ WC.T
            xr = xr - Cr @ (proj @ xr)
            self.Cr, self.proj = Cr, proj
        else:
            self.Cr, self.proj = None, None
        self.xr = xr
        self.k = 1 + Cm.shape[1]
        self.denom = float(xr @ (xr * self.w))
        self.cl_mat = _indicator(self.cl, self.G, np.ones(self.n))

    def fit(self, Y):
        """Y: (n,) or (n, R) raw outcomes. Returns dict of arrays."""
        Y = np.asarray(Y, dtype=float)
        one_d = Y.ndim == 1
        if one_d:
            Y = Y[:, None]
        if self.denom <= 0:
            nan = np.full(Y.shape[1], np.nan)
            return {"coef": nan, "se": nan, "p": nan}
        Yr = absorb_many(Y.copy(), self.codes, self.w)
        if self.Cr is not None:
            Yr = Yr - self.Cr @ (self.proj @ Yr)
        b = (self.xr * self.w) @ Yr / self.denom
        U = Yr - self.xr[:, None] * b[None, :]
        S = self.cl_mat @ (U * (self.xr * self.w)[:, None])
        meat = (S ** 2).sum(axis=0)
        K_total = self.k + self.n_absorbed
        c = (self.G / (self.G - 1)) * ((self.n - 1) /
                                       max(self.n - K_total, 1))
        var = meat / (self.denom ** 2) * c
        se = np.sqrt(np.abs(var))
        with np.errstate(divide="ignore", invalid="ignore"):
            t = b / se
        p = 2 * (1 - stats.t.cdf(np.abs(t), df=self.G - 1))
        out = {"coef": b, "se": se, "p": p}
        return {k: (v[0] if one_d else v) for k, v in out.items()}
