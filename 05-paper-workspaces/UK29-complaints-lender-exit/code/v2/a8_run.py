"""A8: panel-build defects (exposure, self-inclusion, period width, uphold
crosswalk). Controls first, then the real panel.

Register: attacks/ATTACK-REGISTER-V2.md, Attack A8.
"""

import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2lib as V  # noqa: E402

NREP = 200
OUT = os.path.join(V.RESULTS, "v2_a8.json")

CROSSWALK_PERIODS = ["2021_h2", "2022_h1", "2022_h2", "2023_h2"]


# --------------------------------------------------------------- panel rebuild

def restandardise(df):
    """Exactly 01_panel.py lines 111-118 on whatever `intensity` holds."""
    d = df.copy()
    d["log_int"] = np.log1p(d["intensity"])
    d["z"] = (d.groupby("period")["log_int"]
              .transform(lambda s: (s - s.mean()) / s.std(ddof=0)))
    d["pctl"] = (d.groupby("period")["intensity"]
                 .transform(lambda s: s.rank(pct=True)))
    return d


def variant(cc, mode):
    d = cc.copy()
    if mode == "base":
        pass
    elif mode == "months_forced_6":
        d["months"] = 6.0
    elif mode == "drop_freq_label":
        d = d[d["exposure_src"] != "freq_label"].copy()
    elif mode == "drop_twelve_month":
        d = d[d["months"] != 12].copy()
    elif mode == "per_month":
        pass
    else:
        raise KeyError(mode)
    scale = 1.0 if mode == "per_month" else 6.0
    d["intensity"] = d["received"] * scale / d["months"]
    return restandardise(d.reset_index(drop=True))


def loo_standardise(cc):
    """Leave-one-out within-period moments."""
    d = cc.copy()
    x = d["log_int"].to_numpy(float)
    out = np.full(len(d), np.nan)
    for t, g in d.groupby("period"):
        ix = g.index.to_numpy()
        v = x[ix]
        n = len(v)
        if n < 3:
            continue
        s = v.sum()
        ss = (v * v).sum()
        m_loo = (s - v) / (n - 1)
        var_loo = (ss - v * v) / (n - 1) - m_loo ** 2
        sd_loo = np.sqrt(np.clip(var_loo, 0, None))
        out[ix] = np.where(sd_loo > 0, (v - m_loo) / sd_loo, np.nan)
    d["z"] = out
    d["pctl"] = (d.groupby("period")["intensity"]
                 .transform(lambda s: s.rank(pct=True)))
    return d


# ------------------------------------------------------------------- fitting

def fit_h0(cc):
    """Headline risk-set convention (02_headline.py)."""
    ev, exrows, post = V.build_events(cc)
    ev_idx = [int(v["pre_indices"][-1]) for v in ev.values()]
    risk = cc.drop(index=post).copy()
    risk["event"] = 0
    risk.loc[risk.index.isin(ev_idx), "event"] = 1
    risk = risk[risk["z"].notna()]
    X, y, g, ng = V.design(risk, ["z"])
    o = V.fit_or(X, y, g, ng, col=1)
    return o[0], int(risk["event"].sum())


def fit_h(cc, h):
    """Case-control convention (03_attack.py fit_case_control)."""
    ev, exrows, post = V.build_events(cc)
    case_idx = [int(v["pre_indices"][-1 - h]) for v in ev.values()
                if len(v["pre_indices"]) > h]
    if len(case_idx) < 4:
        return np.nan, 0
    ctrl = V.controls_frame(cc, exrows)
    df = V.cc_frame(cc, ctrl, case_idx, xcols=("z",))
    X, y, g, ng = V.design(df, ["z"])
    o = V.fit_or(X, y, g, ng, col=1)
    return o[0], len(case_idx)


# ------------------------------------------------------------- the four limbs

def limb_exposure(cc):
    res = {}
    for mode in ("base", "months_forced_6", "drop_freq_label",
                 "drop_twelve_month", "per_month"):
        d = variant(cc, mode)
        o0, n0 = fit_h0(d)
        o4, n4 = fit_h(d, 4)
        res[mode] = {"or_h0": float(o0), "or_h4": float(o4),
                     "events_h0": n0, "events_h4": n4, "rows": int(len(d))}
    return res


def limb_selfinclusion(cc):
    base = variant(cc, "base")
    loo = loo_standardise(base)
    o0b, _ = fit_h0(base)
    o0l, _ = fit_h0(loo)
    ev, exrows, post = V.build_events(base)
    shift = {}
    for k, v in ev.items():
        i = int(v["pre_indices"][-1])
        shift[k] = {"z_base": float(base.at[i, "z"]),
                    "z_loo": float(loo.at[i, "z"]),
                    "pctl": float(base.at[i, "pctl"])}
    return {"or_h0_base": float(o0b), "or_h0_loo": float(o0l),
            "pct_move": float(100 * (o0l - o0b) / o0b),
            "event_z_shift": shift}


def limb_periodwidth(cc):
    base = variant(cc, "base")
    ev, exrows, post = V.build_events(base)
    ev_idx = [int(v["pre_indices"][-1]) for v in ev.values()]
    nact = base.groupby("period")["nk"].transform("count")
    x = nact.loc[ev_idx].to_numpy(float)
    y = base.loc[ev_idx, "z"].to_numpy(float)
    A = np.column_stack([np.ones(len(x)), x])
    b = np.linalg.lstsq(A, y, rcond=None)[0]
    keep = base[nact >= 100].copy()
    o0, n0 = fit_h0(restandardise(keep.reset_index(drop=True)))
    return {"slope_z_on_active_firms": float(b[1]),
            "intercept": float(b[0]),
            "active_firms_at_events": [int(v) for v in x],
            "or_h0_periods_ge100": float(o0), "events_ge100": n0,
            "rows_ge100": int(len(keep))}


def limb_crosswalk(cc):
    """Within-firm uphold jumps across crosswalk vs non-crosswalk boundaries,
    and Finding 5's firm-side gap excluding count-form rows."""
    d = cc.sort_values(["nk", "pidx"])
    jumps_cw, jumps_non = [], []
    for f, g in d.groupby("nk"):
        r = g[["pidx", "period", "upheld_rate", "upheld_src"]].to_numpy(
            dtype=object)
        for j in range(1, len(r)):
            a, b = r[j - 1], r[j]
            if b[0] - a[0] != 1:
                continue
            if pd.isna(a[2]) or pd.isna(b[2]):
                continue
            cw = (a[1] in CROSSWALK_PERIODS) != (b[1] in CROSSWALK_PERIODS)
            (jumps_cw if cw else jumps_non).append(abs(float(b[2] - a[2])))
    ev, exrows, post = V.build_events(cc)
    exiter_firms = {cc.at[i, "nk"] for i in exrows}
    ex_idx = []
    for v in ev.values():
        ex_idx.extend(list(v["pre_indices"])[-3:])

    def gap(exclude_counts):
        ex = cc.loc[ex_idx]
        pool = cc[~cc["nk"].isin(exiter_firms)]
        if exclude_counts:
            ex = ex[ex["upheld_src"] != "from_counts"]
            pool = pool[pool["upheld_src"] != "from_counts"]
        ex = ex[ex["upheld_rate"].notna()]
        pool = pool[pool["upheld_rate"].notna()
                    & pool["pidx"].isin(set(ex["pidx"]))]
        return float(100 * (pool["upheld_rate"].median()
                            - ex["upheld_rate"].median())), len(ex), len(pool)

    g_all = gap(False)
    g_frac = gap(True)
    return {"median_jump_crosswalk_pp": float(100 * np.median(jumps_cw)),
            "median_jump_other_pp": float(100 * np.median(jumps_non)),
            "n_crosswalk_boundaries": len(jumps_cw),
            "n_other_boundaries": len(jumps_non),
            "finding5_gap_all_pp": g_all[0],
            "finding5_gap_fraction_only_pp": g_frac[0],
            "finding5_rows_all": [g_all[1], g_all[2]],
            "finding5_rows_fraction_only": [g_frac[1], g_frac[2]]}


# ------------------------------------------------------------------- verdict

def verdict_exposure(res):
    bad, weak = [], []
    for mode, r in res.items():
        if mode == "base":
            continue
        if not (4.00 <= r["or_h0"] <= 10.00):
            bad.append(f"{mode}:h0={r['or_h0']:.2f}")
        if not (2.00 <= r["or_h4"] <= 5.00):
            bad.append(f"{mode}:h4={r['or_h4']:.2f}")
        m0 = abs(r["or_h0"] - res["base"]["or_h0"]) / res["base"]["or_h0"]
        m4 = abs(r["or_h4"] - res["base"]["or_h4"]) / res["base"]["or_h4"]
        if 0.15 <= max(m0, m4) < 0.25:
            weak.append(f"{mode}:{max(m0, m4):.3f}")
    return bad, weak


def verdict_all(exp_res, self_res, cw_res):
    bad, weak = verdict_exposure(exp_res)
    if abs(self_res["pct_move"]) > 25.0:
        bad.append(f"loo:{self_res['pct_move']:.1f}pc")
    elif 15.0 <= abs(self_res["pct_move"]) <= 25.0:
        weak.append(f"loo:{self_res['pct_move']:.1f}pc")
    if (cw_res["median_jump_crosswalk_pp"]
            - cw_res["median_jump_other_pp"]) > 5.0:
        bad.append("crosswalk_jump")
    if cw_res["finding5_gap_fraction_only_pp"] < 8.0:
        bad.append("finding5_gap_fraction_only")
    if bad:
        return "OVERTURNED", bad, weak
    if weak:
        return "WEAKENED", bad, weak
    return "SURVIVES", bad, weak


def run_all(cc):
    e = limb_exposure(cc)
    s = limb_selfinclusion(cc)
    w = limb_periodwidth(cc)
    c = limb_crosswalk(cc)
    v, bad, weak = verdict_all(e, s, c)
    return {"exposure": e, "self_inclusion": s, "period_width": w,
            "crosswalk": c, "verdict": v, "breaches": bad, "near": weak}


# ------------------------------------------------------------------ controls

def corrupt_months(cc, rng):
    d = cc.copy()
    k = int(round(0.10 * len(d)))
    ix = rng.choice(len(d), size=k, replace=False)
    d.loc[d.index[ix], "months"] = 12.0
    d["intensity"] = d["received"] * 6.0 / d["months"]
    return restandardise(d)


def permute_irrelevant(cc, rng):
    d = cc.copy()
    d["firm_group"] = d["firm_group"].to_numpy()[rng.permutation(len(d))]
    return d


def main():
    cc = V.load_panel()
    out = {"seed": 0, "nrep": NREP}

    print("CONTROL-F (window parser corrupted: months=12 on a random 10pc)")
    rng = np.random.default_rng(0)
    nF, moved = 0, 0
    base_or = None
    for rep in range(NREP):
        d = corrupt_months(cc, rng)
        e = limb_exposure(d)
        bad, _ = verdict_exposure(e)
        if bad:
            nF += 1
        mv = abs(e["months_forced_6"]["or_h0"] - e["base"]["or_h0"]) \
            / e["base"]["or_h0"]
        if mv >= 0.15:
            moved += 1
        if base_or is None:
            base_or = e["base"]["or_h0"]
    print(f"  exposure limb OVERTURNED on {nF}/{NREP}; "
          f"movement >=15pc attributable to the corruption on {moved}/{NREP} "
          f"(need >=190 on the disjunction)")
    out["control_F"] = {"exposure_overturned": nF,
                        "movement_attributable": moved,
                        "disjunction": max(nF, moved), "need": 190,
                        "passes": bool(max(nF, moved) >= 190)}

    print("CONTROL-T (window parser intact, firm_group permuted)")
    rng = np.random.default_rng(1)
    nT = 0
    for rep in range(NREP):
        d = permute_irrelevant(cc, rng)
        r = run_all(d)
        if r["verdict"] == "SURVIVES":
            nT += 1
    print(f"  SURVIVES on all four limbs {nT}/{NREP} (need >=190)")
    out["control_T"] = {"survives": nT, "need": 190, "passes": bool(nT >= 190)}
    out["admissible"] = bool(out["control_F"]["passes"]
                             and out["control_T"]["passes"])
    print("ADMISSIBLE:", out["admissible"])

    out["real"] = run_all(cc)
    print("real verdict:", out["real"]["verdict"], out["real"]["breaches"],
          out["real"]["near"])
    for m, r in out["real"]["exposure"].items():
        print(f"  {m:20s} h0={r['or_h0']:.3f} h4={r['or_h4']:.3f} "
              f"rows={r['rows']}")
    print("  loo move %:", round(out["real"]["self_inclusion"]["pct_move"], 2))
    print("  crosswalk:", {k: (round(v, 3) if isinstance(v, float) else v)
                           for k, v in out["real"]["crosswalk"].items()})
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2, default=str)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
