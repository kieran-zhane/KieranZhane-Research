"""UK-22 v2: A4 capacity-definition factorial applied to 7.44 and 4.17.

Factorial built programmatically from the register's own capacity fields:
  capacity column   x  within-project aggregator  x  population  x  blank rule
Every cell reports theta, theta_res(primary) and theta_res(maximal).
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

import v2common as V
from v2common import RAW, RESULTS

SNAP = pd.Timestamp("2026-07-17")
CAP_COLS = ["Cumulative Total Capacity (MW)", "MW Connected",
            "MW Increase / Decrease"]
AGGS = ["max_over_rows", "latest_effective", "latest_effective_le_snapshot",
        "sum_over_rows"]
POPS = ["all", "live_only"]
BLANKS = ["documented_fallback", "drop"]


def read_raw() -> pd.DataFrame:
    df = pd.read_csv(os.path.join(RAW, "tec-register-17-july-2026.csv"),
                     low_memory=False)
    df.columns = [c.replace("﻿", "").strip() for c in df.columns]
    df["pid"] = df["Project ID"].astype(str).str.slice(0, 15)
    df["eff"] = pd.to_datetime(df["MW Effective From"], errors="coerce")
    return df


def aggregate(df: pd.DataFrame, col: str, agg: str) -> pd.Series:
    d = df.sort_values(["pid", "MW Effective From"], na_position="first")
    v = pd.to_numeric(d[col], errors="coerce")
    d = d.assign(_v=v)
    if agg == "max_over_rows":
        return d.groupby("pid")["_v"].max()
    if agg == "sum_over_rows":
        return d.groupby("pid")["_v"].sum(min_count=1)
    if agg == "latest_effective":
        return d.groupby("pid")["_v"].last()
    if agg == "latest_effective_le_snapshot":
        dd = d[d["eff"].notna() & (d["eff"] <= SNAP)]
        s = dd.groupby("pid")["_v"].last()
        return s.reindex(d["pid"].unique())
    raise ValueError(agg)


def build_cells(df: pd.DataFrame, dev: pd.DataFrame) -> list[dict]:
    d = df.sort_values(["pid", "MW Effective From"], na_position="first")
    base = d.groupby("pid", as_index=False).agg(
        customer=("Customer Name", "first"), status=("Project Status", "last"))
    from common import norm_series
    base["norm"] = norm_series(base["customer"])
    pos = pd.Series(np.arange(len(dev)), index=dev["norm"])
    base["dev_idx"] = base["norm"].map(pos).astype("Int64")
    mwc = aggregate(d, "MW Connected", "max_over_rows")
    mwi = aggregate(d, "MW Increase / Decrease", "sum_over_rows")
    fallback = pd.concat([mwc, mwi], axis=1).max(axis=1)

    thin = V.thin_mask(dev)
    fp = V.detect(dev, **V.PRIMARY)
    fm = V.detect(dev, **V.MAXIMAL)
    cells = []
    for col in CAP_COLS:
        for agg in AGGS:
            s = aggregate(d, col, agg)
            for blank in BLANKS:
                cap = s.reindex(base["pid"])
                n_blank = int(cap.isna().sum())
                if blank == "documented_fallback":
                    cap = cap.fillna(fallback.reindex(base["pid"])).fillna(0.0)
                    keep_b = np.ones(len(base), bool)
                else:
                    keep_b = cap.notna().to_numpy()
                    cap = cap.fillna(0.0)
                for pop in POPS:
                    keep = keep_b & ((base["status"] != "Built").to_numpy()
                                     if pop == "live_only" else True)
                    c = cap.to_numpy(float) * keep
                    tot = float(c.sum())
                    rec = {"col": col, "agg": agg, "pop": pop, "blank": blank,
                           "projects_kept": int(keep.sum()),
                           "blank_cells": n_blank,
                           "register_gw": round(tot / 1000, 4)}
                    if tot <= 0 or keep.sum() == 0:
                        rec["discarded"] = "register capacity not positive"
                        cells.append(rec)
                        continue
                    ii = base["dev_idx"].to_numpy()
                    has = ~pd.isna(ii)
                    jj = np.where(has, np.nan_to_num(ii.astype(float), nan=0)
                                  .astype(int), 0)
                    for lbl, mask in [("theta", thin),
                                      ("theta_res_primary", thin & ~fp),
                                      ("theta_res_maximal", thin & ~fm)]:
                        sel = has & mask[jj]
                        rec[lbl] = round(100.0 * c[sel].sum() / tot, 4)
                    cells.append(rec)
    return cells


def judge(cells) -> dict:
    ok = [c for c in cells if "discarded" not in c]
    v = np.array([c["theta_res_primary"] for c in ok])
    lo, hi = float(v.min()), float(v.max())
    R = hi - lo
    if lo < 5.173 or R > 3.00:
        verd = "OVERTURNED"
    elif R >= 1.50:
        verd = "WEAKENED"
    else:
        verd = "SURVIVES"
    argl = ok[int(np.argmin(v))]
    argh = ok[int(np.argmax(v))]
    return {"cells_total": len(cells), "cells_kept": len(ok),
            "lo": round(lo, 4), "hi": round(hi, 4), "range": round(R, 4),
            "lo_cell": {k: argl[k] for k in ("col", "agg", "pop", "blank")},
            "hi_cell": {k: argh[k] for k in ("col", "agg", "pop", "blank")},
            "verdict": verd}


def synth_raw(proj: pd.DataFrame, dev: pd.DataFrame, mode: str) -> pd.DataFrame:
    """Synthetic register: one row per project, all three capacity fields equal
    (claim true); thin-standalone projects additionally carry a doubling peak
    followed by an equal reversal (claim false)."""
    thin = V.thin_mask(dev)
    fp = V.detect(dev, **V.PRIMARY)
    rd = thin & ~fp
    idx = proj["dev_idx"].to_numpy()
    isres = np.array([(not pd.isna(i)) and rd[int(i)] for i in idx])
    rows = []
    for i, (pid, cust, st, cap) in enumerate(zip(
            proj["pid"], proj["customer"], proj["status"],
            proj["cap_mw"].to_numpy(float))):
        if mode == "false" and isres[i]:
            rows.append((pid, cust, st, 2 * cap, 2 * cap, 2 * cap, "2020-01-01"))
            rows.append((pid, cust, st, cap, -cap, cap, "2021-01-01"))
        else:
            rows.append((pid, cust, st, cap, cap, cap, "2020-01-01"))
    df = pd.DataFrame(rows, columns=[
        "Project ID", "Customer Name", "Project Status", "MW Connected",
        "MW Increase / Decrease", "Cumulative Total Capacity (MW)",
        "MW Effective From"])
    df["pid"] = df["Project ID"].astype(str).str.slice(0, 15)
    df["eff"] = pd.to_datetime(df["MW Effective From"])
    return df


if __name__ == "__main__":
    proj, dev = V.load_current()
    cf = judge(build_cells(synth_raw(proj, dev, "false"), dev))
    ct = judge(build_cells(synth_raw(proj, dev, "true"), dev))
    print("A4 control FALSE ->", cf["verdict"], cf["lo"], cf["range"])
    print("A4 control TRUE  ->", ct["verdict"], ct["lo"], ct["range"])
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    cells = build_cells(read_raw(), dev) if ok else None
    real = judge(cells) if ok else None
    if real:
        print("A4 REAL ->", real["verdict"], real)
    V.jdump({"A4": {"admissible": ok, "control_false": cf, "control_true": ct,
                    "real": real, "cells": cells}},
            os.path.join(RESULTS, "v2_a4.json"))
    print("wrote v2_a4.json")
