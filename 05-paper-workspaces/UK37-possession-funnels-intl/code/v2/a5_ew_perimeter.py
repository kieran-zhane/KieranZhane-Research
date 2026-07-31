"""ATTACK A5, adversarial protocol v2, implemented exactly as registered.

Confound: the within-England-and-Wales regulated versus non-regulated contrast
has three rival explanations with no conduct-regulation content (product mix,
the 21 March 2016 Mortgage Credit Directive boundary move, and the fact that
MLAR is a United Kingdom book).

POSITIVE CONTROLS RUN FIRST.
"""

import json

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import nnls

import v2common as V

SEED = 0
NB = 2000
BANDS = {21: (1.5, 2.5), 22: (2.5, 5.0), 23: (5.0, 7.5), 24: (7.5, 10.0),
         25: (10.0, 15.0)}
BAND_ITEMS = sorted(BANDS)
COMPARE_YEARS = [2023, 2024, 2025]
BASE_YEAR = 2009


# --------------------------------------------------------------- panel build
def book_panel(sheet="1.7"):
    """Quarterly two-book panel: possessions, arrears cases, band shares."""
    t = V.mlar(sheet)
    out = {}
    for sec, name in [("A", "regulated"), ("B", "non_regulated")]:
        d = pd.DataFrame(index=t.q)
        d["poss"] = t.item(sec, 29)
        d["arrears"] = t.item(sec, 5)
        d["book"] = t.item(sec, 35)
        for it in BAND_ITEMS:
            d[f"b{it}"] = t.band_counts(sec, it)
        d["band_total"] = d[[f"b{it}" for it in BAND_ITEMS]].sum(axis=1)
        for it in BAND_ITEMS:
            d[f"w{it}"] = d[f"b{it}"] / d["band_total"]
        out[name] = d
    return out


def annual(d, year):
    qs = [f"{year}Q{n}" for n in (1, 2, 3, 4)]
    qs = [q for q in qs if q in d.index]
    s = d.loc[qs]
    if len(qs) < 4 or s["poss"].isna().any() or s["arrears"].isna().any():
        return None
    w = np.array([float(s[f"w{it}"].mean()) for it in BAND_ITEMS])
    return {"poss": float(s["poss"].sum()), "arrears": float(s["arrears"].mean()),
            "w": w, "n_q": len(qs)}


def fit_schedule(panel, log):
    """Common band-specific possession schedule, non-negative least squares on
    the pooled two-book panel of aggregate rates against band shares.

    This is what makes a DIRECT standardisation computable: the MLAR numerator
    is not published by band, so the band-specific rates must be identified
    from the panel under the register's own null that the two books share one
    schedule.
    """
    X, y, wts = [], [], []
    for name, d in panel.items():
        for yr in range(2007, 2026):
            a = annual(d, yr)
            if a is None or a["arrears"] <= 0:
                continue
            X.append(a["w"])
            y.append(1000.0 * a["poss"] / a["arrears"])
            wts.append(np.sqrt(a["poss"]))
    X, y, wts = np.array(X), np.array(y), np.array(wts)
    s, _ = nnls(X * wts[:, None], y * wts)
    log(f"common band schedule fitted by non-negative least squares on "
        f"{len(y)} book-years: s = "
        + ", ".join(f"{BANDS[it][0]}%+:{v:.2f}" for it, v in zip(BAND_ITEMS, s)))
    return s


FIXED_SCHEDULES = {
    "geometric_1_2_4_8_16": np.array([1.0, 2.0, 4.0, 8.0, 16.0]),
    "band_midpoint": np.array([2.0, 3.75, 6.25, 8.75, 15.0]),
}


def q_stat(pr09, nr09, prY, nrY, pn09, nn09, pnY, nnY,
           adj=(1.0, 1.0, 1.0, 1.0), boot=NB, seed=SEED):
    """Q(Y) with the registered Poisson bootstrap.

    adj carries the multiplicative composition adjustments for
    (reg 2009, reg Y, non-reg 2009, non-reg Y); they are treated as known.
    """
    def q(a, b, c, d, e, f, g, h):
        with np.errstate(divide="ignore", invalid="ignore"):
            R_r09 = np.asarray(a / b * adj[0], dtype=float)
            R_rY = np.asarray(c / d * adj[1], dtype=float)
            R_n09 = np.asarray(e / f * adj[2], dtype=float)
            R_nY = np.asarray(g / h * adj[3], dtype=float)
            v = (R_r09 / R_rY) / (R_n09 / R_nY)
            v = np.where((R_rY > 0) & (R_nY > 0) & (R_n09 > 0), v, np.nan)
        return v if v.ndim else float(v)
    point = q(pr09, nr09, prY, nrY, pn09, nn09, pnY, nnY)
    rng = np.random.default_rng(seed)
    draws = []
    for v in (pr09, prY, pn09, pnY, nr09, nrY, nn09, nnY):
        draws.append(rng.poisson(max(v, 0), boot).astype(float))
    a, c, e, g, b, d, f, h = draws
    with np.errstate(divide="ignore", invalid="ignore"):
        vals = q(a, b, c, d, e, f, g, h)
    vals = vals[np.isfinite(vals)]
    if len(vals) == 0:
        return point, np.nan, np.nan
    return float(point), float(np.quantile(vals, 0.025)), float(np.quantile(vals, 0.975))


def compute_Q(panel, log, label, schedule=None, standard=None, f_geo=0.0,
              btl=None, btl_rate_mult=None, deep_only=False):
    """Q(Y) for Y in {2023, 2024, 2025} under one specification."""
    reg, non = panel["regulated"], panel["non_regulated"]
    res = {}
    for Y in COMPARE_YEARS:
        a09, aY = annual(reg, BASE_YEAR), annual(reg, Y)
        b09, bY = annual(non, BASE_YEAR), annual(non, Y)
        if None in (a09, aY, b09, bY):
            continue
        pr09, prY = a09["poss"], aY["poss"]
        pn09, pnY = b09["poss"], bY["poss"]
        if f_geo:
            m09, mY = f_geo * pr09, f_geo * prY
            pr09, prY = pr09 - m09, prY - mY
            pn09, pnY = pn09 + m09, pnY + mY
        nr09, nrY = a09["arrears"], aY["arrears"]
        nn09, nnY = b09["arrears"], bY["arrears"]
        if deep_only:
            def deep(d, yr):
                qs = [f"{yr}Q{n}" for n in (1, 2, 3, 4)]
                return float(d.loc[[q for q in qs if q in d.index], "b25"].mean())
            nr09, nrY = deep(reg, BASE_YEAR), deep(reg, Y)
            nn09, nnY = deep(non, BASE_YEAR), deep(non, Y)
        adj = [1.0, 1.0, 1.0, 1.0]
        if schedule is not None and standard is not None:
            den = float(standard @ schedule)
            for i, a in enumerate([a09, aY, b09, bY]):
                own = float(a["w"] @ schedule)
                adj[i] = den / own if own > 0 else np.nan
        if btl is not None and btl_rate_mult is not None:
            k = btl_rate_mult
            star = btl["standard"]
            for i, (bk, yr) in enumerate([("regulated", BASE_YEAR),
                                          ("regulated", Y),
                                          ("non_regulated", BASE_YEAR),
                                          ("non_regulated", Y)]):
                w = btl["share"].get((bk, yr), np.nan)
                if np.isfinite(w):
                    adj[i] *= (1 + (k - 1) * star) / (1 + (k - 1) * w)
        point, lo, hi = q_stat(pr09, nr09, prY, nrY, pn09, nn09, pnY, nnY,
                               adj=tuple(adj))
        res[Y] = {"Q": point, "ci95": [lo, hi],
                  "includes_1": bool(np.isfinite(lo) and lo <= 1.0 <= hi),
                  "below_1p5": bool(np.isfinite(point) and point < 1.5),
                  "adj": [round(float(x), 4) for x in adj],
                  "counts": {"poss_reg_2009": pr09, "poss_reg_Y": prY,
                             "poss_non_2009": pn09, "poss_non_Y": pnY,
                             "arrears_reg_2009": nr09, "arrears_reg_Y": nrY,
                             "arrears_non_2009": nn09, "arrears_non_Y": nnY},
                  "CF_reg": (pr09 / nr09 * adj[0]) / (prY / nrY * adj[1]),
                  "CF_non": (pn09 / nn09 * adj[2]) / (pnY / nnY * adj[3])}
    log(f"  {label}: "
        + "; ".join(f"{Y}: Q={r['Q']:.3f} [{r['ci95'][0]:.3f}, {r['ci95'][1]:.3f}]"
                    f"{' covers 1' if r['includes_1'] else ''}"
                    for Y, r in res.items()))
    return res


def break_test(panel, log, sheet="1.7"):
    """Level break at 2016Q2 in log possessions per arrears case, per book,
    against a linear trend."""
    out = {}
    for name, d in panel.items():
        s = d[["poss", "arrears"]].dropna()
        s = s[s["poss"] > 0]
        t = np.array([int(q[:4]) * 4 + int(q[-1]) - 1 for q in s.index], float)
        t = t - t[0]
        brk = np.array([1.0 if (int(q[:4]) > 2016 or
                                (int(q[:4]) == 2016 and int(q[-1]) >= 2)) else 0.0
                        for q in s.index])
        y = np.log(s["poss"].values / s["arrears"].values)
        X = np.column_stack([np.ones_like(t), t, brk])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        dof = len(y) - X.shape[1]
        sigma2 = float(resid @ resid) / dof
        cov = sigma2 * np.linalg.inv(X.T @ X)
        se = float(np.sqrt(cov[2, 2]))
        tcrit = stats.t.ppf(0.975, dof)
        out[name] = {"break": float(beta[2]), "se": se,
                     "ci95": [float(beta[2] - tcrit * se), float(beta[2] + tcrit * se)],
                     "abs_break": abs(float(beta[2])), "n_quarters": int(len(y))}
        log(f"  2016Q2 break, {sheet} {name}: {beta[2]:+.4f} "
            f"[{out[name]['ci95'][0]:+.4f}, {out[name]['ci95'][1]:+.4f}] "
            f"(n={len(y)} quarters)")
    return out


def btl_shares(log):
    """Buy-to-let share of balances by book from MLAR table 1.33.

    Measured fact about the workbook: in the Balances block of table 1.33 the
    component rows are published as PERCENTAGES of the book's balances and only
    the TOTAL row carries the pounds-million amount, so the share is the
    component row divided by 100 (regulated item 16, non-regulated item 13).
    """
    t = V.mlar("1.33")
    share = {}
    for sec, name, btl_it in [("A", "regulated", 16),
                              ("B", "non_regulated", 13)]:
        b = t.item(sec, btl_it)
        for yr in range(2007, 2026):
            qs = [f"{yr}Q{n}" for n in (1, 2, 3, 4) if f"{yr}Q{n}" in t.qi]
            if len(qs) < 4 or b[qs].isna().any():
                continue
            share[(name, yr)] = float(b[qs].mean()) / 100.0
    log("buy-to-let share of balances (MLAR 1.33): "
        + ", ".join(f"{k[0][:3]}{k[1]}={v:.4f}" for k, v in sorted(share.items())
                    if k[1] in [2009, 2023, 2024, 2025]))
    return share


def a5_verdict(res):
    over, weak = [], []

    def n_cover(d):
        return sum(1 for r in d.values() if r["includes_1"])

    def n_below(d):
        return sum(1 for r in d.values() if r["below_1p5"])

    trig = []
    for key in ["sev_std_reg2009", "sev_std_non2009", "prodmix_equal_rate",
                "geo_f0.10"]:
        if key in res["specs"]:
            trig.append((key, n_cover(res["specs"][key])))
    for key, n in trig:
        if n >= 2:
            over.append(f"95 per cent interval for Q covers 1.0 in {n} of 3 "
                        f"comparison years under {key}")
        elif n == 1:
            weak.append(f"95 per cent interval for Q covers 1.0 in 1 of 3 "
                        f"comparison years under {key}")
    for key in ["sev_std_reg2009", "sev_std_non2009"]:
        n = n_below(res["specs"][key])
        if n >= 2:
            over.append(f"Q below 1.5 in {n} of 3 comparison years under {key}")
        elif n == 1:
            weak.append(f"Q below 1.5 in 1 of 3 comparison years under {key}")
    b = res["break_test_1.7"]
    if (b["non_regulated"]["abs_break"] > 0.35
            and b["regulated"]["abs_break"] < 0.15):
        over.append(f"2016Q2 break in the non-regulated book "
                    f"{b['non_regulated']['break']:+.3f} exceeds 0.35 while the "
                    f"regulated book's break {b['regulated']['break']:+.3f} is "
                    f"below 0.15 in absolute value")
    # WEAKENED clause on the securitised-only instrument
    if "securitised_base" in res["specs"] and "base" in res["specs"]:
        n = 0
        for Y in COMPARE_YEARS:
            a = res["specs"]["base"].get(Y, {}).get("Q")
            c = res["specs"]["securitised_base"].get(Y, {}).get("Q")
            if a and c and np.isfinite(a) and np.isfinite(c) and a > 0 and c > 0:
                if max(a / c, c / a) > 2.0:
                    n += 1
        if n >= 2:
            weak.append(f"securitised-only instrument differs from table 1.7 by "
                        f"more than a factor of 2 in {n} of 3 comparison years")
    if over:
        return "OVERTURNED", over
    if weak:
        return "WEAKENED", weak
    return "SURVIVES", []


def run_spec_battery(panel, log, tag, btl=None):
    specs = {}
    log(f"\n[{tag}] step 1, base specification")
    specs["base"] = compute_Q(panel, log, f"{tag} base")
    sched = fit_schedule(panel, log)
    reg09 = annual(panel["regulated"], BASE_YEAR)["w"]
    non09 = annual(panel["non_regulated"], BASE_YEAR)["w"]
    log(f"[{tag}] step 2, severity standardisation")
    log(f"  2009 regulated band distribution:     "
        + " ".join(f"{v:.4f}" for v in reg09))
    log(f"  2009 non-regulated band distribution: "
        + " ".join(f"{v:.4f}" for v in non09))
    specs["sev_std_reg2009"] = compute_Q(panel, log, f"{tag} severity-standardised "
                                         f"to the 2009 regulated distribution",
                                         schedule=sched, standard=reg09)
    specs["sev_std_non2009"] = compute_Q(panel, log, f"{tag} severity-standardised "
                                         f"to the 2009 non-regulated distribution",
                                         schedule=sched, standard=non09)
    for nm, s in FIXED_SCHEDULES.items():
        specs[f"sev_std_reg2009_{nm}"] = compute_Q(
            panel, log, f"{tag} severity-standardised (schedule {nm})",
            schedule=s, standard=reg09)
    if btl is not None:
        log(f"[{tag}] step 3, product-mix standardisation")
        std = btl.get(("regulated", BASE_YEAR), np.nan)
        bt = {"share": btl, "standard": std}
        specs["prodmix_equal_rate"] = compute_Q(
            panel, log, f"{tag} product-mix standardised, buy-to-let rate equal "
            f"to owner-occupier", btl=bt, btl_rate_mult=1.0)
        specs["prodmix_btl_3x"] = compute_Q(
            panel, log, f"{tag} product-mix standardised, buy-to-let rate three "
            f"times owner-occupier", btl=bt, btl_rate_mult=3.0)
    return specs


# =========================================================== POSITIVE CONTROL
def synthetic_a5(log, seed=SEED):
    """Two-book quarterly panel 2007Q1 to 2025Q4 with one common true schedule
    (true Q = 1), the non-regulated 10 per cent or more share falling from 0.40
    in 2009 to 0.12 in 2024, and 20 per cent of its accounts (deepest first)
    reclassified into the regulated book at 2016Q2."""
    rng = np.random.default_rng(seed)
    s = np.array([2.0, 5.0, 12.0, 25.0, 60.0])          # per 1,000 per year
    shallow_mix = np.array([0.45, 0.30, 0.15, 0.10])
    quarters = [f"{y}Q{q}" for y in range(2007, 2026) for q in (1, 2, 3, 4)]
    rows = {"regulated": [], "non_regulated": []}
    for qi, q in enumerate(quarters):
        y = int(q[:4])
        frac = np.clip((y - 2009) / (2024 - 2009), 0, 1.2)
        deep_non = 0.40 + (0.12 - 0.40) * frac
        w_non = np.concatenate([shallow_mix * (1 - deep_non), [deep_non]])
        w_reg = np.concatenate([shallow_mix * (1 - 0.15), [0.15]])
        n_non, n_reg = 40000.0, 150000.0
        c_non, c_reg = w_non * n_non, w_reg * n_reg
        post = (y > 2016) or (y == 2016 and int(q[-1]) >= 2)
        if post:
            move = 0.20 * n_non
            take = np.zeros(5)
            left = move
            for b in range(4, -1, -1):          # deepest band first
                t = min(left, c_non[b])
                take[b] = t
                left -= t
                if left <= 0:
                    break
            c_non = c_non - take
            c_reg = c_reg + take
        for name, c in [("regulated", c_reg), ("non_regulated", c_non)]:
            lam = float(c @ s) / 1000.0 / 4.0
            rows[name].append({"q": q, "poss": float(rng.poisson(lam)),
                               "arrears": float(c.sum()),
                               "book": float(c.sum()) * 20,
                               **{f"b{it}": float(c[i])
                                  for i, it in enumerate(BAND_ITEMS)}})
    panel = {}
    for name, r in rows.items():
        d = pd.DataFrame(r).set_index("q")
        d["band_total"] = d[[f"b{it}" for it in BAND_ITEMS]].sum(axis=1)
        for it in BAND_ITEMS:
            d[f"w{it}"] = d[f"b{it}"] / d["band_total"]
        panel[name] = d
    log("synthetic A5 panel built: one common true band schedule, so the true "
        "compression ratio Q is 1 by construction")
    return panel


def run(log):
    out = {"attack": "A5", "seed": SEED, "bootstrap_draws": NB}
    log("=" * 78)
    log("A5 POSITIVE CONTROL 1: synthetic two-book panel, true Q = 1 by "
        "construction")
    log("=" * 78)
    sp = synthetic_a5(log)
    sspecs = run_spec_battery(sp, log, "control")
    log("[control] step 4b, 2016Q2 break test")
    sbrk = break_test(sp, log, "control")
    sres = {"specs": sspecs, "break_test_1.7": sbrk}
    v_ctl, why_ctl = a5_verdict(sres)
    unstd = sspecs["base"]
    fac = max(max(r["Q"], 1 / r["Q"]) for r in unstd.values())
    log(f"control precondition: unstandardised Q differs from 1 by a factor of "
        f"up to {fac:.2f} (register expects near 3)")
    log(f"control verdict: {v_ctl}  {why_ctl}")
    out["positive_control_synthetic"] = {
        "verdict": v_ctl, "reasons": why_ctl,
        "unstandardised_Q": {int(k): v["Q"] for k, v in unstd.items()},
        "max_factor_from_1": float(fac),
        "sev_std_reg2009": {int(k): {"Q": v["Q"], "ci95": v["ci95"],
                                     "includes_1": v["includes_1"]}
                            for k, v in sspecs["sev_std_reg2009"].items()},
        "break_test": sbrk}
    out["admissible"] = bool(v_ctl == "OVERTURNED")
    log(f"\nA5 ADMISSIBLE (returns OVERTURNED on the control): {out['admissible']}")

    log("\n" + "=" * 78)
    log("A5 ON THE REAL DATA")
    log("=" * 78)
    panel17 = book_panel("1.7")
    btl = btl_shares(log)
    specs = run_spec_battery(panel17, log, "table 1.7", btl=btl)

    log("\n[table 1.7] step 4a, pre-boundary basis (2009 against 2014 and 2015, "
        "no quarter from 2016Q2 onward)")
    global COMPARE_YEARS
    saved = COMPARE_YEARS
    COMPARE_YEARS = [2014, 2015]
    specs["pre_boundary"] = compute_Q(panel17, log, "table 1.7 pre-boundary")
    COMPARE_YEARS = saved

    log("\n[table 1.7] step 4b, 2016Q2 break test")
    brk17 = break_test(panel17, log, "1.7")

    log("\n[table 1.7] step 5, geographic reallocation bound")
    for f in [0.0, 0.05, 0.10, 0.15]:
        specs[f"geo_f{f:.2f}"] = compute_Q(panel17, log,
                                           f"table 1.7 geographic bound f={f:.2f}",
                                           f_geo=f)

    log("\n[table 1.7] second control: deepest published band only "
        "(10 per cent or more in arrears as the denominator)")
    specs["deep_band_only"] = compute_Q(panel17, log,
                                        "table 1.7 deepest band only",
                                        deep_only=True)

    log("\n[step 6] securitisation scope")
    for sheet, tag in [("1.4", "unsecuritised"), ("1.6", "securitised")]:
        p = book_panel(sheet)
        sp2 = run_spec_battery(p, log, f"table {sheet} ({tag})")
        for k, v in sp2.items():
            specs[f"{tag}_{k}"] = v
        brk = break_test(p, log, sheet)
        out[f"break_test_{sheet}"] = brk
    specs["securitised_base"] = specs.get("securitised_base", {})

    res = {"specs": specs, "break_test_1.7": brk17}
    v, why = a5_verdict(res)

    # second control: fraction of the log distance to 1 closed
    closed = {}
    for Y in COMPARE_YEARS:
        qb = specs["base"].get(Y, {}).get("Q")
        for nm in ["deep_band_only", "sev_std_reg2009", "sev_std_non2009"]:
            qs = specs[nm].get(Y, {}).get("Q")
            if qb and qs and qb > 0 and qs > 0 and abs(np.log(qb)) > 0:
                closed.setdefault(nm, {})[Y] = float(
                    1 - abs(np.log(qs)) / abs(np.log(qb)))
    log("\nsecond control, fraction of the log distance to 1 closed relative to "
        "the unstandardised Q:")
    for nm, d in closed.items():
        log(f"  {nm}: " + ", ".join(f"{Y}: {v:+.1%}" for Y, v in d.items()))
    out["second_control_log_distance_closed"] = closed
    out["second_control_passes"] = bool(
        all(v >= 0.25 for v in closed.get("deep_band_only", {}).values()))

    out["specs"] = {k: {int(y): {kk: vv for kk, vv in r.items() if kk != "counts"}
                        for y, r in v.items()} for k, v in specs.items()}
    out["break_test_1.7"] = brk17
    out["verdict"] = {"verdict": v, "reasons": why}
    log(f"\nA5 verdict: {v}  {why}")
    return out


if __name__ == "__main__":
    lg = V.Tee(V.INTER / "a5_log.txt")
    r = run(lg)
    with open(V.INTER / "a5.json", "w") as f:
        json.dump(r, f, indent=1, default=float)
    lg.close()
