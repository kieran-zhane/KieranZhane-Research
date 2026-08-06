"""A6: "about two thousand loans suffice" is a minimum-budget claim from one draw.

Registered condition (A6), med(b) and p10(b) at alpha = 0.1:
  OVERTURNED if p10(2000) < 0.850, OR med(2000) < 0.880, OR med(1000) >= 0.890.
  WEAKENED   if 0.850 <= p10(2000) < 0.880, or the smallest budget reaching
             p10 >= 0.880 differs from 2,000 by more than a factor of two.
  SURVIVES   if p10(2000) >= 0.880 and med(1000) < 0.890.
R >= 50 redraws; a geometric budget grid with at least three points strictly
between 0 and 2,000.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import (FEATURES, SEED, cp, derive_alphas, dump, label_at, load_panel,
                     worst)  # noqa: E402

H = 60
R = 60
REDRAW_SEEDS = [4000 + 7 * i for i in range(R)]


def budget_grid(max_b, start=250, ratio=np.sqrt(2.0)):
    g, b = [], float(start)
    while b <= max_b:
        g.append(int(round(b)))
        b *= ratio
    if 2000 not in g:
        g.append(2000)
    if int(max_b) not in g:
        g.append(int(max_b))
    return sorted(set(g))


def a6_curve(pool_p1, pool_y, test_p1, test_y, alphas, seeds=REDRAW_SEEDS):
    """Identical code path for the real run and both controls. ``pool`` is the
    in-regime recalibration population, disjoint from the evaluation set."""
    grid = budget_grid(min(len(pool_p1), 40_000))
    s_test = 1.0 - test_p1[test_y == 1]
    out = {"grid": grid, "R": len(seeds), "seeds": seeds, "by_alpha": {}}
    for alpha in alphas:
        rows = {}
        for b in grid:
            covs = []
            for sd in seeds:
                rs = np.random.default_rng(sd)
                idx = rs.choice(len(pool_y), size=b, replace=False)
                y, p = pool_y[idx], pool_p1[idx]
                nd = int(y.sum())
                q1 = cp.conformal_quantile(1.0 - p[y == 1], alpha) if nd else np.inf
                covs.append(float(np.mean(s_test <= q1)))
            c = np.array(covs)
            rows[b] = {"median": float(np.median(c)), "p10": float(np.percentile(c, 10)),
                       "p90": float(np.percentile(c, 90)),
                       "mean_defaults": float(np.mean([
                           pool_y[np.random.default_rng(sd).choice(
                               len(pool_y), size=b, replace=False)].sum()
                           for sd in seeds[:10]]))}
        out["by_alpha"][str(alpha)] = rows
    return out


def a6_verdict(curve):
    rows = curve["by_alpha"]["0.1"]
    grid = curve["grid"]

    def at(b):
        k = min(grid, key=lambda g: abs(g - b))
        return rows[k], k
    r2k, k2 = at(2000)
    r1k, k1 = at(1000)
    first = next((b for b in grid if rows[b]["p10"] >= 0.880), None)
    v = []
    if r2k["p10"] < 0.850 or r2k["median"] < 0.880 or r1k["median"] >= 0.890:
        v.append("OVERTURNED")
    if (0.850 <= r2k["p10"] < 0.880) or (first is None) or (
            first is not None and (first > 4000 or first < 1000)):
        v.append("WEAKENED")
    if r2k["p10"] >= 0.880 and r1k["median"] < 0.890:
        v.append("SURVIVES")
    if not v:
        v.append("WEAKENED")
    return {"verdict": worst(v), "budget_2000_used": k2, "budget_1000_used": k1,
            "p10_2000": r2k["p10"], "med_2000": r2k["median"],
            "med_1000": r1k["median"], "p10_1000": r1k["p10"],
            "first_budget_p10_ge_0880": first,
            "mean_defaults_at_2000": r2k["mean_defaults"]}


# --------------------------------------------------------------------------- #
def synth_pop(n, base_rate, tail, seed):
    """Synthetic in-regime population: defaulter nonconformity heavy-tailed or
    tight; non-defaulters concentrated at low nonconformity."""
    rs = np.random.default_rng(seed)
    y = (rs.random(n) < base_rate).astype(int)
    nd = int(y.sum())
    if tail == "heavy":
        s_def = np.clip(0.5 + 0.45 * rs.standard_t(1.5, size=nd) / 6.0, 0.01, 0.999)
    else:
        s_def = np.clip(rs.normal(0.85, 0.02, size=nd), 0.01, 0.999)
    s_non = np.clip(rs.normal(0.03, 0.01, size=n - nd), 0.001, 0.999)
    p1 = np.empty(n)
    p1[y == 1] = 1.0 - s_def
    p1[y == 0] = s_non
    return p1, y


def build_real(alphas):
    df0 = load_panel()
    df = df0[df0["date"] <= 202009].copy()
    df["y"] = label_at(df, H)
    pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=SEED)
    train = pre.iloc[:300_000]
    model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300).fit(
        train[FEATURES], train["y"])
    gfc = df[df["reg"] == "gfc"].sample(frac=1.0, random_state=1)
    pool = gfc.iloc[:40_000].copy()          # the paper's crisis recalibration slice
    test = gfc.iloc[40_000:100_000].copy()   # the paper's evaluation set
    for fr in (pool, test):
        fr["p1"] = model.predict_proba(fr[FEATURES])[:, 1]
    return pool["p1"].values, pool["y"].values, test["p1"].values, test["y"].values


def main():
    alphas = derive_alphas()
    out = {"horizon": H, "R": R, "alphas": alphas, "controls": {}, "real": {}}

    # CONTROL, CLAIM FALSE: true budget of order 20,000 loans.
    pp, py = synth_pop(200_000, 0.018, "heavy", 900)
    tp, ty = synth_pop(60_000, 0.018, "heavy", 901)
    cf = a6_curve(pp, py, tp, ty, alphas)
    out["controls"]["claim_false"] = {**a6_verdict(cf), "curve": cf["by_alpha"]["0.1"]}

    # CONTROL, CLAIM TRUE: tight scores where 2,000 suffice and 1,000 do not.
    pp, py = synth_pop(200_000, 0.20, "tight", 902)
    tp, ty = synth_pop(60_000, 0.20, "tight", 903)
    ct = a6_curve(pp, py, tp, ty, alphas)
    out["controls"]["claim_true"] = {**a6_verdict(ct), "curve": ct["by_alpha"]["0.1"]}

    # Constructibility scan: is ANY base rate consistent with both SURVIVES limbs?
    scan = {}
    for br in (0.05, 0.10, 0.20, 0.35, 0.50):
        a, b = synth_pop(200_000, br, "tight", 910), synth_pop(60_000, br, "tight", 911)
        c = a6_curve(a[0], a[1], b[0], b[1], alphas, seeds=REDRAW_SEEDS[:30])
        vd = a6_verdict(c)
        scan[str(br)] = {"p10_2000": vd["p10_2000"], "med_1000": vd["med_1000"],
                         "verdict": vd["verdict"]}
    out["claim_true_constructibility_scan"] = scan

    ok = (out["controls"]["claim_true"]["verdict"] == "SURVIVES"
          and out["controls"]["claim_false"]["verdict"] == "OVERTURNED")
    out["admissible"] = bool(ok)
    out["real_adjudicated"] = bool(ok)
    pp, py, tp, ty = build_real(alphas)
    c = a6_curve(pp, py, tp, ty, alphas)
    out["real"] = {**a6_verdict(c), "curve": c["by_alpha"]}
    dump("a6", out)
    ctv, cfv = out["controls"]["claim_true"], out["controls"]["claim_false"]
    print(f"A6 admissible={out['admissible']} true={ctv['verdict']} "
          f"(p10_2k={ctv['p10_2000']:.3f} med_1k={ctv['med_1000']:.3f}) "
          f"false={cfv['verdict']} (p10_2k={cfv['p10_2000']:.3f} med_2k={cfv['med_2000']:.3f})")
    print("  scan:", {k: (round(v['p10_2000'], 3), round(v['med_1000'], 3), v['verdict'])
                      for k, v in scan.items()})
    if out["real"]:
        r = out["real"]
        print(f"  REAL p10(2k)={r['p10_2000']:.3f} med(2k)={r['med_2000']:.3f} "
              f"med(1k)={r['med_1000']:.3f} first_p10>=.88 at {r['first_budget_p10_ge_0880']} "
              f"-> {r['verdict']}")


if __name__ == "__main__":
    main()
