"""UK-22 v2: A7 age-standardised Gate 1 gap; A8 tenure-standardised progression."""
from __future__ import annotations

import os
import sys

import numpy as np
import pandas as pd

import v2common as V
from v2common import PROC, RESULTS, SEED

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from common import AS_AT, RAW, TEC_SNAPSHOTS  # noqa: E402

BANDS = [(-np.inf, 2), (2, 3), (3, 5), (5, 10), (10, np.inf)]
LBL = ["<2", "2-3", "3-5", "5-10", "10+"]


def band_of(a):
    if pd.isna(a):
        return "unknown"
    for (lo, hi), l in zip(BANDS, LBL):
        if lo <= a < hi:
            return l
    return "unknown"


# ===========================================================================
# A7
# ===========================================================================
def std_diff(df, w_ref):
    """Direct standardisation of the two capacity-weighted thin shares."""
    r, wts = {}, {}
    for b in LBL:
        s = df[df.band == b]
        g1 = s[s.g1]
        g0 = s[~s.g1]
        if g1["cap_mw"].sum() > 0 and g0["cap_mw"].sum() > 0:
            r[b] = (float(g1.loc[g1.thin, "cap_mw"].sum() / g1["cap_mw"].sum()),
                    float(g0.loc[g0.thin, "cap_mw"].sum() / g0["cap_mw"].sum()))
            wts[b] = w_ref.get(b, 0.0)
    tw = sum(wts.values())
    if tw <= 0:
        return float("nan"), {}
    d = sum(wts[b] / tw * (r[b][0] - r[b][1]) for b in r)
    detail = {b: {"gate1": round(r[b][0] * 100, 3), "nolabel": round(r[b][1] * 100, 3),
                  "weight": round(wts[b] / tw, 4),
                  "gate1_gw": round(float(df[(df.band == b) & df.g1]["cap_mw"].sum()) / 1000, 3),
                  "nolabel_gw": round(float(df[(df.band == b) & ~df.g1]["cap_mw"].sum()) / 1000, 3)}
           for b in r}
    return d * 100, detail


def a7_boot(df, w_ref, n=2000):
    """Developer-cluster bootstrap of the age-standardised difference, done as
    array sums over per-cluster x band x gate totals."""
    rng = np.random.default_rng(SEED)
    uq, inv = np.unique(df["cluster"].to_numpy(), return_inverse=True)
    bi = np.array([LBL.index(b) if b in LBL else -1 for b in df["band"]])
    g1 = df["g1"].to_numpy(bool)
    cap = df["cap_mw"].to_numpy(float)
    thin = df["thin"].to_numpy(bool)
    nC = len(uq)
    N = np.zeros((nC, 5, 2))
    D = np.zeros((nC, 5, 2))
    ok = bi >= 0
    np.add.at(D, (inv[ok], bi[ok], (~g1[ok]).astype(int)), cap[ok])
    np.add.at(N, (inv[ok], bi[ok], (~g1[ok]).astype(int)),
              cap[ok] * thin[ok])
    w = np.array([w_ref.get(b, 0.0) for b in LBL])
    draws = rng.integers(0, nC, size=(n, nC))
    out = np.empty(n)
    for i in range(n):
        Ni = N[draws[i]].sum(axis=0)
        Di = D[draws[i]].sum(axis=0)
        good = (Di[:, 0] > 0) & (Di[:, 1] > 0)
        ww = w * good
        s = ww.sum()
        if s <= 0:
            out[i] = np.nan
            continue
        r1 = np.divide(Ni[:, 0], Di[:, 0], out=np.zeros(5), where=Di[:, 0] > 0)
        r0 = np.divide(Ni[:, 1], Di[:, 1], out=np.zeros(5), where=Di[:, 1] > 0)
        out[i] = 100.0 * float(((r1 - r0) * ww).sum() / s)
    return float(np.nanmean(out)), float(np.nanpercentile(out, 2.5)), \
        float(np.nanpercentile(out, 97.5))


def run_a7(df, w_ref, tag):
    d, detail = std_diff(df, w_ref)
    m, lo, hi = a7_boot(df, w_ref)
    raw1 = float(df[df.g1 & df.thin]["cap_mw"].sum() / df[df.g1]["cap_mw"].sum()) * 100
    raw0 = float(df[~df.g1 & df.thin]["cap_mw"].sum() / df[~df.g1]["cap_mw"].sum()) * 100
    if d < 3.0 or (lo <= 0 <= hi):
        v = "OVERTURNED"
    elif d < 6.0:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return {"tag": tag, "raw_gate1_pc": round(raw1, 3), "raw_nolabel_pc": round(raw0, 3),
            "raw_diff_pts": round(raw1 - raw0, 3), "delta_std_pts": round(d, 3),
            "bootstrap": {"reps": 2000, "mean": round(m, 3), "lo95": round(lo, 3),
                          "hi95": round(hi, 3)}, "bands": detail, "verdict": v}


def a7_frame():
    tec = pd.read_parquet(os.path.join(PROC, "queue_panel.parquet"))
    cur = tec[tec.snapshot == "2026-07-17"].copy()
    cur["gate_lbl"] = cur["gate"].map({1.0: "Gate 1", 2.0: "Gate 2"}).fillna("no gate label")
    d = cur[cur.gate_lbl.isin(["Gate 1", "no gate label"])].copy()
    d["g1"] = d.gate_lbl == "Gate 1"
    d["band"] = d["age_yrs"].map(band_of)
    d["cluster"] = d["norm"].fillna("__U__" + d["pid"].astype(str))
    w = cur.groupby(cur["age_yrs"].map(band_of))["cap_mw"].sum()
    w = (w.reindex(LBL).fillna(0.0))
    w = (w / w.sum()).to_dict()
    return d, w


def a7_ctrl_false(d):
    rng = np.random.default_rng(SEED)
    e = d.copy()
    for b, idx in e.groupby("band").groups.items():
        idx = np.array(list(idx))
        v = e.loc[idx, "g1"].to_numpy().copy()
        rng.shuffle(v)
        e.loc[idx, "g1"] = v
    return e


def a7_ctrl_true(d):
    rng = np.random.default_rng(SEED)
    e = d.copy()
    g = rng.random(len(e)) < float(d.g1.mean())
    e["g1"] = g
    base = float(d.thin.mean())
    newthin = np.zeros(len(e), bool)
    for b in e["band"].unique():
        for grp in (True, False):
            sel = np.where((e["band"].to_numpy() == b) & (e["g1"].to_numpy() == grp))[0]
            if len(sel) == 0:
                continue
            cap = e["cap_mw"].to_numpy()[sel]
            target = (base + 0.06) if grp else max(base - 0.06, 0.0)
            order = sel[np.argsort(-cap)]
            tot, got = cap.sum(), 0.0
            for r in order:
                if got / tot >= target:
                    break
                newthin[r] = True
                got += e["cap_mw"].to_numpy()[r]
    e["thin"] = newthin
    return e


# ===========================================================================
# A8
# ===========================================================================
ADV = ["Consents Approved", "Under Construction/Commissioning", "Built"]


def a8_frame():
    tec = pd.read_parquet(os.path.join(PROC, "queue_panel.parquet"))
    cur = tec[tec.snapshot == "2026-07-17"].copy()
    n_snap = tec.groupby("pid")["snapshot"].nunique()
    first = tec.groupby("pid")["snapshot"].min()
    eff = {}
    for snap, fname in TEC_SNAPSHOTS:
        if snap != "2026-07-17":
            continue
        raw = pd.read_csv(os.path.join(RAW, fname), low_memory=False)
        raw.columns = [c.replace("﻿", "").strip() for c in raw.columns]
        raw["pid"] = raw["Project ID"].astype(str).str.slice(0, 15)
        e = pd.to_datetime(raw["MW Effective From"], errors="coerce")
        eff = raw.assign(e=e).groupby("pid")["e"].min()
    cur["tenure_snaps"] = cur["pid"].map(n_snap)
    cur["cohort"] = cur["pid"].map(first)
    cur["tenure_eff"] = (AS_AT - cur["pid"].map(eff)).dt.days / 365.25
    cur["advanced"] = cur["status"].isin(ADV)
    cur["cluster"] = cur["norm"].fillna("__U__" + cur["pid"].astype(str))
    return cur[cur.tier.isin(["A_none", "C_substantive"])].copy()


def strata(s, k=5):
    try:
        return pd.qcut(s, k, duplicates="drop").astype(str)
    except Exception:
        return pd.Series(["all"] * len(s), index=s.index)


def tenure_std(df, col):
    st = strata(df[col])
    df = df.assign(_s=st)
    w = df.groupby("_s").size()
    w = w / w.sum()
    num, tw = 0.0, 0.0
    detail = {}
    for s, g in df.groupby("_s"):
        a = g[g.tier == "A_none"]
        c = g[g.tier == "C_substantive"]
        if len(a) == 0 or len(c) == 0:
            continue
        dd = c["advanced"].mean() - a["advanced"].mean()
        num += w[s] * dd
        tw += w[s]
        detail[str(s)] = {"nA": int(len(a)), "nC": int(len(c)),
                          "rateA": round(float(a["advanced"].mean()) * 100, 2),
                          "rateC": round(float(c["advanced"].mean()) * 100, 2),
                          "diff_C_minus_A": round(float(dd) * 100, 2)}
    return (100.0 * num / tw if tw > 0 else float("nan")), detail


def loo_min(df):
    a = df[df.tier == "A_none"]
    c = df[df.tier == "C_substantive"]
    devs = sorted(set(df["cluster"]))
    vals = []
    for d in devs:
        aa = a[a.cluster != d]
        cc = c[c.cluster != d]
        if len(aa) == 0 or len(cc) == 0:
            continue
        vals.append(100.0 * (cc["advanced"].mean() - aa["advanced"].mean()))
    return float(np.min(vals)), float(np.max(vals)), len(devs)


def run_a8(df, tag):
    raw = 100.0 * (df[df.tier == "C_substantive"]["advanced"].mean() -
                   df[df.tier == "A_none"]["advanced"].mean())
    res = {"tag": tag, "raw_diff_pts": round(raw, 3)}
    for col in ["tenure_snaps", "tenure_eff"]:
        d, det = tenure_std(df, col)
        res[f"std_{col}"] = round(d, 3)
        res[f"strata_{col}"] = det
    lo, hi, nd = loo_min(df)
    res["loo_min"] = round(lo, 3)
    res["loo_max"] = round(hi, 3)
    res["distinct_developers"] = nd
    res["distinct_developers_tierA"] = int(df[df.tier == "A_none"]["cluster"].nunique())
    res["distinct_developers_tierC"] = int(df[df.tier == "C_substantive"]["cluster"].nunique())
    coh = {}
    for c, g in df.groupby("cohort"):
        a = g[g.tier == "A_none"]
        cc = g[g.tier == "C_substantive"]
        if len(a) >= 30 and len(cc) > 0:
            coh[str(c)] = round(100.0 * (cc["advanced"].mean() - a["advanced"].mean()), 3)
    res["cohorts_ge30_tierA"] = coh
    below = sum(1 for v in coh.values() if v < 8.0)
    res["cohorts_below_8"] = below
    stds = [res["std_tenure_snaps"], res["std_tenure_eff"]]
    if min(stds) < 8.0 or res["loo_min"] < 8.0 or (coh and below > len(coh) / 2):
        v = "OVERTURNED"
    elif min(stds) < 15.0:
        v = "WEAKENED"
    else:
        v = "SURVIVES" if res["loo_min"] >= 15.0 else "WEAKENED"
    res["verdict"] = v
    return res


def a8_ctrl_false(df):
    rng = np.random.default_rng(SEED)
    e = df.copy()
    for col in ["tenure_snaps"]:
        pass
    st = strata(e["tenure_snaps"])
    e["_s"] = st
    for s, idx in e.groupby("_s").groups.items():
        idx = np.array(list(idx))
        v = e.loc[idx, "tier"].to_numpy().copy()
        rng.shuffle(v)
        e.loc[idx, "tier"] = v
    # the second tenure measure is permuted within its own strata too
    st2 = strata(e["tenure_eff"])
    e["_s2"] = st2
    for s, idx in e.groupby("_s2").groups.items():
        idx = np.array(list(idx))
        v = e.loc[idx, "tier"].to_numpy().copy()
        rng.shuffle(v)
        e.loc[idx, "tier"] = v
    return e


def a8_ctrl_true(df):
    rng = np.random.default_rng(SEED)
    e = df.copy()
    for col in ["tenure_snaps", "tenure_eff"]:
        for t, idx in e.groupby("tier").groups.items():
            idx = np.array(list(idx))
            v = e.loc[idx, col].to_numpy().copy()
            rng.shuffle(v)
            e.loc[idx, col] = v
    return e


if __name__ == "__main__":
    OUT = {}
    d7, w7 = a7_frame()
    cf = run_a7(a7_ctrl_false(d7), w7, "control_claim_false")
    ct = run_a7(a7_ctrl_true(d7), w7, "control_claim_true")
    print("A7 control FALSE ->", cf["verdict"], cf["delta_std_pts"], cf["bootstrap"])
    print("A7 control TRUE  ->", ct["verdict"], ct["delta_std_pts"], ct["bootstrap"])
    ok7 = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    r7 = run_a7(d7, w7, "real") if ok7 else None
    if r7:
        print("A7 REAL ->", r7["verdict"], r7["raw_diff_pts"], r7["delta_std_pts"],
              r7["bootstrap"])
    OUT["A7"] = {"admissible": ok7, "control_false": cf, "control_true": ct,
                 "real": r7}

    d8 = a8_frame()
    c8f = run_a8(a8_ctrl_false(d8), "control_claim_false")
    c8t = run_a8(a8_ctrl_true(d8), "control_claim_true")
    print("A8 control FALSE ->", c8f["verdict"], c8f["std_tenure_snaps"],
          c8f["std_tenure_eff"], c8f["loo_min"])
    print("A8 control TRUE  ->", c8t["verdict"], c8t["std_tenure_snaps"],
          c8t["std_tenure_eff"], c8t["loo_min"])
    ok8 = c8f["verdict"] == "OVERTURNED" and c8t["verdict"] == "SURVIVES"
    r8 = run_a8(d8, "real") if ok8 else None
    if r8:
        print("A8 REAL ->", r8["verdict"], r8["raw_diff_pts"], r8["std_tenure_snaps"],
              r8["std_tenure_eff"], r8["loo_min"], r8["cohorts_ge30_tierA"])
    for x in (c8f, c8t):
        x.pop("strata_tenure_snaps", None), x.pop("strata_tenure_eff", None)
    OUT["A8"] = {"admissible": ok8, "control_false": c8f, "control_true": c8t,
                 "real": r8}
    V.jdump(OUT, os.path.join(RESULTS, "v2_a7_a8.json"))
    print("wrote v2_a7_a8.json")
