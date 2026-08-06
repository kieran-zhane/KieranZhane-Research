"""A4, attacking C4: is within-regime quintile monotonicity a coastal Ian artefact?

Register A4. For each regime, bootstrap the exposure-weighted quintile
loss-ratio vector (B=1000, tract clusters, rng(0)) and report M, the fraction
of replicates in which the five-element vector is monotone non-decreasing, in
four cuts: all claims, excluding all named events, within flood-zone group A,
within flood-zone group X. M_min is the minimum over the eight regime-by-cut
combinations. OVERTURNED if M_min < 0.50; WEAKENED if 0.50 <= M_min < 0.80.
Arms with fewer than 50 claims in a regime are excluded and printed.
Controls run first.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p2lib as L  # noqa: E402

SEED = 0
B = 1000
MIN_POL = 20
W1A, W1B = pd.Timestamp("2022-01-01"), pd.Timestamp("2023-01-01")


def cuts():
    pol, clm = L.load()
    book = pol[(pol["eff"] >= pd.Timestamp("2021-01-01"))
               & (pol["eff"] < W1B)]
    out = {}
    out["all"] = L.cell_panel(book, clm, "tract", W1A, W1B)
    out["ex_named"] = L.cell_panel(book, clm[~clm["named"]], "tract", W1A, W1B)
    z = L.cell_panel(book, clm, "tract", W1A, W1B, extra=("zg",))
    out["zone_A"] = z[z["zg"] == "A"].reset_index(drop=True)
    out["zone_X"] = z[z["zg"] == "X"].reset_index(drop=True)
    return out


def boot_lr(d, seed=SEED, b=B):
    """Tract-cluster bootstrap replicates of the quintile loss-ratio vector."""
    d = d[d["n_pol"] >= MIN_POL]
    sc = d["score"].to_numpy(float)
    ok = np.isfinite(sc)
    d, sc = d[ok], sc[ok]
    expo = d["expo"].to_numpy(float)
    earned = d["earned"].to_numpy(float)
    paid = d["clm_paid"].to_numpy(float)
    claims = d["clm_n"].to_numpy(float)
    tr, inv = np.unique(d["tract"].to_numpy(), return_inverse=True)
    order = np.argsort(inv, kind="mergesort")
    bd = np.searchsorted(inv[order], np.arange(len(tr) + 1))
    rows = [order[bd[i]:bd[i + 1]] for i in range(len(tr))]
    rng = np.random.default_rng(seed)
    V = []
    for _ in range(b):
        pick = rng.integers(0, len(tr), len(tr))
        idx = np.concatenate([rows[t] for t in pick])
        v = L.quintile_lr(sc[idx], expo[idx], earned[idx], paid[idx])
        if v is not None and np.all(np.isfinite(v)):
            V.append(v)
    V = np.asarray(V) if V else np.zeros((0, 5))
    return V, L.quintile_lr(sc, expo, earned, paid), float(claims.sum()), len(d)


def disp(V):
    """Mean over bins of the bootstrap standard deviation of log loss ratio."""
    if not len(V):
        return np.nan
    lv = np.log(np.clip(V, 1e-12, None))
    return float(np.mean(np.std(lv, axis=0, ddof=1)))


def m_stat(d, seed=SEED, b=B):
    V, base, claims, cells = boot_lr(d, seed, b)
    M = (float(np.mean(np.all(np.diff(V, axis=1) >= 0, axis=1)))
         if len(V) else np.nan)
    return {"M": M, "replicates": int(len(V)), "claims": claims,
            "cells": int(cells), "disp": disp(V),
            "quintile_lr": [None if not np.isfinite(x) else round(float(x), 4)
                            for x in (base if base is not None else [])]}


def make_increasing(dd, rng, sigma):
    """Strictly increasing quintile loss ratios with multiplicative lognormal
    cell noise of scale sigma, on the real cell frame and claim sparsity."""
    dd = dd.copy()
    m = ((dd["n_pol"] >= MIN_POL) & np.isfinite(dd["score"])).to_numpy()
    sc = dd.loc[m, "score"].to_numpy(float)
    ea = dd.loc[m, "earned"].to_numpy(float)
    ex = dd.loc[m, "expo"].to_numpy(float)
    pa = dd.loc[m, "clm_paid"].to_numpy(float)
    o = np.argsort(sc, kind="mergesort")
    ce = np.cumsum(ex[o])
    q = np.empty(len(sc), int)
    q[o] = np.clip((ce / ce[-1] * 5).astype(int), 0, 4)
    tgt = np.array([1.0, 2.0, 3.0, 4.0, 5.0])[q]
    noise = np.exp(rng.normal(0, sigma, len(sc)) - sigma ** 2 / 2)
    new = np.where(pa > 0, ea * tgt * noise, 0.0)
    dd["clm_paid"] = 0.0
    dd.loc[m, "clm_paid"] = new
    return dd


def evaluate(C, mode="real", rng=None, sigma=None):
    rows = {}
    for cut, d in C.items():
        for reg in ("RR2", "legacy"):
            dd = d[d["regime"] == reg].reset_index(drop=True).copy()
            if mode == "permute":
                m = (dd["n_pol"] >= MIN_POL).to_numpy()
                s = dd.loc[m, "score"].to_numpy(float).copy()
                rng.shuffle(s)
                dd.loc[m, "score"] = s
            elif mode == "increasing":
                dd = make_increasing(dd, rng, sigma[f"{cut}/{reg}"])
            r = m_stat(dd)
            rows[f"{cut}/{reg}"] = r
    powered = {k: v for k, v in rows.items() if v["claims"] >= 50}
    under = [k for k, v in rows.items() if v["claims"] < 50]
    if powered:
        kmin = min(powered, key=lambda k: powered[k]["M"])
        M_min = powered[kmin]["M"]
    else:
        kmin, M_min = None, np.nan
    verdict = ("OVERTURNED" if (not np.isfinite(M_min) or M_min < 0.50)
               else ("WEAKENED" if M_min < 0.80 else "SURVIVES"))
    return {"combos": {k: {"M": v["M"], "claims": v["claims"],
                           "cells": v["cells"], "quintile_lr": v["quintile_lr"]}
                       for k, v in rows.items()},
            "M_min": M_min, "argmin": kmin, "underpowered_excluded": under,
            "verdict": verdict}


def main():
    print("=" * 74)
    print("A4 on C4  -  controls first")
    print("=" * 74)
    C = cuts()
    # Noise calibration for the claim-true control. Only the BOOTSTRAP
    # DISPERSION of the quintile loss-ratio vector is read off the real panel
    # (the register's "matched to the observed bootstrap dispersion"); the
    # monotone fraction is not computed here.
    GRID = np.array([0.05, 0.1, 0.2, 0.4, 0.7, 1.0, 1.5, 2.0, 2.5])
    sigma, tgt = {}, {}
    rngc = np.random.default_rng(SEED)
    for cut, d in C.items():
        for reg in ("RR2", "legacy"):
            dd = d[d["regime"] == reg].reset_index(drop=True)
            V, _, _, _ = boot_lr(dd, SEED, 200)
            t = disp(V)
            tgt[f"{cut}/{reg}"] = t
            best = (np.inf, GRID[0])
            for s in GRID:
                Vs, _, _, _ = boot_lr(make_increasing(dd, rngc, s), SEED, 200)
                e = abs(disp(Vs) - t)
                if np.isfinite(e) and e < best[0]:
                    best = (e, float(s))
            sigma[f"{cut}/{reg}"] = best[1]
    print("  noise calibration (target bootstrap sd of log LR -> sigma): "
          + " ".join(f"{k}:{tgt[k]:.2f}->{sigma[k]:.2f}" for k in sigma))
    res = {"attack": "A4", "claim": "C4", "sigma_noise": sigma,
           "target_bootstrap_dispersion": tgt}
    cf = evaluate(C, "permute", np.random.default_rng(SEED))
    print(f"  CLAIM-FALSE control (within-regime score permutation): "
          f"M_min={cf['M_min']:.3f} @ {cf['argmin']} -> {cf['verdict']}")
    ct = evaluate(C, "increasing", np.random.default_rng(SEED), sigma)
    print(f"  CLAIM-TRUE  control (strictly increasing + matched noise): "
          f"M_min={ct['M_min']:.3f} @ {ct['argmin']} -> {ct['verdict']}")
    res["control_false"], res["control_true"] = cf, ct
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    res["admissible"] = bool(ok)
    if not ok:
        res["verdict"] = "INADMISSIBLE"
        print("\n  ADMISSIBILITY FAILED - real data not touched.")
    else:
        r = evaluate(C, "real")
        res["real"] = r
        res["verdict"] = r["verdict"]
        print("\n  REAL: " + "  ".join(
            f"{k}={v['M']:.3f}(n={v['claims']:.0f})"
            for k, v in r["combos"].items()))
        print(f"  M_min={r['M_min']:.3f} @ {r['argmin']}; excluded "
              f"{r['underpowered_excluded']} -> {r['verdict']}")
    (L.RESULTS / "v2p2_att4.json").write_text(
        json.dumps(res, indent=2, default=float))
    return res


if __name__ == "__main__":
    main()
