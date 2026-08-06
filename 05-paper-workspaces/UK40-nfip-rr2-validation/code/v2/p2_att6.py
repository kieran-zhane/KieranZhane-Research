"""A6, attacking C6: can any specification show an RR2.0 discrimination gain?

Register A6. Power-increasing, bias-removing enumeration over the dimensions
the pipeline varies: geography x cell minimum x weighting x discriminand x
window. Every cell carries a tract-clustered bootstrap (B=1000, rng(0)) and its
own MDE at 80 per cent power (2.8 x se, the rule in code/04_g2_headline.py).
OVERTURNED if the bootstrap lower bound exceeds zero in any cell whose own MDE
is at or below 0.033, or if T_max >= 0.033 with L(T_max) > -0.005. WEAKENED if
T_max >= 0.033 with L(T_max) <= -0.005. Otherwise SURVIVES. Controls first; the
claim-true control also calibrates the multiplicity threshold.
"""

import itertools
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p2lib as L  # noqa: E402

SEED = 0
B = 1000
MDE_GATE = 0.033
DIMS = {"geo": ["tract", "bg"], "min_pol": [5, 10, 20, 50],
        "weighting": ["expo", "unweighted"],
        "disc": ["auc", "pauc", "lift"],
        "window": ["W1", "H1"]}
WIN = {"W1": (pd.Timestamp("2022-01-01"), pd.Timestamp("2023-01-01")),
       "H1": (pd.Timestamp("2022-01-01"), pd.Timestamp("2022-07-01"))}


class Store:
    """One (geography, window, cell minimum) panel, pre-ranked and pre-ordered
    so a bootstrap replicate is a multiplicity vector, not a gather."""

    def __init__(self, df, min_pol):
        d = df[(df["n_pol"] >= min_pol) & np.isfinite(df["score"])]
        d = d.reset_index(drop=True)
        self.n = len(d)
        self.rr2 = (d["regime"].to_numpy() == "RR2")
        s = d["score"].to_numpy(float)
        u, self.code = np.unique(s, return_inverse=True)
        self.K = len(u)
        self.order = np.argsort(s, kind="mergesort")
        self.expo = d["expo"].to_numpy(float)
        self.clm = d["clm_n"].to_numpy(float)
        tr, self.tract_idx = np.unique(d["tract"].to_numpy(),
                                       return_inverse=True)
        self.n_tracts = len(tr)
        self.claims_rr2 = float(self.clm[self.rr2].sum())
        self.claims_leg = float(self.clm[~self.rr2].sum())

    def draw(self, rng):
        """Tract-cluster bootstrap. Every row in a resampled tract carries that
        tract's draw count, so the replicate is a multiplicity vector."""
        cnt = np.bincount(rng.integers(0, self.n_tracts, self.n_tracts),
                          minlength=self.n_tracts).astype(float)
        return cnt[self.tract_idx]


def _auc_w(S, pw, nw):
    p = np.bincount(S.code, weights=pw, minlength=S.K)
    n = np.bincount(S.code, weights=nw, minlength=S.K)
    den = p.sum() * n.sum()
    if den <= 0:
        return np.nan
    below = np.concatenate(([0.0], np.cumsum(n)[:-1]))
    return float((p * (below + 0.5 * n)).sum() / den)


def _top_decile(S, pw, nw):
    tot = (pw + nw)[S.order]
    c = np.cumsum(tot)
    if c[-1] <= 0:
        return None
    k = np.zeros(S.n, bool)
    k[S.order[c > 0.9 * c[-1]]] = True
    return k


def deltas(S, m):
    """All weighting x discriminand deltas for one replicate multiplicity m."""
    out = {}
    for wname in DIMS["weighting"]:
        if wname == "expo":
            pos, neg = S.clm, S.expo
        else:
            pos, neg = (S.clm > 0).astype(float), (S.clm == 0).astype(float)
        vals = {}
        for rname, r in (("RR2", S.rr2), ("legacy", ~S.rr2)):
            pw, nw = m * pos * r, m * neg * r
            v = {"auc": _auc_w(S, pw, nw)}
            k = _top_decile(S, pw, nw)
            if k is None or pw.sum() <= 0 or nw.sum() <= 0:
                v["pauc"] = v["lift"] = np.nan
            else:
                v["pauc"] = _auc_w(S, pw * k, nw * k)
                qp = pw[k].sum() / pw.sum()
                qn = nw[k].sum() / nw.sum()
                v["lift"] = qp * (1 - qn) + 0.5 * (qp * qn
                                                   + (1 - qp) * (1 - qn))
            vals[rname] = v
        for dname in DIMS["disc"]:
            a, b = vals["RR2"][dname], vals["legacy"][dname]
            out[(wname, dname)] = ((a - b) if np.isfinite(a) and np.isfinite(b)
                                   else np.nan)
    return out


def table(panels):
    rows = []
    for geo, win, mn in itertools.product(DIMS["geo"], DIMS["window"],
                                          DIMS["min_pol"]):
        S = Store(panels[(geo, win)], mn)
        if S.n < 50 or S.claims_leg < 1 or S.claims_rr2 < 1:
            continue
        point = deltas(S, np.ones(S.n))
        rng = np.random.default_rng(SEED)
        acc = {k: np.empty(B) for k in point}
        for i in range(B):
            d = deltas(S, S.draw(rng))
            for k in point:
                acc[k][i] = d[k]
        for (wname, dname), v in point.items():
            a = acc[(wname, dname)]
            a = a[np.isfinite(a)]
            if len(a) < 50 or not np.isfinite(v):
                continue
            se = float(a.std(ddof=1))
            rows.append({"geo": geo, "window": win, "min_pol": mn,
                         "weighting": wname, "disc": dname, "T": float(v),
                         "lo": float(np.percentile(a, 2.5)),
                         "hi": float(np.percentile(a, 97.5)),
                         "se": se, "mde": 2.8 * se, "cells": S.n,
                         "claims_rr2": S.claims_rr2,
                         "claims_leg": S.claims_leg})
        print(f"    {geo}/{win}/min{mn}: {S.n:,} cells done", flush=True)
    return pd.DataFrame(rows)


def evaluate(df, tau=MDE_GATE, mde_gate=MDE_GATE):
    """The register uses 0.033 in two distinct roles: a POWER gate on limb 1
    (only cells whose own MDE is at or below it may carry a positive finding)
    and an EFFECT threshold on limb 2. The registered multiplicity repair
    raises the effect threshold tau; the power gate is not a multiplicity
    threshold and is held at 0.033."""
    if not len(df):
        return {"verdict": "OVERTURNED", "n_cells": 0}
    i = df["T"].idxmax()
    T_max, L_max = float(df.loc[i, "T"]), float(df.loc[i, "lo"])
    powered = df[df["mde"] <= mde_gate]
    sig = powered[powered["lo"] > 0]
    over = bool(len(sig)) or (T_max >= tau and L_max > -0.005)
    weak = (not over) and (T_max >= tau and L_max <= -0.005)
    return {"T_max": T_max, "L_at_T_max": L_max,
            "mde_at_T_max": float(df.loc[i, "mde"]),
            "cell_at_T_max": (f"{df.loc[i, 'geo']}/{df.loc[i, 'window']}/"
                              f"min{df.loc[i, 'min_pol']}/"
                              f"{df.loc[i, 'weighting']}/{df.loc[i, 'disc']}"),
            "n_cells": int(len(df)),
            "tau": float(tau), "mde_gate": float(mde_gate),
            "n_cells_mde_le_gate": int(len(powered)),
            "n_cells_significant_positive": int(len(sig)),
            "significant_cells": [f"{r.geo}/{r.window}/min{r.min_pol}/"
                                  f"{r.weighting}/{r.disc}"
                                  for r in sig.itertuples()][:10],
            "min_mde": float(df["mde"].min()),
            "verdict": ("OVERTURNED" if over
                        else ("WEAKENED" if weak else "SURVIVES"))}


def build(mode="real", seed=SEED):
    pol, clm = L.load()
    out = {}
    rng = np.random.default_rng(seed)
    for geo, win in itertools.product(DIMS["geo"], DIMS["window"]):
        wa, wb = WIN[win]
        book = pol[(pol["eff"] >= pd.Timestamp("2021-01-01"))
                   & (pol["eff"] < pd.Timestamp("2023-01-01"))]
        g = L.cell_panel(book, clm, geo, wa, wb)
        s = g["score"].to_numpy(float)
        if mode == "outcome":
            r = (g["regime"].to_numpy() == "RR2")
            rate = g["clm_n"].to_numpy(float) / np.maximum(
                g["expo"].to_numpy(float), 1e-9)
            sd = rate.std() if rate.std() > 0 else 1.0
            s = np.where(r, rate + rng.normal(0, sd, len(g)), s)
        elif mode == "common":
            ok = np.isfinite(s) & (s > 0)
            mu, sg = np.log(s[ok]).mean(), np.log(s[ok]).std()
            s = np.exp(rng.normal(mu, sg, len(g)))
        g = g.copy()
        g["score"] = s
        out[(geo, win)] = g
    return out


def cached(mode):
    """Compute a specification table once and cache it, so the multiplicity
    repair and any re-adjudication are instant."""
    f = L.P2 / f"att6_table_{mode}.parquet"
    if f.exists():
        return pd.read_parquet(f)
    print(f"  building {mode} table ...", flush=True)
    df = table(build(mode))
    df.to_parquet(f, index=False)
    return df


def main():
    print("=" * 74)
    print("A6 on C6  -  controls first")
    print("=" * 74)
    n = int(np.prod([len(v) for v in DIMS.values()]))
    print(f"  specification space: {n} cells "
          f"({' x '.join(f'{k}:{len(v)}' for k, v in DIMS.items())})")
    res = {"attack": "A6", "claim": "C6", "space": n, "dims": DIMS}
    cf = evaluate(cached("outcome"))
    print(f"  CLAIM-FALSE control (RR2.0 score = outcome + noise): "
          f"T_max={cf['T_max']:+.4f} L={cf['L_at_T_max']:+.4f} "
          f"powered-positive cells={cf['n_cells_significant_positive']} "
          f"-> {cf['verdict']}", flush=True)
    tc = cached("common")
    tau = MDE_GATE
    ct = evaluate(tc, tau)
    ct0 = dict(ct)
    while ct["verdict"] != "SURVIVES" and tau < 1.0:
        tau = round(tau + 0.005, 4)
        ct = evaluate(tc, tau)
    print(f"  CLAIM-TRUE  control (both scores from one common law): "
          f"T_max={ct['T_max']:+.4f} L={ct['L_at_T_max']:+.4f}; at the "
          f"registered tau=0.033 -> {ct0['verdict']} "
          f"({ct0['n_cells_significant_positive']} powered-positive cells); "
          f"multiplicity repair reaches {ct['verdict']} at tau={tau}",
          flush=True)
    res["control_false"], res["control_true"] = cf, ct
    res["control_true_at_registered_tau"] = ct0
    res["tau_used"] = tau
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    res["admissible"] = bool(ok)
    if not ok:
        res["verdict"] = "INADMISSIBLE"
        print("\n  ADMISSIBILITY FAILED - real data not touched.")
    else:
        rt = cached("real")
        r = evaluate(rt, tau)
        res["real"] = r
        res["real_at_registered_tau"] = evaluate(rt, MDE_GATE)
        res["real_table"] = rt.round(5).to_dict("records")
        res["verdict"] = r["verdict"]
        print(f"\n  REAL: T_max={r['T_max']:+.4f} at {r['cell_at_T_max']} "
              f"(L={r['L_at_T_max']:+.4f}, MDE={r['mde_at_T_max']:.4f}); "
              f"{r['n_cells_mde_le_gate']}/{r['n_cells']} cells clear the MDE "
              f"gate; {r['n_cells_significant_positive']} significant positive "
              f"-> {r['verdict']}")
        print(f"  smallest per-cell MDE in the space: {r['min_mde']:.4f}")
    (L.RESULTS / "v2p2_att6.json").write_text(
        json.dumps(res, indent=2, default=float))
    return res


if __name__ == "__main__":
    main()
