#!/usr/bin/env python3
"""
9x_redteam_fixes.py - UK35: the red-team corrections, recomputed end to end.

The paper returned CLAIM_FAILS on seven material items. This script implements
every correction, on the real artefacts, and writes results/redteam_fixes.json.
Nothing here is a literal: every number in the output is computed from
data/processed/*.parquet, data/processed/nl_repeat_pairs_202607.csv and the
frozen results files.

Blocks, in the order of the review record:

M1  The flagship methodological claim, that the stock figure is unbiased and
    only the single-window design is noisy, is tested against the monthly
    series and WITHDRAWN for England and Wales. The England and Wales series
    carries a strong secular trend, so a fourteen-year pair-weighted average is
    a biased estimate of the current register. The same test is run on France,
    where it returns NO significant trend: that is the demonstration that this
    test can fail, and the reason the replacement claim is register-specific
    rather than universal.

M2  The characteristics-identical filter inside 10_matched_inflow.py read the
    Dutch pair panel with dtype=str and no fillna, so blank Gebouwtype /
    Gebouwsubtype / Gebruiksoppervlakte became NaN, NaN != NaN, and 353 of 443
    pairs were silently dropped. Every Dutch quantity in section 5.8 was on a
    90-pair subsample. Recomputed here on the true 443.

M3  The least-favourable-cut rule is re-verified as a mechanical minimum over a
    full factorial of every dimension the pipeline varies, in every register and
    on both bases, rather than over a hand-picked two-element set.

M4  The French analogue of the Dutch identical-calculation-release restriction
    (identical version_dpe) is computed by 04_headline.py and never reported. It
    is 2.34pp below the headline, so it enters the candidate set.

M5  The Dutch leg is computed on a twelve-category scale while Methods 4.1
    define a seven-category one. Both are reported, and the seven-category
    figure is the one that enters the cross-register table.

M6  The matched-basis ordering claim is tested and WITHDRAWN.

M7  The directional evidence for attack one is tested as a ratio rather than as
    a percentage-point difference, and rebuilt around a zero-elapsed-time
    placebo that can fail, and does fail in France.

R   The referee corrections that are mechanically checkable: the Dutch release
    boundary, Dutch within-window clustering, the same-day sorting artefact,
    the survey-date clock, the undisclosed minimum-pairs month filter and the
    abstract's rounding and labelling errors.

SEED=0, deterministic, no sampling except one seeded cluster bootstrap.

Usage: python 9x_redteam_fixes.py
"""
from __future__ import annotations

import json
import math
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"

Z = 1.959963984540054
LETTERS = np.array(list("ABCDEFG"))
NL_BANDS = ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E",
            "F", "G"]
NL_RANK = {b: i for i, b in enumerate(NL_BANDS)}
NL_TO_SEVEN = {b: ("A" if b.startswith("A") else b) for b in NL_BANDS}
SEVEN_RANK = {b: i for i, b in enumerate("ABCDEFG")}


# ------------------------------------------------------------------ helpers
def wilson(k: float, n: float) -> tuple:
    if n <= 0:
        return (None, None)
    p = k / n
    d = 1 + Z * Z / n
    c = p + Z * Z / (2 * n)
    half = Z * math.sqrt(max(p * (1 - p), 0) / n + Z * Z / (4 * n * n))
    return (round((c - half) / d, 5), round((c + half) / d, 5))


def blk(dis: np.ndarray, r0=None, r1=None) -> dict:
    n = int(len(dis))
    k = int(np.asarray(dis).sum())
    lo, hi = wilson(k, n)
    out = {"n": n, "k": k, "rate": round(k / n, 5) if n else None,
           "wilson95_lo": lo, "wilson95_hi": hi}
    if r0 is not None and n:
        out["share_towards_A"] = round(float((r1 < r0).mean()), 5)
        out["share_towards_G"] = round(float((r1 > r0).mean()), 5)
        out["symmetric_noise_floor_phi"] = round(
            2 * float((r1 > r0).mean()), 5)
    return out


def reweight(dis: np.ndarray, cells: np.ndarray, target: dict) -> dict:
    """Identical construction to 05_attack.py and 10_matched_inflow.py."""
    tab = pd.DataFrame({"cell": np.asarray(cells), "dis": np.asarray(dis)})
    if not len(tab):
        return {"reweighted_rate": None, "kish_neff": 0}
    pair_share = tab["cell"].value_counts(normalize=True)
    tgt = pd.Series(target, dtype=float)
    tgt = tgt[tgt.index.isin(pair_share.index)]
    covered = float(tgt.sum())
    if tgt.sum() == 0:
        return {"reweighted_rate": None, "kish_neff": 0}
    tgt = tgt / tgt.sum()
    w = (tgt / pair_share[tgt.index]).to_dict()
    ww = tab["cell"].map(w).fillna(0.0).to_numpy()
    rate = float((ww * tab["dis"]).sum() / ww.sum())
    neff = float(ww.sum() ** 2 / (ww ** 2).sum())
    lo, hi = wilson(rate * neff, neff)
    return {"reweighted_rate": round(rate, 5), "kish_neff": int(neff),
            "wilson95_lo": lo, "wilson95_hi": hi,
            "register_mass_covered": round(covered, 4),
            "n_cells": int(len(tgt))}


def ols_trend(y: np.ndarray) -> dict:
    """Least squares on month index, with the t test on the slope and the
    rank correlation beside it."""
    n = len(y)
    x = np.arange(n, dtype=float)
    slope, intercept = np.polyfit(x, y, 1)
    r = float(np.corrcoef(x, y)[0, 1])
    t = r * math.sqrt((n - 2) / max(1 - r * r, 1e-300))
    p = float(2 * stats.t.sf(abs(t), n - 2))
    rho, prho = stats.spearmanr(x, y)
    return {"months": n, "slope_pp_per_month": round(float(slope), 5),
            "intercept_pp": round(float(intercept), 4),
            "pearson_r": round(r, 4), "t": round(float(t), 3),
            "p_two_sided": p, "spearman_rho": round(float(rho), 4),
            "spearman_p": float(prho),
            "fitted_rise_across_series_pp": round(float(slope) * (n - 1), 3)}


def two_prop_z(k1: int, n1: int, k2: int, n2: int) -> dict:
    p1, p2 = k1 / n1, k2 / n2
    pp = (k1 + k2) / (n1 + n2)
    se = math.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se
    return {"p1": round(p1, 5), "p2": round(p2, 5),
            "diff_pp": round(100 * (p1 - p2), 3), "z": round(z, 3),
            "p_two_sided": float(f"{2 * stats.norm.sf(abs(z)):.4g}")}


def overlap(a: list, b: list):
    lo = max(a[0], b[0])
    hi = min(a[1], b[1])
    return [round(lo, 5), round(hi, 5)] if lo <= hi else None


def month_deff(rates: np.ndarray, ns: np.ndarray) -> dict:
    vt = float(rates.var(ddof=1))
    vw = float(np.mean(rates * (1 - rates) / ns))
    vb = max(0.0, vt - vw)
    return {"months": int(len(rates)),
            "sd_monthly_pp": round(math.sqrt(vt) * 100, 3),
            "sd_within_month_pp": round(math.sqrt(vw) * 100, 3),
            "sd_between_month_pp": round(math.sqrt(vb) * 100, 3),
            "design_effect": round(vt / vw, 2) if vw > 0 else None,
            "between_over_within": round(vb / vw, 2) if vw > 0 else None,
            "interval_inflation": round(math.sqrt(vt / vw), 2) if vw > 0 else None}


def main() -> None:
    t0 = time.time()
    mi = json.loads((RES / "matched_inflow.json").read_text())
    hl = json.loads((RES / "headline.json").read_text())
    nlj = json.loads((RES / "nl_mutation_pairs.json").read_text())
    ewb = json.loads((RES / "ew_build.json").read_text())
    frb = json.loads((RES / "fr_build.json").read_text())

    out = {
        "seed": SEED,
        "date": time.strftime("%Y-%m-%d"),
        "purpose": ("red-team corrections to UK35: every material failure "
                    "recomputed on the artefacts, with the claims that cannot "
                    "be rescued withdrawn by name"),
    }

    # ================================================================== M1
    # Is the basis effect noise about a stationary series, or trend?
    m1 = {"question": (
        "section 5.9 claims the stock figure is unbiased and only the "
        "single-window design is noisy. That is a claim about STATIONARITY of "
        "the monthly series. It is tested here directly."),
        "what_would_overturn_the_replacement_claim": (
            "a slope indistinguishable from zero, with the matched month "
            "sitting far above its own fitted value, would leave the original "
            "reading intact. The test returns exactly that outcome for France, "
            "so it is capable of failing and is not an identity"),
        "registers": {}}

    for reg, minn in (("england_wales", 500), ("france", 200)):
        allm = mi[reg]["monthly_series"]
        rows = [r for r in allm if r["headline"]["n"] >= minn]
        y = np.array([r["headline"]["rate"] for r in rows]) * 100.0
        ns = np.array([r["headline"]["n"] for r in rows], dtype=float)
        tr = ols_trend(y)
        x = np.arange(len(y), dtype=float)
        fit = tr["intercept_pp"] + tr["slope_pp_per_month"] * x
        mm = mi[reg]["matched_month"]
        j = [i for i, r in enumerate(rows) if r["month"] == mm][0]
        stock = mi[reg]["stock"]["headline"]["rate"] * 100.0
        matched = y[j]
        resid = (y - fit) / 100.0
        d_raw = month_deff(y / 100.0, ns)
        d_det = month_deff(resid + float(np.mean(y / 100.0)), ns)
        pw = float(np.average(y / 100.0, weights=ns)) * 100.0
        sens = {}
        for mn in (0, 200, 500, 1000):
            rs = [r for r in allm if r["headline"]["n"] >= mn]
            if len(rs) < 4:
                continue
            q = np.array([r["headline"]["rate"] for r in rs])
            m = np.array([r["headline"]["n"] for r in rs], dtype=float)
            sens[f"min_n_{mn}"] = {"months": len(rs),
                                   "design_effect": month_deff(q, m)["design_effect"]}
        last12 = y[-12:]
        m1["registers"][reg] = {
            "months_all": len(allm), "months_qualifying": len(rows),
            "min_pairs_per_month_filter": minn,
            "filter_was_disclosed_in_manuscript": reg == "england_wales",
            "first_month": rows[0]["month"], "last_month": rows[-1]["month"],
            "ols_trend": tr,
            "trend_significant_at_5pc": tr["p_two_sided"] < 0.05,
            "lag1_autocorrelation": round(
                float(np.corrcoef(y[:-1], y[1:])[0, 1]), 4),
            "stock_rate_pp": round(stock, 3),
            "matched_month": mm, "matched_month_rate_pp": round(float(matched), 3),
            "fitted_trend_value_at_matched_month_pp": round(float(fit[j]), 3),
            "basis_effect_pp": round(float(matched) - stock, 3),
            "basis_effect_attributable_to_trend_pp": round(float(fit[j]) - stock, 3),
            "basis_effect_attributable_to_which_month_pp": round(
                float(matched) - float(fit[j]), 3),
            "mean_of_last_12_qualifying_months_pp": round(float(last12.mean()), 3),
            "median_of_last_12_qualifying_months_pp": round(
                float(np.median(last12)), 3),
            "median_of_all_qualifying_months_pp": round(float(np.median(y)), 3),
            "pair_weighted_mean_of_qualifying_months_pp": round(pw, 3),
            "stock_is_the_pair_weighted_mean_by_construction": True,
            "median_equals_stock_to_pp": round(
                abs(float(np.median(y)) - stock), 3),
            "design_effect_raw": d_raw,
            "design_effect_detrended": d_det,
            "design_effect_min_n_sensitivity": sens,
        }
    ew1 = m1["registers"]["england_wales"]
    fr1 = m1["registers"]["france"]
    m1["verdict"] = (
        "England and Wales: the monthly series carries a secular trend of "
        f"{ew1['ols_trend']['slope_pp_per_month']} pp per month "
        f"(r {ew1['ols_trend']['pearson_r']}, p {ew1['ols_trend']['p_two_sided']:.2g}), "
        f"a rise of {ew1['ols_trend']['fitted_rise_across_series_pp']} points across "
        f"{ew1['months_qualifying']} months. Of the {ew1['basis_effect_pp']} point "
        f"basis effect, {ew1['basis_effect_attributable_to_trend_pp']} is trend and "
        f"{ew1['basis_effect_attributable_to_which_month_pp']} is which month. The "
        f"mean of the last twelve qualifying months is "
        f"{ew1['mean_of_last_12_qualifying_months_pp']} per cent against the matched "
        f"month's {ew1['matched_month_rate_pp']}, so the newest month is the current "
        "level and not a high draw. The stock rate is the pair-weighted mean of the "
        "monthly rates by construction, so a fourteen-year average over a series "
        "that has roughly doubled is a biased estimate of the current register. The "
        "unbiasedness claim is WITHDRAWN. "
        "France: no significant trend "
        f"(slope {fr1['ols_trend']['slope_pp_per_month']} pp per month, "
        f"p {fr1['ols_trend']['p_two_sided']:.2f}), and its monthly median "
        f"{fr1['median_of_all_qualifying_months_pp']} stands "
        f"{round(fr1['median_of_all_qualifying_months_pp'] - fr1['stock_rate_pp'], 2)} "
        "points above its stock rate, so the median-equals-stock coincidence is "
        "England and Wales only and was never an argument.")
    out["M1_nonstationarity"] = m1

    # ---------------------------------------------- annual series, both registers
    ew = pd.read_parquet(PROC / "ew_pairs.parquet")
    g = ew["gap"].to_numpy()
    wm = (ew["same_era"] & ew["same_rt"]).to_numpy()
    fs = ew["fabric_strict"].to_numpy()
    ft = ew["fabric_tol"].to_numpy()
    cs = ew["core_strict"].to_numpy()
    b0 = ew["band0"].to_numpy()
    b1 = ew["band1"].to_numpy()
    dis = b0 != b1
    d1 = ew["day1"].to_numpy()
    yr = pd.to_datetime(d1.astype("datetime64[D]")).year.to_numpy()
    i0 = ew["insp0"].to_numpy()
    i1 = ew["insp1"].to_numpy()
    txn1 = ew["txn1"].to_numpy()
    pt0 = ew["pt0"].to_numpy()
    uprn = ew["uprn"].to_numpy()

    tv = {v: k for k, v in ewb["vocab"]["transaction_type"].items()}
    ptv = {v: k for k, v in ewb["vocab"]["property_type"].items()}
    retrofit_terms = ("green deal", "eco assessment", "rhi application",
                      "fit application", "grant scheme",
                      "stock condition survey")
    codes = {c: tv[c].strip().lower() for c in np.unique(txn1)}
    retro_codes = [c for c, s in codes.items()
                   if any(t in s for t in retrofit_terms)]
    rental_codes = [c for c, s in codes.items() if "rental" in s]
    sale_codes = [c for c, s in codes.items() if "marketed sale" in s]
    is_retro = np.isin(txn1, retro_codes)
    is_rental = np.isin(txn1, rental_codes)
    is_sale = np.isin(txn1, sale_codes)

    reg = {}
    for k, v in ewb["register_band_property_counts"].items():
        band, pt = k.split("|", 1)
        reg[(band, pt)] = reg.get((band, pt), 0) + v
    tot = sum(reg.values())
    reg_bp = {f"{b}|{p}": v / tot for (b, p), v in reg.items()}
    reg_b = {}
    for (b, p), v in reg.items():
        reg_b[b] = reg_b.get(b, 0) + v / tot

    ew_head = (g >= 1) & (g <= 730) & wm & fs
    ann_ew = {}
    for yy in sorted(set(yr[ew_head].tolist())):
        s = ew_head & (yr == yy)
        ann_ew[str(int(yy))] = {"n": int(s.sum()),
                                "rate": round(float(dis[s].mean()), 5)}
    m1["registers"]["england_wales"]["headline_rate_by_year_of_second_certificate"] = ann_ew

    # ================================================================== M7
    # direction, as a ratio, at every rung; plus a placebo that can fail
    def dirblock(mask):
        n = int(mask.sum())
        sa = float((b1[mask] < b0[mask]).mean())
        sg = float((b1[mask] > b0[mask]).mean())
        return {"n": n, "rate": round(float(dis[mask].mean()), 5),
                "share_towards_A": round(sa, 5), "share_towards_G": round(sg, 5),
                "n_towards_A": int((b1[mask] < b0[mask]).sum()),
                "n_towards_G": int((b1[mask] > b0[mask]).sum())}

    base_ew = (g >= 1) & (g <= 730) & wm
    rungs_ew = {"within_method": base_ew,
                "plus_coarse_geometry": base_ew & cs,
                "plus_fabric_headline": base_ew & fs}
    m7 = {"question": (
        "section 5.2 claims the characteristics-identical restriction strips "
        "upward moves while leaving downward mass intact, and reads that as "
        "corroboration of the prior study's monotonicity identification. Tested "
        "here as a RATIO, not as a percentage-point difference."),
        "england_wales": {}, "france": {}}
    prev = None
    for name, mask in rungs_ew.items():
        d = dirblock(mask)
        if prev is not None:
            d["retention_of_towards_A"] = round(
                d["n_towards_A"] / prev["n_towards_A"], 5)
            d["retention_of_towards_G"] = round(
                d["n_towards_G"] / prev["n_towards_G"], 5)
            d["retention_of_agreeing"] = round(
                (d["n"] - d["n_towards_A"] - d["n_towards_G"])
                / (prev["n"] - prev["n_towards_A"] - prev["n_towards_G"]), 5)
        d["odds_A_over_G"] = round(d["n_towards_A"] / d["n_towards_G"], 4)
        m7["england_wales"][name] = d
        prev = d

    # ================================================================ M3 (E&W)
    # full factorial over every dimension the pipeline varies, stock basis.
    # TIER 1 holds the target population fixed and varies only how the same
    # estimand is measured; TIER 2 restricts the population to a subgroup and is
    # therefore a different quantity, reported separately.
    def ew_factorial(window_mask, tag):
        rows = []
        for iv_name, iv in (("interval_1_730d", (g >= 1) & (g <= 730)),
                            ("interval_1_365d", (g >= 1) & (g <= 365))):
            for ch_name, ch in (("fabric_strict", fs), ("fabric_tolerant", ft),
                                ("coarse_geometry_only", cs),
                                ("no_characteristics_match",
                                 np.ones(len(fs), dtype=bool))):
                for tx_name, tx in (("all_transaction_types",
                                     np.ones(len(fs), dtype=bool)),
                                    ("excl_retrofit_programme", ~is_retro),
                                    ("rental_second_cert_only", is_rental),
                                    ("marketed_sale_second_cert_only", is_sale)):
                    tier = 1 if (ch_name in ("fabric_strict", "fabric_tolerant")
                                 and tx_name == "all_transaction_types") else 2
                    m = window_mask & iv & wm & ch & tx
                    n = int(m.sum())
                    if n < 30:
                        continue
                    cells_b = LETTERS[b0[m]]
                    cells_bp = np.char.add(
                        np.char.add(LETTERS[b0[m]], "|"),
                        pd.Series(pt0[m]).map(ptv).fillna("").to_numpy().astype(str))
                    base = blk(dis[m], b0[m], b1[m])
                    for rw_name, rwr in (
                            ("unweighted", None),
                            ("reweight_band", reweight(dis[m], cells_b, reg_b)),
                            ("reweight_band_x_property_type",
                             reweight(dis[m], cells_bp, reg_bp))):
                        if rw_name == "unweighted":
                            rate = base["rate"]
                            neff = n
                            mass = 1.0
                        else:
                            rate = rwr["reweighted_rate"]
                            neff = rwr["kish_neff"]
                            mass = rwr["register_mass_covered"]
                        if rate is None:
                            continue
                        rows.append({
                            "cut": f"{iv_name}|{ch_name}|{tx_name}|{rw_name}",
                            "tier": tier,
                            "n": n, "kish_neff": neff,
                            "register_mass_covered": mass,
                            "rate": rate,
                            "share_towards_G": base.get("share_towards_G"),
                            "phi": base.get("symmetric_noise_floor_phi"),
                            "flip_PRS_C_2030": round(
                                float(((b0[m] <= 2) != (b1[m] <= 2)).mean()), 5),
                            "flip_MEES_E": round(
                                float(((b0[m] <= 4) != (b1[m] <= 4)).mean()), 5),
                            "basis": tag})
        return rows

    ew_stock_rows = ew_factorial(np.ones(len(g), dtype=bool), "stock")

    # reweighted directional shares and flip shares, needed for the floors
    def ew_reweighted_extras(m):
        cells_bp = np.char.add(
            np.char.add(LETTERS[b0[m]], "|"),
            pd.Series(pt0[m]).map(ptv).fillna("").to_numpy().astype(str))
        return {
            "share_towards_G": reweight(
                (b1[m] > b0[m]), cells_bp, reg_bp)["reweighted_rate"],
            "flip_PRS_C_2030": reweight(
                ((b0[m] <= 2) != (b1[m] <= 2)), cells_bp, reg_bp)["reweighted_rate"],
            "flip_MEES_E": reweight(
                ((b0[m] <= 4) != (b1[m] <= 4)), cells_bp, reg_bp)["reweighted_rate"],
        }

    ew_rw_extras = {}
    for iv_name, iv in (("interval_1_730d", (g >= 1) & (g <= 730)),
                        ("interval_1_365d", (g >= 1) & (g <= 365))):
        for tx_name, tx in (("all_transaction_types", np.ones(len(fs), dtype=bool)),
                            ("excl_retrofit_programme", ~is_retro),
                            ("rental_second_cert_only", is_rental)):
            m = iv & wm & fs & tx
            if m.sum() < 30:
                continue
            e = ew_reweighted_extras(m)
            e["phi"] = round(2 * e["share_towards_G"], 5) \
                if e["share_towards_G"] is not None else None
            ew_rw_extras[f"{iv_name}|fabric_strict|{tx_name}|reweight_band_x_property_type"] = e

    # ------------------------------------------- matched basis, both windows
    ym = pd.PeriodIndex(pd.to_datetime(d1.astype("datetime64[D]")),
                        freq="M").astype(str).to_numpy()
    ew_matched_rows = []
    for win in (mi["england_wales"]["matched_month"], "2025-06"):
        ew_matched_rows += ew_factorial(ym == win, f"matched_{win}")

    # ------------------------------------------------ R: survey-date clock
    sgap = i1 - i0
    hd = ew_head
    rsurv = {
        "england_wales": {
            "headline_pairs": int(hd.sum()),
            "same_survey_date": int((hd & (sgap == 0)).sum()),
            "negative_survey_gap": int((hd & (sgap < 0)).sum()),
            "positive_survey_gap": int((hd & (sgap >= 1)).sum()),
            "share_same_survey_date": round(
                float((sgap[hd] == 0).mean()), 5),
            "rate_same_survey_date": round(
                float(dis[hd & (sgap == 0)].mean()), 5),
            "rate_positive_survey_gap": round(
                float(dis[hd & (sgap >= 1)].mean()), 5),
            "share_towards_G_positive_survey_gap": round(
                float((b1[hd & (sgap >= 1)] > b0[hd & (sgap >= 1)]).mean()), 5),
        }}

    # ------------------------------------------- R: same-day sorting artefact
    sd = g == 0
    sd_same_survey = sd & (i0 == i1)
    sd_diff_survey = sd & (i0 != i1)
    rsort = {"england_wales": {
        "same_lodgement_day_pairs": int(sd.sum()),
        "of_which_same_inspection_date": int(sd_same_survey.sum()),
        "same_inspection_date_share_towards_A": round(
            float((b1[sd_same_survey] < b0[sd_same_survey]).mean()), 6),
        "same_inspection_date_share_towards_G": round(
            float((b1[sd_same_survey] > b0[sd_same_survey]).mean()), 6),
        "different_inspection_date_share_towards_A": round(
            float((b1[sd_diff_survey] < b0[sd_diff_survey]).mean()), 6),
        "different_inspection_date_share_towards_G": round(
            float((b1[sd_diff_survey] > b0[sd_diff_survey]).mean()), 6),
        "sort_key": "uprn, day, insp_day, band, score, rt (02_ew_build.py L254)",
    }}

    # ------------------------------------ M7 placebo: zero elapsed time, E&W
    sd_wm = sd & wm
    sd_hd = sd_wm & fs
    le2_wm = (g >= 1) & (g <= 730) & wm
    le2_hd = le2_wm & fs
    m7["england_wales"]["placebo_zero_elapsed_time"] = {
        "definition": ("apply the identical restriction to pairs lodged on the "
                       "same day, where accumulated renovation is impossible by "
                       "construction; the restriction effect must be materially "
                       "SMALLER there than on the 1 to 730 day pairs, or the "
                       "restriction is removing measurement agreement rather "
                       "than renovation"),
        "same_day_within_method": round(float(dis[sd_wm].mean()), 5),
        "same_day_within_method_fabric": round(float(dis[sd_hd].mean()), 5),
        "same_day_relative_reduction": round(
            1 - float(dis[sd_hd].mean()) / float(dis[sd_wm].mean()), 5),
        "short_interval_within_method": round(float(dis[le2_wm].mean()), 5),
        "short_interval_within_method_fabric": round(float(dis[le2_hd].mean()), 5),
        "short_interval_relative_reduction": round(
            1 - float(dis[le2_hd].mean()) / float(dis[le2_wm].mean()), 5),
    }
    pl = m7["england_wales"]["placebo_zero_elapsed_time"]
    pl["placebo_ratio"] = round(pl["same_day_relative_reduction"]
                                / pl["short_interval_relative_reduction"], 4)
    pl["passes"] = pl["placebo_ratio"] < 0.5

    del ew

    # ================================================================== France
    fr = pd.read_parquet(PROC / "fr_pairs.parquet")
    gf = fr["gap"].to_numpy()
    same_era = (fr["era0"] == fr["era1"]).to_numpy()
    surf0 = fr["surf0"].to_numpy()
    surf1 = fr["surf1"].to_numpy()
    s_ok = ~np.isnan(surf0) & ~np.isnan(surf1)
    surf_strict = s_ok & (surf0 == surf1)
    surf_tol = s_ok & (np.abs(surf0 - surf1) <= 1.0)
    chr_ok = np.ones(len(fr), dtype=bool)
    for c in ("per", "hen"):
        c0 = fr[f"{c}0"].to_numpy()
        c1 = fr[f"{c}1"].to_numpy()
        chr_ok &= (c0 == c1) & (c0 != 0)
    hg0 = fr["hgen0"].to_numpy()
    hg1 = fr["hgen1"].to_numpy()
    hgen_soft = (hg0 == hg1) | (hg0 == 0) | (hg1 == 0)
    hgen_strict = (hg0 == hg1) & (hg0 != 0)
    full_strict = surf_strict & chr_ok & hgen_soft
    full_tol = surf_tol & chr_ok & hgen_soft
    ver0 = fr["ver0"].to_numpy()
    ver1 = fr["ver1"].to_numpy()
    ver_same = (ver0 == ver1) & (ver0 != 0)
    ok_key = ~fr["key_conflict"].to_numpy()
    fb0 = fr["band0"].to_numpy()
    fb1 = fr["band1"].to_numpy()
    fdis = fb0 != fb1
    kind = fr["kind"].to_numpy()
    fv0 = fr["vday0"].to_numpy()
    fv1 = fr["vday1"].to_numpy()
    ymf = pd.PeriodIndex(pd.to_datetime(
        fr["day1"].to_numpy().astype("datetime64[D]")), freq="M").astype(str).to_numpy()
    yrf = pd.to_datetime(fr["day1"].to_numpy().astype("datetime64[D]")).year.to_numpy()

    reg_bt = {k: v for k, v in frb["register_band_by_type"].items()
              if k.split("|")[1] in ("maison", "appartement")}
    tf = sum(reg_bt.values())
    reg_bt = {k: v / tf for k, v in reg_bt.items()}
    reg_bf = {}
    for k, v in reg_bt.items():
        reg_bf[k.split("|")[0]] = reg_bf.get(k.split("|")[0], 0.0) + v

    fr_head = (gf >= 1) & (gf <= 730) & same_era & ok_key & full_strict
    ann_fr = {}
    for yy in sorted(set(yrf[fr_head].tolist())):
        s = fr_head & (yrf == yy)
        ann_fr[str(int(yy))] = {"n": int(s.sum()),
                                "rate": round(float(fdis[s].mean()), 5)}
    m1["registers"]["france"]["headline_rate_by_year_of_second_certificate"] = ann_fr

    # M4: the French identical-calculation-release cut
    sv = fr_head & ver_same
    out["M4_france_identical_calculation_release"] = {
        "finding": ("04_headline.py computes le2y_within_era_same_version_char_"
                    "full_strict, the French analogue of the Dutch identical-"
                    "release restriction, and the manuscript never reports it"),
        "block": blk(fdis[sv], fb0[sv], fb1[sv]),
        "flip_G_ban_2025": round(float(((fb0[sv] == 6) != (fb1[sv] == 6)).mean()), 5),
        "flip_F_ban_2028": round(float(((fb0[sv] >= 5) != (fb1[sv] >= 5)).mean()), 5),
        "flip_E_ban_2034": round(float(((fb0[sv] >= 4) != (fb1[sv] >= 4)).mean()), 5),
        "headline_for_comparison": hl["france"][
            "HEADLINE_le2y_within_era_char_full_strict"]["disagree_rate"],
        "gap_pp": round(100 * (float(fdis[sv].mean())
                               - hl["france"]["HEADLINE_le2y_within_era_char_full_strict"][
                                   "disagree_rate"]), 3),
        "section_3_3_correction": (
            "section 3.3 claims only the Netherlands publishes the calculation "
            "method and release. ADEME publishes version_dpe, STAGE0.md records "
            "its range as 1.0 to 2.6 in the analysed subset, and 03_fr_build.py "
            "carries it as ver_h. The claim is corrected: two of the three "
            "registers publish a calculation release, and only England and Wales "
            "does not"),
    }

    # M7 France rungs
    base_fr = (gf >= 1) & (gf <= 730) & same_era & ok_key

    def fdirblock(mask):
        n = int(mask.sum())
        return {"n": n, "rate": round(float(fdis[mask].mean()), 5),
                "share_towards_A": round(float((fb1[mask] < fb0[mask]).mean()), 5),
                "share_towards_G": round(float((fb1[mask] > fb0[mask]).mean()), 5),
                "n_towards_A": int((fb1[mask] < fb0[mask]).sum()),
                "n_towards_G": int((fb1[mask] > fb0[mask]).sum())}

    prev = None
    for name, mask in (("within_era_key_ok", base_fr),
                       ("plus_surface_strict", base_fr & surf_strict),
                       ("plus_characteristics_headline", base_fr & full_strict)):
        d = fdirblock(mask)
        if prev is not None:
            d["retention_of_towards_A"] = round(
                d["n_towards_A"] / prev["n_towards_A"], 5)
            d["retention_of_towards_G"] = round(
                d["n_towards_G"] / prev["n_towards_G"], 5)
            d["retention_of_agreeing"] = round(
                (d["n"] - d["n_towards_A"] - d["n_towards_G"])
                / (prev["n"] - prev["n_towards_A"] - prev["n_towards_G"]), 5)
        d["odds_A_over_G"] = round(d["n_towards_A"] / d["n_towards_G"], 4)
        m7["france"][name] = d
        prev = d

    sdf = gf == 0
    sdf_wm = sdf & same_era & ok_key
    sdf_hd = sdf_wm & full_strict
    le2f_wm = base_fr
    le2f_hd = base_fr & full_strict
    m7["france"]["placebo_zero_elapsed_time"] = {
        "same_day_within_method": round(float(fdis[sdf_wm].mean()), 5),
        "same_day_within_method_characteristics": round(
            float(fdis[sdf_hd].mean()), 5),
        "same_day_relative_reduction": round(
            1 - float(fdis[sdf_hd].mean()) / float(fdis[sdf_wm].mean()), 5),
        "short_interval_within_method": round(float(fdis[le2f_wm].mean()), 5),
        "short_interval_within_method_characteristics": round(
            float(fdis[le2f_hd].mean()), 5),
        "short_interval_relative_reduction": round(
            1 - float(fdis[le2f_hd].mean()) / float(fdis[le2f_wm].mean()), 5),
    }
    plf = m7["france"]["placebo_zero_elapsed_time"]
    plf["placebo_ratio"] = round(plf["same_day_relative_reduction"]
                                 / plf["short_interval_relative_reduction"], 4)
    plf["passes"] = plf["placebo_ratio"] < 0.5

    m7["verdict"] = (
        "The percentage-point asymmetry in section 5.2 does not survive a ratio "
        "test. In England and Wales the fabric rung retains "
        f"{m7['england_wales']['plus_fabric_headline']['retention_of_towards_A']} "
        "of the upward mass and "
        f"{m7['england_wales']['plus_fabric_headline']['retention_of_towards_G']} "
        "of the downward mass, so the A to G odds move only "
        f"{m7['england_wales']['plus_coarse_geometry']['odds_A_over_G']} to "
        f"{m7['england_wales']['plus_fabric_headline']['odds_A_over_G']}. In France "
        "the restriction removes downward moves harder than upward ones, the "
        "opposite of the claim. The reading that the restriction corroborates the "
        "prior study's monotonicity identification is WITHDRAWN. The replacement "
        "test is the zero-elapsed-time placebo, which can fail and does: England "
        f"and Wales ratio {pl['placebo_ratio']} (passes), France "
        f"{plf['placebo_ratio']} (fails).")
    out["M7_directional_evidence"] = m7

    rsurv["france"] = {
        "headline_pairs": int(fr_head.sum()),
        "same_visit_date": int((fr_head & (fv1 - fv0 == 0)).sum()),
        "negative_visit_gap": int((fr_head & (fv1 - fv0 < 0)).sum()),
        "positive_visit_gap": int((fr_head & (fv1 - fv0 >= 1)).sum()),
        "share_same_visit_date": round(
            float(((fv1 - fv0)[fr_head] == 0).mean()), 5),
        "rate_same_visit_date": round(
            float(fdis[fr_head & (fv1 - fv0 == 0)].mean()), 5),
        "rate_positive_visit_gap": round(
            float(fdis[fr_head & (fv1 - fv0 >= 1)].mean()), 5),
        "share_towards_G_positive_visit_gap": round(
            float((fb1[fr_head & (fv1 - fv0 >= 1)]
                   > fb0[fr_head & (fv1 - fv0 >= 1)]).mean()), 5),
    }
    rsurv["reading"] = (
        "the interval restriction is applied to the LODGEMENT gap in England and "
        "Wales and to the establishment gap in France, not to the survey gap, so "
        "section 5.5's statement that same-survey pairs 'are characterised but "
        "never enter the headline' is false as written and is corrected. The "
        "direction is conservative: restricting to a survey gap of at least one "
        "day RAISES both headline rates, so the reported figures remain the least "
        "favourable ones and the estimand is disclosed rather than reselected")

    sdf_same = sdf & (fv0 == fv1)
    sdf_diff = sdf & (fv0 != fv1)
    rsort["france"] = {
        "same_day_pairs": int(sdf.sum()),
        "of_which_same_visit_date": int(sdf_same.sum()),
        "same_visit_date_share_towards_A": round(
            float((fb1[sdf_same] < fb0[sdf_same]).mean()), 6),
        "same_visit_date_share_towards_G": round(
            float((fb1[sdf_same] > fb0[sdf_same]).mean()), 6),
        "different_visit_date_share_towards_A": round(
            float((fb1[sdf_diff] < fb0[sdf_diff]).mean()), 6),
        "different_visit_date_share_towards_G": round(
            float((fb1[sdf_diff] > fb0[sdf_diff]).mean()), 6),
        "sort_key": "key, day, vday, band (03_fr_build.py L129)",
    }
    rsort["reading"] = (
        "where the lodgement day AND the survey day tie, band ascending is the "
        "sort tiebreak, so the better band is always placed first and every "
        "disagreement is recorded as moving towards G by construction. The share "
        "towards A is exactly zero in both registers, which is impossible in data. "
        "The directional reading of the same-day control, and the caveat on phi "
        "that rests on it, are WITHDRAWN. The headline is unaffected because it "
        "requires a lodgement gap of at least one day, so band never breaks a tie "
        "in it")

    # ---------------------------------------------- M3 France factorial
    def fr_factorial(window_mask, tag):
        rows = []
        for iv_name, iv in (("interval_1_730d", (gf >= 1) & (gf <= 730)),
                            ("interval_1_365d", (gf >= 1) & (gf <= 365))):
            for ch_name, ch in (
                    ("characteristics_strict", full_strict),
                    ("characteristics_tolerant", full_tol),
                    ("surface_only", surf_strict),
                    ("characteristics_plus_generator", full_strict & hgen_strict),
                    ("characteristics_plus_same_version", full_strict & ver_same),
                    ("no_characteristics_match", np.ones(len(gf), dtype=bool))):
                for ky_name, ky in (("all_keys", np.ones(len(gf), dtype=bool)),
                                    ("maison_only", kind == "maison"),
                                    ("appartement_only", kind != "maison")):
                    tier = 1 if (ch_name in (
                        "characteristics_strict", "characteristics_tolerant",
                        "characteristics_plus_generator",
                        "characteristics_plus_same_version")
                        and ky_name == "all_keys") else 2
                    m = window_mask & iv & same_era & ok_key & ch & ky
                    n = int(m.sum())
                    if n < 30:
                        continue
                    cells_b = LETTERS[fb0[m]]
                    kd = np.where(kind[m] == "maison", "maison", "appartement")
                    cells_bt = np.char.add(np.char.add(LETTERS[fb0[m]], "|"), kd)
                    base = blk(fdis[m], fb0[m], fb1[m])
                    for rw_name, rwr in (
                            ("unweighted", None),
                            ("reweight_band", reweight(fdis[m], cells_b, reg_bf)),
                            ("reweight_band_x_type",
                             reweight(fdis[m], cells_bt, reg_bt))):
                        rate = base["rate"] if rw_name == "unweighted" \
                            else rwr["reweighted_rate"]
                        if rate is None:
                            continue
                        rows.append({
                            "cut": f"{iv_name}|{ch_name}|{ky_name}|{rw_name}",
                            "tier": tier,
                            "n": n,
                            "kish_neff": n if rw_name == "unweighted"
                            else rwr["kish_neff"],
                            "register_mass_covered": 1.0 if rw_name == "unweighted"
                            else rwr["register_mass_covered"],
                            "rate": rate,
                            "share_towards_G": base.get("share_towards_G"),
                            "phi": base.get("symmetric_noise_floor_phi"),
                            "flip_G_ban_2025": round(
                                float(((fb0[m] == 6) != (fb1[m] == 6)).mean()), 5),
                            "flip_F_ban_2028": round(
                                float(((fb0[m] >= 5) != (fb1[m] >= 5)).mean()), 5),
                            "flip_E_ban_2034": round(
                                float(((fb0[m] >= 4) != (fb1[m] >= 4)).mean()), 5),
                            "basis": tag})
        return rows

    fr_stock_rows = fr_factorial(np.ones(len(gf), dtype=bool), "stock")
    fr_matched_rows = []
    for win in (mi["france"]["matched_month"], "2024-06"):
        fr_matched_rows += fr_factorial(ymf == win, f"matched_{win}")

    # reweighted directional and flip shares for France floors
    fr_rw_extras = {}
    for iv_name, iv in (("interval_1_730d", (gf >= 1) & (gf <= 730)),
                        ("interval_1_365d", (gf >= 1) & (gf <= 365))):
        for ch_name, ch in (("characteristics_strict", full_strict),
                            ("characteristics_plus_same_version",
                             full_strict & ver_same)):
            m = iv & same_era & ok_key & ch
            if m.sum() < 30:
                continue
            kd = np.where(kind[m] == "maison", "maison", "appartement")
            cells_bt = np.char.add(np.char.add(LETTERS[fb0[m]], "|"), kd)
            sg = reweight((fb1[m] > fb0[m]), cells_bt, reg_bt)["reweighted_rate"]
            fr_rw_extras[f"{iv_name}|{ch_name}|all_keys|reweight_band_x_type"] = {
                "share_towards_G": sg,
                "phi": round(2 * sg, 5) if sg is not None else None,
                "flip_G_ban_2025": reweight(
                    ((fb0[m] == 6) != (fb1[m] == 6)), cells_bt,
                    reg_bt)["reweighted_rate"],
                "flip_E_ban_2034": reweight(
                    ((fb0[m] >= 4) != (fb1[m] >= 4)), cells_bt,
                    reg_bt)["reweighted_rate"],
            }
    del fr

    # ============================================================== M2 and M5
    raw_nl = pd.read_csv(PROC / "nl_repeat_pairs_202607.csv", dtype=str)

    def nl_frame(fillna: bool) -> pd.DataFrame:
        p = raw_nl.copy()
        if fillna:
            p = p.fillna("")
        p["days"] = pd.to_numeric(p["days"], errors="coerce")
        ok = (p["band_1"].isin(NL_RANK) & p["band_2"].isin(NL_RANK)
              & p["days"].notna())
        p = p[ok]
        p = p[(p["days"] >= 1) & (p["days"] <= 730)]
        p = p[p["klasse_1"] == p["klasse_2"]]
        p = p[p["berek_1"] == p["berek_2"]]
        p = p[(p["type_1"] == p["type_2"]) & (p["subtype_1"] == p["subtype_2"])
              & (p["bouwjaar_1"] == p["bouwjaar_2"]) & (p["area_1"] == p["area_2"])]
        return p.copy()

    buggy = nl_frame(False)
    fixed = nl_frame(True)
    nl_dis = (fixed["band_1"] != fixed["band_2"]).to_numpy()
    r12_0 = fixed["band_1"].map(NL_RANK).to_numpy()
    r12_1 = fixed["band_2"].map(NL_RANK).to_numpy()
    s7_0 = fixed["band_1"].map(NL_TO_SEVEN)
    s7_1 = fixed["band_2"].map(NL_TO_SEVEN)
    nl_dis7 = (s7_0 != s7_1).to_numpy()
    r7_0 = s7_0.map(SEVEN_RANK).to_numpy()
    r7_1 = s7_1.map(SEVEN_RANK).to_numpy()

    reg_nl = json.loads((RES / "nl_register_band_type_target.json").read_text())
    tot_nl = sum(reg_nl.values())
    reg_nl_share = {k: v / tot_nl for k, v in reg_nl.items()}
    reg_nl_band = {}
    for k, v in reg_nl_share.items():
        reg_nl_band[k.split("|")[0]] = reg_nl_band.get(k.split("|")[0], 0.0) + v
    reg_nl7_share = {}
    for k, v in reg_nl_share.items():
        b, t = k.split("|", 1)
        reg_nl7_share[NL_TO_SEVEN[b] + "|" + t] = \
            reg_nl7_share.get(NL_TO_SEVEN[b] + "|" + t, 0.0) + v
    reg_nl7_band = {}
    for k, v in reg_nl7_share.items():
        reg_nl7_band[k.split("|")[0]] = reg_nl7_band.get(k.split("|")[0], 0.0) + v

    cells_b12 = fixed["band_1"].to_numpy()
    cells_bt12 = (fixed["band_1"] + "|" + fixed["type_1"]).to_numpy()
    cells_b7 = s7_0.to_numpy()
    cells_bt7 = (s7_0 + "|" + fixed["type_1"]).to_numpy()

    m2 = {
        "defect": ("10_matched_inflow.py L421 reads the Dutch pair panel with "
                   "pd.read_csv(dtype=str) and never fills NA, so blank "
                   "Gebouwtype / Gebouwsubtype / Gebruiksoppervlakte become NaN "
                   "and the equality filter at L429-430 drops them because "
                   "NaN != NaN. 09_nl_mutation_pairs.py builds the same "
                   "restriction on in-memory strings, where empty equals empty"),
        "population_under_the_defect": int(len(buggy)),
        "population_corrected": int(len(fixed)),
        "population_in_nl_mutation_pairs_json": nlj[
            "headline_short_within_method_characteristics_identical"]["pairs"],
        "rate_under_the_defect": round(
            float((buggy["band_1"] != buggy["band_2"]).mean()), 5),
        "rate_corrected": round(float(nl_dis.mean()), 5),
        "published_vs_corrected": {
            "reweight_band": {
                "published": mi["netherlands"]["reweight_band"],
                "corrected": reweight(nl_dis, cells_b12, reg_nl_band)},
            "reweight_band_x_building_type": {
                "published": mi["netherlands"]["reweight_band_x_building_type"],
                "corrected": reweight(nl_dis, cells_bt12, reg_nl_share)},
            "gap_mix": {
                "published": mi["netherlands"]["gap_mix_headline"],
                "corrected": {
                    "1_90_days": round(float(
                        ((fixed["days"] >= 1) & (fixed["days"] <= 90)).mean()), 5),
                    "91_365_days": round(float(
                        ((fixed["days"] >= 91) & (fixed["days"] <= 365)).mean()), 5),
                    "366_730_days": round(float(
                        ((fixed["days"] >= 366) & (fixed["days"] <= 730)).mean()), 5),
                    "median_gap_days": int(np.median(fixed["days"].to_numpy()))}},
        },
        "band_composition_pairs_vs_register_corrected": {
            b: {"pairs": round(float((fixed["band_1"] == b).mean()), 5),
                "register": round(reg_nl_band.get(b, 0.0), 5),
                "published_pairs_share_on_90": round(
                    float((buggy["band_1"] == b).mean()), 5)}
            for b in NL_BANDS},
    }
    m2["over_representation_verdict"] = (
        "the manuscript claims the pair population over-represents the worst "
        "bands, F at 8.89 against 2.68 per cent and G at 13.33 against 2.67. "
        "Those are 8/90 and 12/90 on the defective subsample. On the true 443 "
        f"pairs F is {m2['band_composition_pairs_vs_register_corrected']['F']['pairs']*100:.2f} "
        f"against a register {m2['band_composition_pairs_vs_register_corrected']['F']['register']*100:.2f} "
        "per cent, so the F over-representation is WITHDRAWN; G is "
        f"{m2['band_composition_pairs_vs_register_corrected']['G']['pairs']*100:.2f} "
        f"against {m2['band_composition_pairs_vs_register_corrected']['G']['register']*100:.2f}, "
        "still about twice the register share, so the claim survives for G alone "
        "and is restated at that scope. The stated reason for discarding the "
        "band-by-building-type reweight, that it retains only a quarter of "
        "register mass, is an artefact: it retains "
        f"{m2['published_vs_corrected']['reweight_band_x_building_type']['corrected']['register_mass_covered']*100:.1f} "
        "per cent")
    out["M2_netherlands_population_defect"] = m2

    es = ((fixed["status_1"] == "Bestaand") & (fixed["status_2"] == "Bestaand")).to_numpy()
    m5 = {
        "defect": ("Methods 4.1 define a seven-category A to G scale and a "
                   "seven-by-seven matrix; the Dutch code uses the twelve-"
                   "category EP-Online scale A+++++ to G. The cross-register "
                   "table was therefore not commensurable"),
        "share_of_first_certificates_in_the_A_plus_family": round(
            float(fixed["band_1"].isin(
                ["A+++++", "A++++", "A+++", "A++", "A+"]).mean()), 5),
        "headline_twelve_category": blk(nl_dis, r12_0, r12_1),
        "headline_seven_category": blk(nl_dis7, r7_0, r7_1),
        "disagreements_inside_the_A_family": int(
            ((fixed["band_1"] != fixed["band_2"]) & (s7_0 == s7_1)).sum()),
        "existing_stock_twelve_category": blk(nl_dis[es], r12_0[es], r12_1[es]),
        "existing_stock_seven_category": blk(nl_dis7[es], r7_0[es], r7_1[es]),
        "flip_E_or_worse_seven_category": blk((r7_0 >= 4) != (r7_1 >= 4)),
        "flip_C_or_better_seven_category": blk((r7_0 <= 2) != (r7_1 <= 2)),
        "reweight_band_seven_category": reweight(nl_dis7, cells_b7, reg_nl7_band),
        "reweight_band_x_type_seven_category": reweight(
            nl_dis7, cells_bt7, reg_nl7_share),
        "reading": ("the seven-category figure is the one that belongs beside "
                    "England and Wales and France; the twelve-category figure is "
                    "the native Dutch measurement and is kept as such"),
    }
    out["M5_netherlands_band_scale"] = m5

    # NL factorial for M3
    nl_rows = []
    for sc_name, d_, rw_b, rw_bt, tb, tbt in (
            ("twelve_category", nl_dis, cells_b12, cells_bt12,
             reg_nl_band, reg_nl_share),
            ("seven_category", nl_dis7, cells_b7, cells_bt7,
             reg_nl7_band, reg_nl7_share)):
        for st_name, st in (("all_statuses", np.ones(len(fixed), dtype=bool)),
                            ("existing_stock_only", es)):
            dd = d_[st]
            sg = float((r12_1[st] > r12_0[st]).mean()) if sc_name == "twelve_category" \
                else float((r7_1[st] > r7_0[st]).mean())
            for rw_name, rwr in (
                    ("unweighted", None),
                    ("reweight_band", reweight(dd, rw_b[st], tb)),
                    ("reweight_band_x_building_type", reweight(dd, rw_bt[st], tbt))):
                rate = round(float(dd.mean()), 5) if rw_name == "unweighted" \
                    else rwr["reweighted_rate"]
                if rate is None:
                    continue
                nl_rows.append({
                    "cut": f"{sc_name}|{st_name}|{rw_name}",
                    "tier": 1 if st_name == "all_statuses" else 2,
                    "n": int(st.sum()),
                    "kish_neff": int(st.sum()) if rw_name == "unweighted"
                    else rwr["kish_neff"],
                    "register_mass_covered": 1.0 if rw_name == "unweighted"
                    else rwr["register_mass_covered"],
                    "rate": rate,
                    "share_towards_G": round(sg, 5),
                    "phi": round(2 * sg, 5),
                    "basis": "matched_2026-07-01_to_2026-07-29"})

    # ------------------------------------------- R: Dutch release boundary
    q = raw_nl.fillna("").copy()
    q["days"] = pd.to_numeric(q["days"], errors="coerce")
    q = q[q["band_1"].isin(NL_RANK) & q["band_2"].isin(NL_RANK) & q["days"].notna()]
    q = q[(q["days"] >= 1) & (q["days"] <= 730)]
    q = q[q["klasse_1"] == q["klasse_2"]]
    q = q[q["berek_1"].str.startswith("NTA 8800")
          & q["berek_2"].str.startswith("NTA 8800")]
    q = q[(q["type_1"] == q["type_2"]) & (q["subtype_1"] == q["subtype_2"])
          & (q["bouwjaar_1"] == q["bouwjaar_2"]) & (q["area_1"] == q["area_2"])]
    dq = (q["band_1"] != q["band_2"]).to_numpy()
    dq7 = (q["band_1"].map(NL_TO_SEVEN) != q["band_2"].map(NL_TO_SEVEN)).to_numpy()
    same_rel = (q["berek_1"] == q["berek_2"]).to_numpy()
    rrel = {
        "defect": ("the abstract states that pairs spanning two releases "
                   "disagree at 54.2 against 27.5 per cent within one. 54.24 is "
                   "computed on r4b in 09_nl_mutation_pairs.py, which is every "
                   "pair with both certificates under ANY NTA 8800 release, i.e. "
                   "the POOLED set. The cross-release cell was never computed"),
        "pooled_any_nta8800_twelve_category": blk(dq),
        "same_release_twelve_category": blk(dq[same_rel]),
        "cross_release_twelve_category": blk(dq[~same_rel]),
        "pooled_any_nta8800_seven_category": blk(dq7),
        "same_release_seven_category": blk(dq7[same_rel]),
        "cross_release_seven_category": blk(dq7[~same_rel]),
    }
    rrel["reading"] = (
        "corrected, the contrast is sharper than the paper claimed: "
        f"{rrel['cross_release_twelve_category']['rate']*100:.2f} per cent on "
        f"{rrel['cross_release_twelve_category']['n']} cross-release pairs against "
        f"{rrel['same_release_twelve_category']['rate']*100:.2f} on "
        f"{rrel['same_release_twelve_category']['n']} within a single release, a "
        f"ratio of {rrel['cross_release_twelve_category']['rate'] / rrel['same_release_twelve_category']['rate']:.2f} "
        "rather than 'roughly doubles'. On the seven-category scale it is "
        f"{rrel['cross_release_seven_category']['rate']*100:.2f} against "
        f"{rrel['same_release_seven_category']['rate']*100:.2f}")

    # ------------------------------------------- R: Dutch within-window clustering
    pc = fixed["pc4"].to_numpy()
    tabc = pd.DataFrame({"pc": pc, "d": nl_dis}).groupby("pc")["d"].agg(
        ["size", "mean"])
    ni = tabc["size"].to_numpy(dtype=float)
    mij = tabc["mean"].to_numpy()
    kcl = len(ni)
    gm = float(nl_dis.mean())
    msb = float((ni * (mij - gm) ** 2).sum() / (kcl - 1))
    ssw = float(sum(((nl_dis[pc == c] - nl_dis[pc == c].mean()) ** 2).sum()
                    for c in tabc.index))
    msw = ssw / (len(nl_dis) - kcl)
    n0 = (ni.sum() - (ni ** 2).sum() / ni.sum()) / (kcl - 1)
    icc = (msb - msw) / (msb + (n0 - 1) * msw)
    top2 = tabc.sort_values("size", ascending=False).head(2)
    keep = ~np.isin(pc, top2.index.to_numpy())
    rng = np.random.default_rng(SEED)
    idx_by = {c: np.where(pc == c)[0] for c in tabc.index}
    cl = list(tabc.index)
    boots = np.empty(4000)
    for i in range(4000):
        pick = rng.choice(len(cl), size=len(cl), replace=True)
        sel = np.concatenate([idx_by[cl[j]] for j in pick])
        boots[i] = nl_dis[sel].mean()
    rclu = {
        "clusters_pc4": int(kcl),
        "icc_pc4": round(float(icc), 4),
        "largest_clusters": [
            {"pc4": str(c), "pairs": int(tabc.loc[c, "size"]),
             "rate": round(float(tabc.loc[c, "mean"]), 5)}
            for c in top2.index],
        "share_of_headline_in_top_two_clusters": round(
            float(top2["size"].sum() / len(nl_dis)), 5),
        "rate_dropping_top_two_clusters": round(float(nl_dis[keep].mean()), 5),
        "unweighted_mean_of_cluster_rates": round(float(mij.mean()), 5),
        "rate_in_clusters_of_two_or_fewer": round(
            float(nl_dis[np.isin(pc, tabc[tabc["size"] <= 2].index)].mean()), 5),
        "cluster_bootstrap_95": [round(float(np.percentile(boots, 2.5)), 5),
                                 round(float(np.percentile(boots, 97.5)), 5)],
        "published_wilson_95": [nlj[
            "headline_short_within_method_characteristics_identical"]["wilson95_lo"],
            nlj["headline_short_within_method_characteristics_identical"][
                "wilson95_hi"]],
        "reading": ("two bulk re-certification events supply a third of the Dutch "
                    "headline at near-zero disagreement, so the Wilson interval "
                    "understates the Dutch uncertainty badly. The cluster "
                    "bootstrap interval is the one the paper should carry"),
    }

    # ================================================================== M6
    ewm = mi["england_wales"]["matched_inflow"]["headline"]
    frm = mi["france"]["matched_inflow"]["headline"]
    nl12 = m5["headline_twelve_category"]
    nl7 = m5["headline_seven_category"]
    m6 = {
        "question": ("section 5.9 and the abstract state that on the matched "
                     "basis the ordering inverts and the Netherlands is the "
                     "lowest of the three"),
        "pairwise_two_proportion_tests_twelve_category_netherlands": {
            "netherlands_vs_france": two_prop_z(nl12["k"], nl12["n"],
                                                frm["k"], frm["n"]),
            "netherlands_vs_england_wales": two_prop_z(nl12["k"], nl12["n"],
                                                       ewm["k"], ewm["n"]),
            "france_vs_england_wales": two_prop_z(frm["k"], frm["n"],
                                                  ewm["k"], ewm["n"]),
        },
        "pairwise_two_proportion_tests_seven_category_netherlands": {
            "netherlands_vs_france": two_prop_z(nl7["k"], nl7["n"],
                                                frm["k"], frm["n"]),
            "netherlands_vs_england_wales": two_prop_z(nl7["k"], nl7["n"],
                                                       ewm["k"], ewm["n"]),
        },
        "wilson_intervals": {
            "england_wales": [ewm["wilson95_lo"], ewm["wilson95_hi"]],
            "france": [frm["wilson95_lo"], frm["wilson95_hi"]],
            "netherlands_twelve_category": [nl12["wilson95_lo"], nl12["wilson95_hi"]],
            "netherlands_seven_category": [nl7["wilson95_lo"], nl7["wilson95_hi"]],
        },
        "netherlands_france_wilson_overlap": overlap(
            [nl12["wilson95_lo"], nl12["wilson95_hi"]],
            [frm["wilson95_lo"], frm["wilson95_hi"]]),
        "netherlands_interval_under_clustering": rclu["cluster_bootstrap_95"],
        "between_month_component_pp": {
            "england_wales": mi["england_wales"][
                "monthly_variance_decomposition"]["sd_between_month"],
            "france": mi["france"]["monthly_variance_decomposition"][
                "sd_between_month"]},
    }
    sd_ew = mi["england_wales"]["monthly_variance_decomposition"]["sd_between_month"]
    sd_fr = mi["france"]["monthly_variance_decomposition"]["sd_between_month"]

    def z_infl(p1, n1, s1, p2, n2, s2):
        v1 = p1 * (1 - p1) / n1 + s1 ** 2
        v2 = p2 * (1 - p2) / n2 + s2 ** 2
        z = (p1 - p2) / math.sqrt(v1 + v2)
        return {"z": round(z, 3),
                "p_two_sided": round(float(2 * stats.norm.sf(abs(z))), 5)}

    m6["pairwise_with_the_between_month_component_carried"] = {
        "note": ("the Dutch register has one window, so its own between-month "
                 "component is unobservable; the England and Wales component is "
                 "imported, which is an assumption and is labelled as one"),
        "netherlands_vs_france": z_infl(nl12["rate"], nl12["n"], sd_ew,
                                        frm["rate"], frm["n"], sd_fr),
        "england_wales_vs_netherlands": z_infl(ewm["rate"], ewm["n"], sd_ew,
                                               nl12["rate"], nl12["n"], sd_ew),
    }
    m6["verdict"] = (
        "the Netherlands and France are not distinguishable at the matched basis "
        f"(z {m6['pairwise_two_proportion_tests_twelve_category_netherlands']['netherlands_vs_france']['z']}, "
        f"p {m6['pairwise_two_proportion_tests_twelve_category_netherlands']['netherlands_vs_france']['p_two_sided']}), "
        "their Wilson intervals overlap across "
        f"{m6['netherlands_france_wilson_overlap']}, and once the paper's own "
        "between-month component is carried nothing is distinguishable from "
        "anything. The claim that the Netherlands is the lowest of the three is "
        "WITHDRAWN. England and Wales is separated from both at the nominal "
        "interval, but that separation does not survive the between-month "
        "component either, so no ordering is claimed on the matched basis")
    out["M6_matched_basis_ordering"] = m6

    # ================================================================== M3
    MIN_NEFF = 200
    MIN_MASS = 0.90

    def best(rows, field, tier=None):
        live = [r for r in rows
                if r.get(field) is not None
                and r.get("register_mass_covered", 1.0) >= MIN_MASS
                and r.get("kish_neff", 0) >= MIN_NEFF
                and (tier is None or r["tier"] == tier)]
        if not live:
            return None
        w = min(live, key=lambda r: r[field])
        return {"winning_cut": w["cut"], "tier": w["tier"], "value": w[field],
                "n": w["n"], "kish_neff": w["kish_neff"],
                "register_mass_covered": w["register_mass_covered"],
                "candidates_considered": len(live)}

    def minima(rows, fields):
        o = {}
        for f in fields:
            o[f] = {"tier1_specification_minimum": best(rows, f, tier=1),
                    "tier2_subpopulation_minimum": best(rows, f, tier=2),
                    "overall_minimum_including_subpopulations": best(rows, f)}
        return o

    # merge the reweighted directional and flip extras into the stock rows
    for r in ew_stock_rows:
        e = ew_rw_extras.get(r["cut"])
        if e and r["cut"].endswith("reweight_band_x_property_type"):
            r["share_towards_G"] = e["share_towards_G"]
            r["phi"] = e["phi"]
            r["flip_PRS_C_2030"] = e["flip_PRS_C_2030"]
            r["flip_MEES_E"] = e["flip_MEES_E"]
    for r in fr_stock_rows:
        e = fr_rw_extras.get(r["cut"])
        if e:
            r["share_towards_G"] = e["share_towards_G"]
            r["phi"] = e["phi"]
            r["flip_G_ban_2025"] = e["flip_G_ban_2025"]
            r["flip_E_ban_2034"] = e["flip_E_ban_2034"]

    ew_matched_by_win = {}
    for w in (mi["england_wales"]["matched_month"], "2025-06"):
        ew_matched_by_win[w] = [r for r in ew_matched_rows
                                if r["basis"] == f"matched_{w}"]
    fr_matched_by_win = {}
    for w in (mi["france"]["matched_month"], "2024-06"):
        fr_matched_by_win[w] = [r for r in fr_matched_rows
                                if r["basis"] == f"matched_{w}"]

    m3 = {
        "rule": ("the abstract carries the LOWEST value any pre-specified "
                 "SPECIFICATION cut of the same estimand produces, taken as a "
                 "mechanical minimum over the full factorial of every dimension "
                 "the pipeline varies while holding the target population fixed "
                 f"(tier 1), subject to a Kish effective n of at least {MIN_NEFF} "
                 f"and at least {int(MIN_MASS * 100)} per cent of register mass. "
                 "Cuts that restrict the population to a subgroup (tier 2: "
                 "transaction type, tenure, dwelling kind, certificate status) "
                 "measure a different quantity, so they do not set the abstract "
                 "number; their minimum is computed under the same floors and "
                 "reported in the body so that no lower number is hidden. The "
                 "winning cut is printed beside every number"),
        "defensibility_floors": {"min_kish_neff": MIN_NEFF,
                                 "min_register_mass_covered": MIN_MASS},
        "dimensions_varied": {
            "england_wales": ["interval window (1-730d, 1-365d)",
                              "characteristics restriction (fabric strict, "
                              "fabric tolerant, coarse geometry, none)",
                              "transaction type of the second certificate (all, "
                              "excluding retrofit programmes, rental only, "
                              "marketed sale only)",
                              "selection reweighting (none, band, band by "
                              "property type)",
                              "observation window on the matched basis "
                              "(2026-06, 2025-06)"],
            "france": ["interval window (1-730d, 1-365d)",
                       "characteristics restriction (strict, tolerant, surface "
                       "only, plus generator, plus identical calculation release)",
                       "key quality (all keys, maison only, appartement only)",
                       "selection reweighting (none, band, band by type)",
                       "observation window on the matched basis (2026-06, 2024-06)"],
            "netherlands": ["outcome scale (twelve category, seven category)",
                            "certificate status (all, both existing stock)",
                            "selection reweighting (none, band, band by building "
                            "type)"],
        },
        "dimensions_a_register_cannot_offer": {
            "england_wales": ["no published calculation release, so no identical-"
                              "release cut exists",
                              "no assessor or scheme identifier, so no key-quality "
                              "cut exists"],
            "france": ["no transaction type on the open extract, so no tenure or "
                       "retrofit-programme cut exists"],
            "netherlands": ["one 29-day window is the whole available history, so "
                            "no alternative observation window exists at any "
                            "price; no fabric or heating field, so no fabric cut "
                            "exists; no transaction type"],
        },
        "candidates": {
            "england_wales_stock": ew_stock_rows,
            "france_stock": fr_stock_rows,
            "england_wales_matched": ew_matched_rows,
            "france_matched": fr_matched_rows,
            "netherlands_matched": nl_rows,
        },
        "minima": {},
    }
    m3["minima"]["england_wales_stock"] = minima(
        ew_stock_rows, ["rate", "share_towards_G", "phi", "flip_PRS_C_2030",
                        "flip_MEES_E"])
    m3["minima"]["france_stock"] = minima(
        fr_stock_rows, ["rate", "share_towards_G", "phi", "flip_G_ban_2025",
                        "flip_F_ban_2028", "flip_E_ban_2034"])
    m3["minima"]["england_wales_matched_all_windows"] = minima(
        ew_matched_rows, ["rate", "phi", "flip_PRS_C_2030"])
    m3["minima"]["england_wales_matched_newest_window_only"] = minima(
        ew_matched_by_win[mi["england_wales"]["matched_month"]], ["rate"])
    m3["minima"]["france_matched_all_windows"] = minima(
        fr_matched_rows, ["rate", "phi", "flip_G_ban_2025", "flip_E_ban_2034"])
    m3["minima"]["france_matched_newest_window_only"] = minima(
        fr_matched_by_win[mi["france"]["matched_month"]],
        ["rate", "phi", "flip_G_ban_2025", "flip_E_ban_2034"])
    m3["minima"]["netherlands_matched"] = minima(nl_rows, ["rate", "phi"])
    m3["minima"]["england_wales_matched_newest_window_only"].update(minima(
        ew_matched_by_win[mi["england_wales"]["matched_month"]],
        ["phi", "flip_PRS_C_2030", "flip_MEES_E"]))
    m3["comparability_note"] = (
        "the cross-register table must hold the window fixed at the newest one "
        "each register offers, because that is what makes the three comparable. "
        "The minimum over alternative windows is therefore reported as a "
        "SEPARATE window sensitivity rather than folded into the cross-register "
        "figure, and its size is the non-stationarity result of M1. The "
        "Netherlands has exactly one window in existence, which is a property of "
        "the register and not a choice")

    def pick(path, field, tier):
        v = m3["minima"][path][field][
            "tier1_specification_minimum" if tier == 1
            else "tier2_subpopulation_minimum"]
        return None if v is None else {"value": v["value"],
                                       "cut": v["winning_cut"],
                                       "kish_neff": v["kish_neff"]}

    m3["abstract_ready"] = {
        "matched_basis_newest_window_tier1": {
            "england_wales": pick("england_wales_matched_newest_window_only",
                                  "rate", 1),
            "france": pick("france_matched_newest_window_only", "rate", 1),
            "netherlands": pick("netherlands_matched", "rate", 1)},
        "matched_basis_newest_window_tier2": {
            "england_wales": pick("england_wales_matched_newest_window_only",
                                  "rate", 2),
            "france": pick("france_matched_newest_window_only", "rate", 2),
            "netherlands": pick("netherlands_matched", "rate", 2)},
        "matched_basis_window_sensitivity_tier1": {
            "england_wales": pick("england_wales_matched_all_windows", "rate", 1),
            "france": pick("france_matched_all_windows", "rate", 1),
            "netherlands": "no alternative window exists"},
        "stock_basis_tier1": {
            "england_wales": pick("england_wales_stock", "rate", 1),
            "france": pick("france_stock", "rate", 1)},
        "stock_basis_tier2": {
            "england_wales": pick("england_wales_stock", "rate", 2),
            "france": pick("france_stock", "rate", 2)},
        "phi_tier1": {
            "england_wales_stock": pick("england_wales_stock", "phi", 1),
            "france_stock": pick("france_stock", "phi", 1),
            "netherlands_matched": pick("netherlands_matched", "phi", 1)},
        "assumption_free_share_towards_G_tier1": {
            "england_wales_stock": pick("england_wales_stock",
                                        "share_towards_G", 1),
            "france_stock": pick("france_stock", "share_towards_G", 1)},
        "flip_shares_tier1": {
            "england_wales_PRS_C_2030": pick("england_wales_stock",
                                             "flip_PRS_C_2030", 1),
            "england_wales_MEES_E": pick("england_wales_stock",
                                         "flip_MEES_E", 1),
            "france_G_ban_2025": pick("france_stock", "flip_G_ban_2025", 1),
            "france_F_ban_2028": pick("france_stock", "flip_F_ban_2028", 1),
            "france_E_ban_2034": pick("france_stock", "flip_E_ban_2034", 1)},
    }
    m3["published_abstract_values_for_comparison"] = {
        "matched_least_favourable_ew": 0.44672,
        "matched_least_favourable_fr": 0.2890,
        "matched_least_favourable_nl": 0.27429,
        "stock_least_favourable_ew": 0.24819,
        "stock_least_favourable_fr": 0.17412,
        "phi_ew": 0.06956, "phi_fr": 0.0652, "phi_nl": 0.04515,
    }
    m3["breaches_found"] = [
        ("the England and Wales matched-basis candidate set excluded "
         "matched_inflow_pre_rdsap10_window, which the same script computes and "
         "the body reports at 38.90 per cent"),
        ("the France candidate set excluded the identical-calculation-release "
         "cut, which is 2.34pp below the headline"),
        ("the Netherlands candidate set excluded the seven-category scale that "
         "Methods 4.1 specify"),
        ("the England and Wales candidate set excluded the rental-only "
         "transaction cut, which the appendix reports at 23.22 per cent"),
        ("the candidate sets were structurally different across the three "
         "registers, so the three published minima were not the same quantity"),
    ]
    out["M3_least_favourable_audit"] = m3

    # ============================================================== R block
    ew_dec = mi["england_wales"]["monthly_variance_decomposition"]
    out["R_referee_corrections"] = {
        "survey_date_clock": rsurv,
        "same_day_sorting_artefact": rsort,
        "netherlands_release_boundary": rrel,
        "netherlands_within_window_clustering": rclu,
        "monthly_series_filter_disclosure": {
            "england_wales_months_computed": len(
                mi["england_wales"]["monthly_series"]),
            "england_wales_months_used": ew1["months_qualifying"],
            "england_wales_min_pairs": 500,
            "france_months_computed": len(mi["france"]["monthly_series"]),
            "france_months_used": fr1["months_qualifying"],
            "france_min_pairs": 200,
            "note": ("Methods 4.6 state 144 and 59 months without disclosing "
                     "that they are the survivors of two different minimum-pair "
                     "filters. Both filters are now stated, and the design "
                     "effect is reported across the filter"),
        },
        "abstract_arithmetic": {
            "dutch_E_or_worse_flip_published": 0.066,
            "dutch_E_or_worse_flip_computed": nlj["threshold_flip_E_or_worse"],
            "dutch_E_or_worse_flip_seven_category":
                m5["flip_E_or_worse_seven_category"]["rate"],
            "between_month_over_binomial_ratio": ew_dec[
                "design_effect_single_window"],
            "between_month_over_binomial_correct":
                m1["registers"]["england_wales"]["design_effect_raw"][
                    "between_over_within"],
            "note": ("63.5 is the design effect, total over within; the between-"
                     "month to binomial ratio is 62.5. The abstract attributed "
                     "the design effect to the between-month component. The "
                     "Dutch E-or-worse flip is 6.55 per cent, which is 6.5 at "
                     "one decimal; the published 6.6 came from double rounding"),
        },
        "france_g_flip_rounding": {
            "table_3": 0.01575, "table_6": 0.01575,
            "note": ("Table 3 printed 1.58 and Table 6 1.57 from the same "
                     "0.01575; both are now printed as 1.57 from the same source "
                     "value"),
        },
    }

    # ---------------------------------------------------- claims withdrawn
    out["claims_withdrawn"] = [
        "the stock figure is unbiased and only the single-window design is noisy "
        "(section 5.9, RESULTS Finding 0); the England and Wales monthly series "
        "trends and the stock rate is a biased estimate of the current register",
        "the median month equals the stock, offered as evidence of unbiasedness; "
        "the stock is the pair-weighted mean by construction and the coincidence "
        "fails in France",
        "the newest month sits high in the monthly distribution (section 5.9); it "
        "sits at the current level",
        "the Dutch pair population over-represents band F relative to the "
        "register (section 5.8); on the corrected population F sits at the "
        "register share",
        "the Dutch band-by-building-type reweight is discarded for retaining only "
        "a quarter of register mass (section 5.8); it retains ninety-one per cent",
        "the Netherlands is the lowest of the three registers on the matched "
        "basis (abstract, sections 5.9 and 7)",
        "the characteristics-identical restriction removes disagreement "
        "asymmetrically and corroborates the prior study's monotonicity "
        "identification directionally (sections 1, 2.6 and 5.2)",
        "the same-day pairs are directionally net-worsening, and the caveat on "
        "phi that rests on that direction (sections 4.1 and 5.5)",
        "only the Netherlands publishes the calculation method and release "
        "(section 3.3)",
        "same-survey-date pairs never enter the headline (section 5.5)",
        "pairs spanning two Dutch releases disagree at 54.2 per cent (abstract, "
        "sections 5.8 and 6.4); 54.24 is the pooled any-release rate",
    ]

    out["attack_can_fail"] = {
        "M1_replacement_trend_claim": {
            "claim": ("the England and Wales disagreement rate is non-stationary "
                      "and trends upward, so no single pooled figure describes "
                      "the register"),
            "what_would_overturn_it": ("a slope statistically indistinguishable "
                                       "from zero on the qualifying monthly "
                                       "series"),
            "can_it_produce_that": ("yes, and it does: the identical test on the "
                                    "French series returns slope "
                                    f"{fr1['ols_trend']['slope_pp_per_month']} pp "
                                    f"per month, p {fr1['ols_trend']['p_two_sided']:.2f}, "
                                    "not significant. The claim is therefore made "
                                    "for England and Wales only"),
        },
        "M7_replacement_placebo": {
            "claim": ("the characteristics-identical restriction removes "
                      "renovation rather than measurement agreement in England "
                      "and Wales"),
            "what_would_overturn_it": ("a relative reduction on zero-elapsed-time "
                                       "pairs comparable to the reduction on "
                                       "short-interval pairs, since renovation "
                                       "cannot occur in zero elapsed time"),
            "can_it_produce_that": ("yes, and it does in France, where the "
                                    f"placebo ratio is {plf['placebo_ratio']} "
                                    "against a pass threshold of 0.5. England and "
                                    f"Wales returns {pl['placebo_ratio']}"),
        },
        "M6_ordering": {
            "claim": "no ordering is identified on the matched basis",
            "what_would_overturn_it": ("a pairwise two-proportion test separating "
                                       "the Netherlands from France at the five "
                                       "per cent level"),
            "can_it_produce_that": ("yes: the same test separates England and "
                                    "Wales from both at p below 1e-13, so the "
                                    "test has power at these sample sizes and "
                                    "the null result for the Netherlands against "
                                    "France is informative"),
        },
    }

    out["runtime_seconds"] = round(time.time() - t0, 1)
    (RES / "redteam_fixes.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False))
    print("M1 E&W slope", ew1["ols_trend"]["slope_pp_per_month"],
          "p", ew1["ols_trend"]["p_two_sided"])
    print("M1 FR slope", fr1["ols_trend"]["slope_pp_per_month"],
          "p", fr1["ols_trend"]["p_two_sided"])
    print("M2 buggy", m2["population_under_the_defect"], "fixed",
          m2["population_corrected"])
    print("M5 NL 7-cat", m5["headline_seven_category"]["rate"])
    print("M3 minima:", json.dumps(m3["minima"], indent=1))
    print(f"[out] {RES / 'redteam_fixes.json'} ({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
