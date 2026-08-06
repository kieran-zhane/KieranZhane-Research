"""ATT-4, for K5: is "attritional" an event class or a labelling artefact?

Redefine the loss layer without any event label: a claim is CLUSTERED if its own
tract-month claim count is at or above the 90th percentile of that tract's own
claim-month distribution and that tract-month holds at least 5 claims;
otherwise DIFFUSE.  Recompute the RR2.0 calibration-leg AUC on the diffuse class
by loss year.  OVERTURNED if the diffuse AUC exceeds 0.700 in two or more of the
four years; SURVIVES if it is at or below 0.660 in all four.
"""

import numpy as np
import pandas as pd

from v2lib import MIN_POL, PROC, SEED, rank_replace  # noqa: I001
from g2lib import qlr, wauc  # noqa: E402  (v2lib puts code/ on sys.path)

CORE = ["FL", "NC", "SC"]
LEGACY = set("123456789") | set("ABEFGPQRSTW")
YEARS = [2022, 2023, 2024, 2025]
OVERTURN_AT = 0.700
SURVIVE_AT = 0.660


def load_claims():
    parts = [pd.read_parquet(p) for p in sorted(PROC.glob("clm_*.parquet"))]
    c = pd.concat(parts, ignore_index=True)
    rm = c["rateMethod"].astype("string")
    c["regime"] = np.where(rm == "RE", "RR2",
                           np.where(rm.isin(list(LEGACY)), "legacy", "drop"))
    c["tract"] = c["censusGeoid"].astype("string").str[:11]
    c["dol"] = pd.to_datetime(c["dateOfLoss"], errors="coerce", utc=True
                              ).dt.tz_localize(None)
    c["yol"] = pd.to_numeric(c["yearOfLoss"], errors="coerce")
    c["paid"] = (pd.to_numeric(c["amountPaidOnBuildingClaim"],
                               errors="coerce").fillna(0)
                 + pd.to_numeric(c["amountPaidOnContentsClaim"],
                                 errors="coerce").fillna(0))
    c["event"] = c["floodEvent"].astype("string")
    return c


def label_diagnostic(c):
    """Step 1: null-floodEvent share by loss year and by loss month."""
    d = c[c["dol"].notna()].copy()
    d["ym"] = d["dol"].dt.to_period("M").astype(str)
    by_year = (d.groupby(d["yol"])["event"].apply(lambda s: float(s.isna().mean()))
               .to_dict())
    by_month = d.groupby("ym")["event"].apply(
        lambda s: float(s.isna().mean())).sort_index()
    diff = by_month.diff().abs().dropna()
    return {"null_event_share_by_year": {str(int(k)): round(v, 4)
                                         for k, v in by_year.items()
                                         if np.isfinite(k)},
            "n_months": int(len(by_month)),
            "max_month_on_month_change": round(float(diff.max()), 4),
            "max_change_month": str(diff.idxmax())}


def label_free(c):
    """Step 2: tract-month clustering at the 90th percentile with a 5-claim
    floor.  Uses no event label."""
    d = c[c["dol"].notna() & c["tract"].notna()].copy()
    d["ym"] = d["dol"].dt.to_period("M").astype(str)
    tm = d.groupby(["tract", "ym"]).size().rename("tm_n").reset_index()
    p90 = (tm.groupby("tract")["tm_n"]
           .quantile(0.90).rename("p90").reset_index())
    tm = tm.merge(p90, on="tract")
    tm["clustered"] = (tm["tm_n"] >= tm["p90"]) & (tm["tm_n"] >= 5)
    d = d.merge(tm[["tract", "ym", "clustered"]], on=["tract", "ym"], how="left")
    d["clustered"] = d["clustered"].fillna(False)
    return d


def year_cells(py, d, y):
    cells = py[py["yol"] == y].copy()
    for col in ("state", "tract", "regime"):
        cells[col] = cells[col].astype(str)
    cy = d[(d["yol"] == y) & (d["regime"] != "drop")
           & (d["state"].astype(str).isin(CORE))].copy()
    cy["state"] = cy["state"].astype(str)
    cy["regime"] = cy["regime"].astype(str)
    cy["tract"] = cy["tract"].astype(str)
    for flag, pref in ((~cy["clustered"], "dif"), (cy["clustered"], "clu")):
        g = (cy[flag].groupby(["state", "tract", "regime"])
             .agg(**{f"{pref}_n": ("paid", "size"), f"{pref}_paid": ("paid", "sum")})
             .reset_index())
        cells = cells.merge(g, on=["state", "tract", "regime"], how="left")
    for pref in ("dif", "clu"):
        cells[f"{pref}_n"] = cells[f"{pref}_n"].fillna(0.0)
        cells[f"{pref}_paid"] = cells[f"{pref}_paid"].fillna(0.0)
    return cells[cells["n_pol"] >= MIN_POL].reset_index(drop=True)


def year_eval(cells, score_mode="real"):
    """RR2.0 arm only: diffuse AUC and the diffuse loss ratio across the
    price's own exposure-weighted quintiles."""
    d = cells[cells["regime"] == "RR2"]
    s0 = d["score"].to_numpy(float)
    expo = d["expo"].to_numpy(float)
    dif_n = d["dif_n"].to_numpy(float)
    dif_paid = d["dif_paid"].to_numpy(float)
    clu_n = d["clu_n"].to_numpy(float)
    earned = d["earned"].to_numpy(float)
    if score_mode == "real":
        s = s0
    else:
        num = dif_n if score_mode == "diffuse_rate" else clu_n
        rate = np.divide(num, expo, out=np.zeros(len(expo)), where=expo > 0)
        if score_mode == "clustered_rate":
            rng = np.random.default_rng(SEED)
            z = rate == 0
            rate = rate.copy()
            rate[z] = -1e-9 * (1.0 + rng.random(int(z.sum())))
        s = rank_replace(rate, s0, expo)
    auc = wauc(s, dif_n, expo)
    bins = qlr(s, expo, earned, dif_paid, dif_n, q=5)
    lo, hi = (bins[0]["lr"], bins[-1]["lr"]) if bins else (np.nan, np.nan)
    ratio = float(hi / lo) if (np.isfinite(lo) and lo > 0
                               and np.isfinite(hi)) else None
    return {"diffuse_auc": float(auc) if np.isfinite(auc) else None,
            "diffuse_claims": float(dif_n.sum()),
            "clustered_claims": float(clu_n.sum()),
            "cells": int(len(d)),
            "q5_over_q1_diffuse_lr": ratio,
            "quintile_diffuse_lr": [None if not np.isfinite(b["lr"])
                                    else round(b["lr"], 5) for b in bins]}


def run(py, d, tag, score_mode="real"):
    rec = {"tag": tag, "years": {}}
    aucs = []
    for y in YEARS:
        cells = year_cells(py, d, y)
        r = year_eval(cells, score_mode=score_mode)
        rec["years"][str(y)] = r
        aucs.append(r["diffuse_auc"])
        print(f"  [{tag}] {y}: diffuse AUC={r['diffuse_auc']:.4f} "
              f"diffuse claims={r['diffuse_claims']:,.0f} "
              f"clustered={r['clustered_claims']:,.0f} "
              f"Q5/Q1 diffuse LR="
              f"{'-' if r['q5_over_q1_diffuse_lr'] is None else round(r['q5_over_q1_diffuse_lr'], 2)}")
    n_over = sum(1 for a in aucs if a is not None and a > OVERTURN_AT)
    all_under = all(a is not None and a <= SURVIVE_AT for a in aucs)
    v = "OVERTURNED" if n_over >= 2 else ("SURVIVES" if all_under else "WEAKENED")
    rec["n_years_over_0700"] = n_over
    rec["verdict"] = v
    print(f"  [{tag}] years with diffuse AUC > 0.700: {n_over}; VERDICT {v}")
    return rec


def main():
    c = load_claims()
    diag = label_diagnostic(c)
    print("ATT-4 (K5) label-free attritional class")
    print(f"  null floodEvent share by loss year: "
          f"{diag['null_event_share_by_year']}")
    print(f"  max month-on-month change in that share: "
          f"{diag['max_month_on_month_change']} ({diag['max_change_month']})")
    d = label_free(c)
    py = pd.read_parquet(PROC / "panel_year.parquet")
    print(" CONTROL-FALSE: score = realised diffuse rate (must OVERTURN)")
    cf = run(py, d, "control_false", score_mode="diffuse_rate")
    print(" CONTROL-TRUE: score = realised clustered rate (must SURVIVE)")
    ct = run(py, d, "control_true", score_mode="clustered_rate")
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    print(f" ADMISSIBLE: {admissible}")
    out = {"attack": "ATT-4", "claim": "K5", "label_diagnostic": diag,
           "control_false_verdict": cf["verdict"],
           "control_true_verdict": ct["verdict"],
           "attack_admissible": admissible,
           "control_false": cf, "control_true": ct}
    if admissible:
        print(" REAL RUN")
        out["real"] = run(py, d, "real")
        out["verdict"] = out["real"]["verdict"]
    else:
        out["real"] = None
        out["verdict"] = "INADMISSIBLE"
    return out


if __name__ == "__main__":
    main()
