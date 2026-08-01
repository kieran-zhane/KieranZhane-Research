"""UK-37 restriction test, adversarial protocol v2 round three.

ANALYST implementation of attacks/RESTRICTION-TEST-REGISTER.md, run exactly as
registered. SEED=0, deterministic, no network, no new downloads.

The engine below takes a two-book quarterly panel object of the SAME shape the
headline uses (code/v2r2/r2common.py mlar_panel) and returns the complete
results object the register demands. Controls and real data go through
run_test() with no parameter changed.
"""

import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import r2common as R                                             # noqa: E402

SEED = 0
NB_DRAWS = 2000

BASE_YEAR = 2009
BOOKS = R.BOOKS

# ------------------------------------------------------------- registered constants
SURVIVES, WEAKENED, COLLAPSES = "SURVIVES", "WEAKENED", "COLLAPSES"
UNDERPOWERED = "UNDERPOWERED"
LADDER_SURVIVES = 2.20
LADDER_COLLAPSES = 1.50
SEGMENT_FLOOR = 1.20
EVENT_FLOOR = 25
DENOM_FLOOR = 500
WIDTH_FLOOR_SE = 0.20
WIDTH_FLOOR_RATIO = 2.20
SMALL_CELL = 50
GAMMA_TRIGGER = 0.35
RECLASS_FULL = 2.20
RECLASS_BRIDGE = 1.80

# R2-A3 step 2 estimator: its registered break set, reused unchanged.
R2A3_BREAKS = ["2014Q2", "2016Q2", "2020Q1"]
R2A3_TARGET = "2016Q2"
DOCUMENTED_QUARTERS = {"2004Q4", "2014Q2", "2015Q2", "2016Q1", "2016Q2",
                       "2016Q3", "2017Q2", "2020Q1", "2020Q2", "2021Q2",
                       "2023Q2", "2023Q3"}


def qidx(q):
    return int(q[:4]) * 4 + int(q[-1]) - 1


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def r(x, n=6):
    if x is None:
        return None
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return None if not np.isfinite(x) else round(x, n)


# ============================================================ overdispersion
def _pois_phi(P, X):
    """Pearson chi-square / residual df from a Poisson GLM with log link."""
    P = np.asarray(P, float)
    ok = np.isfinite(P) & (P >= 0)
    P, X = P[ok], X[ok]
    m = sm.GLM(P, X, family=sm.families.Poisson()).fit()
    mu = np.asarray(m.fittedvalues, float)
    chi2 = float(np.sum((P - mu) ** 2 / np.maximum(mu, 1e-12)))
    dof = max(len(P) - X.shape[1], 1)
    return chi2 / dof, int(len(P)), int(dof)


def phi_block(panel, qs, num="poss29"):
    """phi on ONE contiguous block of quarters, trend plus quarter seasonals.

    Diagnostic only. Used to show whether the dispersion the width floor reacts
    to is confined to any one sub-window (COVID, say) or is present throughout.
    """
    t = np.array([qidx(q) for q in qs], float)
    t = t - t[0]
    qn = np.array([int(q[-1]) for q in qs])
    X = np.column_stack([np.ones_like(t), t]
                        + [(qn == k).astype(float) for k in (2, 3, 4)])
    per = {}
    for b in BOOKS:
        P = panel[b].loc[qs, num].values.astype(float)
        phi_b, n, dof = _pois_phi(P, X)
        per[b] = {"phi": r(phi_b, 4), "n": n, "df": dof}
    return {"per_book": per, "n_quarters": len(qs),
            "span": [qs[0], qs[-1]],
            "phi": r(max(1.0, max(per[b]["phi"] for b in BOOKS)), 4)}


def estimate_phi(panel, pre_qs, post_qs, num="poss29"):
    """phi from a quasi-Poisson fit of log P_b,q on trend plus quarter seasonals
    over the union of the adjudicating windows.

    Two specifications are computed and both are printed:

      'literal'      trend + quarter seasonals only, exactly the words of the
                     register;
      'segment_dummy' the same plus ONE indicator for the post-bridge block.

    The excised bridge is, by construction, a level break between the two
    blocks of the union. Under 'literal' that break is charged to dispersion,
    which contradicts the register's own statement that on the controls
    'estimated phi is near 1 and the power floor is exercised by cell size
    rather than by dispersion'. 'segment_dummy' absorbs exactly that break and
    nothing else. The caller uses 'segment_dummy' as primary and re-runs the
    ladder under 'literal' as a downgrade-only sensitivity.
    """
    qs = list(pre_qs) + list(post_qs)
    out = {"quarters_used": len(qs),
           "window": [pre_qs[0], pre_qs[-1], post_qs[0], post_qs[-1]]}
    t = np.array([qidx(q) for q in qs], float)
    t = t - t[0]
    qn = np.array([int(q[-1]) for q in qs])
    seas = np.column_stack([(qn == k).astype(float) for k in (2, 3, 4)])
    post = np.array([q in set(post_qs) for q in qs], float)
    X_lit = np.column_stack([np.ones_like(t), t, seas])
    X_seg = np.column_stack([np.ones_like(t), t, seas, post])
    for spec, X in (("literal", X_lit), ("segment_dummy", X_seg)):
        per = {}
        for b in BOOKS:
            P = panel[b].loc[qs, num].values.astype(float)
            phi_b, n, dof = _pois_phi(P, X)
            per[b] = {"phi": r(phi_b, 5), "n": n, "df": dof}
        out[spec] = {"per_book": per,
                     "phi": r(max(1.0, max(per[b]["phi"] for b in BOOKS)), 5)}
    return out


# ============================================================ level shift
def level_shift(panel, breaks, target, num="poss29", den="item5"):
    """R2-A3 step 2, unchanged: log I_b,t = a_b + b_b t + sum_j g_bj 1[t>=k_j].

    OLS with Newey-West (4 lags) standard errors, exactly r2_a3.level_shift;
    the difference gamma_R - gamma_N is fitted directly on the differenced
    left-hand side so its interval needs no covariance assumption.
    """
    idx = list(panel["regulated"].index)
    qs = [q for q in idx
          if all(np.isfinite(panel[b].loc[q, num])
                 and np.isfinite(panel[b].loc[q, den])
                 and panel[b].loc[q, num] > 0
                 and panel[b].loc[q, den] > 0 for b in BOOKS)]
    if target not in qs or not qs:
        return {"status": "break quarter outside estimable sample",
                "target_break": target}
    t = np.array([qidx(q) for q in qs], float)
    t = t - t[0]
    cols = [np.ones_like(t), t]
    for bk in breaks:
        cols.append((np.array([qidx(q) for q in qs]) >= qidx(bk)).astype(float))
    X = np.column_stack(cols)
    j = 2 + list(breaks).index(target)
    per = {}
    for b in BOOKS:
        y = np.log(panel[b].loc[qs, num].values.astype(float)
                   / panel[b].loc[qs, den].values.astype(float))
        beta, se, _ = R.hac_se(X, y, lags=4)
        per[b] = {"gamma": r(beta[j], 5), "se": r(se[j], 5),
                  "trend_per_quarter": r(beta[1], 6)}
    ydiff = (np.log(panel["regulated"].loc[qs, num].values.astype(float)
                    / panel["regulated"].loc[qs, den].values.astype(float))
             - np.log(panel["non_regulated"].loc[qs, num].values.astype(float)
                      / panel["non_regulated"].loc[qs, den].values.astype(float)))
    bd, sd, _ = R.hac_se(X, ydiff, lags=4)
    n, kk = X.shape
    dof = max(n - kk, 1)
    tc = float(stats.t.ppf(0.975, dof))
    d, sed = float(bd[j]), float(sd[j])
    lo, hi = d - tc * sed, d + tc * sed
    return {"status": "run", "target_break": target, "breaks_used": list(breaks),
            "per_book": per, "difference_R_minus_N": r(d, 5),
            "difference_se": r(sed, 5),
            "difference_ci95": [r(lo, 5), r(hi, 5)],
            "n_quarters": int(n),
            "abs_difference_exceeds_0p35": bool(abs(d) > GAMMA_TRIGGER),
            "ci_excludes_zero": bool(lo > 0 or hi < 0),
            "fires": bool(abs(d) > GAMMA_TRIGGER and (lo > 0 or hi < 0))}


# ============================================================ the statistic
def cells_for(panel, years, conv, depth="item5", num="poss29"):
    """The eight (P, A) cells: two books x four endpoint years."""
    c = {}
    for b in BOOKS:
        for y in years:
            v = R.book_year(panel[b], y, depth=depth, conv=conv, num=num)
            c[f"{b}|{y}"] = None if v is None else {"P": float(v["P"]),
                                                    "A": float(v["A"])}
    return c


def _I(c, b, y):
    v = c[f"{b}|{y}"]
    return None if v is None or v["A"] <= 0 else v["P"] / v["A"]


def rho_of(c, y0, y1):
    """rho(y0,y1) = [I_R,y0 I_N,y1] / [I_R,y1 I_N,y0]."""
    a, b = _I(c, "regulated", y0), _I(c, "regulated", y1)
    e, f = _I(c, "non_regulated", y0), _I(c, "non_regulated", y1)
    if None in (a, b, e, f) or b <= 0 or e <= 0 or f <= 0 or a <= 0:
        return np.nan
    return (a / b) / (e / f)


def _nb_draws(mu, phi, size, rng):
    """Draws with mean mu and variance phi*mu (Poisson when phi <= 1)."""
    mu = max(float(mu), 1e-9)
    if phi <= 1.0 + 1e-12:
        return rng.poisson(mu, size).astype(float)
    p = 1.0 / phi
    n = mu * p / (1.0 - p)
    return rng.negative_binomial(max(n, 1e-9), p, size).astype(float)


def variant(panel, name, pre, post, conv, T, phi, depth="item5", num="poss29",
            primary=False):
    """One cell of the closed four-variant grid, computed end to end."""
    y = [pre[0], pre[1], post[0], post[1]]
    c = cells_for(panel, y, conv, depth=depth, num=num)
    S = T - BASE_YEAR
    L_pre, L_post = pre[1] - pre[0], post[1] - post[0]
    k = S / (L_pre + L_post)
    out = {"name": name, "primary": bool(primary),
           "pre_window": list(pre), "post_window": list(post),
           "bridge_window": [pre[1], post[0]], "full_window": [pre[0], post[1]],
           "arrears_convention": conv, "numerator_item": num,
           "denominator_basis": depth,
           "T": int(T), "S": int(S), "L_pre": int(L_pre), "L_post": int(L_post),
           "k": r(k, 6),
           "cells": {kk: (None if v is None else {"P": r(v["P"], 3),
                                                  "A": r(v["A"], 3)})
                     for kk, v in c.items()}}
    if any(v is None for v in c.values()):
        out.update({"status": "UNDECIDABLE",
                    "informative": False,
                    "failing_floors": ["cell missing from the panel"],
                    "band": None})
        return out
    rho_pre = rho_of(c, pre[0], pre[1])
    rho_post = rho_of(c, post[0], post[1])
    rho_bridge = rho_of(c, pre[1], post[0])
    rho_full = rho_of(c, pre[0], post[1])
    resid = abs(np.log(rho_full) - (np.log(rho_pre) + np.log(rho_bridge)
                                    + np.log(rho_post)))
    ln_stable = k * (np.log(rho_pre) + np.log(rho_post))
    rho_stable = float(np.exp(ln_stable))
    Ps = [c[f"{b}|{yy}"]["P"] for b in BOOKS for yy in y]
    As = [c[f"{b}|{yy}"]["A"] for b in BOOKS for yy in y]
    sum_inv = float(np.sum([1.0 / p if p > 0 else np.inf for p in Ps]))
    se = k * float(np.sqrt(phi * sum_inv))
    lo_a, hi_a = float(np.exp(ln_stable - 1.96 * se)), float(np.exp(ln_stable + 1.96 * se))

    # bridge interval (no k), for the reclassification finding
    bc = [c[f"{b}|{yy}"]["P"] for b in BOOKS for yy in (pre[1], post[0])]
    se_b = float(np.sqrt(phi * np.sum([1.0 / p if p > 0 else np.inf for p in bc])))
    lo_b = float(np.exp(np.log(rho_bridge) - 1.96 * se_b))
    hi_b = float(np.exp(np.log(rho_bridge) + 1.96 * se_b))

    # register rule 2: any adjudicating cell below 50 possessions
    mc = None
    min_P = min(Ps)
    if min_P < SMALL_CELL:
        rng = np.random.default_rng(SEED)
        sim = {}
        for b in BOOKS:
            for yy in y:
                sim[(b, yy)] = _nb_draws(c[f"{b}|{yy}"]["P"], phi, NB_DRAWS, rng)
        def lnrho(y0, y1):
            with np.errstate(divide="ignore", invalid="ignore"):
                return (np.log(sim[("regulated", y0)] / c[f"regulated|{y0}"]["A"])
                        - np.log(sim[("regulated", y1)] / c[f"regulated|{y1}"]["A"])
                        - np.log(sim[("non_regulated", y0)] / c[f"non_regulated|{y0}"]["A"])
                        + np.log(sim[("non_regulated", y1)] / c[f"non_regulated|{y1}"]["A"]))
        with np.errstate(divide="ignore", invalid="ignore"):
            draws = k * (lnrho(pre[0], pre[1]) + lnrho(post[0], post[1]))
        draws = draws[np.isfinite(draws)]
        if len(draws) >= 100:
            mc = {"n_draws_used": int(len(draws)),
                  "lo": r(float(np.exp(np.quantile(draws, 0.025))), 6),
                  "hi": r(float(np.exp(np.quantile(draws, 0.975))), 6),
                  "seed": SEED}
        exact = {f"{b}|{yy}": [r(v, 3) for v in R.poisson_exact_ci(
                    c[f"{b}|{yy}"]["P"])] for b in BOOKS for yy in y}
        out["exact_poisson_cell_ci95"] = exact

    lo, hi, gov = lo_a, hi_a, "analytic"
    if mc is not None and np.isfinite(mc["lo"]) and np.isfinite(mc["hi"]):
        if (mc["hi"] / max(mc["lo"], 1e-12)) > (hi_a / max(lo_a, 1e-12)):
            lo, hi, gov = mc["lo"], mc["hi"], "monte_carlo_negative_binomial"

    ratio = hi / lo if lo > 0 else np.inf
    floors = []
    if min(Ps) < EVENT_FLOOR:
        floors.append(f"event floor: min cell P = {min(Ps):.1f} < {EVENT_FLOOR}")
    if min(As) < DENOM_FLOOR:
        floors.append(f"denominator floor: min cell A = {min(As):.1f} < {DENOM_FLOOR}")
    if se > WIDTH_FLOOR_SE:
        floors.append(f"width floor: SE(ln rho_stable) = {se:.4f} > {WIDTH_FLOOR_SE}")
    elif ratio > WIDTH_FLOOR_RATIO:
        floors.append(f"width floor: governing interval ratio = {ratio:.4f} "
                      f"> {WIDTH_FLOOR_RATIO}")
    informative = not floors

    band = (SURVIVES if lo >= LADDER_SURVIVES
            else (WEAKENED if lo >= LADDER_COLLAPSES else COLLAPSES))

    out.update({
        "status": "computed",
        "rho_pre": r(rho_pre), "rho_bridge": r(rho_bridge),
        "rho_post": r(rho_post), "rho_full": r(rho_full),
        "tiling_identity_log_residual": r(resid, 15),
        "tiling_identity_ok": bool(resid < 1e-9),
        "rho_stable": r(rho_stable),
        "ln_rho_stable": r(ln_stable),
        "se_ln_rho_stable": r(se, 6),
        "phi_used": r(phi, 5),
        "sum_inverse_P_8cells": r(sum_inv, 9),
        "ci95_analytic": [r(lo_a), r(hi_a)],
        "ci95_monte_carlo": mc,
        "ci95_governing": [r(lo), r(hi)],
        "governing_interval": gov,
        "interval_ratio_hi_over_lo": r(ratio, 5),
        "LB": r(lo),
        "MDE80": r(float(np.exp(2.802 * se)), 6),
        "min_cell_P": r(min(Ps), 3), "min_cell_A": r(min(As), 3),
        "min_segment_rho": r(min(rho_pre, rho_post)),
        "rho_bridge_se": r(se_b, 6),
        "rho_bridge_ci95": [r(lo_b), r(hi_b)],
        "informative": bool(informative),
        "failing_floors": floors,
        "band": band,
    })
    return out


# ============================================================ break search
def break_search(panel, windows, num="poss29", den="item5"):
    """Data-driven scan for undocumented breaks inside the adjudicating windows.

    Downgrade-only, per the register: a break found this way may never move a
    window or upgrade a verdict; it can only cap a SURVIVES at WEAKENED.
    """
    idx = list(panel["regulated"].index)
    cand = []
    for (y0, y1) in windows:
        for q in idx:
            yr = int(q[:4])
            if y0 < yr <= y1 and q not in DOCUMENTED_QUARTERS:
                cand.append(q)
    cand = sorted(set(cand))
    hits, best = [], None
    for q in cand:
        breaks = sorted({"2016Q2", "2020Q1", q}, key=qidx)
        res = level_shift(panel, breaks, q, num=num, den=den)
        if res.get("status") != "run":
            continue
        rec = {"quarter": q, "difference_R_minus_N": res["difference_R_minus_N"],
               "ci95": res["difference_ci95"], "fires": res["fires"]}
        if res["fires"]:
            hits.append(rec)
        if best is None or abs(rec["difference_R_minus_N"]) > abs(best["difference_R_minus_N"]):
            best = rec
    return {"n_candidates": len(cand), "candidates_scanned": cand,
            "max_abs_difference": best, "firing_quarters": hits,
            "any_fires": bool(hits)}


# ============================================================ diagnostics
def perimeter_jump(panel, q="2016Q2", den="item5"):
    idx = list(panel["regulated"].index)
    if q not in idx:
        return {"status": "quarter absent"}
    i = idx.index(q)
    if i < 4:
        return {"status": "fewer than four preceding quarters"}
    prev = idx[i - 4:i]
    out = {"status": "run", "quarter": q, "preceding_quarters": prev}
    for b in BOOKS:
        v = float(panel[b].loc[q, den])
        m = float(panel[b].loc[prev, den].mean())
        out[b] = {"A_at_break": r(v, 3), "mean_prev_4Q": r(m, 3),
                  "change": r(v - m, 3),
                  "change_pct": r(100.0 * (v - m) / m, 4) if m else None}
    aR = out["regulated"]
    out["implied_share_of_regulated_arrears_denominator"] = (
        r(aR["change"] / aR["A_at_break"], 6) if aR["A_at_break"] else None)
    out["note"] = ("descriptive only; the register forbids using a small "
                   "measured jump to argue that a COLLAPSES verdict should be "
                   "disregarded")
    return out


# ============================================================ the test
def run_test(panel, label, headline_conv="mean4Q", other_conv="Q4",
             depth="item5", num="poss29", phi_spec="segment_dummy",
             log=print, do_break_search=True):
    """The registered restriction test. Identical code path for controls."""
    meta = R.panel_meta(panel)
    T = meta["term"]
    S = T - BASE_YEAR
    out = {"label": label, "T": int(T), "S": int(S),
           "years_complete": meta["years_complete"],
           "headline_arrears_convention": headline_conv,
           "other_arrears_convention": other_conv,
           "numerator_item": num, "denominator_basis": depth}

    # --- adjudicating windows -> phi
    pre_qs = R.qlabels(2009, 2015)
    post_qs = R.qlabels(2018, T)
    pre_qs = [q for q in pre_qs if q in panel["regulated"].index]
    post_qs = [q for q in post_qs if q in panel["regulated"].index]
    phis = estimate_phi(panel, pre_qs, post_qs, num=num)
    phi = phis[phi_spec]["phi"]
    out["phi"] = {"used": r(phi, 5), "spec_used": phi_spec, "detail": phis}
    log(f"  phi ({phi_spec}) = {phi:.4f}   "
        f"[literal spec would give {phis['literal']['phi']:.4f}]")

    # --- level shifts and the integrity branch
    ls = {}
    ls["2016Q2"] = level_shift(panel, R2A3_BREAKS, "2016Q2", num=num, den=depth)
    ls["2014Q2"] = level_shift(panel, R2A3_BREAKS, "2014Q2", num=num, den=depth)
    ls["2015Q2"] = level_shift(panel, ["2015Q2", "2016Q2", "2020Q1"], "2015Q2",
                               num=num, den=depth)
    ls_supp = {
        "2014Q2_single_break": level_shift(panel, ["2014Q2"], "2014Q2",
                                           num=num, den=depth),
        "2015Q2_single_break": level_shift(panel, ["2015Q2"], "2015Q2",
                                           num=num, den=depth),
        "2014Q2_joint": level_shift(panel, ["2014Q2", "2015Q2", "2016Q2",
                                            "2020Q1"], "2014Q2",
                                    num=num, den=depth),
        "2015Q2_joint": level_shift(panel, ["2014Q2", "2015Q2", "2016Q2",
                                            "2020Q1"], "2015Q2",
                                    num=num, den=depth),
    }
    out["level_shifts"] = ls
    out["level_shifts_supplementary"] = ls_supp
    branch = bool(ls["2014Q2"].get("fires") or ls["2015Q2"].get("fires"))
    out["integrity_branch"] = {
        "fires": branch,
        "rule": ("|gamma_R - gamma_N| > 0.35 with 95% interval excluding zero "
                 "at 2014Q2 or 2015Q2 -> the 2009-2013 fallback pre segment "
                 "becomes the adjudicating pre segment and V2 becomes PRIMARY"),
        "at_2014Q2": ls["2014Q2"].get("fires"),
        "at_2015Q2": ls["2015Q2"].get("fires"),
        "supplementary_specs_fire": {kk: vv.get("fires")
                                     for kk, vv in ls_supp.items()},
        "primary_variant": "V2" if branch else "V1"}
    for q in ("2016Q2", "2014Q2", "2015Q2"):
        d = ls[q]
        if d.get("status") == "run":
            log(f"  level shift {q}: gamma_R - gamma_N = "
                f"{d['difference_R_minus_N']:+.4f} "
                f"[{d['difference_ci95'][0]:+.4f}, {d['difference_ci95'][1]:+.4f}]"
                f"  fires={d['fires']}")

    # --- the closed four-variant grid
    prim = "V2" if branch else "V1"
    grid = [
        ("V1", (2009, 2015), (2018, T), headline_conv),
        ("V2", (2009, 2013), (2018, T), headline_conv),
        ("V3", (2009, 2015), (2019, T), headline_conv),
        ("V4", (2009, 2015), (2018, T), other_conv),
    ]
    variants = {}
    for nm, pre, post, conv in grid:
        variants[nm] = variant(panel, nm, pre, post, conv, T, phi,
                               depth=depth, num=num, primary=(nm == prim))
    out["variants"] = variants
    for nm in ("V1", "V2", "V3", "V4"):
        v = variants[nm]
        if v["status"] != "computed":
            log(f"  {nm}: {v['status']}")
            continue
        log(f"  {nm}{'*' if v['primary'] else ' '} pre {v['pre_window']} post "
            f"{v['post_window']} conv {v['arrears_convention']:7s} "
            f"k={v['k']:.6f}  rho_pre={v['rho_pre']:.4f} "
            f"rho_bridge={v['rho_bridge']:.4f} rho_post={v['rho_post']:.4f} "
            f"rho_full={v['rho_full']:.4f}")
        log(f"      rho_stable={v['rho_stable']:.4f} SE={v['se_ln_rho_stable']:.4f} "
            f"CI [{v['ci95_governing'][0]:.4f}, {v['ci95_governing'][1]:.4f}] "
            f"({v['governing_interval']}) MDE80={v['MDE80']:.4f} "
            f"informative={v['informative']} band={v['band']} "
            f"minP={v['min_cell_P']:.0f} minA={v['min_cell_A']:.0f} "
            f"identity_resid={v['tiling_identity_log_residual']:.2e}")
        if v["failing_floors"]:
            for f in v["failing_floors"]:
                log(f"      FLOOR FAILED  {f}")

    # --- undocumented break scan (downgrade only)
    if do_break_search:
        P = variants[prim]
        wins = [tuple(P["pre_window"]), tuple(P["post_window"])]
        out["undocumented_break_scan"] = break_search(panel, wins, num=num,
                                                      den=depth)
    else:
        out["undocumented_break_scan"] = {"any_fires": False,
                                          "note": "not run"}

    # --- descriptive diagnostics
    out["perimeter_jump_2016Q2"] = perimeter_jump(panel, "2016Q2", den=depth)

    # --- decision rule
    out["decision"] = decide(variants, prim, out["undocumented_break_scan"])
    v = out["decision"]
    log(f"  VERDICT {v['verdict']}  (step {v['step']})")
    for d in v["downgrades_applied"]:
        log(f"      downgrade: {d}")

    # --- three-part reclassification finding, read off the primary
    P = variants[prim]
    if P["status"] == "computed":
        cond_i = v["verdict"] == COLLAPSES
        cond_ii = P["rho_full"] >= RECLASS_FULL
        cond_iii = (P["rho_bridge"] >= RECLASS_BRIDGE
                    and P["rho_bridge_ci95"][0] > 1.00)
        if cond_i and cond_ii and cond_iii:
            finding = "SUBSTANTIALLY_RECLASSIFICATION"
        elif v["verdict"] == WEAKENED and cond_iii:
            finding = "PARTIALLY_RECLASSIFICATION"
        elif v["verdict"] == SURVIVES and (P["rho_bridge"] < RECLASS_BRIDGE
                                           or P["rho_bridge_ci95"][0] <= 1.00
                                           <= P["rho_bridge_ci95"][1]):
            finding = "NOT_RECLASSIFICATION_DRIVEN"
        else:
            finding = "NONE_OF_THE_THREE_REGISTERED_LABELS"
        out["reclassification_finding"] = {
            "label": finding,
            "condition_i_verdict_COLLAPSES": bool(cond_i),
            "condition_ii_rho_full_ge_2.20": bool(cond_ii),
            "condition_iii_rho_bridge_ge_1.80_and_LB_gt_1.00": bool(cond_iii),
            "rho_full": P["rho_full"], "rho_bridge": P["rho_bridge"],
            "rho_bridge_ci95": P["rho_bridge_ci95"],
            "bridge_below_1": bool(P["rho_bridge"] < 1.00)}
    return out


def decide(variants, prim, scan):
    """Steps 1 to 4 of the registered decision rule, in the binding order."""
    P = variants[prim]
    downs, notes = [], []
    if P["status"] != "computed":
        return {"verdict": UNDERPOWERED, "step": "1",
                "primary_variant": prim,
                "reason": f"primary variant {prim} is {P['status']}",
                "downgrades_applied": [], "LB": None, "notes": notes}

    # Step 1: power floor on the primary
    if not P["informative"]:
        forced = [nm for nm, v in variants.items()
                  if nm != prim and v["status"] == "computed"
                  and v["informative"] and v["band"] == COLLAPSES]
        if forced:
            return {"verdict": COLLAPSES, "step": "1 (exception)",
                    "primary_variant": prim,
                    "reason": ("primary is UNDERPOWERED (" +
                               "; ".join(P["failing_floors"]) +
                               ") but informative non-primary variant(s) " +
                               ", ".join(forced) + " return COLLAPSES; "
                               "informative bad news counts"),
                    "downgrades_applied": [], "LB": P["LB"], "notes": notes}
        return {"verdict": UNDERPOWERED, "step": "1",
                "primary_variant": prim,
                "reason": "; ".join(P["failing_floors"]),
                "failing_floors": P["failing_floors"],
                "downgrades_applied": [], "LB": P["LB"], "notes": notes}

    # Step 2: ladder on LB
    band = P["band"]
    step = "2"

    # Step 3: downgrade-only conditions
    order = {COLLAPSES: 0, WEAKENED: 1, SURVIVES: 2}
    if band == SURVIVES and P["min_segment_rho"] < SEGMENT_FLOOR:
        band = WEAKENED
        downs.append(f"3(a) min(rho_pre, rho_post) = {P['min_segment_rho']:.4f}"
                     f" < {SEGMENT_FLOOR}")
    both = all(np.isfinite(P[kk]) for kk in ("rho_pre", "rho_post"))
    if band == SURVIVES and not both:
        band = WEAKENED
        downs.append("3(b) only one clean segment adjudicable")
    for nm, v in variants.items():
        if nm == prim or v["status"] != "computed" or not v["informative"]:
            continue
        if order[v["band"]] < order[band]:
            downs.append(f"3(c) informative non-primary {nm} returns "
                         f"{v['band']} (LB {v['LB']:.4f}), which is worse")
            band = v["band"]
    if band == SURVIVES and scan.get("any_fires"):
        qs = ", ".join(h["quarter"] for h in scan.get("firing_quarters", []))
        band = WEAKENED
        downs.append(f"3(d) undocumented in-window break(s) at {qs} with "
                     f"|gamma_R - gamma_N| > 0.35 and interval excluding zero")
    if downs:
        step = "3"
    return {"verdict": band, "step": step, "primary_variant": prim,
            "LB": P["LB"], "downgrades_applied": downs,
            "reason": (f"LB = {P['LB']:.4f} read against 2.20 / 1.50"),
            "notes": notes}
