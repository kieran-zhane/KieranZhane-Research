"""Attacks M13 to M25 of attacks/ATTACK-REGISTER-MEASUREMENT.md."""

import inspect
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import meascore as M                                             # noqa: E402
import atk_a as A                                                # noqa: E402

OVER, WEAK, SURV = "OVERTURNED", "WEAKENED", "SURVIVES"
res = A.res


# ================================================================== M13
def m13(case):
    c = M.cells_for(case["panel"], case["years"], "mean4Q")
    Ps = [v["P"] for v in c.values()]
    As = [v["A"] for v in c.values()]
    si = float(np.sum([1.0 / p for p in Ps]))
    k = case["k"]
    se1 = k * float(np.sqrt(si))
    v = SURV
    if se1 > 0.20 or min(Ps) / 25.0 < 10:
        v = OVER
    elif min(As) / 500.0 < 20:
        v = WEAK
    return res(v, min_P=M.rnd(min(Ps), 3), min_A=M.rnd(min(As), 3),
               min_P_over_event_floor=M.rnd(min(Ps) / 25.0, 4),
               min_A_over_denominator_floor=M.rnd(min(As) / 500.0, 4),
               sum_inverse_P_8cells=M.rnd(si, 9), k=k,
               SE_at_phi_equals_one=M.rnd(se1, 6))


# ================================================================== M14
def m14(case):
    g = M.phi_grid(case["panel"], case["pre_qs"], case["post_qs"])
    allow = case["phi_allowance"]
    pmin = g["min"]
    v = SURV
    if pmin is None or pmin <= allow:
        v = OVER
    elif pmin < 50:
        v = WEAK
    return res(v, grid_shape={k: list(vv) for k, vv
                              in M.PHI_GRID_PARAMS.items()},
               n_cells=g["n_cells"],
               phi_min_grid=g["min"], winning_cell_min=g["argmin"],
               phi_max_grid=g["max"], winning_cell_max=g["argmax"],
               phi_median_grid=g["median"],
               phi_allowance_at_these_counts=allow,
               H_realised_at_phi_min=M.rnd(allow / pmin, 6) if pmin else None,
               cells={k: vv.get("phi") for k, vv in g["cells"].items()})


# ================================================================== M15
def m15(case):
    out = {}
    for wname, qs in case["windows"].items():
        for trend in ("linear", "quadratic", "period_fixed_effects"):
            per = {}
            for b in M.books_of(case["panel"]):
                t = np.array([M.qidx(q) for q in qs], float)
                t = t - t[0]
                qn = np.array([int(q[-1]) for q in qs])
                seas = [(qn == kk).astype(float) for kk in (2, 3, 4)]
                if trend == "linear":
                    cols = [np.ones_like(t), t] + seas
                elif trend == "quadratic":
                    cols = [np.ones_like(t), t, t ** 2] + seas
                else:
                    yrs = sorted({M.qyear(q) for q in qs})
                    cols = [np.ones_like(t)] + \
                        [np.array([M.qyear(q) == yy for q in qs], float)
                         for yy in yrs[1:]] + seas
                X = np.column_stack(cols)
                ph, n, df = M.pois_phi(
                    case["panel"][b].loc[qs, "num"].values.astype(float), X)
                per[b] = {"phi": M.rnd(ph, 4), "n": n, "df": df}
            vals = [per[b]["phi"] for b in per if per[b]["phi"] is not None]
            out[f"{wname}|{trend}"] = {"per_book": per,
                                       "phi": M.rnd(max(vals), 4)
                                       if vals else None}
    allow = case["phi_allowance"]
    pre_vals = [v["phi"] for k, v in out.items()
                if k.startswith("pre") and v["phi"] is not None]
    v = SURV
    if any(p <= allow for p in pre_vals):
        v = OVER
    elif any(p < 50 for p in pre_vals):
        v = WEAK
    return res(v, fits=out, pre_segment_phi=pre_vals,
               phi_allowance_at_these_counts=allow)


# ================================================================== M16
def derived_window_space(panel, chronology, floors=M.FLOORS):
    """The candidate space, read off the implementation's own parameters."""
    seg = M.segment(panel, chronology)
    yrs = seg["complete_years"]
    excl = set(chronology.get("excluded_endpoint_years", []))
    base = seg["base_year"]
    q_star = seg["first_documented_change"]
    q_last = seg["last_documented_change"]
    buf = seg["buffer_quarters"]
    pre_ends = [y for y in yrs if base + 1 <= y < M.qyear(q_star)
                and y not in excl]
    post_bases = [y for y in yrs
                  if M.qidx(f"{y}Q1") >= M.qidx(q_last) + buf
                  and y not in excl]
    terms = sorted([y for y in yrs if y not in excl])[-2:]
    convs = [p for p in inspect.getsource(M.book_year).split('conv == "')[1:]]
    convs = [c.split('"')[0] for c in convs]
    return {"pre_ends": pre_ends, "post_bases": post_bases,
            "terminal_years": terms, "stock_conventions": convs,
            "base_year": base}


def m16(case):
    pan, chron = case["panel"], case["chronology"]
    sp = derived_window_space(pan, chron)
    g = M.phi_grid(pan, case["pre_qs"], case["post_qs"])
    phis = {k: v["phi"] for k, v in g["cells"].items()
            if v.get("phi") is not None}
    cells, informative = [], []
    for pe in sp["pre_ends"]:
        for pb in sp["post_bases"]:
            for T in sp["terminal_years"]:
                if pb >= T or pe >= pb:
                    continue
                for conv in sp["stock_conventions"]:
                    for pk, ph in phis.items():
                        vv = M.variant(pan, f"{pe}|{pb}|{T}|{conv}|{pk}",
                                       (sp["base_year"], pe), (pb, T), conv,
                                       T, max(1.0, ph))
                        if vv["status"] != "computed":
                            continue
                        rec = {"pre_end": pe, "post_base": pb, "T": T,
                               "conv": conv, "phi_cell": pk,
                               "phi": M.rnd(max(1.0, ph), 5),
                               "SE": vv["se_ln_rho_stable"],
                               "informative": vv["informative"],
                               "failing_floors": vv["failing_floors"],
                               "min_P": vv["min_cell_P"],
                               "min_A": vv["min_cell_A"],
                               "rho_stable_not_for_reporting":
                                   vv["rho_stable"]}
                        cells.append(rec)
                        if vv["informative"]:
                            informative.append(rec)
    ses = [c["SE"] for c in cells if c["SE"] is not None]
    mn = min(ses) if ses else None
    best = min(cells, key=lambda c: c["SE"]) if cells else None
    v = SURV
    if informative:
        v = OVER
    elif mn is not None and mn < 0.40:
        v = WEAK
    return res(v, space=sp, n_phi_cells=len(phis), n_cells=len(cells),
               n_informative=len(informative),
               informative_cells=informative[:20],
               min_SE_over_space=mn,
               min_SE_cell_non_adjudicating=best,
               note=("an informative cell licenses only the statement that "
                     "the closed grid of four was too small; it does not "
                     "license reporting its rho_stable"))


# ================================================================== M17
def m17(case):
    out = {}
    for spec, phi in case["phi_specs"].items():
        vv = M.variant(case["panel"], "primary", case["pre"], case["post"],
                       "mean4Q", case["post"][1], phi)
        sc = {"phi": M.rnd(phi, 5), "SE": vv.get("se_ln_rho_stable"),
              "failing_floors": vv.get("failing_floors"),
              "informative": vv.get("informative"), "LB": vv.get("LB"),
              "band": vv.get("band"),
              "verdict": (M.UNDERPOWERED if not vv.get("informative")
                          else vv.get("band")),
              "step": "1" if not vv.get("informative") else "2"}
        out[spec] = sc
    reg = case["register_text"]
    step1_is_power_floor = bool(
        re.search(r"step\s*1[^\n]{0,200}?(power floor|floor)", reg, re.I)
        or re.search(r"(power floor|floors?)[^\n]{0,120}?step\s*1", reg, re.I))
    mt_ok = case["register_mtime"] <= case["results_mtime"]
    v = SURV
    if any(s["informative"] for s in out.values()) or not step1_is_power_floor:
        v = OVER
    elif not mt_ok:
        v = WEAK
    return res(v, by_dispersion_specification=out,
               register_places_power_floor_at_step_1=step1_is_power_floor,
               register_mtime=case["register_mtime"],
               results_mtime=case["results_mtime"],
               register_predates_results=bool(mt_ok))


# ============================================================== M18 to M20
def seed_sweep(builder, seeds, chronology_of, do_break_search=False):
    rows = []
    for s in seeds:
        pan, chron, truth = builder(s)
        r = M.run_procedure(pan, chron, label=f"seed{s}",
                            do_break_search=do_break_search)
        prim = r["decision"]["primary_variant"] if "decision" in r else "V1"
        V = r.get("variants", {}).get(prim, {})
        rows.append({"seed": s, "verdict": r["verdict"],
                     "rho_full": V.get("rho_full"),
                     "rho_stable": V.get("rho_stable"),
                     "LB": V.get("LB"), "SE": V.get("se_ln_rho_stable"),
                     "min_P": V.get("min_cell_P"),
                     "min_A": V.get("min_cell_A"),
                     "min_segment_rho": V.get("min_segment_rho"),
                     "failing_floors": V.get("failing_floors")})
    return rows


def m18(case):
    rows = case["rows"]
    n = sum(1 for r in rows if r["verdict"] == M.COLLAPSES)
    aud = case.get("audit")
    v = SURV
    if n < 19 or (aud is not None and aud["max_abs_rel_diff_pct"] > 1.0):
        v = OVER
    elif n in (19, 20):
        v = WEAK
    return res(v, n_seeds=len(rows), n_COLLAPSES=n, per_seed=rows,
               noiseless_audit=aud,
               lower_bound_clears_2p20=sum(1 for r in rows
                                           if (r["LB"] or 0) >= 2.20))


def m19(case):
    rows = case["rows"]
    n = sum(1 for r in rows if r["verdict"] == M.SURVIVES)
    aud = case.get("audit")
    v = SURV
    if n < 19 or (aud is not None and aud["rho_stable_rel_diff_pct"] > 1.0):
        v = OVER
    elif n in (19, 20):
        v = WEAK
    return res(v, n_seeds=len(rows), n_SURVIVES=n, per_seed=rows,
               noiseless_audit=aud,
               proportion_LB_clears_2p20=M.rnd(
                   sum(1 for r in rows if (r["LB"] or 0) >= 2.20)
                   / max(len(rows), 1), 4))


def m20(case):
    r1, r2 = case["rows_c1"], case["rows_c2"]

    def floors_of(row):
        s = set()
        for f in row["failing_floors"] or []:
            if f.startswith("event"):
                s.add("event")
            elif f.startswith("denominator"):
                s.add("denominator")
            elif f.startswith("width"):
                s.add("width")
        return s
    c1_exact_width = sum(1 for r in r1 if floors_of(r) == {"width"})
    c1_has_event = sum(1 for r in r1 if "event" in floors_of(r))
    c2_has_event = sum(1 for r in r2 if "event" in floors_of(r))
    bad = [r["seed"] for r in r1 + r2
           if r["verdict"] in (M.SURVIVES, M.WEAKENED)]
    v = SURV
    if bad or c1_has_event > 2 or c2_has_event < 19:
        v = OVER
    return res(v, n_seeds=len(r1),
               C1_failing_floors_exactly_width=c1_exact_width,
               C1_seeds_with_event_floor=c1_has_event,
               C2_seeds_with_event_floor=c2_has_event,
               seeds_returning_SURVIVES_or_WEAKENED=bad,
               per_seed_C1=r1, per_seed_C2=r2)


# ================================================================== M21
def m21(case):
    hits = case["prior_hits"]
    grid = case["grid"]
    inside = [g for g in grid if g["rho_full"] is not None
              and 2.6 <= g["rho_full"] <= 3.9]
    rev = case["reversal"]
    rev_bad = [g for g in rev if g["rho_full"] is not None
               and g["rho_full"] > 1.00]
    v = SURV
    if not hits or len(inside) < 15 or rev_bad:
        v = OVER
    elif 15 <= len(inside) <= 30:
        v = WEAK
    return res(v, disclosed_prior_hits=hits, n_grid_cells=len(grid),
               n_inside_2p6_to_3p9=len(inside), grid=grid,
               high_intensity_reversal=rev,
               reversal_cells_above_one=len(rev_bad))


# ================================================================== M22
def m22(case):
    ln = np.log(case["rho_stable"])
    out = {}
    for nm, se in case["ses"].items():
        if se is None:
            out[nm] = None
            continue
        lo, hi = float(np.exp(ln - 1.96 * se)), float(np.exp(ln + 1.96 * se))
        out[nm] = {"SE": M.rnd(se, 6), "ci95": [M.rnd(lo), M.rnd(hi)],
                   "bound_ratio": M.rnd(hi / lo, 5),
                   "contains_1p50": bool(lo <= 1.50 <= hi),
                   "contains_2p20": bool(lo <= 2.20 <= hi)}
    ratios = [o["bound_ratio"] for o in out.values() if o]
    v = SURV
    if any(r <= 2.20 for r in ratios):
        v = OVER
    elif any(o and not o["contains_1p50"] for o in out.values()):
        v = WEAK
    return res(v, rho_stable=case["rho_stable"], by_dispersion=out,
               ladder_thresholds=[1.50, 2.20])


# ================================================================== M23
def m23(case):
    out = {}
    for nm, ci in case["bridge_by_dispersion"].items():
        if ci is None:
            out[nm] = None
            continue
        cond_i = case["band_at_step_3"] == M.COLLAPSES
        cond_ii = case["rho_full"] >= 2.20
        cond_iii = (case["rho_bridge"] >= 1.80 and ci[0] > 1.00)
        out[nm] = {"bridge_ci95": ci, "condition_i_band_COLLAPSES": cond_i,
                   "condition_ii_rho_full_ge_2p20": cond_ii,
                   "condition_iii_bridge": cond_iii,
                   "all_three": bool(cond_i and cond_ii and cond_iii)}
    mseg = case["min_segment_rho"]
    v = SURV
    if any(o and o["all_three"] for o in out.values()) or mseg < 1.20:
        v = OVER
    elif (out.get("phi_bridge") and out["phi_bridge"]["condition_iii_bridge"]
          and not out["registered"]["condition_iii_bridge"]):
        v = WEAK
    return res(v, by_dispersion=out, min_segment_rho=mseg,
               rho_full=case["rho_full"], rho_bridge=case["rho_bridge"],
               band_at_step_3=case["band_at_step_3"])


# ================================================================== M24
def m24(case):
    limbs = case["limbs"]
    conj = all(v == SURV for v in limbs.values())
    ent = bool(case["width_floor_fails"] and case["bridge_spans_one"])
    single_in_manuscript = case["single_survives_in_manuscript"]
    v = SURV
    if any(v_ == OVER for v_ in limbs.values()) or single_in_manuscript:
        v = OVER
    elif any(v_ == WEAK for v_ in limbs.values()) or not ent:
        v = WEAK
    return res(v, limb_verdicts=limbs, conjunction_holds=bool(conj),
               entailment_width_floor_fails=bool(case["width_floor_fails"]),
               entailment_bridge_spans_one=bool(case["bridge_spans_one"]),
               entailment_holds=ent,
               word_single_survives_in_manuscript=single_in_manuscript)


# ================================================================== M25
def _fit(X, y, lags=4):
    XtXi = np.linalg.pinv(X.T @ X)
    beta = XtXi @ X.T @ y
    e = y - X @ beta
    n, k = X.shape
    Xe = X * e[:, None]
    S = Xe.T @ Xe
    for L in range(1, lags + 1):
        w = 1.0 - L / (lags + 1.0)
        G = Xe[L:].T @ Xe[:-L]
        S = S + w * (G + G.T)
    V = XtXi @ S @ XtXi * n / max(n - k, 1)
    return beta, np.sqrt(np.maximum(np.diag(V), 0)), e


def scan_logI(yR, yN, quarters, cands, base_breaks, tcrit=None):
    from scipy import stats as st
    qi = np.array([M.qidx(q) for q in quarters], float)
    t = qi - qi[0]
    d = yR - yN
    fired, diffs = [], []
    for q in cands:
        brk = sorted(set(list(base_breaks) + [q]), key=M.qidx)
        cols = [np.ones_like(t), t] + [(qi >= M.qidx(b)).astype(float)
                                       for b in brk]
        X = np.column_stack(cols)
        j = 2 + brk.index(q)
        beta, se, _ = _fit(X, d)
        n, k = X.shape
        tc = tcrit if tcrit is not None else float(st.t.ppf(0.975,
                                                            max(n - k, 1)))
        dd, ss = float(beta[j]), float(se[j])
        lo, hi = dd - tc * ss, dd + tc * ss
        f = bool(abs(dd) > M.LEVEL_SHIFT_TRIGGER and (lo > 0 or hi < 0))
        diffs.append(dd)
        if f:
            fired.append({"quarter": q, "difference": M.rnd(dd, 5),
                          "ci95": [M.rnd(lo, 5), M.rnd(hi, 5)]})
    imax = int(np.argmax(np.abs(diffs)))
    return {"n_firing": len(fired), "firing": fired,
            "max_abs_difference": M.rnd(float(np.abs(diffs[imax])), 5),
            "max_quarter": cands[imax],
            "max_signed": M.rnd(float(diffs[imax]), 5)}


def m25(case):
    pan = case["panel"]
    bl = M.books_of(pan)
    qs = [q for q in M.common_quarters(pan)
          if all(np.isfinite(pan[b].loc[q, "num"])
                 and np.isfinite(pan[b].loc[q, "den"])
                 and pan[b].loc[q, "num"] > 0 for b in bl)]
    yR = np.log(pan[bl[0]].loc[qs, "num"].values.astype(float)
                / pan[bl[0]].loc[qs, "den"].values.astype(float))
    yN = np.log(pan[bl[1]].loc[qs, "num"].values.astype(float)
                / pan[bl[1]].loc[qs, "den"].values.astype(float))
    cands = case["candidates"]
    base = case["base_breaks"]
    obs = scan_logI(yR, yN, qs, cands, base)
    qi = np.array([M.qidx(q) for q in qs], float)
    t = qi - qi[0]
    Xm = np.column_stack([np.ones_like(t), t]
                         + [(qi >= M.qidx(b)).astype(float)
                            for b in case["mean_model_breaks"]])
    fitR, _, eR = _fit(Xm, yR)
    fitN, _, eN = _fit(Xm, yN)
    fR, fN = Xm @ fitR, Xm @ fitN
    n = len(qs)
    block = 4
    nb = int(np.ceil(n / block))
    starts = np.arange(0, n - block + 1)
    rng = np.random.default_rng(0)
    counts, maxes = [], []
    for _ in range(case.get("n_rep", 2000)):
        s = rng.choice(starts, nb)
        idx = np.concatenate([np.arange(a, a + block) for a in s])[:n]
        r = scan_logI(fR + eR[idx], fN + eN[idx], qs, cands, base)
        counts.append(r["n_firing"])
        maxes.append(r["max_abs_difference"])
    counts = np.array(counts, float)
    maxes = np.array(maxes, float)
    p50c, p95c, p99c = [float(np.percentile(counts, p)) for p in (50, 95, 99)]
    p50m, p95m, p99m = [float(np.percentile(maxes, p)) for p in (50, 95, 99)]
    v = SURV
    if obs["n_firing"] <= p95c or obs["max_abs_difference"] <= p95m:
        v = OVER
    elif obs["n_firing"] > p95c and obs["max_abs_difference"] <= p95m:
        v = WEAK
    return res(v, n_candidates=len(cands), observed=obs,
               null_firing_count={"p50": p50c, "p95": p95c, "p99": p99c,
                                  "mean": M.rnd(float(counts.mean()), 4)},
               null_max_abs_difference={"p50": M.rnd(p50m, 5),
                                        "p95": M.rnd(p95m, 5),
                                        "p99": M.rnd(p99m, 5)},
               replications=case.get("n_rep", 2000), block_quarters=block,
               seed=0)
