"""Restriction procedure D, stated series independently.

This module is the released artefact. It takes four things and nothing else:

  panel        two labelled books, each a quarterly frame with a count
               numerator (a flow) and a count denominator (a stock), covering
               the claimed comparison span
  chronology   the publisher's own dated changes, the years no endpoint may
               use, the publication-lag buffer and the break set
  ladder       two thresholds on the lower bound
  floors       an event floor, a denominator floor and a width floor

and returns exactly one of

  SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED, UNDECIDABLE

together with the segment statistics, the excised bridge, the tiling residual,
the dispersion estimate, the floors and the reason.

No identifier in this file names a publisher, a country or a sheet. That is
checked mechanically by the attack that targets it.
"""

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

SEED = 0
MC_DRAWS = 2000

SURVIVES = "SURVIVES"
WEAKENED = "WEAKENED"
COLLAPSES = "COLLAPSES"
UNDERPOWERED = "UNDERPOWERED"
UNDECIDABLE = "UNDECIDABLE"
TERMINAL_STATES = (SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED, UNDECIDABLE)

LADDER = {"survives_lb": 2.20, "collapses_lb": 1.50, "segment_floor": 1.20}
FLOORS = {"event": 25, "denominator": 500, "width_se": 0.20,
          "width_ratio": 2.20}
LEVEL_SHIFT_TRIGGER = 0.35
TILING_TOLERANCE = 1e-9
SMALL_CELL = 50
MDE_Z = 2.802
K_SCREEN = 1.230769


# --------------------------------------------------------------- utilities
def qidx(q):
    return int(q[:4]) * 4 + int(q[-1]) - 1


def qyear(q):
    return int(q[:4])


def qlabels(y0, y1):
    return [f"{y}Q{n}" for y in range(y0, y1 + 1) for n in (1, 2, 3, 4)]


def rnd(x, n=6):
    if x is None:
        return None
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return None if not np.isfinite(x) else round(x, n)


def books_of(panel):
    return list(panel.keys())


def complete_years(panel):
    """Calendar years for which both books carry four usable quarters."""
    bl = books_of(panel)
    idx = set(panel[bl[0]].index)
    for b in bl[1:]:
        idx &= set(panel[b].index)
    yrs = sorted({qyear(q) for q in idx})
    out = []
    for y in yrs:
        qs = [f"{y}Q{n}" for n in (1, 2, 3, 4)]
        if not all(q in idx for q in qs):
            continue
        ok = True
        for b in bl:
            v = panel[b].loc[qs, ["num", "den"]]
            if v.isna().any().any() or (v["den"] <= 0).any():
                ok = False
        if ok:
            out.append(y)
    return out


def common_quarters(panel):
    bl = books_of(panel)
    idx = set(panel[bl[0]].index)
    for b in bl[1:]:
        idx &= set(panel[b].index)
    return sorted(idx, key=qidx)


# --------------------------------------------------------- the cell algebra
def book_year(frame, year, conv):
    """(P, A) for one book-year. P is the flow summed over the calendar year;
    A is the stock under the named convention."""
    qs = [f"{year}Q{n}" for n in (1, 2, 3, 4)]
    keep = [q for q in qs if q in frame.index]
    if len(keep) < 4:
        return None
    fl = frame.loc[keep, "num"]
    if fl.isna().any():
        return None
    P = float(fl.sum())
    if conv == "mean4Q":
        dq = keep
    elif conv == "Q4":
        dq = [f"{year}Q4"]
    elif conv == "Q1":
        dq = [f"{year}Q1"]
    else:
        raise ValueError(f"unknown stock convention {conv}")
    dq = [q for q in dq if q in frame.index]
    if not dq:
        return None
    den = frame.loc[dq, "den"]
    if den.isna().any():
        return None
    A = float(den.mean())
    if A <= 0:
        return None
    return {"P": P, "A": A}


def cells_for(panel, years, conv):
    c = {}
    for b in books_of(panel):
        for y in years:
            c[f"{b}|{y}"] = book_year(panel[b], y, conv)
    return c


def _I(c, b, y):
    v = c.get(f"{b}|{y}")
    if v is None or v["A"] <= 0 or v["P"] <= 0:
        return None
    return v["P"] / v["A"]


def rho_of(c, books, y0, y1):
    a, b = _I(c, books[0], y0), _I(c, books[0], y1)
    e, f = _I(c, books[1], y0), _I(c, books[1], y1)
    if None in (a, b, e, f):
        return np.nan
    return (a / b) / (e / f)


# ------------------------------------------------------------- dispersion
def pois_phi(P, X):
    """Pearson chi-square over residual degrees of freedom, log link."""
    P = np.asarray(P, float)
    ok = np.isfinite(P) & (P >= 0)
    P, X = P[ok], X[ok]
    if len(P) <= X.shape[1]:
        return np.nan, int(len(P)), 0
    m = sm.GLM(P, X, family=sm.families.Poisson()).fit()
    mu = np.asarray(m.fittedvalues, float)
    chi2 = float(np.sum((P - mu) ** 2 / np.maximum(mu, 1e-12)))
    dof = max(len(P) - X.shape[1], 1)
    return chi2 / dof, int(len(P)), int(dof)


def design(quarters, post_mask, grain, seasonals, trend):
    """Design matrix for a dispersion fit. The free parameters of this
    function are the dispersion specification grid; nothing is hand listed."""
    t = np.array([qidx(q) for q in quarters], float)
    t = (t - t[0]) / (1.0 if grain == "quarterly" else 4.0)
    cols = [np.ones_like(t)]
    if trend == "linear":
        cols.append(t)
    elif trend == "linear_plus_post":
        cols.append(t)
        cols.append(np.asarray(post_mask, float))
    elif trend == "period_fixed_effects":
        keys = sorted({qyear(q) for q in quarters})
        for kk in keys[1:]:
            cols.append(np.array([qyear(q) == kk for q in quarters], float))
    else:
        raise ValueError(trend)
    if seasonals == "included" and grain == "quarterly":
        qn = np.array([int(q[-1]) for q in quarters])
        for kk in (2, 3, 4):
            cols.append((qn == kk).astype(float))
    return np.column_stack(cols)


PHI_GRID_PARAMS = {
    "grain": ("quarterly", "annual"),
    "seasonals": ("included", "excluded"),
    "trend": ("linear", "linear_plus_post", "period_fixed_effects"),
    "aggregation": ("max_over_books", "pooled"),
}


def _annual_counts(panel, quarters):
    yrs = sorted({qyear(q) for q in quarters})
    keep = [y for y in yrs
            if all(f"{y}Q{n}" in quarters for n in (1, 2, 3, 4))]
    out = {}
    for b in books_of(panel):
        out[b] = np.array([float(panel[b].loc[[f"{y}Q{n}" for n in (1, 2, 3, 4)],
                                              "num"].sum()) for y in keep])
    return keep, out


def phi_cell(panel, pre_qs, post_qs, grain, seasonals, trend, aggregation):
    """One cell of the derived dispersion grid."""
    qs = list(pre_qs) + list(post_qs)
    post = [q in set(post_qs) for q in qs]
    if grain == "annual":
        yrs, cnt = _annual_counts(panel, set(qs))
        if len(yrs) < 4:
            return {"phi": None, "n": 0, "df": 0}
        labels = [f"{y}Q1" for y in yrs]
        pm = [any(q in set(post_qs) for q in
                  [f"{y}Q{n}" for n in (1, 2, 3, 4)]) for y in yrs]
        X = design(labels, pm, "annual", seasonals, trend)
        series = {b: cnt[b] for b in books_of(panel)}
    else:
        X = design(qs, post, "quarterly", seasonals, trend)
        series = {b: panel[b].loc[qs, "num"].values.astype(float)
                  for b in books_of(panel)}
    if aggregation == "pooled":
        Xs = np.vstack([X] * len(series))
        ys = np.concatenate([series[b] for b in books_of(panel)])
        bl = books_of(panel)
        dum = np.zeros((len(ys), len(bl) - 1))
        for j, b in enumerate(bl[1:]):
            dum[j * len(X):(j + 1) * len(X) + 0, j] = 0.0
        off = 0
        for j, b in enumerate(bl):
            if j > 0:
                dum[off:off + len(X), j - 1] = 1.0
            off += len(X)
        Xs = np.column_stack([Xs, dum])
        ph, n, df = pois_phi(ys, Xs)
        return {"phi": rnd(ph, 5), "n": n, "df": df}
    vals, ns, dfs = [], [], []
    for b in books_of(panel):
        ph, n, df = pois_phi(series[b], X)
        vals.append(ph)
        ns.append(n)
        dfs.append(df)
    vals = [v for v in vals if v is not None and np.isfinite(v)]
    if not vals:
        return {"phi": None, "n": 0, "df": 0}
    return {"phi": rnd(max(vals), 5), "n": int(sum(ns)), "df": int(sum(dfs))}


def phi_grid(panel, pre_qs, post_qs):
    """The whole derived grid, enumerated from PHI_GRID_PARAMS."""
    cells = {}
    for g in PHI_GRID_PARAMS["grain"]:
        for s in PHI_GRID_PARAMS["seasonals"]:
            if g == "annual" and s == "included":
                continue
            for tr in PHI_GRID_PARAMS["trend"]:
                for ag in PHI_GRID_PARAMS["aggregation"]:
                    key = f"{g}|{s}|{tr}|{ag}"
                    try:
                        cells[key] = phi_cell(panel, pre_qs, post_qs,
                                              g, s, tr, ag)
                    except Exception as exc:            # noqa: BLE001
                        cells[key] = {"phi": None, "error": str(exc)}
    ok = {k: v["phi"] for k, v in cells.items()
          if v.get("phi") is not None and np.isfinite(v["phi"])}
    if not ok:
        return {"cells": cells, "min": None, "max": None, "median": None,
                "argmin": None, "argmax": None, "n_cells": len(cells)}
    kmin = min(ok, key=ok.get)
    kmax = max(ok, key=ok.get)
    return {"cells": cells, "n_cells": len(cells),
            "min": rnd(ok[kmin], 5), "argmin": kmin,
            "max": rnd(ok[kmax], 5), "argmax": kmax,
            "median": rnd(float(np.median(list(ok.values()))), 5)}


def phi_primary(panel, pre_qs, post_qs):
    """The two specifications the procedure reports: with and without an
    indicator for the post-bridge block."""
    out = {}
    for name, trend in (("segment_dummy", "linear_plus_post"),
                        ("literal", "linear")):
        c = phi_cell(panel, pre_qs, post_qs, "quarterly", "included", trend,
                     "max_over_books")
        out[name] = {"phi": max(1.0, c["phi"]) if c["phi"] else None,
                     "n": c["n"], "df": c["df"]}
    return out


# ------------------------------------------------------------ level shift
def hac_se(X, y, lags=4):
    XtXi = np.linalg.pinv(X.T @ X)
    beta = XtXi @ X.T @ y
    e = y - X @ beta
    n, k = X.shape
    S = (X * e[:, None]).T @ (X * e[:, None])
    for L in range(1, lags + 1):
        w = 1.0 - L / (lags + 1.0)
        G = (X[L:] * e[L:, None]).T @ (X[:-L] * e[:-L, None])
        S = S + w * (G + G.T)
    V = XtXi @ S @ XtXi * n / max(n - k, 1)
    return beta, np.sqrt(np.maximum(np.diag(V), 0)), e


def level_shift(panel, breaks, target, corr_correct=False):
    """log(num/den) per book on constant, trend and break indicators; the
    difference between the two books' shifts at `target`, Newey-West at 4.

    The PRIMARY difference standard error is the one the register fixes at
    section 2.3, `sqrt(se_R^2 + se_N^2)`, and it is what `difference_se`,
    `difference_ci95`, `ci_excludes_zero` and `fires` carry. The standard error
    of the differenced regression, which earlier runs reported under the same
    name, is retained beside it under `difference_se_hac_differenced` with its
    own interval and flags. `corr_correct=True` is the correlation-corrected
    variant M8 registers explicitly, and it then governs the primary fields.
    """
    bl = books_of(panel)
    qs = [q for q in common_quarters(panel)
          if all(np.isfinite(panel[b].loc[q, "num"])
                 and np.isfinite(panel[b].loc[q, "den"])
                 and panel[b].loc[q, "num"] > 0
                 and panel[b].loc[q, "den"] > 0 for b in bl)]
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
    per, resid = {}, {}
    for b in bl:
        y = np.log(panel[b].loc[qs, "num"].values.astype(float)
                   / panel[b].loc[qs, "den"].values.astype(float))
        beta, se, e = hac_se(X, y, lags=4)
        per[b] = {"gamma": rnd(beta[j], 5), "se": rnd(se[j], 5)}
        resid[b] = e
    ydiff = (np.log(panel[bl[0]].loc[qs, "num"].values.astype(float)
                    / panel[bl[0]].loc[qs, "den"].values.astype(float))
             - np.log(panel[bl[1]].loc[qs, "num"].values.astype(float)
                      / panel[bl[1]].loc[qs, "den"].values.astype(float)))
    bd, sd, _ = hac_se(X, ydiff, lags=4)
    n, kk = X.shape
    dof = max(n - kk, 1)
    tc = float(stats.t.ppf(0.975, dof))
    d = float(bd[j])
    rho_res = float(np.corrcoef(resid[bl[0]], resid[bl[1]])[0, 1])
    se_hac = float(sd[j])                       # differenced-regression HAC
    se_reg = float(np.sqrt(per[bl[0]]["se"] ** 2
                           + per[bl[1]]["se"] ** 2))   # register section 2.3
    formula = "sqrt(se_R^2 + se_N^2), ATTACK-REGISTER-MEASUREMENT.md 2.3"
    if corr_correct:
        vr = per[bl[0]]["se"] ** 2 + per[bl[1]]["se"] ** 2 \
            - 2.0 * rho_res * per[bl[0]]["se"] * per[bl[1]]["se"]
        se_reg = float(np.sqrt(max(vr, 0.0)))
        formula = ("sqrt(se_R^2 + se_N^2 - 2 r se_R se_N), the correlation "
                   "correction M8 registers explicitly")
        d = float(per[bl[0]]["gamma"] - per[bl[1]]["gamma"])
    lo, hi = d - tc * se_reg, d + tc * se_reg
    lo_h, hi_h = d - tc * se_hac, d + tc * se_hac
    return {"status": "run", "target_break": target,
            "breaks_used": list(breaks), "per_book": per,
            "difference": rnd(d, 5),
            "difference_se": rnd(se_reg, 5),
            "difference_se_formula": formula,
            "difference_ci95": [rnd(lo, 5), rnd(hi, 5)],
            "difference_se_hac_differenced": rnd(se_hac, 5),
            "difference_ci95_hac_differenced": [rnd(lo_h, 5), rnd(hi_h, 5)],
            "se_ratio_registered_over_hac": rnd(se_reg / se_hac, 4)
            if se_hac else None,
            "residual_correlation": rnd(rho_res, 5),
            "corr_corrected": bool(corr_correct),
            "n_quarters": int(n),
            "abs_exceeds_trigger": bool(abs(d) > LEVEL_SHIFT_TRIGGER),
            "ci_excludes_zero": bool(lo > 0 or hi < 0),
            "fires": bool(abs(d) > LEVEL_SHIFT_TRIGGER and (lo > 0 or hi < 0)),
            "ci_excludes_zero_hac_differenced": bool(lo_h > 0 or hi_h < 0),
            "fires_hac_differenced": bool(abs(d) > LEVEL_SHIFT_TRIGGER
                                          and (lo_h > 0 or hi_h < 0))}


# ------------------------------------------------------------ segmentation
def segment(panel, chronology):
    """Documentation-first segmentation. A data-driven break search may never
    reach this function."""
    yrs = complete_years(panel)
    excl = set(chronology.get("excluded_endpoint_years", []))
    if not yrs:
        return {"status": UNDECIDABLE, "reason": "no complete year in panel"}
    base = min(yrs)
    moves = [m for m in chronology.get("moves", []) if m.get("moves_window")]
    if not moves:
        return {"status": UNDECIDABLE,
                "reason": "documentation names no window-moving change"}
    q_star = min(m["quarter"] for m in moves)
    q_last = max(m["quarter"] for m in moves)
    buf = int(chronology.get("buffer_quarters", 0))
    pre_cand = [y for y in yrs
                if y > base and y < qyear(q_star) and y not in excl]
    if not pre_cand:
        return {"status": UNDECIDABLE,
                "reason": ("no complete label-stable year between the base "
                           "year and the first documented change"),
                "base_year": base, "first_documented_change": q_star}
    pre_end = max(pre_cand)
    post_cand = [y for y in yrs
                 if qidx(f"{y}Q1") >= qidx(q_last) + buf and y not in excl]
    if not post_cand:
        return {"status": UNDECIDABLE,
                "reason": "no complete label-stable year after the buffer",
                "base_year": base, "first_documented_change": q_star}
    post_base = min(post_cand)
    term_cand = [y for y in yrs if y > post_base and y not in excl]
    if not term_cand:
        return {"status": UNDECIDABLE,
                "reason": "no admissible terminal year",
                "base_year": base, "first_documented_change": q_star}
    term = max(term_cand)
    fb = [m["quarter"] for m in chronology.get("integrity_candidates", [])]
    if fb:
        cand = [y for y in yrs if y > base and y < qyear(min(fb))
                and y not in excl]
        pre_end_fb = max(cand) if cand else pre_end
    else:
        pre_end_fb = pre_end
    post_cand2 = [y for y in post_cand if y > post_base]
    post_base_alt = min(post_cand2) if post_cand2 else post_base
    return {"status": "segmented", "base_year": base, "pre_end": pre_end,
            "post_base": post_base, "terminal_year": term,
            "first_documented_change": q_star,
            "last_documented_change": q_last, "buffer_quarters": buf,
            "pre_end_fallback": pre_end_fb, "post_base_alt": post_base_alt,
            "excluded_endpoint_years": sorted(excl),
            "complete_years": yrs}


# ---------------------------------------------------------------- variants
def nb_draws(mu, phi, size, rng):
    mu = max(float(mu), 1e-9)
    if phi <= 1.0 + 1e-12:
        return rng.poisson(mu, size).astype(float)
    p = 1.0 / phi
    n = mu * p / (1.0 - p)
    return rng.negative_binomial(max(n, 1e-9), p, size).astype(float)


def variant(panel, name, pre, post, conv, term, phi, floors=FLOORS,
            ladder=LADDER, primary=False):
    bl = books_of(panel)
    years = [pre[0], pre[1], post[0], post[1]]
    c = cells_for(panel, years, conv)
    S = term - pre[0]
    L_pre, L_post = pre[1] - pre[0], post[1] - post[0]
    if L_pre <= 0 or L_post <= 0:
        return {"name": name, "status": UNDECIDABLE, "informative": False,
                "failing_floors": ["a segment has zero length"], "band": None,
                "primary": bool(primary)}
    k = S / (L_pre + L_post)
    out = {"name": name, "primary": bool(primary),
           "pre_window": list(pre), "post_window": list(post),
           "bridge_window": [pre[1], post[0]], "full_window": [pre[0], post[1]],
           "stock_convention": conv, "T": int(term), "S": int(S),
           "L_pre": int(L_pre), "L_post": int(L_post), "k": rnd(k, 6),
           "cells": {kk: (None if v is None else
                          {"P": rnd(v["P"], 3), "A": rnd(v["A"], 3)})
                     for kk, v in c.items()}}
    if any(v is None for v in c.values()):
        out.update({"status": UNDECIDABLE, "informative": False,
                    "failing_floors": ["an adjudicating cell is absent"],
                    "band": None})
        return out
    rho_pre = rho_of(c, bl, pre[0], pre[1])
    rho_post = rho_of(c, bl, post[0], post[1])
    rho_bridge = rho_of(c, bl, pre[1], post[0])
    rho_full = rho_of(c, bl, pre[0], post[1])
    if not all(np.isfinite(x) and x > 0
               for x in (rho_pre, rho_post, rho_bridge, rho_full)):
        out.update({"status": UNDECIDABLE, "informative": False,
                    "failing_floors": ["a segment contrast is not finite"],
                    "band": None})
        return out
    resid = abs(np.log(rho_full) - (np.log(rho_pre) + np.log(rho_bridge)
                                    + np.log(rho_post)))
    ln_stable = k * (np.log(rho_pre) + np.log(rho_post))
    rho_stable = float(np.exp(ln_stable))
    Ps = [c[f"{b}|{y}"]["P"] for b in bl for y in years]
    As = [c[f"{b}|{y}"]["A"] for b in bl for y in years]
    sum_inv = float(np.sum([1.0 / p if p > 0 else np.inf for p in Ps]))
    se = k * float(np.sqrt(phi * sum_inv))
    lo_a = float(np.exp(ln_stable - 1.96 * se))
    hi_a = float(np.exp(ln_stable + 1.96 * se))
    bc = [c[f"{b}|{y}"]["P"] for b in bl for y in (pre[1], post[0])]
    se_b = float(np.sqrt(phi * np.sum([1.0 / p if p > 0 else np.inf
                                       for p in bc])))
    lo_b = float(np.exp(np.log(rho_bridge) - 1.96 * se_b))
    hi_b = float(np.exp(np.log(rho_bridge) + 1.96 * se_b))
    mc = None
    if min(Ps) < SMALL_CELL:
        rng = np.random.default_rng(SEED)
        sim = {(b, y): nb_draws(c[f"{b}|{y}"]["P"], phi, MC_DRAWS, rng)
               for b in bl for y in years}

        def lnr(y0, y1):
            with np.errstate(divide="ignore", invalid="ignore"):
                return (np.log(sim[(bl[0], y0)] / c[f"{bl[0]}|{y0}"]["A"])
                        - np.log(sim[(bl[0], y1)] / c[f"{bl[0]}|{y1}"]["A"])
                        - np.log(sim[(bl[1], y0)] / c[f"{bl[1]}|{y0}"]["A"])
                        + np.log(sim[(bl[1], y1)] / c[f"{bl[1]}|{y1}"]["A"]))
        with np.errstate(divide="ignore", invalid="ignore"):
            dr = k * (lnr(pre[0], pre[1]) + lnr(post[0], post[1]))
        dr = dr[np.isfinite(dr)]
        if len(dr) >= 100:
            mc = {"n_draws_used": int(len(dr)),
                  "lo": rnd(float(np.exp(np.quantile(dr, 0.025))), 6),
                  "hi": rnd(float(np.exp(np.quantile(dr, 0.975))), 6)}
    lo, hi, gov = lo_a, hi_a, "analytic"
    if mc is not None and np.isfinite(mc["lo"]) and np.isfinite(mc["hi"]):
        if (mc["hi"] / max(mc["lo"], 1e-12)) > (hi_a / max(lo_a, 1e-12)):
            lo, hi, gov = mc["lo"], mc["hi"], "monte_carlo"
    ratio = hi / lo if lo > 0 else np.inf
    ff = []
    if min(Ps) < floors["event"]:
        ff.append(f"event floor: min cell P = {min(Ps):.1f} < {floors['event']}")
    if min(As) < floors["denominator"]:
        ff.append(f"denominator floor: min cell A = {min(As):.1f} "
                  f"< {floors['denominator']}")
    if se > floors["width_se"]:
        ff.append(f"width floor: SE(ln rho_stable) = {se:.4f} "
                  f"> {floors['width_se']}")
    elif ratio > floors["width_ratio"]:
        ff.append(f"width floor: governing interval ratio = {ratio:.4f} "
                  f"> {floors['width_ratio']}")
    band = (SURVIVES if lo >= ladder["survives_lb"]
            else (WEAKENED if lo >= ladder["collapses_lb"] else COLLAPSES))
    phi_max_realised = ((floors["width_se"] / k) ** 2) / sum_inv
    out.update({
        "status": "computed",
        "rho_pre": rnd(rho_pre), "rho_bridge": rnd(rho_bridge),
        "rho_post": rnd(rho_post), "rho_full": rnd(rho_full),
        "tiling_identity_log_residual": rnd(resid, 15),
        "tiling_identity_ok": bool(resid < TILING_TOLERANCE),
        "rho_stable": rnd(rho_stable), "ln_rho_stable": rnd(ln_stable),
        "se_ln_rho_stable": rnd(se, 6), "phi_used": rnd(phi, 5),
        "sum_inverse_P_8cells": rnd(sum_inv, 9),
        "ci95_analytic": [rnd(lo_a), rnd(hi_a)],
        "ci95_monte_carlo": mc, "ci95_governing": [rnd(lo), rnd(hi)],
        "governing_interval": gov,
        "interval_ratio_hi_over_lo": rnd(ratio, 5),
        "LB": rnd(lo), "MDE80": rnd(float(np.exp(MDE_Z * se)), 6),
        "min_cell_P": rnd(min(Ps), 3), "min_cell_A": rnd(min(As), 3),
        "min_segment_rho": rnd(min(rho_pre, rho_post)),
        "rho_bridge_se": rnd(se_b, 6),
        "rho_bridge_ci95": [rnd(lo_b), rnd(hi_b)],
        "phi_max_realised": rnd(phi_max_realised, 5),
        "H_realised": rnd(phi_max_realised / phi, 6) if phi else None,
        "informative": bool(not ff), "failing_floors": ff, "band": band})
    return out


# ------------------------------------------------------------- break search
def break_search(panel, windows, chronology):
    documented = {m["quarter"] for m in chronology.get("moves", [])}
    documented |= {m["quarter"] for m in
                   chronology.get("integrity_candidates", [])}
    documented |= set(chronology.get("documented_quarters", []))
    bset = list(chronology.get("break_set", []))
    idx = common_quarters(panel)
    cand = []
    for (y0, y1) in windows:
        for q in idx:
            if y0 < qyear(q) <= y1 and q not in documented:
                cand.append(q)
    cand = sorted(set(cand), key=qidx)
    hits, hits_h, best = [], [], None
    for q in cand:
        breaks = sorted(set(bset[1:] + [q]), key=qidx) if len(bset) > 1 \
            else sorted(set(bset + [q]), key=qidx)
        res = level_shift(panel, breaks, q)
        if res.get("status") != "run":
            continue
        rec = {"quarter": q, "difference": res["difference"],
               "se": res["difference_se"],
               "se_formula": res["difference_se_formula"],
               "ci95": res["difference_ci95"], "fires": res["fires"],
               "se_hac_differenced": res["difference_se_hac_differenced"],
               "ci95_hac_differenced": res["difference_ci95_hac_differenced"],
               "fires_hac_differenced": res["fires_hac_differenced"]}
        if res["fires"]:
            hits.append(rec)
        if res["fires_hac_differenced"]:
            hits_h.append(rec["quarter"])
        if best is None or abs(rec["difference"]) > abs(best["difference"]):
            best = rec
    return {"n_candidates": len(cand), "candidates": cand,
            "max_abs_difference": best, "firing_quarters": hits,
            "n_firing": len(hits), "any_fires": bool(hits),
            "se_used": "sqrt(se_R^2 + se_N^2), register section 2.3",
            "firing_quarters_hac_differenced": hits_h,
            "n_firing_hac_differenced": len(hits_h)}


# --------------------------------------------------------------- decision
def decide(variants, prim, scan, ladder=LADDER):
    P = variants[prim]
    downs = []
    if P["status"] != "computed":
        return {"verdict": UNDECIDABLE, "step": "0",
                "primary_variant": prim,
                "reason": f"primary variant {prim} is {P['status']}: "
                          + "; ".join(P.get("failing_floors", [])),
                "downgrades_applied": [], "LB": None}
    if not P["informative"]:
        forced = [nm for nm, v in variants.items()
                  if nm != prim and v["status"] == "computed"
                  and v["informative"] and v["band"] == COLLAPSES]
        if forced:
            return {"verdict": COLLAPSES, "step": "1 (exception)",
                    "primary_variant": prim,
                    "reason": ("primary fails a floor but informative "
                               "non-primary " + ", ".join(forced)
                               + " returns COLLAPSES"),
                    "downgrades_applied": [], "LB": P["LB"]}
        return {"verdict": UNDERPOWERED, "step": "1",
                "primary_variant": prim,
                "reason": "; ".join(P["failing_floors"]),
                "failing_floors": P["failing_floors"],
                "downgrades_applied": [], "LB": P["LB"]}
    band = P["band"]
    step = "2"
    order = {COLLAPSES: 0, WEAKENED: 1, SURVIVES: 2}
    if band == SURVIVES and P["min_segment_rho"] < ladder["segment_floor"]:
        band = WEAKENED
        downs.append(f"3(a) min segment contrast {P['min_segment_rho']:.4f} "
                     f"< {ladder['segment_floor']}")
    for nm, v in variants.items():
        if nm == prim or v["status"] != "computed" or not v["informative"]:
            continue
        if order[v["band"]] < order[band]:
            downs.append(f"3(c) informative non-primary {nm} returns "
                         f"{v['band']}")
            band = v["band"]
    if band == SURVIVES and scan.get("any_fires"):
        band = WEAKENED
        downs.append("3(d) undocumented in-window break(s) at "
                     + ", ".join(h["quarter"]
                                 for h in scan.get("firing_quarters", [])))
    if downs:
        step = "3"
    return {"verdict": band, "step": step, "primary_variant": prim,
            "LB": P["LB"], "downgrades_applied": downs,
            "reason": f"LB = {P['LB']:.4f} against "
                      f"{ladder['survives_lb']} / {ladder['collapses_lb']}"}


# ------------------------------------------------------- the whole procedure
def run_procedure(panel, chronology, ladder=LADDER, floors=FLOORS,
                  stock_convention="mean4Q", alt_convention="Q4",
                  phi_spec="segment_dummy", do_break_search=True,
                  label="", segmentation_override=None):
    """D. Returns exactly one of the five terminal states."""
    out = {"label": label, "stock_convention": stock_convention,
           "alt_convention": alt_convention, "phi_spec": phi_spec,
           "ladder": dict(ladder), "floors": dict(floors)}
    seg = segmentation_override or segment(panel, chronology)
    out["segmentation"] = seg
    if seg["status"] != "segmented":
        out["verdict"] = UNDECIDABLE
        out["decision"] = {"verdict": UNDECIDABLE, "step": "0",
                           "reason": seg["reason"],
                           "downgrades_applied": [], "LB": None}
        return out
    base, pre_end = seg["base_year"], seg["pre_end"]
    post_base, term = seg["post_base"], seg["terminal_year"]
    pre_qs = [q for q in qlabels(base, pre_end) if q in common_quarters(panel)]
    post_qs = [q for q in qlabels(post_base, term)
               if q in common_quarters(panel)]
    phis = phi_primary(panel, pre_qs, post_qs)
    phi = phis[phi_spec]["phi"]
    out["phi"] = {"used": rnd(phi, 5), "spec_used": phi_spec, "detail": phis}
    ls = {}
    bset = chronology.get("break_set", [])
    for m in chronology.get("moves", []):
        if m["quarter"] in common_quarters(panel):
            bs = sorted(set(bset + [m["quarter"]]), key=qidx) if bset \
                else [m["quarter"]]
            ls[m["quarter"]] = level_shift(panel, bs, m["quarter"])
    integ = {}
    for m in chronology.get("integrity_candidates", []):
        q = m["quarter"]
        bs = sorted(set([q] + [x for x in bset if qyear(x) > qyear(q)]),
                    key=qidx) if bset else [q]
        integ[q] = level_shift(panel, bs, q)
    out["level_shifts"] = ls
    out["integrity_tests"] = integ
    fires = any(v.get("fires") for v in integ.values())
    out["integrity_branch"] = {"fires": bool(fires),
                               "primary_variant": "V2" if fires else "V1"}
    prim = "V2" if fires else "V1"
    grid = [("V1", (base, pre_end), (post_base, term), stock_convention),
            ("V2", (base, seg["pre_end_fallback"]), (post_base, term),
             stock_convention),
            ("V3", (base, pre_end), (seg["post_base_alt"], term),
             stock_convention),
            ("V4", (base, pre_end), (post_base, term), alt_convention)]
    variants = {}
    for nm, pre, post, conv in grid:
        variants[nm] = variant(panel, nm, pre, post, conv, term, phi,
                               floors=floors, ladder=ladder,
                               primary=(nm == prim))
    out["variants"] = variants
    if do_break_search:
        P = variants[prim]
        wins = [(pre[0], pre[1]) for pre in [(base, pre_end)]] \
            + [(post_base, term)]
        out["undocumented_break_scan"] = break_search(panel, wins, chronology)
    else:
        out["undocumented_break_scan"] = {"any_fires": False,
                                          "note": "not run"}
    out["decision"] = decide(variants, prim, out["undocumented_break_scan"],
                             ladder=ladder)
    out["verdict"] = out["decision"]["verdict"]
    P = variants[prim]
    if P["status"] == "computed":
        ci = out["decision"]["verdict"] == COLLAPSES
        cii = P["rho_full"] >= ladder["survives_lb"]
        ciii = (P["rho_bridge"] >= 1.80 and P["rho_bridge_ci95"][0] > 1.00)
        if ci and cii and ciii:
            lab = "SUBSTANTIALLY_RECLASSIFICATION"
        elif out["decision"]["verdict"] == WEAKENED and ciii:
            lab = "PARTIALLY_RECLASSIFICATION"
        elif out["decision"]["verdict"] == SURVIVES and (
                P["rho_bridge"] < 1.80 or P["rho_bridge_ci95"][0] <= 1.00
                <= P["rho_bridge_ci95"][1]):
            lab = "NOT_RECLASSIFICATION_DRIVEN"
        else:
            lab = "NONE_OF_THE_THREE_REGISTERED_LABELS"
        out["reclassification_finding"] = {
            "label": lab, "condition_i": bool(ci), "condition_ii": bool(cii),
            "condition_iii": bool(ciii), "rho_full": P["rho_full"],
            "rho_bridge": P["rho_bridge"],
            "rho_bridge_ci95": P["rho_bridge_ci95"]}
    assert out["verdict"] in TERMINAL_STATES
    return out


# ----------------------------------------------- the screening statistic
def h_screen(counts):
    """Dispersion headroom from ONE published quarterly count series.

    The only argument is the series. No segment endpoint, no documentation
    object and no second book may enter here; the attack on this claim checks
    that mechanically by reading this signature.
    """
    s = pd.Series(counts).dropna()
    s = s[s.index.map(lambda q: isinstance(q, str) and len(q) == 6)]
    s = s.sort_index(key=lambda ix: [qidx(q) for q in ix])
    qs = list(s.index)
    if len(qs) < 12:
        return {"status": "too short", "n_quarters": len(qs)}
    x = s.values.astype(float)
    keep = np.isfinite(x) & (x > 0)
    qs = [q for q, kp in zip(qs, keep) if kp]
    x = x[keep]
    t = np.array([qidx(q) for q in qs], float)
    t = t - t[0]
    qn = np.array([int(q[-1]) for q in qs])
    X = np.column_stack([np.ones_like(t), t]
                        + [(qn == kk).astype(float) for kk in (2, 3, 4)])
    ph, n, df = pois_phi(x, X)
    yrs = sorted({qyear(q) for q in qs})
    full = [y for y in yrs if all(f"{y}Q{n_}" in qs for n_ in (1, 2, 3, 4))]
    if len(full) < 2:
        return {"status": "fewer than two complete calendar years",
                "phi_screen": rnd(ph, 5)}
    y_first, y_last = full[0], full[-1]
    P_first = float(sum(s.loc[f"{y_first}Q{n_}"] for n_ in (1, 2, 3, 4)))
    P_last = float(sum(s.loc[f"{y_last}Q{n_}"] for n_ in (1, 2, 3, 4)))
    if P_first <= 0 or P_last <= 0:
        return {"status": "an endpoint year total is not positive",
                "phi_screen": rnd(ph, 5)}
    sum_inv = 4.0 * (1.0 / P_first + 1.0 / P_last)
    phi_max = ((FLOORS["width_se"] / K_SCREEN) ** 2) / sum_inv
    H = phi_max / ph if ph and np.isfinite(ph) and ph > 0 else np.inf
    return {"status": "computed", "n_quarters": len(qs), "df": df,
            "phi_screen": rnd(ph, 5), "first_complete_year": y_first,
            "last_complete_year": y_last, "P_first": rnd(P_first, 3),
            "P_last": rnd(P_last, 3), "sum_inverse_screen": rnd(sum_inv, 9),
            "k_screen": K_SCREEN, "phi_max_screen": rnd(phi_max, 5),
            "H_screen_at_phi_screen": rnd(H, 6),
            "statistic": "H_screen_at_phi_screen = phi_max_screen / "
                         "phi_screen, the screening dispersion of section 2.5; "
                         "it is NOT H_screen_at_phi_min_grid",
            "predicted_width_floor": "pass" if H >= 1.0 else "fail",
            "event_floor_pass": bool(min(P_first, P_last) >= FLOORS["event"]),
            "min_endpoint_year_total": rnd(min(P_first, P_last), 3)}
