#!/usr/bin/env python3
"""A9 tail points, finished after the sweep process was killed at N = 150.

`a9_threshold_sweep.py` completed both controls and every real grid point from
N = 1 to N = 150 and was then killed by the OS on the next point, before it
could write `results/v2_a9.json`. Those rows are in `code/v2/a9.log`. This
script computes only the grid points that never ran, one per invocation of the
fit, writing each row to `code/v2/a9_tail.jsonl` as it lands so a second kill
loses at most one point.

The only change from the sweep's `one_n` is that the design is materialised once
as a single float64 array and the pandas frame is dropped before the fit, the
same measure `a1_pooled_interaction.py` took for the 485,112-row fits it had to
repeat. Identical columns in identical order, so identical arithmetic; it exists
because a 485,112 x 144 design held as a frame with three live copies is what
the OS killed.

The grid is re-derived from the concentration distribution exactly as the sweep
derives it. Nothing is written by hand.
"""
from __future__ import annotations

import gc
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import PROC  # noqa: E402
from _v2design import build_design, fit  # noqa: E402

HERE = Path(__file__).resolve().parent
LOG = HERE / "a9.log"
OUT = HERE / "a9_tail.jsonl"
DENSE_TO = 40
COARSE = [45, 50, 60, 70, 80, 90, 100]
TAIL_TARGETS = [150, 500, 2000]
COLS = ["open_insolvency", "band", "sic_section", "floor_area", "age_years",
        "postcode_area", "reg_addr_key", "n_companies_at_address"]


def done_from_log() -> set[int]:
    ns = set()
    for line in LOG.read_text().splitlines():
        if "[REAL]" in line:
            ns.add(int(line.split("N=")[1].split()[0]))
    return ns


def one_n(df: pd.DataFrame, n: int) -> dict:
    t0 = time.time()
    sub = df[df["n_companies_at_address"] <= n]
    X, yv, dd = build_design(sub, "open_insolvency")
    cols = list(X.columns)
    A = np.empty((X.shape[0], len(cols)), dtype=np.float64, order="F")
    for j, c in enumerate(cols):
        A[:, j] = X[c].to_numpy(dtype=np.float64)
    g = dd["reg_addr_key"].astype("category").cat.codes.to_numpy()
    o = {"N": n, "n": int(len(dd)), "events": int(yv.sum()),
         "n_clusters": int(len(np.unique(g)))}
    del X, dd, sub
    gc.collect()

    res = fit(A, yv)
    p_iid = np.asarray(res.pvalues, float).copy()
    start = np.asarray(res.params, float).copy()
    conv = bool(res.converged)
    del res
    gc.collect()
    rc = fit(A, yv, groups=g, start=start)
    par = np.asarray(rc.params, float).copy()
    pv = np.asarray(rc.pvalues, float).copy()
    del rc
    gc.collect()
    for b in ("A", "F", "G"):
        nm = f"band_{b}"
        if nm in cols:
            j = cols.index(nm)
            o[f"band_{b}_or"] = round(float(np.exp(par[j])), 5)
            o[f"band_{b}_p_clustered"] = float(f"{pv[j]:.4e}")
            o[f"band_{b}_p_iid"] = float(f"{p_iid[j]:.4e}")
    o["converged"] = conv
    o["secs"] = round(time.time() - t0, 1)
    del A, yv, g
    gc.collect()
    return o


def main() -> None:
    df = pd.read_parquet(PROC / "analysis_sample.parquet", columns=COLS)
    conc = np.sort(df["n_companies_at_address"].unique())
    above = [int(x) for x in conc if x > 100]
    tail = [int(above[int(np.argmin(np.abs(np.array(above) - t)))])
            for t in TAIL_TARGETS] if above else []
    grid = sorted(set(list(range(1, DENSE_TO + 1)) + COARSE + tail + [int(conc.max())]))
    have = done_from_log()
    if OUT.exists():
        have |= {json.loads(ln)["N"] for ln in OUT.read_text().splitlines() if ln.strip()}
    todo = [n for n in grid if n not in have]
    print(f"grid {len(grid)} points, {len(have)} already computed, "
          f"{len(todo)} to run: {todo}", flush=True)
    for n in todo:
        r = one_n(df, n)
        with open(OUT, "a") as fh:
            fh.write(json.dumps(r) + "\n")
        print(f"  [TAIL] N={r['N']:<7} n={r['n']:>7,} ev={r['events']:>6} "
              f"A_OR={r.get('band_A_or')} A_p={r.get('band_A_p_clustered')} "
              f"F_OR={r.get('band_F_or')} ({r['secs']}s)", flush=True)
    print("tail complete", flush=True)


if __name__ == "__main__":
    main()
