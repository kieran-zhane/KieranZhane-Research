"""ATTACK A1, adversarial protocol v2, implemented exactly as registered.

Confound: stock saturation and duration composition. The registered
computation, falsification condition and positive controls are reproduced
verbatim in the header of each section below and are not modified here.

POSITIVE CONTROLS RUN FIRST. The synthetic four-regime panel and the Irish
over-10-year subpopulation are both built and A1 is run on them UNCHANGED
before any real-data number is produced.

Output: attacks/v2_intermediate/a1.json (log written by run_all.py).
"""

import json

import numpy as np
import pandas as pd

import v2common as V

SEED = 0
NB = 2000
REGIMES = ["IE", "EW", "US_JUD", "US_NONJUD"]
EVENT_FLOOR = 20


# ---------------------------------------------------------------- statistics
def rates_from_panel(panel):
    """panel: {regime: DataFrame(index=year, cols=[disp, stock_mean, entry_flow])}

    Returns R (stock-based per 1,000), F (flow-matched per 1,000) as dicts of
    Series keyed by regime.
    """
    R, F = {}, {}
    for r, d in panel.items():
        R[r] = 1000.0 * d["disp"] / d["stock_mean"]
        F[r] = 1000.0 * d["disp"] / d["entry_flow"]
    return R, F


def cohort_completion(panel, H, exact=None):
    """C(y,H) = sum disp over y..y+H-1 / sum entry flow over y..y+H-1, x1000.

    Aggregate-convolution form for Ireland and England and Wales, restricted to
    entry years with complete horizon coverage. Where an exact loan-level
    cohort table is supplied (the United States legs) it is used instead, as
    registered.
    """
    exact = exact or {}
    C = {}
    for r, d in panel.items():
        if r in exact and H in exact[r]:
            C[r] = pd.Series(exact[r][H])
            continue
        yrs = list(d.index)
        vals = {}
        for y in yrs:
            win = [y + k for k in range(H)]
            if not all(w in d.index for w in win):
                continue
            num = float(d.loc[win, "disp"].sum())
            den = float(d.loc[win, "entry_flow"].sum())
            if den > 0:
                vals[y] = 1000.0 * num / den
        C[r] = pd.Series(vals)
    return C


def ratio_series(num_r, den_r, rate):
    """P(y) = rate[num_r](y) / rate[den_r](y) on the common index."""
    a, b = rate[num_r], rate[den_r]
    idx = sorted(set(a.index) & set(b.index))
    return pd.Series({y: float(a[y] / b[y]) for y in idx
                      if np.isfinite(a[y]) and np.isfinite(b[y]) and b[y] > 0})


def spread_series(rate, regimes):
    idx = None
    for r in regimes:
        s = set(rate[r].index)
        idx = s if idx is None else (idx & s)
    out = {}
    for y in sorted(idx):
        vals = [rate[r][y] for r in regimes]
        if all(np.isfinite(v) and v > 0 for v in vals):
            out[y] = float(max(vals) / min(vals))
    return pd.Series(out)


def a1_statistics(panel, label, log, event_floor=EVENT_FLOOR, exact=None):
    """The full A1 statistic set on one panel. Used unchanged on controls."""
    R, F = rates_from_panel(panel)
    C5 = cohort_completion(panel, 5, exact)
    C3 = cohort_completion(panel, 3, exact)
    C8 = cohort_completion(panel, 8, exact)

    P_stock = ratio_series("EW", "IE", R)
    P_flow = ratio_series("EW", "IE", F)
    P_C5 = ratio_series("EW", "IE", C5)
    G_stock = spread_series(R, REGIMES)
    G_flow = spread_series(F, REGIMES)
    G_C5 = spread_series(C5, REGIMES)

    # event floor: a regime-year with fewer than 20 dispossession events is
    # reported but excluded from majority counts.
    excl_P, excl_G = [], []
    for y in P_flow.index:
        for r in ["IE", "EW"]:
            if y in panel[r].index and panel[r].loc[y, "disp"] < event_floor:
                excl_P.append((r, int(y), float(panel[r].loc[y, "disp"])))
    for y in G_flow.index:
        for r in REGIMES:
            if y in panel[r].index and panel[r].loc[y, "disp"] < event_floor:
                excl_G.append((r, int(y), float(panel[r].loc[y, "disp"])))
    excl_P_years = sorted({y for _, y, _ in excl_P})
    excl_G_years = sorted({y for _, y, _ in excl_G})

    def majority_below(series, thr, excl):
        yrs = [y for y in series.index if y not in excl]
        if not yrs:
            return float("nan"), 0, 0
        n_below = sum(1 for y in yrs if series[y] < thr)
        return n_below / len(yrs), n_below, len(yrs)

    fr_P_flow, nb_P_flow, n_P_flow = majority_below(P_flow, 2.0, excl_P_years)
    fr_P_C5, nb_P_C5, n_P_C5 = majority_below(P_C5, 2.0, excl_P_years)
    fr_G_flow, nb_G_flow, n_G_flow = majority_below(G_flow, 2.0, excl_G_years)
    fr_G_C5, nb_G_C5, n_G_C5 = majority_below(G_C5, 2.0, excl_G_years)

    # pooled P_flow with the registered Poisson bootstrap (2,000 draws, SEED=0)
    yrs_pool = [y for y in P_flow.index if y not in excl_P_years]
    kEW = float(sum(panel["EW"].loc[y, "disp"] for y in yrs_pool))
    eEW = float(sum(panel["EW"].loc[y, "entry_flow"] for y in yrs_pool))
    kIE = float(sum(panel["IE"].loc[y, "disp"] for y in yrs_pool))
    eIE = float(sum(panel["IE"].loc[y, "entry_flow"] for y in yrs_pool))
    pooled, plo, phi = V.poisson_bootstrap_ratio(kEW, eEW, kIE, eIE, NB, SEED)

    # pooled cohort form at H = 5
    yrs_pool5 = [y for y in P_C5.index if y not in excl_P_years]
    if yrs_pool5:
        wEW = [y + k for y in yrs_pool5 for k in range(5)]
        wIE = wEW
        kEW5 = float(sum(panel["EW"].loc[y, "disp"] for y in wEW if y in panel["EW"].index))
        eEW5 = float(sum(panel["EW"].loc[y, "entry_flow"] for y in wEW if y in panel["EW"].index))
        kIE5 = float(sum(panel["IE"].loc[y, "disp"] for y in wIE if y in panel["IE"].index))
        eIE5 = float(sum(panel["IE"].loc[y, "entry_flow"] for y in wIE if y in panel["IE"].index))
        pooled5, plo5, phi5 = V.poisson_bootstrap_ratio(kEW5, eEW5, kIE5, eIE5, NB, SEED)
    else:
        pooled5 = plo5 = phi5 = float("nan")

    # per-year bootstrap intervals on P_flow
    P_flow_ci = {}
    for y in P_flow.index:
        _, lo, hi = V.poisson_bootstrap_ratio(
            panel["EW"].loc[y, "disp"], panel["EW"].loc[y, "entry_flow"],
            panel["IE"].loc[y, "disp"], panel["IE"].loc[y, "entry_flow"], NB, SEED)
        P_flow_ci[int(y)] = [round(lo, 4), round(hi, 4)]

    # rho(y) = log P_flow / log P_stock
    rho = {}
    for y in sorted(set(P_flow.index) & set(P_stock.index)):
        ls, lf = np.log(P_stock[y]), np.log(P_flow[y])
        rho[int(y)] = float(lf / ls) if abs(ls) > 1e-12 else float("nan")
    rho_yrs = [y for y in rho if y not in excl_P_years and np.isfinite(rho[y])]
    fr_rho = (sum(1 for y in rho_yrs if rho[y] < 0.5) / len(rho_yrs)) if rho_yrs else float("nan")

    log(f"\n--- A1 statistics on {label} ---")
    log(f"{'year':>6} {'R_IE':>9} {'R_EW':>9} {'F_IE':>9} {'F_EW':>9} "
        f"{'P_stock':>9} {'P_flow':>9} {'P_C5':>9} {'G_stock':>9} {'G_flow':>9} {'rho':>7}")
    allyrs = sorted(set(P_stock.index) | set(P_flow.index))
    for y in allyrs:
        def g(s, y):
            return f"{s[y]:9.3f}" if y in s.index and np.isfinite(s[y]) else f"{'.':>9}"
        log(f"{int(y):>6} {g(R['IE'], y)} {g(R['EW'], y)} {g(F['IE'], y)} {g(F['EW'], y)} "
            f"{g(P_stock, y)} {g(P_flow, y)} {g(P_C5, y)} {g(G_stock, y)} {g(G_flow, y)} "
            f"{rho.get(int(y), float('nan')):7.3f}")
    log(f"event-floor exclusions (<{event_floor} events) for P: {excl_P}")
    log(f"event-floor exclusions for G: {excl_G}")
    log(f"P_flow  < 2.0 in {nb_P_flow}/{n_P_flow} covered years ({fr_P_flow:.1%})")
    log(f"P_C5(H=5) < 2.0 in {nb_P_C5}/{n_P_C5} covered years ({fr_P_C5:.1%})")
    log(f"G_flow  < 2.0 in {nb_G_flow}/{n_G_flow} covered years ({fr_G_flow:.1%})")
    log(f"G_C5    < 2.0 in {nb_G_C5}/{n_G_C5} covered years ({fr_G_C5:.1%})")
    log(f"pooled P_flow {pooled:.3f} [{plo:.3f}, {phi:.3f}]  (includes 1.0: "
        f"{bool(plo <= 1.0 <= phi)})")
    log(f"pooled P_C5   {pooled5:.3f} [{plo5:.3f}, {phi5:.3f}]  (includes 1.0: "
        f"{bool(plo5 <= 1.0 <= phi5)})")
    log(f"rho < 0.5 in {fr_rho:.1%} of covered years")

    res = {
        "label": label,
        "R_stock_per_1000": {r: {int(y): round(float(v), 4) for y, v in R[r].items()
                                 if np.isfinite(v)} for r in REGIMES},
        "F_flow_per_1000": {r: {int(y): round(float(v), 4) for y, v in F[r].items()
                                if np.isfinite(v)} for r in REGIMES},
        "C_H3_per_1000": {r: {int(y): round(float(v), 4) for y, v in C3[r].items()}
                          for r in REGIMES},
        "C_H5_per_1000": {r: {int(y): round(float(v), 4) for y, v in C5[r].items()}
                          for r in REGIMES},
        "C_H8_per_1000": {r: {int(y): round(float(v), 4) for y, v in C8[r].items()}
                          for r in REGIMES},
        "P_stock": {int(y): round(float(v), 4) for y, v in P_stock.items()},
        "P_flow": {int(y): round(float(v), 4) for y, v in P_flow.items()},
        "P_flow_ci95": P_flow_ci,
        "P_cohort_H5": {int(y): round(float(v), 4) for y, v in P_C5.items()},
        "G_stock": {int(y): round(float(v), 4) for y, v in G_stock.items()},
        "G_flow": {int(y): round(float(v), 4) for y, v in G_flow.items()},
        "G_cohort_H5": {int(y): round(float(v), 4) for y, v in G_C5.items()},
        "rho": {int(y): round(float(v), 4) for y, v in rho.items() if np.isfinite(v)},
        "event_floor_exclusions_P": excl_P,
        "event_floor_exclusions_G": excl_G,
        "frac_P_flow_below_2": fr_P_flow, "n_P_flow": n_P_flow, "n_below_P_flow": nb_P_flow,
        "frac_P_C5_below_2": fr_P_C5, "n_P_C5": n_P_C5, "n_below_P_C5": nb_P_C5,
        "frac_G_flow_below_2": fr_G_flow, "n_G_flow": n_G_flow, "n_below_G_flow": nb_G_flow,
        "frac_G_C5_below_2": fr_G_C5,
        "pooled_P_flow": [round(pooled, 4), round(plo, 4), round(phi, 4)],
        "pooled_P_flow_includes_1": bool(plo <= 1.0 <= phi),
        "pooled_P_C5": [round(pooled5, 4), round(plo5, 4), round(phi5, 4)],
        "pooled_P_C5_includes_1": bool(plo5 <= 1.0 <= phi5),
        "frac_rho_below_0p5": fr_rho,
    }
    return res


def a1_verdict(res, primary="P_cohort_H5"):
    """Mechanical read of the registered falsification condition."""
    over = []
    if primary == "P_cohort_H5":
        if res["frac_P_C5_below_2"] > 0.5:
            over.append("P_flow(H=5) < 2.0 in more than 50 per cent of covered years")
    else:
        if res["frac_P_flow_below_2"] > 0.5:
            over.append("P_flow < 2.0 in more than 50 per cent of covered years")
    if res["pooled_P_flow_includes_1"]:
        over.append("95 per cent bootstrap interval for pooled P_flow includes 1.0")
    if res["frac_G_flow_below_2"] > 0.5:
        over.append("G_flow < 2.0 in more than 50 per cent of covered years")
    if over:
        return "OVERTURNED", over
    weak = []
    fr = res["frac_P_C5_below_2"] if primary == "P_cohort_H5" else res["frac_P_flow_below_2"]
    nb = res["n_below_P_C5"] if primary == "P_cohort_H5" else res["n_below_P_flow"]
    if nb >= 1 and fr <= 0.5:
        weak.append(f"P_flow below 2.0 in {nb} of covered years (<= 50 per cent)")
    if res["frac_rho_below_0p5"] > 0.5:
        weak.append("rho below 0.5 in more than 50 per cent of covered years")
    if weak:
        return "WEAKENED", weak
    return "SURVIVES", []


# =========================================================== POSITIVE CONTROL 1
def synthetic_panel(log):
    """Registered control: four regimes, ONE common true dispossession
    probability of 0.06 per entrant, regime-specific cure hazards giving mean
    arrears-stock durations of 12 quarters (regime A) to 2 quarters (regime D),
    Poisson entries with mean 10,000 per quarter over 80 quarters, SEED=0.
    """
    rng = np.random.default_rng(SEED)
    NQ, LAM, PD = 80, 10000, 0.06
    mean_dur = {"IE": 12.0, "US_JUD": 8.6667, "US_NONJUD": 5.3333, "EW": 2.0}
    panel = {}
    for r, D in mean_dur.items():
        p_exit = 1.0 / D
        entries = rng.poisson(LAM, NQ)
        entry_q = np.repeat(np.arange(NQ), entries)
        n = entry_q.size
        dur = rng.geometric(p_exit, n)            # spell length in quarters, >= 1
        exit_q = entry_q + dur - 1
        disp = rng.random(n) < PD                 # per-entrant dispossession
        # quarterly aggregates
        q_entries = np.bincount(entry_q, minlength=NQ).astype(float)
        m = exit_q < NQ
        q_disp = np.bincount(exit_q[m & disp], minlength=NQ)[:NQ].astype(float)
        # stock at each quarter end = spells covering that quarter
        starts = np.bincount(entry_q, minlength=NQ + 1).astype(float)
        ends = np.bincount(np.clip(exit_q + 1, 0, NQ), minlength=NQ + 1).astype(float)
        stock = np.cumsum(starts[:NQ]) - np.cumsum(ends[:NQ])
        # shallowest-band estimator: band = spell age below 1 quarter, w = 1
        band = q_entries * 1.0
        rows = []
        for yi in range(NQ // 4):
            sl = slice(4 * yi, 4 * yi + 4)
            rows.append({"year": 2001 + yi,
                         "disp": q_disp[sl].sum(),
                         "stock_mean": stock[sl].mean(),
                         "entry_flow": (band[sl] / 1.0).sum()})
        panel[r] = pd.DataFrame(rows).set_index("year")
    log("synthetic control panel built: mean stock durations (quarters) "
        + ", ".join(f"{k}={v:.2f}" for k, v in mean_dur.items()))
    for r in REGIMES:
        d = panel[r]
        log(f"  {r:>10}: entries/yr {d['entry_flow'].mean():,.0f}, "
            f"mean stock {d['stock_mean'].mean():,.0f}, "
            f"disp/yr {d['disp'].mean():,.0f}")
    return panel


# =============================================================== REAL PANELS
def build_real_panel(log, ew_entry_estimator="shallow_band"):
    """The registered real four-regime panel.

    Scope cut is the pipeline's central cell, read from code/10_perimeter_panel.py
    and code/06_headline.py: Ireland PDH (banks and non-banks) against MLAR
    table 1.7 sub-table A (FCA-regulated). Matched severity is the paper's
    headline cut: Ireland more than 90 days past due, England and Wales
    arrears at or above 1.5 per cent of balance, United States D180.
    """
    cbi = V.load_cbi()
    st = V.cbi_stocks(cbi, formats=("PDH",))
    on = V.cbi_series(cbi, V.CBI_LBL["repo_on_order"], formats=("PDH",))
    vol = V.cbi_series(cbi, V.CBI_LBL["repo_voluntary"], formats=("PDH",))
    ie_disp_q = on.add(vol, fill_value=0)
    xw = pd.read_csv(V.PROC / "severity_crosswalk.csv")
    cell = xw[(xw["rate"] == 0.04) & (xw["remaining_term_years"] == 20)]
    m15 = float(cell[cell["band_edge_pct"] == 1.5]["months_equivalent"].iloc[0])
    m25 = float(cell[cell["band_edge_pct"] == 2.5]["months_equivalent"].iloc[0])
    w_ew = (m25 - m15) / 3.0
    w_ie = (180 - 90) / 91.25
    log(f"band widths in quarters: Ireland w={w_ie:.4f} (91 to 180 days), "
        f"England and Wales w={w_ew:.4f} (crosswalk cell in force rate=0.04, "
        f"term=20: months_equivalent 1.5%={m15}, 2.5%={m25})")

    t17 = V.mlar("1.7")
    ew_band15 = t17.band_counts("A", 21)
    ew_new_cases = t17.item("A", 1)
    ew_arr = t17.item("A", 5)
    ew_poss = t17.item("A", 29)

    fr = V.load_freddie()
    fr = fr[fr["ever_d180"] & fr["default_period"].notna()].copy()
    fr["state"] = fr["property_state"]
    fr = fr[~fr["state"].isin(V.TERRITORY) & ~fr["state"].isin(V.AMBIGUOUS)]
    fr["regime"] = np.where(fr["state"].isin(V.JUDICIAL), "US_JUD", "US_NONJUD")
    fr["entry"] = fr["default_period"].astype(int)
    fr["entry_year"] = fr["entry"] // 100
    fr["term_month"] = fr["last_reporting"].astype(int)
    fr["forced"] = fr["terminal_zb"].isin(["02", "09"])
    fr["forced_year"] = np.where(fr["forced"], fr["term_month"] // 100, -1)
    panel_end = int(fr["term_month"].max())
    log(f"Freddie panel end (max last_reporting) = {panel_end}; "
        f"{len(fr):,} D180 loans in the two classified regimes")

    years_ie_ew = [y for y in range(2010, 2026)]
    years_us = [y for y in range(2010, 2025)]

    def qkeys(y):
        return [f"{y}Q{n}" for n in (1, 2, 3, 4)]

    panel = {}
    # Ireland
    rows = []
    for y in years_ie_ew:
        qs = qkeys(y)
        if not all(q in st.index for q in qs):
            continue
        band = st.loc[qs, "b91_180"]
        stock = st.loc[qs, "gt90"]
        disp = ie_disp_q.reindex([q for q in qs]).sum()
        if band.isna().any() or stock.isna().any():
            continue
        rows.append({"year": y, "disp": float(disp),
                     "stock_mean": float(stock.mean()),
                     "entry_flow": float((band / w_ie).sum())})
    panel["IE"] = pd.DataFrame(rows).set_index("year")

    # England and Wales, both registered estimators
    rows_sb, rows_dc = [], []
    for y in years_ie_ew:
        qs = qkeys(y)
        if not all(q in t17.qi for q in qs):
            continue
        b = ew_band15[qs]
        nc = ew_new_cases[qs]
        stock = ew_arr[qs]
        k = t17.year_sum(ew_poss, y)
        if b.isna().any() or stock.isna().any() or not np.isfinite(k):
            continue
        rows_sb.append({"year": y, "disp": float(k),
                        "stock_mean": float(stock.mean()),
                        "entry_flow": float((b / w_ew).sum())})
        if not nc.isna().any():
            rows_dc.append({"year": y, "disp": float(k),
                            "stock_mean": float(stock.mean()),
                            "entry_flow": float(nc.sum())})
    ew_sb = pd.DataFrame(rows_sb).set_index("year")
    ew_dc = pd.DataFrame(rows_dc).set_index("year")
    log("\nEngland and Wales entry-flow estimators (sub-table A):")
    log(f"{'year':>6} {'shallow band/w':>15} {'published new cases':>21} "
        f"{'ratio sb/dc':>12}")
    for y in ew_sb.index:
        d = ew_dc.loc[y, "entry_flow"] if y in ew_dc.index else np.nan
        log(f"{y:>6} {ew_sb.loc[y, 'entry_flow']:>15,.0f} {d:>21,.0f} "
            f"{ew_sb.loc[y, 'entry_flow'] / d:>12.3f}")
    # also print sub-tables B and C for the direct check, as registered
    for sec in ["B", "C"]:
        nc = V.mlar("1.7").item(sec, 1)
        tot = {y: float(nc[qkeys(y)].sum()) for y in years_ie_ew
               if all(q in t17.qi for q in qkeys(y)) and not nc[qkeys(y)].isna().any()}
        log(f"published new cases in quarter, sub-table {sec}: "
            + ", ".join(f"{y}:{v:,.0f}" for y, v in sorted(tot.items())))
    panel["EW_shallow_band"] = ew_sb
    panel["EW_direct_new_cases"] = ew_dc

    # United States
    exact = {}
    for r in ["US_JUD", "US_NONJUD"]:
        sub = fr[fr["regime"] == r]
        ent = sub.groupby("entry_year").size()
        dis = sub[sub["forced"]].groupby("forced_year").size()
        e_arr = sub["entry"].values
        t_arr = sub["term_month"].values
        rows = []
        for y in years_us:
            qends = [y * 100 + m for m in (3, 6, 9, 12)]
            stocks = [int(((e_arr <= q) & (t_arr >= q)).sum()) for q in qends]
            rows.append({"year": y,
                         "disp": float(dis.get(y, 0)),
                         "stock_mean": float(np.mean(stocks)),
                         "entry_flow": float(ent.get(y, 0))})
        panel[r] = pd.DataFrame(rows).set_index("year")
        # registered exact cohort-completion form for the United States legs
        forced = sub["forced"].values
        mon = V.months_between(e_arr, t_arr)
        exact[r] = {}
        for H in (3, 5, 8):
            vals = {}
            for y in years_us:
                if (y + H) * 100 + 12 > panel_end:
                    continue
                m = sub["entry_year"].values == y
                n = int(m.sum())
                if n == 0:
                    continue
                k = int((m & forced & (mon <= 12 * H)).sum())
                vals[y] = 1000.0 * k / n
            exact[r][H] = vals
    return panel, exact, {"w_ie": w_ie, "w_ew": w_ew, "panel_end_us": panel_end}


# =========================================================== POSITIVE CONTROL 2
def irish_over10_control(log):
    """Registered second control: restrict the Irish leg to the 'over 10 yrs'
    bucket published from 2019Q3 and confirm the stock-based rate there is at
    least three times smaller than the flow-matched rate on the same
    subpopulation.
    """
    cbi = V.load_cbi()
    st = V.cbi_stocks(cbi, formats=("PDH",))
    on = V.cbi_series(cbi, V.CBI_LBL["repo_on_order"], formats=("PDH",))
    vol = V.cbi_series(cbi, V.CBI_LBL["repo_voluntary"], formats=("PDH",))
    disp_q = on.add(vol, fill_value=0)
    b510 = V.cbi_series(cbi, V.CBI_LBL["arrears_5_10"], formats=("PDH",))
    rows = []
    for y in range(2020, 2026):
        qs = [f"{y}Q{n}" for n in (1, 2, 3, 4)]
        if not all(q in st.index for q in qs):
            continue
        s = st.loc[qs, "gt10y"]
        b = b510.reindex(qs)
        if s.isna().any() or b.isna().any():
            continue
        k = float(disp_q.reindex(qs).sum())
        stock_mean = float(s.mean())
        # entry flow into the over-10-year state: the band immediately below is
        # 5 to 10 years, width 20 quarters, so quarterly entry flow = stock/20
        entry_flow = float((b / 20.0).sum())
        rows.append({"year": y, "disp": k, "stock_mean": stock_mean,
                     "entry_flow": entry_flow,
                     "R_stock": 1000 * k / stock_mean,
                     "F_flow": 1000 * k / entry_flow})
    d = pd.DataFrame(rows).set_index("year")
    d["flow_over_stock"] = d["F_flow"] / d["R_stock"]
    log("\nA1 positive control 2, Irish 'over 10 yrs' subpopulation (PDH):")
    log(f"{'year':>6} {'>10y stock':>12} {'5-10y stock':>12} {'entry flow':>12} "
        f"{'R_stock':>9} {'F_flow':>9} {'F/R':>7}")
    for y, r in d.iterrows():
        log(f"{y:>6} {r['stock_mean']:>12,.0f} "
            f"{r['entry_flow'] * 20 / 4:>12,.0f} {r['entry_flow']:>12,.0f} "
            f"{r['R_stock']:>9.3f} {r['F_flow']:>9.3f} {r['flow_over_stock']:>7.2f}")
    ok = bool((d["flow_over_stock"] >= 3.0).all())
    log(f"control 2 passes (stock-based rate at least three times smaller than "
        f"flow-matched in every year): {ok}; min ratio "
        f"{d['flow_over_stock'].min():.2f}")
    return {"table": {int(y): {k: round(float(v), 4) for k, v in r.items()}
                      for y, r in d.iterrows()},
            "min_flow_over_stock": float(d["flow_over_stock"].min()),
            "passes": ok}


def run(log):
    out = {"attack": "A1", "seed": SEED, "bootstrap_draws": NB}

    log("=" * 78)
    log("A1 POSITIVE CONTROL 1: synthetic four-regime panel, claim false by "
        "construction")
    log("=" * 78)
    syn = synthetic_panel(log)
    ctl = a1_statistics(syn, "SYNTHETIC CONTROL", log, event_floor=EVENT_FLOOR)
    v_ctl, why_ctl = a1_verdict(ctl, primary="P_cohort_H5")
    v_ctl_alt, _ = a1_verdict(ctl, primary="P_flow")
    # the register's explicit control criteria
    pooled, plo, phi = ctl["pooled_P_flow"]
    ctl_crit = {
        "pooled_P_flow_in_0p8_1p25": bool(0.8 <= pooled <= 1.25),
        "pooled_P_flow_interval_covers_1": bool(plo <= 1.0 <= phi),
        "G_flow_below_2_majority": bool(ctl["frac_G_flow_below_2"] > 0.5),
        "verdict_on_control": v_ctl,
        "verdict_on_control_alt_primary": v_ctl_alt,
    }
    log(f"\ncontrol criteria: {json.dumps(ctl_crit, indent=1)}")
    log(f"control verdict: {v_ctl}  {why_ctl}")
    out["positive_control_synthetic"] = {"statistics": ctl, "criteria": ctl_crit}

    ctl2 = irish_over10_control(log)
    out["positive_control_irish_over10"] = ctl2

    # Protocol v2 section 2 admissibility: the attack run UNCHANGED on the
    # constructed case must return OVERTURNED.
    admissible = (v_ctl == "OVERTURNED")
    out["admissible"] = bool(admissible)
    log(f"\nA1 ADMISSIBLE (returns OVERTURNED on the control): {admissible}")

    log("\n" + "=" * 78)
    log("A1 ON THE REAL DATA")
    log("=" * 78)
    raw, exact, meta = build_real_panel(log)
    out["meta"] = meta

    variants = {}
    for est in ["shallow_band", "direct_new_cases"]:
        panel = {"IE": raw["IE"], "EW": raw[f"EW_{est}"],
                 "US_JUD": raw["US_JUD"], "US_NONJUD": raw["US_NONJUD"]}
        variants[est] = a1_statistics(panel, f"REAL, E&W entry flow = {est}",
                                      log, exact=exact)
    # "report both estimators and use whichever is less favourable to the
    # claim": the least favourable estimator is the one producing the LOWEST
    # England and Wales to Ireland ratios, that is the largest fraction of
    # covered years below 2.0, ties broken on the pooled ratio.
    cand = sorted(variants, key=lambda k: (-variants[k]["frac_P_C5_below_2"],
                                           variants[k]["pooled_P_flow"][0]))
    less_fav = cand[0]
    log(f"\nless favourable England and Wales entry-flow estimator: {less_fav}")
    out["variants"] = variants
    out["binding_estimator"] = less_fav
    v, why = a1_verdict(variants[less_fav], primary="P_cohort_H5")
    v_alt, why_alt = a1_verdict(variants[less_fav], primary="P_flow")
    out["verdict_primary_cohort_H5"] = {"verdict": v, "reasons": why}
    out["verdict_annual_flow_form"] = {"verdict": v_alt, "reasons": why_alt}
    log(f"\nA1 verdict (P_flow read at H=5, cohort form): {v}  {why}")
    log(f"A1 verdict (P_flow read as the annual flow-matched form): {v_alt}  {why_alt}")
    return out


if __name__ == "__main__":
    lg = V.Tee(V.INTER / "a1_log.txt")
    r = run(lg)
    with open(V.INTER / "a1.json", "w") as f:
        json.dump(r, f, indent=1, default=float)
    lg.close()
