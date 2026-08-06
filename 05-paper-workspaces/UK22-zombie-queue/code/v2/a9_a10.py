"""UK-22 v2: A9 affiliation rate across the detector grid; A10 parsed-accounts
construct validity with a power gate."""
from __future__ import annotations

import os
import sys

import numpy as np
import pandas as pd

import v2common as V
from v2common import RESULTS

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from common import SHARED, wilson  # noqa: E402
from a1_a2_a3 import _override  # noqa: E402


def rates(proj, dev, params):
    """Affiliation-detection rate over matched projects and over thin projects."""
    flag = V.detect(dev, **params)
    thin = V.thin_mask(dev)
    idx = proj["dev_idx"].to_numpy()
    has = ~pd.isna(idx)
    ii = np.where(has, np.nan_to_num(idx.astype(float), nan=0).astype(int), 0)
    m = has
    f = flag[ii]
    t = thin[ii]
    r_all = float(f[m].mean()) * 100
    sel = m & t
    r_thin = float(f[sel].mean()) * 100 if sel.sum() else float("nan")
    return r_all, r_thin, int(m.sum()), int((f & m).sum()), int(sel.sum())


def run_a9(proj, dev, tag):
    a_strict = rates(proj, dev, V.STRICT)
    a_primary = rates(proj, dev, V.PRIMARY)
    a_max = rates(proj, dev, V.MAXIMAL)
    a_quoted = a_max[0]          # the abstract quotes the maximal detector's 4.17
    grid = [rates(proj, dev, g)[0] for g in V.grid_points()]
    gap = abs(69.6 - a_quoted)
    if a_strict[0] < 43.3 or gap > 10.0:
        v = "OVERTURNED"
    elif a_strict[0] < 55.0 or gap > 5.0:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return {"tag": tag, "a_strict_matched_pc": round(a_strict[0], 3),
            "a_strict_thin_pc": round(a_strict[1], 3),
            "a_primary_matched_pc": round(a_primary[0], 3),
            "a_primary_thin_pc": round(a_primary[1], 3),
            "a_maximal_matched_pc": round(a_max[0], 3),
            "a_quoted_pc": round(a_quoted, 3),
            "gap_from_69_6": round(gap, 3),
            "matched_projects": a_strict[2], "thin_projects": a_strict[4],
            "grid_min_pc": round(float(np.min(grid)), 3),
            "grid_max_pc": round(float(np.max(grid)), 3),
            "verdict": v}


def run_a10(proj, dev, tag, synth=None):
    cn = dev["company_number"].astype(str).str.strip().str.upper()
    thin = V.thin_mask(dev)
    rows = []
    for f in ["accounts_may2026.parquet", "accounts_september2023.parquet"]:
        a = pd.read_parquet(os.path.join(SHARED, f),
                            columns=["company_number", "net_assets",
                                     "total_assets", "balance_sheet_date"])
        a["company_number"] = a["company_number"].astype(str).str.strip().str.upper()
        a = a.dropna(subset=["company_number"])
        a = a.sort_values("balance_sheet_date").drop_duplicates(
            "company_number", keep="last")
        j = pd.DataFrame({"company_number": cn, "thin": thin,
                          "tier": np.where(thin, "thin", "substantive")})
        j = j.merge(a, on="company_number", how="left")
        j["file"] = f
        rows.append(j)
    J = pd.concat(rows, ignore_index=True)
    if synth is not None:
        J.loc[J["thin"], "net_assets"] = synth
        J.loc[J["thin"], "total_assets"] = synth
    best = (J.dropna(subset=["net_assets"])
             .sort_values("balance_sheet_date")
             .drop_duplicates("company_number", keep="last"))
    n_thin = int(best["thin"].sum())
    res = {"tag": tag, "developers": int(len(dev)),
           "joined_rows_with_net_assets": int(len(best)),
           "n_thin_with_net_assets": n_thin,
           "n_substantive_with_net_assets": int((~best["thin"]).sum())}
    if n_thin < 12:
        res["verdict"] = "INADMISSIBLE_FOR_POWER"
        return res
    t = best[best["thin"]]
    k = int((t["net_assets"] > 316_000).sum())
    q = k / n_thin
    lo, hi = wilson(k, n_thin)
    k5 = int((t["net_assets"] > 500_000).sum())
    c = best[~best["thin"]]
    res.update({"q_gt_316k": round(q, 4), "wilson_lo": round(lo, 4),
                "wilson_hi": round(hi, 4),
                "q_gt_500k": round(k5 / n_thin, 4),
                "tierC_q_gt_316k": round(float((c["net_assets"] > 316_000).mean()), 4)
                if len(c) else None})
    if q > 0.50 and lo > 0.25:
        v = "OVERTURNED"
    elif q > 0.25 or (0.10 < lo <= 0.25):
        v = "WEAKENED"
    else:
        v = "SURVIVES" if hi < 0.50 else "WEAKENED"
    res["verdict"] = v
    return res


if __name__ == "__main__":
    OUT = {}
    proj, dev = V.load_current()
    allrows = np.arange(len(dev))
    d_false = _override(dev, allrows, {"n_at_addr": 1.0, "addr_big_ex": 0.0,
                                       "group_at_addr": 0.0})
    d_true = _override(dev, allrows, {"n_at_addr": 2.0, "addr_big_ex": 1.0,
                                      "group_at_addr": 0.0})
    cf = run_a9(proj, d_false, "control_claim_false")
    ct = run_a9(proj, d_true, "control_claim_true")
    print("A9 control FALSE ->", cf["verdict"], cf["a_strict_matched_pc"],
          cf["gap_from_69_6"])
    print("A9 control TRUE  ->", ct["verdict"], ct["a_strict_matched_pc"],
          ct["a_quoted_pc"], ct["gap_from_69_6"])
    ok9 = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    r9 = run_a9(proj, dev, "real") if ok9 else None
    r9_diag = run_a9(proj, dev, "diagnostic_not_adjudicated")
    if r9:
        print("A9 REAL ->", r9["verdict"], r9)
    OUT["A9"] = {"admissible": ok9, "control_false": cf, "control_true": ct,
                 "real": r9, "diagnostic_only": None if ok9 else r9_diag}

    c10f = run_a10(proj, dev, "control_claim_false", synth=5_000_000.0)
    c10t = run_a10(proj, dev, "control_claim_true", synth=1_000.0)
    real10 = run_a10(proj, dev, "real")
    print("A10 real gate ->", real10)
    print("A10 control FALSE ->", c10f["verdict"], "| TRUE ->", c10t["verdict"])
    if real10["verdict"] == "INADMISSIBLE_FOR_POWER":
        adm = False
    else:
        adm = (c10f["verdict"] == "OVERTURNED" and c10t["verdict"] == "SURVIVES")
    OUT["A10"] = {"admissible": adm, "power_gate": real10, "control_false": c10f,
                  "control_true": c10t,
                  "real": real10 if adm else None}
    V.jdump(OUT, os.path.join(RESULTS, "v2_a9_a10.json"))
    print("wrote v2_a9_a10.json")
