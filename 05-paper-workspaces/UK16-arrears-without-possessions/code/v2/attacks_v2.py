"""UK-16 protocol v2: the five registered attacks, implemented exactly as
written in attacks/ATTACK-REGISTER-V2.md. Each takes a Panel and returns a
dict carrying every registered statistic and a mechanical verdict.

No falsification condition is altered anywhere in this file.
"""
import numpy as np

from uk16v2 import (ADJ_YEARS, BOUND_RATIO_FLOOR, DENOM_FLOOR, EVENT_FLOOR,
                    POOL, REF, SE_FLOOR, SECS, label_stable_windows, qlist,
                    quasi_poisson_phi)

PAPER_CUTS = ((4, 0), (8, 0), (12, 0), (4, 4), (8, 4))   # the published family
COVID_Q = ("2020Q2", "2020Q3", "2020Q4", "2021Q1", "2021Q2")


# ============================================================ V2-A1
def a1(panel, D_all, D_counts):
    out = {"attack": "V2-A1", "D_all": D_all, "D_counts": D_counts}
    wins = label_stable_windows(D_counts)
    out["label_stable_windows"] = [
        {"from": w["from"], "to": w["to"], "y0": w["y0"], "y1": w["y1"]}
        for w in wins]

    # 3. rho straddling, exactly as published, and rho within each window
    out["rho_straddle_pooled"] = _f(panel.rho_pooled(REF, POOL, 4, 0))
    out["rho_straddle_2025"] = _f(panel.rho(REF, 2025, 4, 0))
    rho_straddle = out["rho_straddle_pooled"]

    per = []
    for w in wins:
        if w["y0"] is None or w["y1"] is None or w["y0"] == w["y1"]:
            per.append({"from": w["from"], "to": w["to"], "rho": None})
            continue
        cuts = {f"w{a}l{b}": _f(panel.rho(w["y0"], w["y1"], a, b))
                for a, b in PAPER_CUTS}
        cuts = {k: v for k, v in cuts.items() if v is not None and np.isfinite(v)}
        win_cut = min(cuts, key=cuts.get) if cuts else None
        per.append({"from": w["from"], "to": w["to"], "y0": w["y0"],
                    "y1": w["y1"], "rho_flow_4q0": _f(panel.rho(w["y0"], w["y1"], 4, 0)),
                    "rho_stock": _f(panel.C_stock("A", w["y0"], w["y1"])
                                    / panel.C_stock("B", w["y0"], w["y1"])),
                    "rho_by_cut": cuts, "winning_cut": win_cut,
                    "rho_least_favourable": min(cuts.values()) if cuts else None})
    out["per_window"] = per

    cut16 = "2016Q1"
    pre = [w for w in per if w.get("y1") is not None and w["to"] < cut16]
    post = [w for w in per if w.get("y0") is not None and w["from"] == cut16]
    out["rho_pre"] = pre[-1]["rho_flow_4q0"] if pre else None
    out["rho_post"] = post[0]["rho_flow_4q0"] if post else None
    out["pre_window"] = (pre[-1]["from"], pre[-1]["to"], pre[-1]["y0"], pre[-1]["y1"]) if pre else None
    out["post_window"] = (post[0]["from"], post[0]["to"], post[0]["y0"], post[0]["y1"]) if post else None

    # 4/5. the move in the series the claim actually uses
    steps = {}
    Dset = set(D_all)
    for name, attr in (("loan_accounts", "loans"), ("arrears_cases", "stock"),
                       ("new_possessions", "poss")):
        a = panel.sec(attr, "A")
        b = panel.sec(attr, "B")
        share = a / (a + b)
        d = np.diff(share)
        dq = panel.q[1:]
        keep = [i for i, q in enumerate(dq)
                if q not in Dset and q[:4] not in ("2007", "2008")
                and np.isfinite(d[i])]
        m = float(np.median(np.abs(d[np.array(keep)]))) if keep else np.nan
        rec = {"median_abs_step_off_D": m}
        for q in ("2016Q1", "2025Q2"):
            if q in dq:
                v = float(d[dq.index(q)])
                rec[q] = {"step": v, "ratio_to_m": (abs(v) / m) if m > 0 else float("inf")}
        steps[name] = rec
    out["share_steps"] = steps

    arr16 = steps["arrears_cases"].get("2016Q1", {}).get("ratio_to_m", np.nan)
    out["arrears_2016Q1_ratio_to_m"] = _f(arr16)

    # size of the move as a fraction of the post-move regulated arrears book
    aA = panel.sec("stock", "A")
    aB = panel.sec("stock", "B")
    sh = aA / (aA + aB)
    i16 = panel.qi["2016Q1"]
    out["arrears_share_A"] = {"2015Q4": _f(float(sh[i16 - 1])),
                              "2016Q1": _f(float(sh[i16]))}
    out["move_as_share_of_post_move_regulated_arrears"] = _f(
        float((sh[i16] - sh[i16 - 1]) / sh[i16]))

    # power floors on the adjudicating cells of rho_post
    out["power"] = _power_check(panel, out["post_window"], D_counts)

    # verdict
    rp = out["rho_post"]
    cond_i = bool(np.isfinite(arr16) and arr16 > 5.0)
    cond_ii = bool(rp is not None and rp < 2.00)
    denom = max(v for v in (out["rho_pre"], out["rho_post"]) if v is not None)
    ratio = rho_straddle / denom if denom else float("inf")
    out["straddle_over_label_stable"] = _f(ratio)
    out["conditions"] = {"step_gt_5m": cond_i, "rho_post_lt_2": cond_ii,
                         "straddle_ratio": _f(ratio)}
    if (cond_i and cond_ii) or ratio >= 2.00:
        v = "OVERTURNED"
    elif rp is not None and 2.00 <= rp < 2.60:
        v = "WEAKENED"
    elif cond_i and rp is not None and rp >= 2.60:
        v = "WEAKENED"
    elif rp is not None and rp >= 2.60 and ratio < 1.50:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    out["verdict_substantive"] = v
    out["verdict"] = "UNDERPOWERED" if not out["power"]["passes"] else v
    return out


def _power_check(panel, window, D_counts):
    if window is None:
        return {"passes": False, "reason": "no label-stable post window"}
    _, _, y0, y1 = window
    cells = {}
    ok = True
    for s in SECS:
        for Y in (y0, y1):
            p = panel.year_sum("poss", s, Y)
            f = panel.window_inflow(s, Y, 4, 0)
            cells[f"P_{s}_{Y}"] = _f(p)
            cells[f"F_{s}_{Y}"] = _f(f)
            if not np.isfinite(p) or p < EVENT_FLOOR:
                ok = False
            if not np.isfinite(f) or f < DENOM_FLOOR:
                ok = False
    qs = [q for q in panel.q if window[0] <= q <= window[1]]
    phi = {s: quasi_poisson_phi(panel, s, qs) for s in SECS}
    var = 0.0
    for s in SECS:
        var += phi[s] * (1.0 / panel.year_sum("poss", s, y0)
                         + 1.0 / panel.year_sum("poss", s, y1))
    se = float(np.sqrt(var))
    br = float(np.exp(2 * 1.96 * se))
    se_pois = float(np.sqrt(sum(1.0 / panel.year_sum("poss", s, Y)
                                for s in SECS for Y in (y0, y1))))
    if not np.isfinite(se) or se > SE_FLOOR or br > BOUND_RATIO_FLOOR:
        ok = False
    return {"passes": bool(ok), "cells": cells, "phi": {k: _f(v) for k, v in phi.items()},
            "se_log_rho_post": _f(se), "bound_ratio": _f(br),
            "se_log_rho_post_poisson_only": _f(se_pois)}


# ============================================================ V2-A2
def a2(panel):
    out = {"attack": "V2-A2"}
    years = (REF,) + ADJ_YEARS
    grid = []
    for w in range(1, 41):
        for l in range(0, 41):
            ok = True
            for s in SECS:
                for Y in years:
                    win = panel.window(Y, w, l)
                    if win is None:
                        ok = False
                        break
                    if panel.window_inflow(s, Y, w, l) < DENOM_FLOOR:
                        ok = False
                        break
                    if panel.year_sum("poss", s, Y) < EVENT_FLOOR:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                grid.append((w, l))
    out["grid_size"] = len(grid)
    out["grid_contains_paper_cuts"] = sorted(set(PAPER_CUTS) - set(grid)) == []
    out["paper_cuts_missing"] = [list(c) for c in sorted(set(PAPER_CUTS) - set(grid))]

    reg, agg = {}, {}
    for Y in ADJ_YEARS:
        reg[Y] = {(w, l): panel.C_flow("A", REF, Y, w, l) for w, l in grid}
        agg[Y] = {(w, l): panel.attacked_aggregate(REF, Y, w, l) for w, l in grid}
    stock_A = {Y: panel.C_stock("A", REF, Y) for Y in ADJ_YEARS}

    def _argmin(d):
        k = min(d, key=lambda x: d[x])
        return list(k), _f(d[k])

    out["regulated_grid_min_by_year"] = {}
    out["aggregate_grid_min_by_year"] = {}
    for Y in ADJ_YEARS:
        cut, val = _argmin(reg[Y])
        out["regulated_grid_min_by_year"][str(Y)] = {"cut_w_l": cut, "value": val,
                                                     "stock_cut": _f(stock_A[Y])}
        cut, val = _argmin(agg[Y])
        out["aggregate_grid_min_by_year"][str(Y)] = {"cut_w_l": cut, "value": val}

    reg_all = min(min(reg[Y].values()) for Y in ADJ_YEARS)
    reg_all = min(reg_all, min(stock_A.values()))
    reg_2025 = min(min(reg[2025].values()), stock_A[2025])
    agg_all = min(min(agg[Y].values()) for Y in ADJ_YEARS)
    paper6_2025 = min([panel.C_flow("A", REF, 2025, w, l) for w, l in PAPER_CUTS]
                      + [stock_A[2025]])
    paper6_agg = min(panel.attacked_aggregate(REF, Y, w, l)
                     for Y in ADJ_YEARS for w, l in PAPER_CUTS)
    out["regulated_min_any_year_any_cut"] = _f(reg_all)
    out["regulated_2025_grid_min"] = _f(reg_2025)
    out["aggregate_fully_attacked_grid_min"] = _f(agg_all)
    out["paper_six_cut_regulated_2025_min"] = _f(paper6_2025)
    out["paper_six_cut_aggregate_min"] = _f(paper6_agg)

    # supplementary, not adjudicating: the same minima with short windows
    # excluded, so the adjudicator can see how much of the fall is short-window
    long_grid = [(w, l) for w, l in grid if w >= 4]
    if long_grid:
        r25 = min(reg[2025][c] for c in long_grid)
        aall = min(agg[Y][c] for Y in ADJ_YEARS for c in long_grid)
        out["supplementary_w_ge_4"] = {
            "regulated_2025_min": _f(min(r25, stock_A[2025])),
            "aggregate_min": _f(aall),
            "n_cells": len(long_grid)}

    if len(grid) == 0 or (len(grid) + 1) < 6 or not out["grid_contains_paper_cuts"]:
        out["verdict"] = "UNDERPOWERED"
        return out
    if reg_all <= 1.00 or reg_2025 < 1.50 or agg_all <= 1.00:
        v = "OVERTURNED"
    elif (1.50 <= reg_2025 < 2.50) or (agg_all <= 1.22 - 0.05):
        v = "WEAKENED"
    elif reg_2025 >= 2.50 and agg_all >= 1.17:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    out["verdict"] = v
    return out


# ============================================================ V2-A3
def a3(panel, D_counts, rng):
    out = {"attack": "V2-A3"}
    allq = [q for q in panel.q]
    post = [q for q in panel.q if q >= "2016Q1" and q < "2025Q2"]
    noc = [q for q in panel.q if q not in COVID_Q]
    phis = {}
    for lab, qs in (("full_span", allq), ("label_stable_post_2016", post),
                    ("ex_covid", noc)):
        phis[lab] = {s: _f(quasi_poisson_phi(panel, s, qs)) for s in SECS}
    out["phi"] = phis
    phi = phis["full_span"]

    P0 = {s: panel.year_sum("poss", s, REF) for s in SECS}
    Pp = {s: sum(panel.year_sum("poss", s, y) for y in POOL) for s in SECS}
    CA = panel.C_flow_pooled("A", REF, POOL, 4, 0)
    CB = panel.C_flow_pooled("B", REF, POOL, 4, 0)
    rho = CA / CB
    out["point"] = {"C_A": _f(CA), "C_B": _f(CB), "rho": _f(rho)}

    def _ci(point, var):
        se = float(np.sqrt(var))
        return [_f(point * np.exp(-1.96 * se)), _f(point * np.exp(1.96 * se))], _f(se)

    qp = {}
    ci_a, se_a = _ci(CA, phi["A"] * (1 / P0["A"] + 1 / Pp["A"]))
    ci_b, se_b = _ci(CB, phi["B"] * (1 / P0["B"] + 1 / Pp["B"]))
    ci_r, se_r = _ci(rho, sum(phi[s] * (1 / P0[s] + 1 / Pp[s]) for s in SECS))
    qp = {"C_A": {"ci": ci_a, "se_log": se_a, "bound_ratio": _f(ci_a[1] / ci_a[0])},
          "C_B": {"ci": ci_b, "se_log": se_b, "bound_ratio": _f(ci_b[1] / ci_b[0])},
          "rho": {"ci": ci_r, "se_log": se_r, "bound_ratio": _f(ci_r[1] / ci_r[0])}}
    out["quasi_poisson"] = qp

    # seeded moving-block bootstrap, block 4, 5000 draws
    bs = _block_bootstrap(panel, rng, nboot=5000, block=4)
    out["bootstrap"] = bs

    def _covers(ci, x):
        return ci[0] <= x <= ci[1]

    over = False
    reasons = []
    for meth, d in (("quasi_poisson", qp), ("bootstrap", bs)):
        if _covers(d["rho"]["ci"], 1.00):
            over = True
            reasons.append(f"{meth}: rho interval covers 1.00")
        if _covers(d["C_B"]["ci"], CA):
            over = True
            reasons.append(f"{meth}: C_B interval covers the C_A point estimate")
        if _covers(d["C_A"]["ci"], 1.00):
            over = True
            reasons.append(f"{meth}: C_A interval covers 1.00")
        if d["C_B"]["bound_ratio"] > BOUND_RATIO_FLOOR:
            over = True
            reasons.append(f"{meth}: C_B bound ratio {d['C_B']['bound_ratio']} > 2.20")
    out["overturn_reasons"] = reasons
    surv = all((not _covers(d["rho"]["ci"], 1.00)) and d["C_A"]["ci"][0] >= 2.55
               and d["C_B"]["bound_ratio"] <= BOUND_RATIO_FLOOR
               for d in (qp, bs))
    weak = all(not _covers(d["rho"]["ci"], 1.00) for d in (qp, bs)) and \
        any(d["C_A"]["ci"][0] < 2.55 for d in (qp, bs))
    out["verdict"] = "OVERTURNED" if over else ("SURVIVES" if surv else
                                                ("WEAKENED" if weak else "WEAKENED"))
    return out


def _block_bootstrap(panel, rng, nboot=5000, block=4):
    """Moving-block bootstrap over quarters within segment, recomputing the
    pooled factors. Blocks of 4 quarters drawn with replacement inside the
    baseline period and inside the pooled comparison period."""
    per = {"base": [f"{REF}Q{n}" for n in (1, 2, 3, 4)],
           "pool": [f"{y}Q{n}" for y in POOL for n in (1, 2, 3, 4)]}
    idx = {k: np.array([panel.qi[q] for q in v]) for k, v in per.items()}
    draws = {"C_A": [], "C_B": [], "rho": []}
    for _ in range(nboot):
        vals = {}
        for s in SECS:
            tot = {}
            for k, ii in idx.items():
                n = len(ii)
                nb = max(int(np.ceil(n / block)), 1)
                starts = rng.integers(0, max(n - block + 1, 1), nb)
                sel = np.concatenate([ii[st:st + block] for st in starts])[:n]
                tot[k] = (panel.sec("poss", s)[sel].sum(),
                          panel.sec("inflow", s)[sel].sum())
            vals[s] = ((tot["base"][0] / tot["base"][1])
                       / (tot["pool"][0] / tot["pool"][1]))
        draws["C_A"].append(vals["A"])
        draws["C_B"].append(vals["B"])
        draws["rho"].append(vals["A"] / vals["B"])
    res = {}
    for k, v in draws.items():
        v = np.asarray(v, float)
        lo, hi = np.percentile(v, [2.5, 97.5])
        res[k] = {"ci": [_f(lo), _f(hi)], "bound_ratio": _f(hi / lo)}
    return res


# ============================================================ V2-A4
def a4(panel, note_text):
    out = {"attack": "V2-A4", "note_2025Q2": note_text}
    excess, detail = {}, {}
    for s in SECS:
        p = panel.sec("poss", s)
        obs = float(p[panel.qi["2025Q2"]])
        base_q = [f"2025Q{n}" for n in (1, 3, 4)] + [f"2024Q{n}" for n in (1, 2, 3, 4)]
        b1 = float(np.median([p[panel.qi[q]] for q in base_q]))
        p24 = panel.year_sum("poss", s, 2024)
        p25 = panel.year_sum("poss", s, 2025)
        exq2_24 = p24 - float(p[panel.qi["2024Q2"]])
        exq2_25 = p25 - obs
        g = exq2_25 / exq2_24 if exq2_24 > 0 else np.nan
        b2 = float(p[panel.qi["2024Q2"]]) * g
        e = max(obs - b1, obs - b2, 0.0)
        excess[s] = e
        detail[s] = {"observed_2025Q2": _f(obs), "median_baseline": _f(b1),
                     "same_quarter_growth_baseline": _f(b2),
                     "growth_ex_Q2": _f(g), "excess_bound": _f(e),
                     "P_2023Q2": _f(float(p[panel.qi["2023Q2"]])),
                     "P_2024Q2": _f(float(p[panel.qi["2024Q2"]]))}
    out["excess"] = detail

    adj = _adjusted_panel(panel, excess)
    stats = {}
    for lab, pn, terminal, pool in (("as_published", panel, 2025, POOL),
                                    ("excess_reversed", adj, 2025, POOL),
                                    ("drop_2025", panel, 2024, (2023, 2024))):
        stats[lab] = {
            "C_A_terminal": _f(pn.C_flow("A", REF, terminal, 4, 0)),
            "C_B_terminal": _f(pn.C_flow("B", REF, terminal, 4, 0)),
            "C_A_pooled": _f(pn.C_flow_pooled("A", REF, pool, 4, 0)),
            "C_B_pooled": _f(pn.C_flow_pooled("B", REF, pool, 4, 0)),
            "rho_pooled": _f(pn.rho_pooled(REF, pool, 4, 0)),
            "terminal_year": terminal}
    out["statistics"] = stats

    base = stats["as_published"]
    moves = {}
    for lab in ("excess_reversed", "drop_2025"):
        moves[lab] = {k: _f(100 * (stats[lab][k] / base[k] - 1))
                      for k in ("C_A_terminal", "C_B_terminal", "C_A_pooled",
                                "C_B_pooled", "rho_pooled")}
    out["pct_moves"] = moves

    v = "SURVIVES"
    reasons = []
    for lab in ("excess_reversed", "drop_2025"):
        s = stats[lab]
        if not (0.85 <= s["C_B_pooled"] <= 1.10):
            v = "OVERTURNED"
            reasons.append(f"{lab}: pooled C_B {s['C_B_pooled']} outside [0.85,1.10]")
        if s["C_A_terminal"] < 1.50:
            v = "OVERTURNED"
            reasons.append(f"{lab}: regulated terminal factor {s['C_A_terminal']} < 1.50")
        if s["rho_pooled"] < 2.00:
            v = "OVERTURNED"
            reasons.append(f"{lab}: rho pooled {s['rho_pooled']} < 2.00")
    if v != "OVERTURNED":
        weak = []
        for lab in ("excess_reversed", "drop_2025"):
            if stats[lab]["C_A_terminal"] < 2.55:
                weak.append(f"{lab}: regulated terminal floor below 2.55")
            for k in ("C_A_pooled", "C_B_pooled", "rho_pooled"):
                if abs(moves[lab][k]) >= 10:
                    weak.append(f"{lab}: {k} moves {moves[lab][k]} per cent")
        if weak:
            v = "WEAKENED"
            reasons = weak
        else:
            big = [f"{lab}:{k}" for lab in moves for k in moves[lab]
                   if abs(moves[lab][k]) >= 5]
            if big:
                v = "WEAKENED"
                reasons = ["moves of 5 per cent or more: " + ", ".join(big)]
    out["reasons"] = reasons
    out["verdict"] = v
    return out


def _adjusted_panel(panel, excess):
    from uk16v2 import Panel
    poss = {s: panel.poss[s].copy() for s in SECS}
    stock = {s: panel.stock[s].copy() for s in SECS}
    i = panel.qi["2025Q2"]
    for s in SECS:
        poss[s][i] -= excess[s]
        stock[s][i] += excess[s]
    return Panel(panel.q, poss, stock, panel.inflow, panel.loans)


# ============================================================ V2-A5
def a5(panel, D_all, conduct_q, rng, nrep=1000):
    out = {"attack": "V2-A5", "conduct_quarters": sorted(conduct_q)}
    rA = panel.sec("poss", "A") / panel.sec("stock", "A")
    rB = panel.sec("poss", "B") / panel.sec("stock", "B")
    with np.errstate(divide="ignore", invalid="ignore"):
        g = np.log(rA / rB)
    d = np.diff(g)
    dq = panel.q[1:]
    finite = np.isfinite(d)
    obs_max = float(np.max(np.abs(d[finite])))
    out["observed_max_abs_step"] = _f(obs_max)

    sigma = 1.4826 * float(np.median(np.abs(d[finite] - np.median(d[finite]))))
    out["null_step_sigma_mad"] = _f(sigma)

    cand = sorted((set(D_all) | set(conduct_q) | {"2016Q1", "2016Q2"})
                  & set(dq))
    out["candidate_quarters"] = cand
    floor = None
    rec_by_delta = {}
    for delta in [round(0.1 * k, 1) for k in range(1, 11)]:
        recs = []
        for q in cand:
            j = dq.index(q)
            noise = rng.normal(0.0, sigma, size=(nrep, len(dq)))
            noise[:, j] += delta
            hit = (np.argmax(np.abs(noise), axis=1) == j).mean()
            recs.append(hit)
        rec_by_delta[delta] = {"mean": _f(float(np.mean(recs))),
                               "min": _f(float(np.min(recs)))}
        if floor is None and np.mean(recs) >= 0.80:
            floor = delta
    out["recovery_by_delta"] = rec_by_delta
    out["detection_floor"] = floor
    if floor is None or floor > obs_max:
        out["verdict"] = "UNDERPOWERED"
        out["reason"] = ("smallest recoverable shift "
                         f"{floor} exceeds the observed maximum step {_f(obs_max)}")
        return out

    order = sorted([(i, q) for i, q in enumerate(dq) if finite[i]],
                   key=lambda t: (-abs(d[t[0]]), t[0]))
    top3 = [(q, _f(float(d[i]))) for i, q in order[:3]]
    out["top3_steps"] = top3
    out["largest_step_quarter"] = order[0][1]
    out["largest_step"] = _f(float(d[order[0][0]]))
    cq = [q for q in conduct_q if q in dq]
    cvals = [abs(float(d[dq.index(q)])) for q in cq if finite[dq.index(q)]]
    cmax = max(cvals) if cvals else 0.0
    out["largest_conduct_step"] = _f(float(cmax))
    out["conduct_step_detail"] = {q: _f(float(d[dq.index(q)])) for q in cq}
    ratio = (abs(d[order[0][0]]) / cmax) if cmax > 0 else float("inf")
    out["largest_over_conduct"] = _f(ratio)

    top3q = [q for q, _ in top3]
    if out["largest_step_quarter"] in ("2016Q1", "2016Q2") and ratio >= 1.50:
        v = "OVERTURNED"
    elif any(q in ("2016Q1", "2016Q2") for q in top3q):
        v = "WEAKENED"
    elif (not any(q in set(D_all) for q in top3q)) and out["largest_step_quarter"] in cq:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    out["verdict"] = v
    return out


def _f(x):
    if x is None:
        return None
    x = float(x)
    if not np.isfinite(x):
        return None if np.isnan(x) else (1e30 if x > 0 else -1e30)
    return round(x, 6)
