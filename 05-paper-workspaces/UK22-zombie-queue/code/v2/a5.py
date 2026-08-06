"""UK-22 v2: A5 joint age-by-detector grid, swept, plus the age-threshold curve."""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

import v2common as V
from v2common import AS_AT, PROC, RESULTS

BANDS = [(-np.inf, 2), (2, 3), (3, 5), (5, 10), (10, np.inf)]
LBL = ["<2", "2-3", "3-5", "5-10", "10+"]
AGES = [None] + [round(x * 0.5, 1) for x in range(0, 21)]


def band_of(a):
    if pd.isna(a):
        return "unknown"
    for (lo, hi), l in zip(BANDS, LBL):
        if lo <= a < hi:
            return l
    return "unknown"


def ref_weights() -> np.ndarray:
    tec = pd.read_parquet(os.path.join(PROC, "queue_panel.parquet"))
    ref = tec[tec.snapshot == "2023-02-14"].copy()
    ref["age_at_snap"] = ((pd.Timestamp("2023-02-14") - ref["incorporation_date"])
                          .dt.days / 365.25)
    ref["b"] = ref["age_at_snap"].map(band_of)
    w = ref[ref.matched].groupby("b")["cap_mw"].sum().reindex(LBL).fillna(0.0)
    return (w / w.sum()).to_numpy(float)


def dev_cap(proj, n_dev, cap=None):
    idx = proj["dev_idx"].to_numpy()
    has = ~pd.isna(idx)
    ii = np.where(has, np.nan_to_num(idx.astype(float), nan=0).astype(int), 0)
    c = proj["cap_mw"].to_numpy(float) if cap is None else cap
    out = np.zeros(n_dev)
    np.add.at(out, ii[has], c[has])
    return out


def flag_matrix(dev):
    pts = list(V.grid_points())
    F = np.empty((len(dev), len(pts)), dtype=bool)
    for i, g in enumerate(pts):
        F[:, i] = V.detect(dev, **g)
    return F, pts


def run_a5(proj, dev, tag, w_ref) -> dict:
    n = len(dev)
    capdev = dev_cap(proj, n)
    thin = V.thin_mask(dev)
    age = ((AS_AT - dev["incorporation_date"]).dt.days / 365.25).to_numpy(float)
    bidx = np.array([LBL.index(band_of(a)) if band_of(a) in LBL else -1
                     for a in age])
    TOT = float(proj["cap_mw"].sum())
    F, pts = flag_matrix(dev)
    G = (~F).astype(np.float32)

    rows, meta = [], []
    for a in AGES:
        m = np.ones(n, bool) if a is None else (np.nan_to_num(age, nan=-1) >= a)
        den = TOT if a is None else float(capdev[m].sum())
        ret = (TOT if a is None else float(capdev[m].sum())) / TOT
        rows.append(capdev * thin * m)
        meta.append(("raw", a, den, ret))
        for b in range(5):
            rows.append(capdev * thin * m * (bidx == b))
            meta.append((f"band{b}", a, float(capdev[m & (bidx == b)].sum()), ret))
    W = np.array(rows, dtype=np.float32)
    NUM = W @ G  # (len(meta), n_grid)

    cells = {}
    for j, (kind, a, den, ret) in enumerate(meta):
        if kind == "raw":
            cells[("raw", a)] = (100.0 * NUM[j] / den if den > 0
                                 else np.full(NUM.shape[1], np.nan), ret)
    for a in AGES:
        js = [j for j, mm in enumerate(meta) if mm[1] == a and mm[0] != "raw"]
        rates = np.zeros((5, NUM.shape[1]))
        wgt = np.zeros(5)
        for k, j in enumerate(js):
            den = meta[j][2]
            if den > 0:
                rates[k] = 100.0 * NUM[j] / den
                wgt[k] = w_ref[k]
        s = wgt.sum()
        std = (rates * (wgt / s)[:, None]).sum(axis=0) if s > 0 else \
            np.full(NUM.shape[1], np.nan)
        cells[("std", a)] = (std, cells[("raw", a)][1])

    best, btuple, bcell = np.inf, None, None
    n_ret = 0
    for (kind, a), (vals, ret) in cells.items():
        if ret < 0.50:
            continue
        n_ret += 1
        k = int(np.nanargmin(vals))
        if vals[k] < best:
            best, btuple, bcell = float(vals[k]), pts[k], (kind, a)
    res = {"tag": tag, "grid_points_detector": len(pts),
           "age_values": len(AGES), "cells_total": len(cells),
           "cells_retained_ge50pc": n_ret,
           "mJ": round(best, 4),
           "mJ_cell": {"leg": bcell[0], "min_age": bcell[1]},
           "mJ_tuple": {k: (str(v) if k == "K" and np.isinf(v) else v)
                        for k, v in btuple.items()},
           "verdict_grid": V.verdict3(best, 3.67, 4.12)}
    # published joint cell: primary detector, a = 3
    pi = [i for i, g in enumerate(pts)
          if g == {**V.PRIMARY, "K": 50}][0] if False else None
    for i, g in enumerate(pts):
        if (g["K"] == 50 and g["stem_on"] and g["lo"] == 2 and g["hi"] == 500
                and g["L1"] == 3 and g["L2"] == 8 and g["bigset"] == "base"):
            pi = i
            break
    res["theta_res_primary_a3"] = round(float(cells[("raw", 3.0)][0][pi]), 4)
    res["_curve"] = [{"a": a,
                      "retention": round(cells[("raw", a)][1], 4),
                      "primary": round(float(cells[("raw", a)][0][pi]), 4)}
                     for a in AGES if a is not None]
    return res


def modify(dev, proj, mode):
    from a1_a2_a3 import _override, resid_rows
    rr = resid_rows(dev)
    d = dev.copy()
    p = proj.copy()
    if mode == "false":
        d = _override(d, rr, {"n_at_addr": 2.0, "addr_big_ex": 1.0,
                              "group_at_addr": 0.0})
        inc = d["incorporation_date"].to_numpy().copy()
        inc[rr] = np.datetime64((AS_AT - pd.Timedelta(days=11 * 365)).date())
        d["incorporation_date"] = pd.to_datetime(inc)
        return p, d
    d = _override(d, rr, {"n_at_addr": 1.0, "addr_big_ex": 0.0,
                          "group_at_addr": 0.0, "n_at_stem1": 1.0,
                          "n_at_stem2": 1.0, "stem1_big_ex": 0.0,
                          "stem2_big_ex": 0.0})
    # residual projects hold identical capacity, total residual GW preserved
    idx = p["dev_idx"].to_numpy()
    isr = np.array([(not pd.isna(i)) and (int(i) in set(rr.tolist())) for i in idx])
    cap = p["cap_mw"].to_numpy(float).copy()
    cap[isr] = cap[isr].mean()
    p["cap_mw"] = cap
    # capacity-weighted uniform ages on [0, 20] inside each arm, so the retained
    # capacity fraction is identical in both arms at every threshold
    capdev = dev_cap(p, len(d))
    isres = np.zeros(len(d), bool)
    isres[rr] = True
    age = np.full(len(d), np.nan)
    present = capdev > 0
    for grp in (True, False):
        sel = np.where(present & (isres == grp))[0]
        if len(sel) == 0:
            continue
        w = capdev[sel]
        cum = (np.cumsum(w) - 0.5 * w) / w.sum()
        age[sel] = 20.0 * cum
    d["incorporation_date"] = AS_AT - pd.to_timedelta(
        np.where(np.isnan(age), 0, age) * 365.25, unit="D")
    d.loc[np.isnan(age), "incorporation_date"] = pd.NaT
    return p, d


if __name__ == "__main__":
    proj, dev = V.load_current()
    w_ref = ref_weights()
    pf, df_ = modify(dev, proj, "false")
    pt, dt = modify(dev, proj, "true")
    cf = run_a5(pf, df_, "control_claim_false", w_ref)
    ct = run_a5(pt, dt, "control_claim_true", w_ref)
    print("A5 control FALSE ->", cf["verdict_grid"], cf["mJ"])
    print("A5 control TRUE  ->", ct["verdict_grid"], ct["mJ"], ct["mJ_cell"])
    ok = cf["verdict_grid"] == "OVERTURNED" and ct["verdict_grid"] == "SURVIVES"
    real = run_a5(proj, dev, "real", w_ref) if ok else None
    if real:
        curve = real.pop("_curve")
        rep = abs(real["theta_res_primary_a3"] - 5.70) > 0.10
        real["reproduction_leg"] = {
            "theta_res_primary_a3": real["theta_res_primary_a3"],
            "published": 5.70, "fails": bool(rep)}
        real["verdict"] = "OVERTURNED" if (rep or real["verdict_grid"] ==
                                           "OVERTURNED") else real["verdict_grid"]
        print("A5 REAL ->", real["verdict"], real["mJ"], real["mJ_cell"],
              real["mJ_tuple"], "a3:", real["theta_res_primary_a3"])
        print("curve:", [(c["a"], c["primary"], c["retention"]) for c in curve[::4]])
        real["age_curve"] = curve
    for d in (cf, ct):
        d.pop("_curve", None)
    V.jdump({"A5": {"admissible": ok, "control_false": cf, "control_true": ct,
                    "real": real}}, os.path.join(RESULTS, "v2_a5.json"))
    print("wrote v2_a5.json")
