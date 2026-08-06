"""UK-22 v2 reverification: A1 (jackknife), A2 (detector grid), A3 (taxonomy line).

Both positive controls are built and run BEFORE the real-data leg of each attack.
An attack whose claim-false control does not return OVERTURNED, or whose
claim-true control does not return SURVIVES, is reported INADMISSIBLE and its
real-data result is withheld.
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

import v2common as V
from v2common import RESULTS, THIN, TIER_A

RES: dict = {}


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def dev_cap(proj: pd.DataFrame, n_dev: int) -> np.ndarray:
    """Total register capacity held by each developer index."""
    idx = proj["dev_idx"].to_numpy()
    has = ~pd.isna(idx)
    ii = np.where(has, np.nan_to_num(idx.astype(float), nan=0).astype(int), 0)
    c = proj["cap_mw"].to_numpy(float)
    out = np.zeros(n_dev)
    np.add.at(out, ii[has], c[has])
    return out


def theta_from(capdev: np.ndarray, resid_dev: np.ndarray, tot: float) -> float:
    return 100.0 * capdev[resid_dev].sum() / tot


# ===========================================================================
# A1  developer-level jackknife on the abstract statistic
# ===========================================================================
def run_a1(proj: pd.DataFrame, dev: pd.DataFrame, tag: str) -> dict:
    thin = V.thin_mask(dev)
    capdev = dev_cap(proj, len(dev))
    tot = float(proj["cap_mw"].sum())
    res: dict = {"tag": tag, "register_gw": tot / 1000}
    for lbl, g in [("strict", V.STRICT), ("primary", V.PRIMARY),
                   ("maximal", V.MAXIMAL)]:
        flag = V.detect(dev, **g)
        rd = thin & ~flag
        rcap = np.where(rd, capdev, 0.0)
        RESID = rcap.sum()
        base = 100.0 * RESID / tot
        # J1: minimum over every distinct matched developer identity
        with np.errstate(invalid="ignore"):
            th_drop = 100.0 * (RESID - rcap) / (tot - capdev)
        j1 = float(np.nanmin(th_drop))
        jwin = dev["norm"].to_numpy()[int(np.nanargmin(th_drop))]
        # Jk: drop the k largest residual holders jointly, ranked by residual GW
        order = np.argsort(-rcap)
        jk = {}
        for k in range(1, 11):
            sel = order[:k]
            jk[k] = float(100.0 * (RESID - rcap[sel].sum()) /
                          (tot - capdev[sel].sum()))
        top1 = float(rcap.max() / RESID) if RESID > 0 else float("nan")
        res[lbl] = {
            "theta_res": round(base, 4),
            "residual_gw": round(RESID / 1000, 4),
            "residual_developers": int(rd.sum()),
            "J1": round(j1, 4), "J1_dropped": str(jwin),
            "Jk": {str(k): round(v, 4) for k, v in jk.items()},
            "largest_holder_share_of_residual": round(top1, 4),
            "top5_residual_gw": round(float(rcap[order[:5]].sum()) / 1000, 4),
        }
    p, m = res["primary"], res["maximal"]
    ov = (p["J1"] < 5.173 or p["Jk"]["5"] < 5.173 or
          p["largest_holder_share_of_residual"] > 0.333 or m["J1"] < 2.78)
    wk = (5.173 <= p["J1"] < 6.70) or (5.173 <= p["Jk"]["5"] < 5.95)
    res["verdict"] = "OVERTURNED" if ov else ("WEAKENED" if wk else "SURVIVES")
    return res


def a1_control_false(proj, dev):
    """One residual holder carries 60 per cent of the residual GW."""
    thin = V.thin_mask(dev)
    flag = V.detect(dev, **V.PRIMARY)
    rd = thin & ~flag
    p2 = proj.copy()
    idx = p2["dev_idx"].to_numpy()
    isr = np.array([(not pd.isna(i)) and rd[int(i)] for i in idx])
    rcap = p2["cap_mw"].to_numpy(float) * isr
    RESID = rcap.sum()
    order = np.argsort(-rcap)
    host = int(p2["dev_idx"].to_numpy()[order[0]])
    got, take = 0.0, []
    for r in order:
        if not isr[r]:
            break
        take.append(r)
        got += rcap[r]
        if got >= 0.60 * RESID:
            break
    di = p2["dev_idx"].to_numpy().copy()
    di[np.array(take)] = host
    p2["dev_idx"] = pd.array(di, dtype="Int64")
    return p2


def a1_control_true(proj, dev):
    """Residual GW spread equally over all residual holders."""
    thin = V.thin_mask(dev)
    flag = V.detect(dev, **V.PRIMARY)
    rd = thin & ~flag
    p2 = proj.copy()
    idx = p2["dev_idx"].to_numpy()
    isr = np.array([(not pd.isna(i)) and rd[int(i)] for i in idx])
    rows = np.where(isr)[0]
    RESID = float(p2["cap_mw"].to_numpy(float)[rows].sum())
    holders = np.where(rd)[0]
    cap = p2["cap_mw"].to_numpy(float).copy()
    cap[rows] = RESID / len(rows)
    di = p2["dev_idx"].to_numpy().copy()
    di[rows] = holders[np.arange(len(rows)) % len(holders)]
    p2["cap_mw"] = cap
    p2["dev_idx"] = pd.array(di, dtype="Int64")
    return p2


# ===========================================================================
# A2  the full detector grid
# ===========================================================================
def run_a2(proj, dev, tag) -> dict:
    thin = V.thin_mask(dev)
    capdev = dev_cap(proj, len(dev))
    tot = float(proj["cap_mw"].sum())
    pts = list(V.grid_points())
    vals = np.empty(len(pts))
    for i, g in enumerate(pts):
        flag = V.detect(dev, **g)
        vals[i] = theta_from(capdev, thin & ~flag, tot)
    k = int(np.argmin(vals))
    m = float(vals[k])
    res = {"tag": tag, "grid_size": len(pts), "m": round(m, 4),
           "winning_tuple": {kk: (str(vv) if kk == "K" and np.isinf(vv) else vv)
                             for kk, vv in pts[k].items()},
           "grid_max": round(float(vals.max()), 4),
           "published_points": {}}
    for lbl, g in [("strict", V.STRICT), ("primary", V.PRIMARY),
                   ("maximal", V.MAXIMAL)]:
        flag = V.detect(dev, **g)
        res["published_points"][lbl] = round(
            theta_from(capdev, thin & ~flag, tot), 4)
    res["verdict"] = V.verdict3(m, 3.67, 4.12)
    res["_vals"] = vals
    res["_pts"] = pts
    return res


def _override(dev, rows, spec):
    d = dev.copy()
    for bs in V.BIGSETS:
        sb = d[f"self_big__{bs}"].to_numpy(float)
        if "addr_big_ex" in spec:
            v = d[f"big_at_addr__{bs}"].to_numpy(float).copy()
            v[rows] = sb[rows] + spec["addr_big_ex"]
            d[f"big_at_addr__{bs}"] = v
        for s in ("1", "2"):
            key = f"stem{s}_big_ex"
            if key in spec:
                v = d[f"big_at_stem{s}__{bs}"].to_numpy(float).copy()
                v[rows] = sb[rows] + spec[key]
                d[f"big_at_stem{s}__{bs}"] = v
    for col, key in [("n_at_addr", "n_at_addr"), ("group_at_addr", "group_at_addr"),
                     ("n_at_stem1", "n_at_stem1"), ("n_at_stem2", "n_at_stem2"),
                     ("stem1_len", "stem1_len"), ("stem2_len", "stem2_len")]:
        if key in spec:
            v = d[col].to_numpy(float).copy()
            v[rows] = spec[key]
            d[col] = v
    return d


def resid_rows(dev, params=None):
    thin = V.thin_mask(dev)
    flag = V.detect(dev, **(params or V.PRIMARY))
    return np.where(thin & ~flag)[0]


# ===========================================================================
# A3  the thin / substantive taxonomy line
# ===========================================================================
BURDEN = ["NO ACCOUNTS FILED", "DORMANT", "MICRO ENTITY", "TOTAL EXEMPTION SMALL",
          "TOTAL EXEMPTION FULL", "SMALL", "UNAUDITED ABRIDGED",
          "AUDIT EXEMPTION SUBSIDIARY", "FILING EXEMPTION SUBSIDIARY",
          "AUDITED ABRIDGED", "PARTIAL EXEMPTION", "MEDIUM", "FULL", "GROUP",
          "INITIAL", "NO CALL FOR ACCOUNTS", "ACCOUNTS TYPE NOT AVAILABLE"]


def run_a3(proj, dev, tag, observed_cats) -> dict:
    capdev = dev_cap(proj, len(dev))
    tot = float(proj["cap_mw"].sum())
    cats = [c for c in BURDEN if c in observed_cats]
    extra = sorted(set(observed_cats) - set(BURDEN) - {None})
    order = cats + extra
    cat = dev["accounts_category"].to_numpy()
    flag_p = V.detect(dev, **V.PRIMARY)
    flag_m = V.detect(dev, **V.MAXIMAL)
    curve = []
    for j in range(1, len(order) + 1):
        sel = set(order[:j])
        t = np.isin(cat, list(sel))
        curve.append({
            "line_after": order[j - 1], "thin_set_size": j,
            "theta": round(theta_from(capdev, t, tot), 4),
            "theta_res_primary": round(theta_from(capdev, t & ~flag_p, tot), 4),
            "theta_res_maximal": round(theta_from(capdev, t & ~flag_m, tot), 4)})
    tA = np.isin(cat, list(TIER_A))
    s1 = theta_from(capdev, tA & ~flag_p, tot)
    return {"tag": tag, "category_order": order, "curve": curve,
            "s1_tierA_only_primary": round(s1, 4),
            "verdict": V.verdict3(s1, 5.173, 6.20)}


def a3_set_cat(dev, rows, value):
    d = dev.copy()
    c = d["accounts_category"].to_numpy(dtype=object).copy()
    c[rows] = value
    d["accounts_category"] = c
    for bs, s in V.BIGSETS.items():
        d[f"self_big__{bs}"] = (pd.Series(c).isin(s).astype(int)).to_numpy()
    return d


# ===========================================================================
if __name__ == "__main__":
    proj, dev = V.load_current()
    observed = set(pd.read_parquet(V.CH_PARQUET, columns=["accounts_category"])
                   ["accounts_category"].dropna().unique())
    print("accounts_category values on the register:", sorted(observed))

    # ---------------- A1 ----------------
    cf = run_a1(a1_control_false(proj, dev), dev, "control_claim_false")
    ct = run_a1(a1_control_true(proj, dev), dev, "control_claim_true")
    print("A1 control FALSE ->", cf["verdict"], cf["primary"]["J1"])
    print("A1 control TRUE  ->", ct["verdict"], ct["primary"]["J1"],
          ct["primary"]["Jk"]["5"], ct["maximal"]["J1"],
          ct["primary"]["largest_holder_share_of_residual"])
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    real = run_a1(proj, dev, "real") if ok else None
    RES["A1"] = {"admissible": ok, "control_false": cf, "control_true": ct,
                 "real": real}
    if real:
        print("A1 REAL ->", real["verdict"], real["primary"])

    # ---------------- A2 ----------------
    rr = resid_rows(dev)
    dev_false = _override(dev, rr, {"n_at_addr": 3.0, "addr_big_ex": 1.0,
                                    "group_at_addr": 0.0})
    dev_true = _override(dev, rr, {"n_at_addr": 1.0, "addr_big_ex": 0.0,
                                   "group_at_addr": 0.0, "n_at_stem1": 1.0,
                                   "n_at_stem2": 1.0, "stem1_big_ex": 0.0,
                                   "stem2_big_ex": 0.0})
    c2f = run_a2(proj, dev_false, "control_claim_false")
    c2t = run_a2(proj, dev_true, "control_claim_true")
    print("A2 control FALSE ->", c2f["verdict"], c2f["m"])
    print("A2 control TRUE  ->", c2t["verdict"], c2t["m"])
    ok2 = c2f["verdict"] == "OVERTURNED" and c2t["verdict"] == "SURVIVES"
    r2 = run_a2(proj, dev, "real") if ok2 else None
    if r2 is not None:
        vals, pts = r2.pop("_vals"), r2.pop("_pts")
        np.save(os.path.join(RESULTS, "v2_a2_grid.npy"), vals)
        print("A2 REAL ->", r2["verdict"], r2["m"], r2["winning_tuple"],
              r2["published_points"])
    for d in (c2f, c2t):
        d.pop("_vals", None), d.pop("_pts", None)
    RES["A2"] = {"admissible": ok2, "control_false": c2f, "control_true": c2t,
                 "real": r2}

    # ---------------- A3 ----------------
    d3f = a3_set_cat(dev, rr, "MICRO ENTITY")
    d3t = a3_set_cat(dev, rr, "DORMANT")
    c3f = run_a3(proj, d3f, "control_claim_false", observed)
    c3t = run_a3(proj, d3t, "control_claim_true", observed)
    print("A3 control FALSE ->", c3f["verdict"], c3f["s1_tierA_only_primary"])
    print("A3 control TRUE  ->", c3t["verdict"], c3t["s1_tierA_only_primary"])
    ok3 = c3f["verdict"] == "OVERTURNED" and c3t["verdict"] == "SURVIVES"
    r3 = run_a3(proj, dev, "real", observed) if ok3 else None
    if r3:
        print("A3 REAL ->", r3["verdict"], r3["s1_tierA_only_primary"])
    for d in (c3f, c3t):
        d.pop("curve", None)
    RES["A3"] = {"admissible": ok3, "control_false": c3f, "control_true": c3t,
                 "real": r3}

    V.jdump(RES, os.path.join(RESULTS, "v2_a1_a2_a3.json"))
    print("wrote v2_a1_a2_a3.json")
