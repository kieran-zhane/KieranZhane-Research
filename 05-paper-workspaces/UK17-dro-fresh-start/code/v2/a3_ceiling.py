"""A3. Deferral-netted fee-only window and the fee/ceiling collinearity.

Attacks C4 (headline is fee-attributable; ceiling step -4.1 per cent;
fee-only quarter 897 a month against pooled 758).
"""
import json

import numpy as np
import pandas as pd
import statsmodels.api as sm

import v2common as V
from a2_persistence import derive_post_windows

OUT = V.RESULTS / "v2"
OUT.mkdir(exist_ok=True)
NBOOT = 4000
FEE = pd.Period("2024-04", "M")
CEIL = pd.Period("2024-07", "M")
MAR = pd.Period("2024-03", "M")


def march_shortfall(ew):
    """D under the primary specification, and under the paper's 2024-02 variant."""
    # primary: March is in the fit sample with its own indicator
    X = V.design_v2(ew, 1, "month", True, V.PRIMARY["steps"], True)
    y = ew["DRO_NSA"].to_numpy(dtype=float)
    m = (V.win(ew["period_m"], pd.Period("2015-01", "M"), V.PRE_END)
         & ew["DRO_NSA"].notna() & ~V.win(ew["period_m"], *V.C.COVID_BLOCK))
    ok = m.to_numpy()
    keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
    res = sm.GLM(y[ok], X.loc[ok, keep].to_numpy(dtype=float),
                 family=sm.families.Poisson()).fit(cov_type="HAC",
                                                   cov_kwds={"maxlags": 6})
    Xm = X[keep].loc[(ew["period_m"] == MAR).to_numpy()].copy()
    Xm["announce_2024_03"] = 0.0
    cf = float(np.exp(Xm.to_numpy(dtype=float) @ res.params).sum())
    actual = float(ew.loc[ew["period_m"] == MAR, "DRO_NSA"].iloc[0])
    d_primary = cf - actual
    # paper's variant: fit to 2024-02, no announcement column, project March
    r = V.fit_cell(ew, MAR, MAR, fit_end=pd.Period("2024-02", "M"),
                   announce=False, n_boot=1000)
    return {"D_primary": d_primary, "D_paper_variant": -r["excess_point"],
            "march_actual": actual, "march_cf_primary": cf,
            "march_cf_paper": r["counterfactual_point"]}


def joint_cells(ew):
    orders = V.derive_trend_orders(ew)
    cells = []
    for su in V.derive_step_subsets():
        for ann in (True, False):
            for o in orders:
                cells.append((su, ann, o))
    out = []
    y = ew["DRO_NSA"].to_numpy(dtype=float)
    m = (V.win(ew["period_m"], pd.Period("2015-01", "M"), pd.Period("2026-06", "M"))
         & ew["DRO_NSA"].notna() & ~V.win(ew["period_m"], *V.C.COVID_BLOCK))
    ok = m.to_numpy()
    for su, ann, o in cells:
        X = V.design_v2(ew, o, "month", True, su, ann)
        X["step_fee"] = (ew["period_m"] >= FEE).astype(float)
        X["step_ceiling"] = (ew["period_m"] >= CEIL).astype(float)
        keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
        M = X.loc[ok, keep].to_numpy(dtype=float)
        n, p = M.shape
        cond = float(np.linalg.cond(M))
        if n - p < p or cond >= 1e12:
            continue
        try:
            res = sm.GLM(y[ok], M, family=sm.families.Poisson()).fit(
                cov_type="HAC", cov_kwds={"maxlags": 6})
        except Exception:
            continue
        rec = {"steps": "+".join(su) or "none", "announce": ann, "order": o,
               "vif_fee": _vif(M, keep, "step_fee"),
               "vif_ceiling": _vif(M, keep, "step_ceiling")}
        for nm in ("step_fee", "step_ceiling"):
            j = keep.index(nm)
            b, se = float(res.params[j]), float(res.bse[j])
            rec[nm] = {"pct": float(100 * (np.exp(b) - 1)),
                       "lo95": float(100 * (np.exp(b - 1.96 * se) - 1)),
                       "hi95": float(100 * (np.exp(b + 1.96 * se) - 1)),
                       "z": b / se if se else np.nan}
        out.append(rec)
    return out


def _vif(M, keep, name):
    j = keep.index(name)
    others = [i for i in range(M.shape[1]) if i != j]
    yy, XX = M[:, j], M[:, others]
    b, *_ = np.linalg.lstsq(XX, yy, rcond=None)
    r = yy - XX @ b
    ss = ((yy - yy.mean()) ** 2).sum()
    r2 = 1 - (r ** 2).sum() / ss if ss > 0 else 1.0
    return float(1.0 / max(1e-12, 1 - r2))


def run_a3(ew, tag, verbose=True):
    D = march_shortfall(ew)
    d_use = D["D_primary"]
    s3 = V.fit_cell(ew, FEE, pd.Period("2024-06", "M"), n_boot=NBOOT)
    s12 = V.fit_cell(ew, *V.POST12, n_boot=NBOOT)
    E3, C3 = s3["excess_point"], s3["counterfactual_point"]
    E12, C12 = s12["excess_point"], s12["counterfactual_point"]
    posts = [h for h, _ in derive_post_windows()]
    per = ew["period_m"]
    Rs = {}
    for h in posts:
        months = [FEE + i for i in range(h)]
        exc = []
        for p in months:
            r = V.fit_cell(ew, p, p, n_boot=200)
            exc.append(max(r["excess_point"], 0.0))
        tot = sum(exc) or 1.0
        d3 = d_use * sum(e for p, e in zip(months, exc)
                         if p <= pd.Period("2024-06", "M")) / tot
        p3 = (E3 - d3) / C3
        p12 = (E12 - d_use) / C12
        Rs[h] = {"D3": float(d3), "p3_adj": float(100 * p3),
                 "p12_adj": float(100 * p12), "R": float(p3 / p12)}
    cells = joint_cells(ew)
    n = len(cells)
    ceil_pos = [c for c in cells if c["step_ceiling"]["lo95"] > 0]
    ceil_pt_pos = [c for c in cells if c["step_ceiling"]["pct"] > 0]
    low_fee = [c for c in cells if c["step_fee"]["pct"] < 15
               and min(c["vif_fee"], c["vif_ceiling"]) < 10]
    R3 = Rs[3]["R"]
    if (R3 < 1.00 or (n and len(ceil_pos) / n >= 0.25) or low_fee):
        verdict = "OVERTURNED"
    elif (1.00 <= R3 < 1.10) or (n and len(ceil_pt_pos) / n >= 0.25):
        verdict = "WEAKENED"
    elif all(v["R"] >= 1.10 for v in Rs.values()) and not ceil_pos:
        verdict = "SURVIVES"
    else:
        verdict = "WEAKENED"
    res = {"tag": tag, "march_shortfall": D, "E3": E3, "C3": C3, "E12": E12,
           "C12": C12, "R_by_h": Rs, "R3": R3,
           "n_joint_cells": n,
           "share_ceiling_interval_above_zero": (len(ceil_pos) / n) if n else None,
           "share_ceiling_point_positive": (len(ceil_pt_pos) / n) if n else None,
           "n_low_fee_cells_with_vif_lt10": len(low_fee),
           "low_fee_examples": low_fee[:5],
           "fee_pct_range": [min(c["step_fee"]["pct"] for c in cells),
                             max(c["step_fee"]["pct"] for c in cells)] if n else None,
           "ceiling_pct_range": [min(c["step_ceiling"]["pct"] for c in cells),
                                 max(c["step_ceiling"]["pct"] for c in cells)] if n else None,
           "vif_range": [min(min(c["vif_fee"], c["vif_ceiling"]) for c in cells),
                         max(max(c["vif_fee"], c["vif_ceiling"]) for c in cells)] if n else None,
           "primary_cell": next((c for c in cells if c["order"] == 1 and c["announce"]
                                 and c["steps"].count("+") == 2), None),
           "verdict": verdict}
    if verbose:
        print(f"[A3 {tag}] D_primary {d_use:,.0f} D_paper {D['D_paper_variant']:,.0f} "
              f"R3 {R3:.3f}  R range {min(v['R'] for v in Rs.values()):.3f}-"
              f"{max(v['R'] for v in Rs.values()):.3f}  cells {n} "
              f"ceil>0 {len(ceil_pos)} pt>0 {len(ceil_pt_pos)} lowfee {len(low_fee)}"
              f" -> {verdict}")
    return res


def main():
    ew = V.load()
    mu, phi, seas, keep, res = V._fitted_path(ew, "DRO_NSA",
                                              pd.Period("2015-01", "M"), V.PRE_END)
    # ---- control FALSE: fee +25 per cent, genuine ceiling +20 per cent
    mult_f = {}
    for p in ew["period_m"]:
        f = 1.0
        if p >= FEE:
            f *= 1.25
        if p >= CEIL:
            f *= 1.20
        if f != 1.0:
            mult_f[p] = f
    false_df, _ = V.synth_series(ew, mult=mult_f, seed=0,
                                 fit_start=pd.Period("2015-01", "M"),
                                 fit_end=V.PRE_END)
    out = {"control_false": run_a3(false_df, "control_false")}
    # ---- control TRUE: fee +30 decaying log-linearly to +24 by month 12, ceiling 0,
    #      600 orders moved from March 2024 into April 2024
    mult_t = {}
    for p in ew["period_m"]:
        if p >= FEE:
            k = (p - FEE).n + 1
            if k <= 12:
                lg = np.log(1.30) + (k - 1) / 11.0 * (np.log(1.24) - np.log(1.30))
            else:
                lg = np.log(1.24)
            mult_t[p] = float(np.exp(lg))
    extra = np.zeros(len(ew))
    extra[(ew["period_m"] == MAR).to_numpy()] = -600.0
    extra[(ew["period_m"] == FEE).to_numpy()] = 600.0
    true_df, _ = V.synth_series(ew, mult=mult_t, seed=0,
                                fit_start=pd.Period("2015-01", "M"),
                                fit_end=V.PRE_END, extra=extra)
    out["control_true"] = run_a3(true_df, "control_true")
    out["controls_pass"] = (out["control_false"]["verdict"] == "OVERTURNED"
                            and out["control_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(out["controls_pass"])
    out["real"] = (run_a3(ew, "real") if out["admissible"]
                   else {"verdict": "NOT RUN: attack inadmissible"})
    (OUT / "a3.json").write_text(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
