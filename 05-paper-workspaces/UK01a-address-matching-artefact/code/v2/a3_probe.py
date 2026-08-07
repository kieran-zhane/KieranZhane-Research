#!/usr/bin/env python3
"""Isolate the A3 sweep point that killed the process twice, at the same k.

Both invocations died immediately after the k = 50 flag set, during the next
one, with a link-function overflow warning and no traceback. This runs that one
point alone, printing resident memory at each stage, to establish whether the
cause is the fit's memory or something else before anything is changed.
"""
from __future__ import annotations

import gc
import os
import resource
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import INSOLVENT_STATUS, PROC  # noqa: E402
from _v2design import build_design, fit  # noqa: E402
from a3_leave_self_out import COLS, MIN_RESIDENTS, MIN_SHARE  # noqa: E402

K = int(sys.argv[1]) if len(sys.argv) > 1 else 75


def rss() -> str:
    return f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9:.2f}GB peak"


def main() -> None:
    t0 = time.time()
    df = pd.read_parquet(PROC / "analysis_sample.parquet", columns=COLS)
    ch = pd.read_parquet(PROC / "ch_addresses.parquet",
                         columns=["company_status", "reg_addr_key"])
    ch["ins"] = ch["company_status"].isin(INSOLVENT_STATUS)
    g = ch.groupby("reg_addr_key", observed=True)["ins"].agg(n="size", k="sum")
    del ch
    gc.collect()
    g.index = g.index.astype(object)
    d = df.merge(g, left_on="reg_addr_key", right_index=True, how="left")
    d["n"] = d["n"].fillna(1).astype(int)
    d["k"] = d["k"].fillna(0).astype(int)
    d["k_others"] = d["k"] - d["open_insolvency"].astype(int)
    d["others"] = d["n"] - 1
    d["share_others"] = np.where(d["others"] > 0, d["k_others"] / d["others"], 0.0)
    d["eligible"] = (d["n"] >= MIN_RESIDENTS) & (d["share_others"] >= MIN_SHARE)
    fl = (d["eligible"] & (d["k_others"] >= K)).to_numpy()
    print(f"k={K}: flag removes {fl.sum():,} firms, "
          f"{(fl & df['open_insolvency'].to_numpy()).sum():,} events, {rss()}", flush=True)
    sub = df[~fl]
    del d, g, df
    gc.collect()

    X, yv, dd = build_design(sub, "open_insolvency")
    cols = list(X.columns)
    print(f"design {X.shape[0]:,} x {X.shape[1]}, events {int(yv.sum()):,}, {rss()}",
          flush=True)
    ev_by_band = {c: int(yv[X[c].to_numpy() > 0].sum()) for c in cols
                  if c.startswith("band_")}
    n_by_band = {c: int((X[c].to_numpy() > 0).sum()) for c in cols
                 if c.startswith("band_")}
    print("band rows  ", n_by_band, flush=True)
    print("band events", ev_by_band, flush=True)
    A = np.empty((X.shape[0], len(cols)), dtype=np.float64, order="F")
    for j, c in enumerate(cols):
        A[:, j] = X[c].to_numpy(dtype=np.float64)
    grp = dd["reg_addr_key"].astype("category").cat.codes.to_numpy()
    del X, dd, sub
    gc.collect()
    print(f"array built, {len(np.unique(grp)):,} clusters, {rss()}", flush=True)

    res = fit(A, yv)
    print(f"iid fit converged={bool(res.converged)} "
          f"max|beta|={np.abs(np.asarray(res.params, float)).max():.3g} "
          f"{time.time() - t0:.0f}s {rss()}", flush=True)
    params = np.asarray(res.params, float).copy()
    del res
    gc.collect()
    rc = fit(A, yv, groups=grp, start=params)
    print(f"clustered fit done {time.time() - t0:.0f}s {rss()}", flush=True)
    for b in ("A", "F"):
        if f"band_{b}" in cols:
            j = cols.index(f"band_{b}")
            print(f"  band {b}: OR={np.exp(rc.params[j]):.5f} p={rc.pvalues[j]:.4e}",
                  flush=True)
    print("PID", os.getpid(), "done", flush=True)


if __name__ == "__main__":
    main()
