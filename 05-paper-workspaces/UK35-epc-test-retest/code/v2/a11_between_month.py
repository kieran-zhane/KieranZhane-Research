#!/usr/bin/env python3
"""A11 for K11. The between-month component is an artefact of the minimum-pairs
filter and of the trend. Statistic is the MINIMUM ratio over the 5 x 2 grid.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import PROC, SEED, admissible, dump

GRID = [0, 100, 200, 500, 1000]


def series_stats(months, rate, n, detrend):
    y = np.asarray(rate, float)
    nn = np.asarray(n, float)
    if len(y) < 4:
        return None
    if detrend:
        pr = [pd.Period(m, freq="M") for m in months]
        x = np.array([(p - pr[0]).n for p in pr], float)
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        y = y - X @ beta + y.mean()
    between = float(np.std(y, ddof=1))
    within = float(np.mean(np.sqrt(np.clip(np.asarray(rate, float)
                                           * (1 - np.asarray(rate, float)), 0, 1)
                                   / nn)))
    return {"months": int(len(y)), "between_sd_pp": round(between * 100, 5),
            "mean_within_sd_pp": round(within * 100, 5),
            "ratio": round(between / within, 5) if within > 0 else None}


def grid_stats(months, rate, n):
    cells = {}
    for mn in GRID:
        k = np.asarray(n) >= mn
        if k.sum() < 4:
            continue
        mm = [m for m, kk in zip(months, k) if kk]
        for det in (False, True):
            s = series_stats(mm, np.asarray(rate)[k], np.asarray(n)[k], det)
            if s:
                cells[f"min_n_{mn}|{'detrended' if det else 'raw'}"] = s
    vals = {k: v["ratio"] for k, v in cells.items() if v["ratio"] is not None}
    lo = min(vals, key=vals.get)
    return {"grid": cells, "minimum_ratio": vals[lo], "argmin_cell": lo,
            "cells_evaluated": len(vals)}


def verdict(g):
    r = g["minimum_ratio"]
    if r is None or r < 3.0:
        return "OVERTURNED"
    return "WEAKENED" if r < 5.0 else "SURVIVES"


def load_ew_monthly():
    ew = pd.read_parquet(PROC / "ew_pairs.parquet",
                         columns=["gap", "band0", "band1", "same_era",
                                  "same_rt", "fabric_strict", "day1"])
    g = ew["gap"].to_numpy()
    m = ((g >= 1) & (g <= 730) & ew["same_era"].to_numpy()
         & ew["same_rt"].to_numpy() & ew["fabric_strict"].to_numpy())
    d = ew[m]
    mo = pd.PeriodIndex(pd.to_datetime(d["day1"].to_numpy()
                                       .astype("datetime64[D]")),
                        freq="M").astype(str).to_numpy()
    dis = d["band0"].to_numpy() != d["band1"].to_numpy()
    t = pd.DataFrame({"m": mo, "d": dis}).groupby("m")["d"].agg(["size", "mean"])
    t = t.sort_index()
    return list(t.index), t["mean"].to_numpy(), t["size"].to_numpy()


def main():
    months, rate, n = load_ew_monthly()
    pooled = float((rate * n).sum() / n.sum())
    rng = np.random.default_rng(SEED)
    out = {"attack": "A11", "claim": "K11", "seed": SEED,
           "population": "England and Wales headline monthly series, "
                         "month of second certificate",
           "months_observed": len(months), "pooled_rate": round(pooled, 6)}

    cf_rate = rng.binomial(n, pooled) / n
    cfg = grid_stats(months, cf_rate, n)
    sd_inj = 0.10
    mrate = np.clip(pooled + rng.normal(0, sd_inj, len(n)), 0.001, 0.999)
    ct_rate = rng.binomial(n, mrate) / n
    ctg = grid_stats(months, ct_rate, n)
    out["control_false"] = {"construction": "iid binomial at the pooled rate "
                                            "with the observed monthly counts",
                            **cfg, "verdict": verdict(cfg)}
    out["control_true"] = {"construction": "injected between-month sd of 10 "
                                           "percentage points", **ctg,
                           "verdict": verdict(ctg)}
    out["control_false_verdict"] = verdict(cfg)
    out["control_true_verdict"] = verdict(ctg)
    out["attack_admissible"] = admissible(verdict(cfg), verdict(ctg))

    rg = grid_stats(months, rate, n)
    out["real"] = {**rg, "verdict": verdict(rg)}
    out["verdict"] = verdict(rg) if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a11_between_month", out))
    print("CF", out["control_false_verdict"], "CT", out["control_true_verdict"],
          "ADM", out["attack_admissible"], "REAL", out["verdict"],
          "min ratio", rg["minimum_ratio"], "at", rg["argmin_cell"])


if __name__ == "__main__":
    main()
