"""A7 core: the equivalent-basis scale coefficient and the paired firm-cluster
bootstrap of ladder differences.

Register: attacks/ATTACK-REGISTER-V2.md, Attack A7.
"""

import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a1core as A  # noqa: E402
import v2lib as V  # noqa: E402

NBOOT = 2000


def add_scale_surge(cc):
    """03_attack.py lines 57-64, verbatim in effect."""
    d = cc.copy()
    s = d.sort_values(["nk", "pidx"])
    pm = s.groupby("nk")["z"].transform(lambda x: x.shift(1).expanding().mean())
    pc = s.groupby("nk")["z"].transform(
        lambda x: x.shift(1).expanding().count())
    d["scale"] = pm.reindex(d.index)
    d["n_prior"] = pc.reindex(d.index).fillna(0)
    d["surge"] = d["z"] - d["scale"]
    return d


class Boot:
    """Firm-resampling machinery shared by every limb."""

    def __init__(self, cc, zcol="z", assign=None):
        """assign: optional {key: event_row} replacing the roster events, used
        by the synthetic positive-control panels."""
        self.cc = cc
        self.z = cc[zcol].to_numpy(float)
        self.nk = cc["nk"].to_numpy()
        self.per = cc["pidx"].to_numpy(int)
        rows = {}
        for i, f in enumerate(self.nk):
            rows.setdefault(f, []).append(i)
        self.firm_rows = {f: np.asarray(sorted(v, key=lambda r: self.per[r]),
                                        dtype=int) for f, v in rows.items()}
        if assign is None:
            ev, exrows, post = V.build_events(cc)
            self.ev = ev
            self.keys = list(ev.keys())
            self.pre = {k: np.asarray(ev[k]["pre_indices"], int)
                        for k in self.keys}
            self.exiter_firms = {cc.at[i, "nk"] for i in exrows}
        else:
            self.ev = None
            self.keys = list(assign)
            self.pre = {}
            self.exiter_firms = set()
            for k, r in assign.items():
                f = self.nk[r]
                fr = self.firm_rows[f]
                self.pre[k] = fr[self.per[fr] <= self.per[r]]
                self.exiter_firms.add(f)
        self.ctrl_firms = np.array(sorted(f for f in self.firm_rows
                                          if f not in self.exiter_firms))
        self.all_firms = np.array(sorted(self.firm_rows))
        self.ctrl_rows = np.concatenate(
            [self.firm_rows[f] for f in self.ctrl_firms])
        # firm of each event key
        self.key_firm = {k: self.nk[self.pre[k][-1]] for k in self.keys}

    def case_row(self, k, h):
        p = self.pre[k]
        return int(p[-1 - h]) if len(p) > h else None

    def fit(self, ctrl_rows, case_rows):
        if len(case_rows) < 4:
            return np.nan
        z = np.concatenate([self.z[ctrl_rows], self.z[case_rows]])
        y = np.zeros(len(z))
        y[len(ctrl_rows):] = 1.0
        ok = np.isfinite(z)
        a, b, conv = A._newton(z[ok], y[ok])
        if not conv or not np.isfinite(b) or abs(b) > 15:
            return np.nan
        return float(b)

    def point(self, h, keys=None):
        keys = self.keys if keys is None else keys
        cr = [self.case_row(k, h) for k in keys]
        cr = [c for c in cr if c is not None]
        return self.fit(self.ctrl_rows, np.asarray(cr, int))

    def paired(self, specs, seed=0, nboot=NBOOT):
        """specs: list of (h, keys). Returns array (nboot, len(specs)) of
        log odds ratios computed on the SAME firm resample."""
        rng = np.random.default_rng(seed)
        nf = len(self.all_firms)
        out = np.full((nboot, len(specs)), np.nan)
        for d in range(nboot):
            pick = self.all_firms[rng.integers(0, nf, size=nf)]
            cr, cnt = [], {}
            for f in pick:
                cnt[f] = cnt.get(f, 0) + 1
                if f not in self.exiter_firms:
                    cr.append(self.firm_rows[f])
            crows = np.concatenate(cr) if cr else np.zeros(0, int)
            for j, (h, keys) in enumerate(specs):
                cs = []
                for k in keys:
                    f = self.key_firm[k]
                    m = cnt.get(f, 0)
                    if m == 0:
                        continue
                    r = self.case_row(k, h)
                    if r is None:
                        continue
                    cs.extend([r] * m)
                out[d, j] = self.fit(crows, np.asarray(cs, int))
        return out


def diff_ci(mat, i, j):
    d = mat[:, i] - mat[:, j]
    d = d[np.isfinite(d)]
    if len(d) < 100:
        return None, None, None, len(d)
    lo, hi = np.percentile(d, [2.5, 97.5])
    return float(np.median(d)), float(lo), float(hi), int(len(d))


def scale_basis(cc, assign=None):
    """logit = b z + g scale on the paper's own scale/surge frame.

    span{scale, surge} = span{scale, z}, so this is the same fit the paper
    reports, reparameterised. Returns g's odds ratio and clustered interval.
    """
    d = add_scale_surge(cc)
    if assign is None:
        ev, exrows, post = V.build_events(d)
        cases = [int(v["pre_indices"][-1]) for v in ev.values()]
    else:
        cases = [int(r) for r in assign.values()]
        exfirms = {d.at[r, "nk"] for r in cases}
        exrows = set(d.index[d["nk"].isin(exfirms)])
    cases = [i for i in cases
             if d.at[i, "n_prior"] >= 2 and pd.notna(d.at[i, "scale"])]
    ctrl = d.drop(index=sorted(exrows))
    ctrl = ctrl[(ctrl["n_prior"] >= 2) & ctrl["scale"].notna()
                & ctrl["z"].notna()]
    frame = pd.concat([d.loc[sorted(cases)].assign(event=1),
                       ctrl.assign(event=0)])
    frame = frame.dropna(subset=["z", "scale", "surge"])
    X = np.column_stack([np.ones(len(frame)),
                         frame["scale"].to_numpy(float),
                         frame["surge"].to_numpy(float)])
    y = frame["event"].to_numpy(float)
    g, ng = V.gcodes_of(frame["nk"])
    o_s, lo_s, hi_s, b_s, se_s, _ = V.fit_or(X, y, g, ng, col=1)
    o_g, lo_g, hi_g, b_g, se_g, _ = V.fit_or(X, y, g, ng, col=2)
    # equivalent basis: logit = b z + gg scale, gg = beta_scale - beta_surge
    X2 = np.column_stack([np.ones(len(frame)),
                          frame["z"].to_numpy(float),
                          frame["scale"].to_numpy(float)])
    o_z, lo_z, hi_z, b_z, se_z, _ = V.fit_or(X2, y, g, ng, col=1)
    o_gg, lo_gg, hi_gg, b_gg, se_gg, _ = V.fit_or(X2, y, g, ng, col=2)
    return {"joint_scale_or": o_s, "joint_surge_or": o_g,
            "basis_z_or": o_z, "basis_z_ci": [lo_z, hi_z],
            "conditional_scale_or": o_gg,
            "conditional_scale_ci": [lo_gg, hi_gg],
            "conditional_scale_beta": b_gg, "conditional_scale_se": se_gg,
            "events": int(y.sum()), "rows": int(len(frame))}


def verdict_scale(r):
    o = r["conditional_scale_or"]
    lo, hi = r["conditional_scale_ci"]
    if lo is None or not np.isfinite(o):
        return "OVERTURNED"
    if (lo <= 1.0 <= hi) or o < 1.50:
        return "OVERTURNED"
    return "SURVIVES"


def verdict_peak(lo, hi):
    if lo is None:
        return "OVERTURNED"
    return "OVERTURNED" if lo <= 0.0 <= hi else "SURVIVES"


def verdict_decay(lo, hi, mlo, mhi):
    if lo is None:
        return "OVERTURNED"
    if lo <= 0.0 <= hi:
        return "OVERTURNED"
    if mlo is not None and mlo <= 0.0 <= mhi:
        return "UNTESTED"
    return "SURVIVES"
