#!/usr/bin/env python3
"""A9 (C6): "stable for any N at most 5" is evaluated on a grid with a hole.

Registered computation. Refit the M1 specification at every integer N from 1 to
100 clustered on the address key, and at the concentration values the data
actually contains above 100 up to the no-filter case, enumerated from the
concentration distribution. Report band A and band F odds ratios and clustered
p at every N, print the winning and losing N beside every claim, and report the
least favourable N inside the claimed-stable region N <= 5.

Falsification: OVERTURNED if at any integer N <= 5 band A's clustered p exceeds
0.05, or band F's point estimate falls below 1.380. WEAKENED if band A's
clustered p first exceeds 0.05 at N = 6 or N = 7. SURVIVES if band A holds
p < 0.05 for every N <= 5 and the first loss occurs at N >= 8.

Controls. FALSE: the same sweep with band shuffled within postcode area,
SEED=0; must return OVERTURNED at every N. TRUE: the same sweep on simulated
outcomes with a real band effect independent of concentration; must return
SURVIVES with no N <= 5 losing significance.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import RESULTS, dump, load_sample, rng  # noqa: E402
from _v2design import build_design, fit  # noqa: E402

STRIDE_ABOVE_100 = 12       # deviation: realised values >100 sampled at a stride


def one_n(df: pd.DataFrame, n: int, y: str, band_col: str) -> dict:
    sub = df[df["n_companies_at_address"] <= n]
    X, yv, dd = build_design(sub, y, band_col=band_col)
    res = fit(X, yv)
    g = dd["reg_addr_key"].astype("category").cat.codes.to_numpy()
    rc = fit(X, yv, groups=g, start=res.params)
    o = {"N": n, "n": int(len(dd)), "events": int(yv.sum()),
         "n_clusters": int(len(np.unique(g)))}
    for b in ("A", "F", "G"):
        nm = f"band_{b}"
        if nm in X.columns:
            o[f"band_{b}_or"] = round(float(np.exp(rc.params[nm])), 5)
            o[f"band_{b}_p_clustered"] = float(f"{rc.pvalues[nm]:.4e}")
            o[f"band_{b}_p_iid"] = float(f"{res.pvalues[nm]:.4e}")
    return o


def sweep(df: pd.DataFrame, y: str, grid: list[int], band_col: str = "band",
          tag: str = "") -> list[dict]:
    rows = []
    t0 = time.time()
    for n in grid:
        r = one_n(df, n, y, band_col)
        rows.append(r)
        print(f"  [{tag}] N={n:<9} n={r['n']:>7,} ev={r['events']:>6} "
              f"A_OR={r.get('band_A_or')} A_p={r.get('band_A_p_clustered')} "
              f"F_OR={r.get('band_F_or')}  ({time.time() - t0:.0f}s)", flush=True)
    return rows


def verdict(rows: list[dict]) -> dict:
    by_n = {r["N"]: r for r in rows}
    low = [r for r in rows if r["N"] <= 5]
    bad_a = [r["N"] for r in low if r.get("band_A_p_clustered", 1) > 0.05]
    bad_f = [r["N"] for r in low if r.get("band_F_or", 0) < 1.380]
    first_loss = None
    for r in sorted(rows, key=lambda x: x["N"]):
        if r.get("band_A_p_clustered", 1) > 0.05:
            first_loss = r["N"]
            break
    worst = max(low, key=lambda r: r.get("band_A_p_clustered", 1)) if low else None
    v = "SURVIVES"
    if bad_a or bad_f:
        v = "OVERTURNED"
    elif first_loss in (6, 7):
        v = "WEAKENED"
    return {"verdict": v, "N_le5_band_A_p_gt_0.05": bad_a,
            "N_le5_band_F_or_lt_1.380": bad_f,
            "first_N_losing_band_A_significance": first_loss,
            "least_favourable_N_in_claimed_region": (worst or {}).get("N"),
            "least_favourable_band_A_p": (worst or {}).get("band_A_p_clustered"),
            "least_favourable_band_F_or": (worst or {}).get("band_F_or"),
            "band_F_min_in_claimed_region": min(
                (r.get("band_F_or", np.nan) for r in low), default=None),
            "N_with_max_band_F": max(rows, key=lambda r: r.get("band_F_or", 0))["N"],
            "N_with_min_band_F": min(rows, key=lambda r: r.get("band_F_or", 1e9))["N"],
            "n_grid_points": len(by_n)}


def main() -> None:
    df = load_sample()
    conc = np.sort(df["n_companies_at_address"].unique())
    above = [int(x) for x in conc if x > 100]
    grid_real = list(range(1, 101)) + above[::STRIDE_ABOVE_100] + [int(conc.max())]
    grid_real = sorted(set(grid_real))
    grid_ctl = list(range(1, 101))
    out = {"attack": "A9", "claim": "C6",
           "realised_concentration_values": int(len(conc)),
           "realised_values_above_100": len(above),
           "grid_real_points": len(grid_real), "grid_control_points": len(grid_ctl),
           "deviation": (f"realised values above 100 sampled at stride "
                         f"{STRIDE_ABOVE_100} ({len(above[::STRIDE_ABOVE_100])} of "
                         f"{len(above)}) plus the maximum; every integer 1-100 run. "
                         "Controls run on 1-100 only. Compute bound; the adjudicated "
                         "region N<=7 is covered at every integer.")}

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: band shuffled within postcode area", flush=True)
    d2 = df.copy()
    r = rng(90)
    b = d2["band"].astype("object").to_numpy().copy()
    for _, idx in d2.groupby("postcode_area", observed=True).indices.items():
        s = b[idx].copy()
        r.shuffle(s)
        b[idx] = s
    d2["band_shuf"] = pd.Categorical(b, categories=list(d2["band"].cat.categories),
                                     ordered=True)
    cf_rows = sweep(d2, "open_insolvency", grid_ctl, band_col="band_shuf", tag="FALSE")
    cf_v = verdict(cf_rows)
    n_sig = sum(1 for r in cf_rows if r.get("band_A_p_clustered", 1) <= 0.05)
    out["control_false"] = {
        "verdict": cf_v, "rows": cf_rows,
        "n_N_with_band_A_significant": n_sig,
        "required": "OVERTURNED, band A not significant at any N",
        "passes": bool(cf_v["verdict"] == "OVERTURNED" and n_sig == 0)}
    print(f"CONTROL FALSE verdict={cf_v['verdict']} sig_at={n_sig}/100 "
          f"pass={out['control_false']['passes']}", flush=True)

    # ---------------------------------------------------------- CONTROL TRUE
    print("CONTROL TRUE: real band effect independent of concentration", flush=True)
    X, yv, dd = build_design(df[df["n_companies_at_address"] <= 5],
                             "open_insolvency")
    m1 = fit(X, yv)
    bmap = {c: float(m1.params[c]) for c in X.columns if c.startswith("band_")}
    Xf, yf, ddf = build_design(df, "open_insolvency")
    beta = np.zeros(Xf.shape[1])
    cols = list(Xf.columns)
    for j, c in enumerate(cols):
        if c in bmap:
            beta[j] = bmap[c]
        elif c in m1.params.index and not c.startswith("band_"):
            beta[j] = float(m1.params[c])
    eta = Xf.to_numpy(float) @ beta
    rate = float(df["open_insolvency"].mean())
    lo, hi = -40.0, 40.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if float(np.mean(1 / (1 + np.exp(-(eta + mid))))) > rate:
            hi = mid
        else:
            lo = mid
    eta = eta + (lo + hi) / 2
    d3 = ddf.copy()
    d3["y_sim"] = (rng(91).random(len(eta)) < 1 / (1 + np.exp(-eta))).astype(int)
    ct_rows = sweep(d3, "y_sim", grid_ctl, tag="TRUE")
    ct_v = verdict(ct_rows)
    out["control_true"] = {"verdict": ct_v, "rows": ct_rows,
                           "sim_event_rate": round(float(d3["y_sim"].mean()), 5),
                           "required": "SURVIVES, no N<=5 losing significance",
                           "passes": bool(ct_v["verdict"] == "SURVIVES")}
    print(f"CONTROL TRUE verdict={ct_v['verdict']} pass={out['control_true']['passes']}",
          flush=True)

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])
    if out["admissible"]:
        print("REAL SWEEP", flush=True)
        rows = sweep(df, "open_insolvency", grid_real, tag="REAL")
        out["real"] = {"rows": rows, **verdict(rows)}
        print("VERDICT:", out["real"]["verdict"], flush=True)
    else:
        out["real"] = {"skipped": "attack inadmissible; claim C6 UNTESTED by A9"}
    dump(out, RESULTS / "v2_a9.json")


if __name__ == "__main__":
    main()
