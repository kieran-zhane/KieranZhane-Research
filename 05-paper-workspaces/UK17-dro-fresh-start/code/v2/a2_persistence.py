"""A2. Post-window x trend-order cross, plus the never-run 2025-11 admin leg.

Attacks C3 (permanent level shift, 804 orders a month at 27 months).
Controls: exact pull-forward (must OVERTURN), constant 1.247 step (must SURVIVE).
"""
import ast
import json

import numpy as np
import pandas as pd

import v2common as V

OUT = V.RESULTS / "v2"
OUT.mkdir(exist_ok=True)
NBOOT = 4000
ADMIN = pd.Period("2025-12", "M")


def derive_post_windows():
    """Every post-window end the pipeline evaluates, read out of the code."""
    got = []
    for f in ("02_headline.py", "03_attack.py"):
        tree = ast.parse((V.CODE / f).read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.For):
                try:
                    v = ast.literal_eval(node.iter)
                except Exception:
                    continue
                if isinstance(v, list) and v and isinstance(v[0], tuple) \
                        and len(v[0]) == 2 and isinstance(v[0][0], int) \
                        and isinstance(v[0][1], str) and len(v[0][1]) == 7:
                    got = v
    return [(m, pd.Period(e, "M")) for m, e in got]


def run_a2(ew, tag, verbose=True):
    posts = derive_post_windows()
    orders = V.derive_trend_orders(ew)
    a = pd.Period("2024-04", "M")
    grid, dropped = {}, []
    for h, end in posts:
        for o in orders:
            r = V.fit_cell(ew, a, end, order=o, n_boot=NBOOT)
            if not r["admissible"]:
                dropped.append({"cell": f"h={h}|order={o}", "reason": r["reason"]})
                continue
            grid[f"h={h}|order={o}"] = {
                "h": h, "order": o, "excess": float(r["excess_point"]),
                "per_month": float(r["excess_point"] / h),
                "pct": float(r["pct_excess_point"]),
                "lo95": float(r.get("excess_lo95", np.nan)),
                "hi95": float(r.get("excess_hi95", np.nan))}
    h_max = max(h for h, _ in posts)
    e12 = {o: grid[f"h=12|order={o}"]["excess"] for o in orders
           if f"h=12|order={o}" in grid}
    rows = []
    for o in orders:
        k = f"h={h_max}|order={o}"
        if k not in grid or o not in e12:
            continue
        g = grid[k]
        rows.append({"order": o, "E27": g["excess"], "per_month": g["per_month"],
                     "pct": g["pct"], "lo95": g["lo95"], "hi95": g["hi95"],
                     "r": (g["excess"] / h_max) / (e12[o] / 12) if e12[o] else np.nan})
    # --- the 2025-11 administrative-change leg, longest post window ---
    admin = {}
    for o in orders:
        r_drop = V.fit_cell(ew[ew["period_m"] < ADMIN].reset_index(drop=True),
                            a, ADMIN - 1, order=o, n_boot=NBOOT)
        admin[f"drop_from_2025_12|order={o}"] = {
            "excess": float(r_drop.get("excess_point", np.nan)),
            "months": int(((ADMIN - 1) - a).n + 1),
            "per_month": float(r_drop.get("excess_point", np.nan)
                               / (((ADMIN - 1) - a).n + 1)),
            "lo95": float(r_drop.get("excess_lo95", np.nan)),
            "hi95": float(r_drop.get("excess_hi95", np.nan))}
        admin[f"admin_step_entered|order={o}"] = admin_step_leg(ew, o, h_max)
    per = [x["per_month"] for x in rows]
    rr = [x["r"] for x in rows]
    spans = [x for x in rows if not (np.isfinite(x["lo95"]) and
                                     not (x["lo95"] <= 0 <= x["hi95"]))]
    any_span = len(spans) > 0
    if any_span or min(rr) < 0.50 or min(per) < 402:
        verdict = "OVERTURNED"
    elif (402 <= min(per) < 500) or (0.50 <= min(rr) < 0.80):
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    res = {"tag": tag, "post_windows": [h for h, _ in posts], "orders": orders,
           "n_cells": len(grid), "dropped": dropped, "grid": grid,
           "long_window_by_order": rows,
           "min_per_month": float(min(per)), "min_r": float(min(rr)),
           "n_intervals_spanning_zero": len(spans),
           "spanning_orders": [x["order"] for x in spans],
           "admin_leg": admin, "verdict": verdict}
    if verbose:
        print(f"[A2 {tag}] cells {len(grid)} orders {orders} "
              f"min per-month {min(per):,.0f} min r {min(rr):.3f} "
              f"spanning {len(spans)} -> {verdict}")
        for x in rows:
            print(f"    order {x['order']}: E27 {x['E27']:>10,.0f} "
                  f"[{x['lo95']:>10,.0f},{x['hi95']:>10,.0f}] "
                  f"{x['per_month']:>8,.0f}/month  {x['pct']:+7.1f}%  r={x['r']:.3f}")
    return res


def admin_step_leg(ew, order, h_max):
    """Full-sample joint model with fee, ceiling and a 2025-12 admin step; the
    counterfactual zeroes the fee and ceiling steps and keeps the admin step."""
    import statsmodels.api as sm
    d = ew
    steps = tuple(V.PRIMARY["steps"])
    X = V.design_v2(d, order, "month", True, steps, True)
    X["step_fee"] = (d["period_m"] >= pd.Period("2024-04", "M")).astype(float)
    X["step_ceiling"] = (d["period_m"] >= pd.Period("2024-07", "M")).astype(float)
    X["step_admin"] = (d["period_m"] >= ADMIN).astype(float)
    y = d["DRO_NSA"].to_numpy(dtype=float)
    m = (V.win(d["period_m"], pd.Period("2015-01", "M"), pd.Period("2026-06", "M"))
         & d["DRO_NSA"].notna() & ~V.win(d["period_m"], *V.C.COVID_BLOCK))
    ok = m.to_numpy()
    keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
    try:
        res = sm.GLM(y[ok], X.loc[ok, keep].to_numpy(dtype=float),
                     family=sm.families.Poisson()).fit(
            cov_type="HAC", cov_kwds={"maxlags": 6})
    except Exception as e:
        return {"error": str(e)}
    rows = V.win(d["period_m"], pd.Period("2024-04", "M"),
                 pd.Period("2026-06", "M")).to_numpy()
    Xc = X[keep].copy()
    for c in ("step_fee", "step_ceiling"):
        if c in keep:
            Xc[c] = 0.0
    with np.errstate(over="ignore"):
        cf = float(np.exp(Xc.loc[rows].to_numpy(dtype=float) @ res.params).sum())
    actual = float(np.nansum(y[rows]))
    j = keep.index("step_admin") if "step_admin" in keep else None
    return {"excess": actual - cf, "per_month": (actual - cf) / h_max,
            "admin_step_pct": (float(100 * (np.exp(res.params[j]) - 1))
                               if j is not None else None),
            "admin_step_z": (float(res.params[j] / res.bse[j])
                             if j is not None else None)}


def main():
    ew = V.load()
    a, b = pd.Period("2024-04", "M"), pd.Period("2026-06", "M")
    # primary counterfactual mean path (linear, primary spec, pre-treatment fit)
    mu, phi, seas, keep, res = V._fitted_path(ew, "DRO_NSA",
                                              pd.Period("2015-01", "M"), V.PRE_END)
    per = ew["period_m"].to_numpy()
    post = np.array([(p >= a) and (p <= b) for p in per])
    idx = np.where(post)[0]
    first12, last15 = idx[:12], idx[12:]
    cf12, cf15 = mu[first12].sum(), mu[last15].sum()
    # ---- control FALSE: exact pull-forward, +9,091 in months 1-12, repaid 13-27
    extra = np.zeros(len(mu))
    extra[first12] = 9091.0 * mu[first12] / cf12
    extra[last15] = -9091.0 * mu[last15] / cf15
    false_df, _ = V.synth_series(ew, seed=0, fit_start=pd.Period("2015-01", "M"),
                                 fit_end=V.PRE_END, extra=extra)
    out = {"control_false": run_a2(false_df, "control_false")}
    # ---- control TRUE: constant 1.247 over all 27 post months
    mult = {p: 1.247 for p in ew["period_m"] if a <= p <= b}
    true_df, _ = V.synth_series(ew, mult=mult, seed=0,
                                fit_start=pd.Period("2015-01", "M"),
                                fit_end=V.PRE_END)
    out["control_true"] = run_a2(true_df, "control_true")
    out["controls_pass"] = (out["control_false"]["verdict"] == "OVERTURNED"
                            and out["control_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(out["controls_pass"])
    out["real"] = (run_a2(ew, "real") if out["admissible"]
                   else {"verdict": "NOT RUN: attack inadmissible"})
    (OUT / "a2.json").write_text(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
