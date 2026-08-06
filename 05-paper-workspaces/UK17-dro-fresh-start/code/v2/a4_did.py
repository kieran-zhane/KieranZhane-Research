"""A4. The decisive control on the treated series' own estimator.

Attacks C5 (common distress shock rejected, DiD 1.401 [1.377, 1.425]).
"""
import json

import numpy as np
import pandas as pd
import statsmodels.api as sm

import v2common as V

OUT = V.RESULTS / "v2"
OUT.mkdir(exist_ok=True)
NBOOT = 4000
BS = "total_breathing_space_NSA"
POSTA, POSTB = V.POST12


def ramp_test(df, ycol, s, e, seasonality="harm2", covid=None, freq_steps=True):
    """Is the trend coefficient the same over the first and second half?"""
    d = df
    steps = (tuple(k for k in V.PRIMARY["steps"] if s <= V.ALL_STEPS[k] <= e)
             if freq_steps else ())
    X = V.design_v2(d, 1, seasonality, "working_days" in d.columns, steps, False)
    m = V.win(d["period_m"], s, e) & d[ycol].notna()
    if covid is not None:
        m &= ~V.win(d["period_m"], *covid)
    ok = m.to_numpy()
    if ok.sum() < 8:
        return None
    idx = np.where(ok)[0]
    half = idx[len(idx) // 2]
    X = X.copy()
    X["t_second"] = X["t1"] * (np.arange(len(d)) >= half).astype(float)
    keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
    if "t_second" not in keep:
        return None
    M = X.loc[ok, keep].to_numpy(dtype=float)
    n, p = M.shape
    if n - p < p or np.linalg.cond(M) >= 1e12:
        return None
    y = d[ycol].to_numpy(dtype=float)
    try:
        r = sm.GLM(y[ok], M, family=sm.families.Poisson()).fit(
            cov_type="HAC", cov_kwds={"maxlags": 6})
    except Exception:
        return None
    j = keep.index("t_second")
    z = float(r.params[j] / r.bse[j]) if r.bse[j] else np.inf
    return {"n": int(n), "p": int(p), "z_ramp": z, "passes": bool(abs(z) < 1.96)}


def cf_ratio(df, ycol, s, e, pa, pb, seasonality="harm2", covid=None, n_boot=NBOOT):
    r = V.fit_cell(df, pa, pb, fit_start=s, fit_end=e, seasonality=seasonality,
                   covid=covid, announce=False, ycol=ycol, n_boot=n_boot,
                   use_workdays=("working_days" in df.columns))
    if not r["admissible"]:
        return None
    return r


def did_star(df_dro, df_ctrl, ctrl_col, s_ctrl, e_ctrl, ctrl_seas, ctrl_covid,
             pa=POSTA, pb=POSTB, ctrl_pa=None, ctrl_pb=None):
    """Trend-adjusted DiD with both sides drawn from their own fitted models."""
    ctrl_pa = ctrl_pa or pa
    ctrl_pb = ctrl_pb or pb
    dro = V.fit_cell(df_dro, pa, pb, n_boot=NBOOT)
    ctrl = cf_ratio(df_ctrl, ctrl_col, s_ctrl, e_ctrl, ctrl_pa, ctrl_pb,
                    seasonality=ctrl_seas, covid=ctrl_covid)
    if ctrl is None:
        return None
    d_dro = _draws(df_dro, "DRO_NSA", pd.Period("2015-01", "M"), V.PRE_END,
                   pa, pb, "month", V.C.COVID_BLOCK, True)
    d_ctrl = _draws(df_ctrl, ctrl_col, s_ctrl, e_ctrl, ctrl_pa, ctrl_pb,
                    ctrl_seas, ctrl_covid, False)
    a_dro, a_ctrl = dro["actual"], ctrl["actual"]
    B = a_ctrl / ctrl["counterfactual_point"]
    rat_dro = a_dro / dro["counterfactual_point"]
    draws = (a_dro / d_dro) / (a_ctrl / d_ctrl)
    lo, hi = np.percentile(draws, [2.5, 97.5])
    sd_log = float(np.std(np.log(draws), ddof=1))
    from scipy import stats as st
    mde = float(np.exp((st.norm.ppf(0.975) + st.norm.ppf(0.80)) * sd_log))
    return {"dro_ratio_trend_adj": float(rat_dro), "B": float(B),
            "did_star": float(rat_dro / B), "lo95": float(lo), "hi95": float(hi),
            "mde_80": mde, "ctrl_actual": a_ctrl,
            "ctrl_cf": float(ctrl["counterfactual_point"]),
            "ctrl_window": f"{s_ctrl}..{e_ctrl}", "ctrl_n_fit": ctrl["n_fit"]}


def _draws(df, ycol, s, e, pa, pb, seasonality, covid, announce):
    X = V.design_v2(df, 1, seasonality, "working_days" in df.columns,
                    tuple(k for k in V.PRIMARY["steps"] if s <= V.ALL_STEPS[k] <= e),
                    announce)
    y = df[ycol].to_numpy(dtype=float)
    m = V.win(df["period_m"], s, e) & df[ycol].notna()
    if covid is not None:
        m &= ~V.win(df["period_m"], *covid)
    ok = m.to_numpy()
    keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
    res = sm.GLM(y[ok], X.loc[ok, keep].to_numpy(dtype=float),
                 family=sm.families.Poisson()).fit(cov_type="HAC",
                                                   cov_kwds={"maxlags": 6})
    mu = res.fittedvalues
    pear = (y[ok] - mu) / np.sqrt(mu)
    phi = float(max((pear ** 2).sum() / (ok.sum() - len(keep)), 1.0))
    F = {"res": res, "cols": keep, "X_full": X[keep], "phi": phi}
    rows = V.win(df["period_m"], pa, pb).to_numpy()
    return V.C.bootstrap_cf(F, rows, n_boot=NBOOT, seed=V.SEED)


def run_a4(ew, bs_df, tag, ni=None, sc=None, verbose=True):
    starts = [p for p in pd.period_range("2021-05", "2023-03", freq="M")]
    ramp = {}
    for s in starts:
        r = ramp_test(bs_df, BS, s, V.PRE_END)
        if r:
            ramp[str(s)] = r
    ok_starts = [pd.Period(k, "M") for k, v in ramp.items() if v["passes"]]
    res = {"tag": tag, "ramp_test": ramp,
           "n_admissible_windows": len(ok_starts),
           "admissible_windows": [str(s) for s in ok_starts]}
    if not ok_starts:
        res["verdict"] = "WEAKENED"
        res["note"] = "no Breathing Space fit window passes the ramp test"
        if verbose:
            print(f"[A4 {tag}] no admissible BS window -> WEAKENED")
        return res
    s0 = min(ok_starts)
    d = did_star(ew, bs_df, BS, s0, V.PRE_END, "harm2", None)
    res["breathing_space"] = d
    res["B_range_across_admissible"] = []
    for s in ok_starts:
        c = cf_ratio(bs_df, BS, s, V.PRE_END, POSTA, POSTB, "harm2", None, n_boot=500)
        if c:
            res["B_range_across_admissible"].append(
                {"start": str(s), "B": float(c["actual"] / c["counterfactual_point"])})
    B, did = d["B"], d["did_star"]
    if not (0.893 <= B <= 1.12) or (d["lo95"] <= 1.0 <= d["hi95"]):
        verdict = "OVERTURNED"
    elif did < 1.12:
        verdict = "WEAKENED"
    elif did >= 1.12 and not (d["lo95"] <= 1.0 <= d["hi95"]) and 0.893 <= B <= 1.12:
        verdict = "SURVIVES"
    else:
        verdict = "WEAKENED"
    res["verdict"] = verdict
    # comparators on the same estimator, reported for scale
    if ni is not None:
        res["northern_ireland"] = _comparator(ew, ni, "ni_DRO", "2019-01", "2023-03")
    if sc is not None:
        res["scotland"] = _comparator_q(ew, sc)
    if verbose:
        print(f"[A4 {tag}] window {d['ctrl_window']}  B={B:.3f}  "
              f"DiD*={did:.3f} [{d['lo95']:.3f},{d['hi95']:.3f}]  "
              f"MDE {d['mde_80']:.3f} -> {verdict}")
    return res


def _comparator(ew, df, col, s_from, s_to):
    outs = {}
    for s in pd.period_range(s_from, s_to, freq="M"):
        r = ramp_test(df, col, s, V.PRE_END, seasonality="harm2")
        if r and r["passes"]:
            outs[str(s)] = r
    if not outs:
        return {"admissible_windows": 0}
    s0 = pd.Period(min(outs), "M")
    d = did_star(ew, df, col, s0, V.PRE_END, "harm2", None)
    return {"admissible_windows": len(outs), **(d or {})}


def _comparator_q(ew, sc):
    """Scotland is quarterly: identical estimator at quarterly frequency."""
    sc = sc.copy()
    sc["period_m"] = sc["period_q"].dt.asfreq("M", how="start")
    outs = {}
    for s in pd.period_range("2016-01", "2022-10", freq="Q"):
        s_m = s.asfreq("M", how="start")
        r = ramp_test(sc, "sc_map", s_m, pd.Period("2024-01", "M"),
                      seasonality="harm2", freq_steps=False)
        if r and r["passes"]:
            outs[str(s)] = r
    if not outs:
        return {"admissible_windows": 0}
    s0 = pd.Period(min(outs), "Q").asfreq("M", how="start")
    d = did_star(ew, sc, "sc_map", s0, pd.Period("2024-01", "M"), "harm2", None,
                 ctrl_pa=pd.Period("2024-04", "M"), ctrl_pb=pd.Period("2025-01", "M"))
    return {"admissible_windows": len(outs), "frequency": "quarterly", **(d or {})}


def main():
    ew = V.load()
    ni = pd.read_csv(V.PROC / "monthly_ni.csv")
    ni["period_m"] = pd.PeriodIndex(ni["period_m"], freq="M")
    sc = pd.read_csv(V.PROC / "quarterly_scotland.csv")
    sc["period_q"] = pd.PeriodIndex(sc["period_q"], freq="Q")
    # ---- control FALSE: the SAME +24.7 per cent shock on both series
    mult = V.step_mult(pd.Period("2024-04", "M"), 1.247, ew)
    dro_shock, _ = V.synth_series(ew, mult=mult, seed=0,
                                  fit_start=pd.Period("2015-01", "M"),
                                  fit_end=V.PRE_END)
    bs_shock, _ = V.synth_series(ew, mult=mult, seed=0, ycol=BS,
                                 fit_start=pd.Period("2021-06", "M"),
                                 fit_end=V.PRE_END, seasonality="harm2", covid=None)
    bs_flat, _ = V.synth_series(ew, mult=None, seed=0, ycol=BS,
                                fit_start=pd.Period("2021-06", "M"),
                                fit_end=V.PRE_END, seasonality="harm2", covid=None)
    out = {"control_false": run_a4(dro_shock, bs_shock, "control_false")}
    out["control_true"] = run_a4(dro_shock, bs_flat, "control_true")
    out["controls_pass"] = (out["control_false"]["verdict"] == "OVERTURNED"
                            and out["control_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(out["controls_pass"])
    out["real"] = (run_a4(ew, ew, "real", ni=ni, sc=sc) if out["admissible"]
                   else {"verdict": "NOT RUN: attack inadmissible"})
    (OUT / "a4.json").write_text(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
