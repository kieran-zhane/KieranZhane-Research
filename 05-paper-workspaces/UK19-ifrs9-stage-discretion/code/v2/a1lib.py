"""A1 machinery: the derived candidate grid and the minimum over it.

The grid is built from grid.json, which 00_grid.py derives programmatically.
Nothing in the dimension values is typed by hand here either.
"""

import json
import os

import numpy as np
import pandas as pd

import engine as E
import v2common as V

HERE = os.path.dirname(os.path.abspath(__file__))


def full_design(df, controls, nsa=False):
    """Fixed-layout design: every reference-date level, every control, every
    missing indicator. See engine.py for why this has the same column space as
    the published per-subsample design."""
    X = [np.ones((len(df), 1))]
    X.append(pd.get_dummies(df["Period"]).astype(float).to_numpy())
    if nsa:
        X.append(pd.get_dummies(df["NSA"]).astype(float).to_numpy())
    for c in controls:
        v = df[c].to_numpy(float)
        miss = ~np.isfinite(v)
        med = float(np.nanmedian(v[~miss])) if (~miss).any() else 0.0
        X.append(np.where(miss, med, v)[:, None])
        if miss.any():
            X.append(miss.astype(float)[:, None])
    return np.hstack(X)


class Grid:
    def __init__(self, p):
        with open(os.path.join(HERE, "grid.json")) as f:
            g = json.load(f)
        self.g = g
        MIX, QUALITY = V.control_blocks(p)
        self.p = p
        self.codes, self.banks = pd.factorize(p.LEI_Code)
        self.Q = {"S3": E.basis(full_design(p, MIX + QUALITY)),
                  "S4": E.basis(full_design(p, MIX + QUALITY, nsa=True))}
        self.d1 = [d["tag"] for d in g["d1"]]
        self.d3 = sorted({round(x, 6) for x in g["d3"]})
        Ti = p.groupby("LEI_Code").size()
        bb = p.groupby("LEI_Code")["gca_tot"].median()
        bc = p.groupby("LEI_Code")["w_core"].median()
        bs = p.groupby("LEI_Code")["scope_ratio_oth_vs_cre"].median()
        lei = p.LEI_Code.to_numpy()
        # enumerate distinct retained bank sets over D2 x D4 x D5 x D6
        self.cuts = []
        seen = {}
        for t in g["d2"]:
            for ib, b in enumerate(g["d4"]):
                for ic, c in enumerate(g["d5"]):
                    for isc, s in enumerate(g["d6"]):
                        keep = Ti.index[(Ti >= t) & (bb >= b) & (bc >= c) & (bs >= s)]
                        if len(keep) < 50:
                            continue
                        key = tuple(keep)
                        if key in seen:
                            continue
                        rows = np.flatnonzero(np.isin(lei, keep))
                        if len(rows) < 500:
                            continue
                        nb = int((pd.Series(self.codes[rows]).value_counts() >= 4).sum())
                        if nb < 50:
                            continue
                        seen[key] = 1
                        self.cuts.append({"minT": t, "q_book": g["deciles"][ib],
                                          "q_core": g["deciles"][ic],
                                          "q_scope": g["deciles"][isc],
                                          "min_book": b, "min_core": c, "min_scope": s,
                                          "rows": rows, "n_banks_ge4": nb,
                                          "n_obs": int(len(rows))})
        self.n_cells = len(self.cuts) * len(self.d1) * len(self.d3)

    def run(self, y, keep_top=10):
        """Minimum style share over every admissible cell of the cross product."""
        recs = []
        for cut in self.cuts:
            rows = cut["rows"]
            for tail in self.d3:
                yy = y
                if tail > 0:
                    lo, hi = np.quantile(y[rows], [tail, 1 - tail])
                    yy = y.copy()
                    yy[rows] = np.clip(y[rows], lo, hi)
                for sp in self.d1:
                    r, k = E.resid_on_basis(self.Q[sp], yy, rows)
                    vc = E.vc_fast(self.codes[rows], r, k)
                    if not np.isfinite(vc["style_share"]):
                        continue
                    recs.append((vc["style_share"], sp, tail, cut, vc, k))
        recs.sort(key=lambda z: z[0])
        top = []
        for s, sp, tail, cut, vc, k in recs[:keep_top]:
            top.append({"style_share": float(s), "spec": sp, "tail": tail,
                        "minT": cut["minT"], "q_book": cut["q_book"],
                        "q_core": cut["q_core"], "q_scope": cut["q_scope"],
                        "min_book_meur": cut["min_book"], "min_core": cut["min_core"],
                        "min_scope": cut["min_scope"],
                        "n_banks": vc["n_banks"], "n_obs": vc["n_obs"],
                        "sd_mu_pp": vc["sd_mu_pp"], "sd_eps_pp": vc["sd_eps_pp"],
                        "F": vc["F"], "df_between": vc["df_between"],
                        "df_within": vc["df_within"], "first_stage_rank": k})
        return (recs[0][0] if recs else np.nan), top, len(recs)
