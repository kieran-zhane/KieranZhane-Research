"""Round 4 re-registered attacks: M9, M10, M11, M19, M20, M22, M23, M25, M29b.

ATTACK-REGISTER-MEASUREMENT.md section R4.2. Every construction below is
derived numerically here rather than hand listed, and every constant the
register fixes (0.35, 19 of 21, 2.20, 1.20, 5 per cent, 0.20) is read from the
register and never recomputed.

R4.1.1 is implemented throughout: each attack returns `fired` and
`fired_values`, the identifiers and values of every registered condition that
held, and OVERTURNED governs when an OVERTURNED and a WEAKENED condition both
hold.
"""

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats as st

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(CODE / "v2r3"))
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import r2common as R                                             # noqa: E402
import meascore as M                                             # noqa: E402
import panels as P                                               # noqa: E402
import syn as S                                                  # noqa: E402
import atk_a as A                                                # noqa: E402
import atk_b as Bk                                               # noqa: E402
import build as B                                                # noqa: E402

OVER, WEAK, SURV = "OVERTURNED", "WEAKENED", "SURVIVES"
SEED = 0
SEEDS = list(range(21))
YEARS = [2009, 2015, 2018, 2025]
K_MLAR = 16.0 / 13.0
PHI_REG = 280.05281


def res(v, fired=None, **d):
    d["verdict"] = v
    d["fired"] = fired or []
    return d


def registered_span(pan):
    """The whole-span dispersion window the register fixes.

    2009Q1 to 2025Q4, YEARS[0] to YEARS[-1], 68 quarters. Intersected with
    the panel's common quarters so a panel that starts late or ends early is
    not padded. This is NOT M.common_quarters(pan), which runs to whatever
    the publisher has released and on the real panel reaches 2026Q1, giving
    69 quarters and an unregistered window.
    """
    return [q for q in M.qlabels(YEARS[0], YEARS[-1])
            if q in M.common_quarters(pan)]


# ====================================================================
#  constructions, all solved numerically and printed
# ====================================================================
_CAL = {}


def _noiseless(**kw):
    fr, _ = S.core("cal", noise="none", **kw)
    pan = S.to_panel(fr)
    bl = M.books_of(pan)
    c = M.cells_for(pan, YEARS, "mean4Q")
    rp = M.rho_of(c, bl, 2009, 2015)
    rq = M.rho_of(c, bl, 2018, 2025)
    return {"rho_pre": rp, "rho_post": rq,
            "rho_stable": float(np.exp(K_MLAR * (np.log(rp) + np.log(rq)))),
            "rho_full": M.rho_of(c, bl, 2009, 2025),
            "rho_bridge": M.rho_of(c, bl, 2015, 2018),
            "min_P": min(v["P"] for v in c.values()),
            "min_A": min(v["A"] for v in c.values()),
            "sum_inv": float(np.sum([1.0 / v["P"] for v in c.values()]))}


def calibrate():
    """Every free construction parameter of R4.2, solved by bisection."""
    if _CAL:
        return _CAL
    # SYN-B-FAR: r_fall giving a noiseless rho_stable of exactly 5.00
    lo, hi = 3.0, 20.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if _noiseless(r_fall=mid)["rho_stable"] < 5.0:
            lo = mid
        else:
            hi = mid
    rf = 0.5 * (lo + hi)
    # common scale so every adjudicating possession cell exceeds 1,000
    lo, hi = 0.5, 20.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if _noiseless(r_fall=rf, stock_scale=mid)["min_P"] < 1000.0:
            lo = mid
        else:
            hi = mid
    ss_min = 0.5 * (lo + hi)
    ss = 2.0 if 2.0 > ss_min else float(np.ceil(ss_min * 10) / 10)
    # SYN-C2: non-regulated core giving a noiseless minimum cell of 10
    lo, hi = 50.0, 1200.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if _noiseless(r_fall=3.0, n_core_a0=mid)["min_P"] < 10.0:
            lo = mid
        else:
            hi = mid
    nc2 = 0.5 * (lo + hi)
    # SYN-A-13.7: second-charge stock giving a 13.7 per cent implied share
    lo, hi = 1_000.0, 400_000.0
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if _share137(mid)[0] < 0.137:
            lo = mid
        else:
            hi = mid
    sc137 = 0.5 * (lo + hi)
    # M9 CONTROL-FALSE: common scale putting MDS80 at the middle of [0.45,0.75]
    tgt = 0.60 / M.MDE_Z
    lo, hi = 0.001, 1.0                       # pre-specified bracket
    for _ in range(60):
        mid = float(np.sqrt(lo * hi))
        if _m9_se(mid) > tgt:
            lo = mid
        else:
            hi = mid
    ss9 = float(np.sqrt(lo * hi))
    # M23 panels: within-year amplitude giving an estimated dispersion of 280
    lo, hi = 0.05, 1.5
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if _amp_phi(mid) < 280.0:
            lo = mid
        else:
            hi = mid
    amp = 0.5 * (lo + hi)
    _CAL.update({
        "SYN_B_FAR_r_fall": rf,
        "SYN_B_FAR_noiseless": _noiseless(r_fall=rf, stock_scale=ss),
        "SYN_B_FAR_stock_scale": ss,
        "SYN_B_FAR_min_scale_for_1000": ss_min,
        "SYN_C2_n_core_a0": nc2,
        "SYN_C2_noiseless_min_cell": _noiseless(r_fall=3.0,
                                                n_core_a0=nc2)["min_P"],
        "SYN_A_137_sc_a0": sc137,
        "SYN_A_137_share": _share137(sc137)[0],
        "SYN_A_137_moved_population": _share137(sc137)[1],
        "M9_control_false_scale": ss9,
        "M9_control_false_se": _m9_se(ss9),
        "M9_control_false_MDS80": M.MDE_Z * _m9_se(ss9),
        "M23_amplitude": amp, "M23_phi_at_amplitude": _amp_phi(amp),
        "M23_cell_count": 5000.0})
    return _CAL


def _share137(sc):
    fr, _ = S.core("a137", r_fall=1.0, sc_a0=sc, noise="none")
    pan = S.to_panel(fr)
    idx = list(pan["regulated"].index)
    i = idx.index(S.MOVE_Q)
    v = float(pan["regulated"].loc[S.MOVE_Q, "den"])
    m = float(pan["regulated"].loc[idx[i - 4:i], "den"].mean())
    return (v - m) / v, v - m


def _m9_se(scale, seed=SEED, date="2014Q2"):
    pan = S.to_panel(S.core("m9cf", r_fall=3.0, stock_scale=scale,
                            seed=seed)[0])
    bs = sorted(set(["2016Q2", "2020Q1", date]), key=M.qidx)
    return M.level_shift(pan, bs, date)["difference_se"]


def _amp_phi(amp):
    pan = alt_panel(1.60, 2.20, 1.60, 5000.0, amp, seed=SEED)
    r = M.run_procedure(pan, CH_ALT, do_break_search=False)
    return r["phi"]["used"]


# ------------------------------------------------------------ builders
def syn_b_far(seed=SEED, noise="poisson", nb_phi=None, scale_down=1.0):
    c = calibrate()
    return S.to_panel(S.core(
        "SYN-B-FAR", r_fall=c["SYN_B_FAR_r_fall"],
        stock_scale=c["SYN_B_FAR_stock_scale"] * scale_down, seed=seed,
        noise=noise, nb_phi=nb_phi)[0])


def syn_b_far_thin(seed=SEED):
    """SYN-B-FAR-THIN: the truth held at 5.00, the precision removed."""
    c = calibrate()
    if "SYN_B_FAR_THIN_scale_down" not in c:
        sc, se = 1.0, None
        while sc > 1e-6:
            r = M.run_procedure(syn_b_far(seed=SEED, scale_down=sc),
                                dict(S.SYN_CHRONOLOGY), do_break_search=False)
            V = r["variants"][r["decision"]["primary_variant"]]
            se = V.get("se_ln_rho_stable")
            if se is not None and se > 0.30:
                break
            sc *= 0.9
        c["SYN_B_FAR_THIN_scale_down"] = sc
        c["SYN_B_FAR_THIN_seed0_SE"] = se
        c["SYN_B_FAR_THIN_seed0_min_cell"] = V.get("min_cell_P")
    return syn_b_far(seed=seed, scale_down=c["SYN_B_FAR_THIN_scale_down"])


def syn_c1(seed=SEED):
    """SYN-C1 reparameterised: SYN-B-FAR on SYN-NB(60), no thinning."""
    return syn_b_far(seed=seed, noise="nb", nb_phi=60.0)


def syn_c2(seed=SEED):
    c = calibrate()
    return S.to_panel(S.core("SYN-C2", r_fall=3.0,
                             n_core_a0=c["SYN_C2_n_core_a0"], seed=seed)[0])


def syn_a_137(seed=SEED):
    c = calibrate()
    return S.to_panel(S.core("SYN-A-13.7", r_fall=1.0,
                             sc_a0=c["SYN_A_137_sc_a0"], seed=seed)[0])


CH_ALT = {"moves": [{"quarter": "2016Q2", "moves_window": True,
                     "event": "the window-moving change"}],
          "integrity_candidates": [],
          "excluded_endpoint_years": [2016, 2017],
          "buffer_quarters": 6, "break_set": ["2016Q2"]}


def alt_panel(rho_pre, rho_bridge, rho_post, C, amp, seed=SEED, i0=0.02,
              y0=2009, y1=2025):
    """Segment contrasts fixed exactly; annual possession counts held flat so
    every adjudicating cell carries the same expected count and the realised
    segment contrasts are within a per cent of their targets; a within-year
    pattern that cancels exactly in annual totals and that the quarterly mean
    model cannot fit sets the estimated dispersion."""
    quarters = R.qlabels(y0, y1)
    g = {}
    for y in range(y0, y1 + 1):
        if y <= 2015:
            f = np.log(rho_pre) * (y - 2009) / 6.0
        elif y <= 2018:
            f = np.log(rho_pre) + np.log(rho_bridge) * (y - 2015) / 3.0
        else:
            f = (np.log(rho_pre) + np.log(rho_bridge)
                 + np.log(rho_post) * (y - 2018) / 7.0)
        g[y] = float(np.exp(-f))
    rng = np.random.default_rng(seed)
    out = {}
    for bk in ("regulated", "non_regulated"):
        A_, mu = [], []
        for q in quarters:
            y = int(q[:4])
            gm = g[y] if bk == "regulated" else 1.0
            A_.append(C / (i0 * gm))
            s = 1.0 + amp * (1.0 if int(q[-1]) % 2 == 1 else -1.0) \
                * (1.0 if y % 2 == 0 else -1.0)
            mu.append(C * s / 4.0)
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = rng.poisson(np.maximum(mu, 0.0)).astype(float)
        f_["den"] = np.array(A_, float)
        out[bk] = f_
    return out


def syn_withhold(seed=SEED):
    c = calibrate()
    return alt_panel(1.60, 2.20, 1.60, c["M23_cell_count"], c["M23_amplitude"],
                     seed=seed)


def m23_control_false_panel(seed=SEED):
    c = calibrate()
    return alt_panel(1.30, 5.70 / (1.30 * 1.30), 1.30, c["M23_cell_count"],
                     c["M23_amplitude"], seed=seed)


def syn_denom(seed=SEED, A_mean=460.0, P_mean=400.0):
    """SYN-DENOM: the denominator floor fails while the width floor passes."""
    quarters = R.qlabels(2009, 2025)
    rng = np.random.default_rng(seed)
    out = {}
    for bk in ("regulated", "non_regulated"):
        f_ = pd.DataFrame(index=pd.Index(quarters, name="quarter"))
        f_["num"] = rng.poisson(np.full(len(quarters),
                                        P_mean / 4.0)).astype(float)
        f_["den"] = np.full(len(quarters), A_mean)
        out[bk] = f_
    return out


# ====================================================================
#  M9. C9 restated to a power claim. Attack unchanged, R4.1.1 added.
# ====================================================================
def m9(case):
    out = A.m9(case)
    fired = []
    for d, o in out["per_date"].items():
        if o["MDS80"] > M.LEVEL_SHIFT_TRIGGER:
            fired.append({"condition": "OVERTURNED: MDS80 > 0.35",
                          "date": d, "value": o["MDS80"]})
    for d, o in out["per_date"].items():
        if o["abs_interval_contains_trigger"]:
            fired.append({"condition": "WEAKENED: 95 per cent interval on the "
                                       "absolute difference contains 0.35",
                          "date": d, "value": o["abs_ci95"]})
    out["fired"] = fired
    out["verdict_precedence"] = "R4.1.1: OVERTURNED governs"
    return out


# ====================================================================
#  M10. R4.1.3 target-relative conditions; WEAKENED confined to the four
#  cells at the realised date.
# ====================================================================
def _m10_cells(pan, dates):
    bl = M.books_of(pan)
    cells = {}
    for q in dates:
        idx = list(pan[bl[0]].index)
        if q not in idx:
            continue
        i = idx.index(q)
        if i < 4:
            continue
        for conv in ("stock", "mean4Q_stock"):
            for bn, prev in (("mean_prev_4Q", idx[i - 4:i]),
                             ("prev_Q", idx[i - 1:i])):
                rec = {}
                for b in bl:
                    v = (float(pan[b].loc[q, "den"]) if conv == "stock"
                         else float(pan[b].loc[idx[max(0, i - 3):i + 1],
                                               "den"].mean()))
                    m_ = float(pan[b].loc[prev, "den"].mean())
                    rec[b] = {"level": M.rnd(v, 3), "baseline": M.rnd(m_, 3),
                              "change": M.rnd(v - m_, 3),
                              "pct": M.rnd(100.0 * (v - m_) / m_, 4)
                              if m_ else None,
                              "share_of_level": M.rnd((v - m_) / v, 6)
                              if v else None}
                cells[f"{q}|{conv}|{bn}"] = rec
    return cells


def m10(case):
    pan = case["panel"]
    bl = M.books_of(pan)
    cells = _m10_cells(pan, case["dates"])
    tgt = float(case["target_gain"])
    reg = f"{case['realised_date']}|stock|mean_prev_4Q"
    gain = cells[reg][bl[0]]["change"]
    rel = abs(gain - tgt) / abs(tgt)
    doc = f"{case['documented_date']}|stock|mean_prev_4Q"
    gain_doc = cells[doc][bl[0]]["change"] if doc in cells else None
    floor = (5000.0 / 20414.5) * tgt
    largest = max([k for k in cells if k.endswith("|stock|mean_prev_4Q")],
                  key=lambda k: abs(cells[k][bl[0]]["change"]))
    opposite = (np.sign(cells[largest][bl[0]]["change"])
                != np.sign(cells[largest][bl[1]]["change"]))
    four = {k: v[bl[0]]["share_of_level"] for k, v in cells.items()
            if k.startswith(case["realised_date"] + "|")}
    outside = {k: v for k, v in four.items()
               if v is None or not (0.10 <= v <= 0.18)}
    other = {k: v[bl[0]]["share_of_level"] for k, v in cells.items()
             if not k.startswith(case["realised_date"] + "|")}
    fired = []
    if rel > 0.01:
        fired.append({"condition": "OVERTURNED: gain at the realised date "
                                   "differs from target_gain by > 1 per cent",
                      "value": M.rnd(rel, 8)})
    if gain_doc is not None and gain_doc < floor:
        fired.append({"condition": "OVERTURNED: gain at the documented date "
                                   "below 0.244923 x target_gain",
                      "value": gain_doc, "threshold": M.rnd(floor, 4)})
    if not opposite:
        fired.append({"condition": "OVERTURNED: changes not of opposite sign "
                                   "at the largest cell", "value": largest})
    if outside:
        fired.append({"condition": "WEAKENED: implied share outside 10 to 18 "
                                   "per cent in a cell at the realised date",
                      "value": outside})
    v = OVER if any(f["condition"].startswith("OVERTURNED") for f in fired) \
        else (WEAK if fired else SURV)
    return res(v, fired=fired, cells=cells, registered_cell=reg,
               target_gain=M.rnd(tgt, 4), registered_gain=gain,
               relative_difference=M.rnd(rel, 8),
               gain_at_documented_date=gain_doc,
               documented_date_floor=M.rnd(floor, 4),
               largest_cell=largest, opposite_signs_at_largest=bool(opposite),
               four_cells_at_realised_date=four,
               cells_at_other_dates_not_read=other)


def m10_emptiness_sweep(n=400):
    """Is the cell {all four shares inside 10 to 18 per cent} occupiable at
    ANY size of the moved segment? Swept programmatically, not asserted."""
    rows, ok = [], []
    for sc in np.geomspace(2_000.0, 600_000.0, n):
        pan = S.to_panel(S.core("sweep", r_fall=1.0, sc_a0=float(sc),
                                noise="none")[0])
        cl = _m10_cells(pan, [S.MOVE_Q])
        sh = {k: v["regulated"]["share_of_level"] for k, v in cl.items()}
        inside = all(s is not None and 0.10 <= s <= 0.18 for s in sh.values())
        rows.append({"sc_a0": M.rnd(float(sc), 2),
                     "shares": {k.split("|", 1)[1]: s for k, s in sh.items()},
                     "all_four_inside": bool(inside)})
        if inside:
            ok.append(rows[-1])
    above = [r for r in rows
             if all(s is not None and s >= 0.10 for s in r["shares"].values())]
    below = [r for r in rows
             if all(s is not None and s <= 0.18 for s in r["shares"].values())]
    lo_a = min([r["sc_a0"] for r in above]) if above else None
    hi_b = max([r["sc_a0"] for r in below]) if below else None
    return {"n_sizes_swept": len(rows), "n_with_all_four_inside": len(ok),
            "sizes_with_all_four_inside": ok[:5],
            "smallest_size_with_every_share_at_least_0p10": M.rnd(lo_a, 2),
            "largest_size_with_every_share_at_most_0p18": M.rnd(hi_b, 2),
            "n_sizes_with_every_share_at_least_0p10": len(above),
            "n_sizes_with_every_share_at_most_0p18": len(below),
            "the_two_size_sets_are_disjoint": bool(
                lo_a is not None and hi_b is not None and lo_a > hi_b),
            "reading": "no moved-segment size satisfies the WEAKENED "
                       "condition's band at all four cells: every size large "
                       "enough to lift the four-quarter-mean cells to 0.10 is "
                       "already too large for the quarter-stock cells to stay "
                       "below 0.18",
            "sweep": rows[::20]}


# ====================================================================
#  M11. One pre-specified test at a rule-selected dispersion.
# ====================================================================
def m11(case):
    pan = case["panel"]
    bl = M.books_of(pan)
    pre_end, post_base = case["bridge"]
    bq = [q for q in M.qlabels(pre_end + 1, post_base - 1)
          if q in M.common_quarters(pan)]
    X = M.design(bq, [False] * len(bq), "quarterly", "included", "linear")
    df_book = len(bq) - X.shape[1]
    cb = M.phi_cell({b: pan[b].loc[bq] for b in bl}, bq, [], "quarterly",
                    "included", "linear", "max_over_books")
    span = registered_span(pan)
    cs = M.phi_cell({b: pan[b].loc[span] for b in bl}, span, [], "quarterly",
                    "included", "linear", "max_over_books")
    phis = {"registered": case["phi_registered"],
            "phi_bridge": max(1.0, cb["phi"]) if (cb["phi"] and df_book >= 4)
            else None,
            "phi_span": max(1.0, cs["phi"]) if cs["phi"] else None}
    governing = "phi_bridge" if df_book >= 4 else "phi_span"
    c = M.cells_for(pan, [pre_end, post_base], "mean4Q")
    rb = M.rho_of(c, bl, pre_end, post_base)
    si = float(np.sum([1.0 / c[f"{b}|{y}"]["P"] for b in bl
                       for y in (pre_end, post_base)]))
    out = {}
    for nm, ph in phis.items():
        if ph is None:
            out[nm] = None
            continue
        se = float(np.sqrt(ph * si))
        lo, hi = rb * np.exp(-1.96 * se), rb * np.exp(1.96 * se)
        out[nm] = {"phi": M.rnd(ph, 5), "se": M.rnd(se, 6),
                   "ci95": [M.rnd(lo), M.rnd(hi)],
                   "excludes_one": bool(lo > 1.0 or hi < 1.0),
                   "lower_bound": M.rnd(lo)}
    G = out[governing]
    fired = []
    if G["excludes_one"]:
        fired.append({"condition": "OVERTURNED: the governing interval "
                                   "excludes 1.00", "value": G["ci95"]})
    elif G["lower_bound"] > 0.90:
        fired.append({"condition": "WEAKENED: governing interval includes "
                                   "1.00 with a lower bound above 0.90",
                      "value": G["lower_bound"]})
    v = OVER if G["excludes_one"] else (WEAK if G["lower_bound"] > 0.90
                                        else SURV)
    return res(v, fired=fired, rho_bridge=M.rnd(rb),
               bridge_quarters=len(bq), bridge_residual_df_per_book=df_book,
               selection_rule="df per book >= 4 selects phi_bridge, else "
                              "phi_span",
               governing_dispersion=governing, sum_inverse_P_bridge=M.rnd(si, 9),
               phi_span_window=f"{span[0]} to {span[-1]}",
               phi_span_n_quarters=len(span),
               by_dispersion=out, covers_one=bool(not G["excludes_one"]))


# ====================================================================
#  M19, M20. Constructions replaced, thresholds untouched.
# ====================================================================
def _sweep(builder, chron=None, seeds=SEEDS):
    ch = chron or dict(S.SYN_CHRONOLOGY)
    rows = []
    for s in seeds:
        pan = builder(s)
        r = M.run_procedure(pan, ch, label=f"seed{s}", do_break_search=False)
        prim = r["decision"]["primary_variant"]
        V = r.get("variants", {}).get(prim, {})
        rows.append({"seed": s, "verdict": r["verdict"],
                     "rho_full": V.get("rho_full"),
                     "rho_stable": V.get("rho_stable"), "LB": V.get("LB"),
                     "SE": V.get("se_ln_rho_stable"),
                     "min_P": V.get("min_cell_P"), "min_A": V.get("min_cell_A"),
                     "min_segment_rho": V.get("min_segment_rho"),
                     "phi": r.get("phi", {}).get("used"),
                     "failing_floors": V.get("failing_floors")})
    return rows


def m19(case):
    rows = case["rows"]
    n = sum(1 for r in rows if r["verdict"] == M.SURVIVES)
    aud = case.get("audit")
    fired = []
    if n < 19:
        fired.append({"condition": "OVERTURNED: SURVIVES at fewer than 19 of "
                                   "21 seeds", "value": n})
    if aud is not None and aud["rho_stable_rel_diff_pct"] > 1.0:
        fired.append({"condition": "OVERTURNED: noiseless rho_stable differs "
                                   "from the target by > 1 per cent",
                      "value": aud["rho_stable_rel_diff_pct"]})
    if n in (19, 20):
        fired.append({"condition": "WEAKENED: SURVIVES at 19 or 20 of 21",
                      "value": n})
    v = OVER if any(f["condition"].startswith("OVERTURNED") for f in fired) \
        else (WEAK if fired else SURV)
    return res(v, fired=fired, n_seeds=len(rows), n_SURVIVES=n, per_seed=rows,
               noiseless_audit=aud,
               proportion_LB_clears_2p20=M.rnd(
                   sum(1 for r in rows if (r["LB"] or 0) >= 2.20)
                   / max(len(rows), 1), 4))


def m20(case):
    r1, r2 = case["rows_c1"], case["rows_c2"]

    def floors_of(row):
        s = set()
        for f in row["failing_floors"] or []:
            s.add(f.split(" floor")[0])
        return s
    c1_exact = sum(1 for r in r1 if floors_of(r) == {"width"})
    c1_event = sum(1 for r in r1 if "event" in floors_of(r))
    c2_event = sum(1 for r in r2 if "event" in floors_of(r))
    bad = [r["seed"] for r in r1 + r2
           if r["verdict"] in (M.SURVIVES, M.WEAKENED)]
    fired = []
    if bad:
        fired.append({"condition": "OVERTURNED: a control returns SURVIVES or "
                                   "WEAKENED at some seed", "value": bad})
    if c1_event > 2:
        fired.append({"condition": "OVERTURNED: C1 shows the event floor at "
                                   "more than 2 of 21 seeds", "value": c1_event})
    if c2_event < 19:
        fired.append({"condition": "OVERTURNED: C2 shows the event floor at "
                                   "fewer than 19 of 21 seeds",
                      "value": c2_event})
    v = OVER if fired else SURV
    return res(v, fired=fired, n_seeds=len(r1),
               C1_failing_floors_exactly_width=c1_exact,
               C1_seeds_with_event_floor=c1_event,
               C2_seeds_with_event_floor=c2_event,
               seeds_returning_SURVIVES_or_WEAKENED=bad,
               per_seed_C1=r1, per_seed_C2=r2)


# ====================================================================
#  M22. Bound-ratio limb only, binary.
# ====================================================================
def four_ses(pan, k, phi_reg, nrep=2000):
    ph_a, _ = A.annual_phi(pan, (2009, 2015), (2018, 2025))
    se_bs, _, _ = A.block_bootstrap_se(pan, (2009, 2015), (2018, 2025), k,
                                       n_rep=nrep)
    qs_pre = [q for q in M.qlabels(2009, 2015) if q in M.common_quarters(pan)]
    qs_post = [q for q in M.qlabels(2018, 2025) if q in M.common_quarters(pan)]
    g = M.phi_grid(pan, qs_pre, qs_post)
    c = M.cells_for(pan, YEARS, "mean4Q")
    si = float(np.sum([1.0 / v["P"] for v in c.values()]))
    return {"registered": k * float(np.sqrt(phi_reg * si)),
            "phi_annual": k * float(np.sqrt(ph_a * si)),
            "block_bootstrap": se_bs,
            "phi_min_grid": k * float(np.sqrt(max(1.0, g["min"]) * si))}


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
                   "contains_1p50_diagnostic_only": bool(lo <= 1.50 <= hi),
                   "contains_2p20_diagnostic_only": bool(lo <= 2.20 <= hi)}
    bad = {nm: o["bound_ratio"] for nm, o in out.items()
           if o and o["bound_ratio"] <= 2.20}
    fired = []
    if bad:
        fired.append({"condition": "OVERTURNED: bound ratio at or below 2.20 "
                                   "under a dispersion choice", "value": bad})
    return res(OVER if bad else SURV, fired=fired,
               rho_stable=case["rho_stable"], by_dispersion=out,
               no_WEAKENED_band_registered=True)


# ====================================================================
#  M23. Both controls rebuilt above the segment floor; R4.1.2 enforced.
# ====================================================================
def m23(case):
    out = {}
    for nm, ci in case["bridge_by_dispersion"].items():
        if ci is None:
            out[nm] = None
            continue
        ci_ = case["band_at_step_3"] == M.COLLAPSES
        cii = case["rho_full"] >= 2.20
        ciii = (case["rho_bridge"] >= 1.80 and ci[0] > 1.00)
        out[nm] = {"bridge_ci95": ci, "condition_i_band_COLLAPSES": ci_,
                   "condition_ii_rho_full_ge_2p20": cii,
                   "condition_iii_bridge": ciii,
                   "all_three": bool(ci_ and cii and ciii)}
    mseg = case["min_segment_rho"]
    three = [nm for nm, o in out.items() if o and o["all_three"]]
    fired = []
    if three:
        fired.append({"condition": "OVERTURNED: the three-part reclassification "
                                   "condition holds", "value": three})
    if mseg < 1.20:
        fired.append({"condition": "OVERTURNED: min(rho_pre, rho_post) < 1.20 "
                                   "(the segment floor)", "value": mseg})
    if (out.get("phi_bridge") and out["phi_bridge"]["condition_iii_bridge"]
            and out.get("registered")
            and not out["registered"]["condition_iii_bridge"]):
        fired.append({"condition": "WEAKENED: condition (iii) holds under "
                                   "phi_bridge but not under the registered "
                                   "dispersion", "value": True})
    v = OVER if (three or mseg < 1.20) else (WEAK if fired else SURV)
    return res(v, fired=fired, by_dispersion=out, min_segment_rho=mseg,
               rho_full=case["rho_full"], rho_bridge=case["rho_bridge"],
               band_at_step_3=case["band_at_step_3"],
               three_part_condition_fired=bool(three),
               segment_floor_fired=bool(mseg < 1.20))


def m23_case(pan, chron=None):
    ch = chron or dict(S.SYN_CHRONOLOGY)
    r = M.run_procedure(pan, ch, do_break_search=False)
    V = r["variants"][r["decision"]["primary_variant"]]
    bl = M.books_of(pan)
    pre_end, post_base = 2015, 2018
    bq = [q for q in M.qlabels(pre_end + 1, post_base - 1)
          if q in M.common_quarters(pan)]
    X = M.design(bq, [False] * len(bq), "quarterly", "included", "linear")
    df_book = len(bq) - X.shape[1]
    span = registered_span(pan)
    cs = M.phi_cell({b: pan[b].loc[span] for b in bl}, span, [], "quarterly",
                    "included", "linear", "max_over_books")
    c = M.cells_for(pan, [pre_end, post_base], "mean4Q")
    rb = M.rho_of(c, bl, pre_end, post_base)
    si = float(np.sum([1.0 / c[f"{b}|{y}"]["P"] for b in bl
                       for y in (pre_end, post_base)]))
    by = {"registered": V["rho_bridge_ci95"], "phi_bridge": None}
    if cs["phi"]:
        se = float(np.sqrt(max(1.0, cs["phi"]) * si))
        by["phi_span"] = [M.rnd(rb * np.exp(-1.96 * se)),
                          M.rnd(rb * np.exp(1.96 * se))]
    return {"bridge_by_dispersion": by, "band_at_step_3": V["band"],
            "rho_full": V["rho_full"], "rho_bridge": V["rho_bridge"],
            "min_segment_rho": V["min_segment_rho"],
            "procedure_verdict": r["verdict"], "phi": r["phi"]["used"],
            "bridge_residual_df_per_book": df_book,
            "phi_span": M.rnd(max(1.0, cs["phi"]), 5) if cs["phi"] else None,
            "phi_span_window": f"{span[0]} to {span[-1]}",
            "phi_span_n_quarters": len(span),
            "rho_pre": V["rho_pre"], "rho_post": V["rho_post"],
            "SE": V["se_ln_rho_stable"]}


# ====================================================================
#  M25. Vectorised scan and null; ladder search on the CONTROL-TRUE.
# ====================================================================
def _prep(quarters, cands, base_breaks, lags=4):
    qi = np.array([M.qidx(q) for q in quarters], float)
    t = qi - qi[0]
    prep = []
    for q in cands:
        brk = sorted(set(list(base_breaks) + [q]), key=M.qidx)
        X = np.column_stack([np.ones_like(t), t]
                            + [(qi >= M.qidx(b)).astype(float) for b in brk])
        j = 2 + brk.index(q)
        XtXi = np.linalg.pinv(X.T @ X)
        n, k = X.shape
        prep.append({"q": q, "X": X, "XtXi": XtXi, "P": XtXi @ X.T, "j": j,
                     "tc": float(st.t.ppf(0.975, max(n - k, 1))),
                     "scale": n / max(n - k, 1), "lags": lags})
    return prep


def _scan_batch(D, prep):
    """D is (n, B). Returns firing counts (B,) and max abs differences (B,)."""
    B_ = D.shape[1]
    counts = np.zeros(B_, int)
    diffs = np.zeros((len(prep), B_))
    for ci, p in enumerate(prep):
        X, j, lags = p["X"], p["j"], p["lags"]
        beta = p["P"] @ D
        E = D - X @ beta
        Xe = X[:, None, :] * E[:, :, None]
        Sm = np.einsum("nbi,nbj->bij", Xe, Xe)
        for L in range(1, lags + 1):
            w = 1.0 - L / (lags + 1.0)
            G = np.einsum("nbi,nbj->bij", Xe[L:], Xe[:-L])
            Sm = Sm + w * (G + np.transpose(G, (0, 2, 1)))
        V = np.einsum("ik,bkl,lm->bim", p["XtXi"], Sm, p["XtXi"]) * p["scale"]
        se = np.sqrt(np.maximum(V[:, j, j], 0.0))
        d = beta[j]
        lo, hi = d - p["tc"] * se, d + p["tc"] * se
        counts += ((np.abs(d) > M.LEVEL_SHIFT_TRIGGER)
                   & ((lo > 0) | (hi < 0))).astype(int)
        diffs[ci] = d
    return counts, np.max(np.abs(diffs), axis=0), diffs


def _series(pan):
    bl = M.books_of(pan)
    qs = [q for q in M.common_quarters(pan)
          if all(np.isfinite(pan[b].loc[q, "num"])
                 and np.isfinite(pan[b].loc[q, "den"])
                 and pan[b].loc[q, "num"] > 0 for b in bl)]
    yR = np.log(pan[bl[0]].loc[qs, "num"].values.astype(float)
                / pan[bl[0]].loc[qs, "den"].values.astype(float))
    yN = np.log(pan[bl[1]].loc[qs, "num"].values.astype(float)
                / pan[bl[1]].loc[qs, "den"].values.astype(float))
    return qs, yR, yN


def _null(qs, yR, yN, prep, mean_breaks, n_rep, block=4, seed=0):
    qi = np.array([M.qidx(q) for q in qs], float)
    t = qi - qi[0]
    Xm = np.column_stack([np.ones_like(t), t]
                         + [(qi >= M.qidx(b)).astype(float)
                            for b in mean_breaks])
    bR, _, eR = Bk._fit(Xm, yR)
    bN, _, eN = Bk._fit(Xm, yN)
    fD = Xm @ bR - Xm @ bN
    eD = eR - eN
    n = len(qs)
    nb = int(np.ceil(n / block))
    starts = np.arange(0, n - block + 1)
    rng = np.random.default_rng(seed)
    D = np.empty((n, n_rep))
    for r in range(n_rep):
        s = rng.choice(starts, nb)
        idx = np.concatenate([np.arange(a, a + block) for a in s])[:n]
        D[:, r] = fD + eD[idx]
    counts, maxes, _ = _scan_batch(D, prep)
    return {"p50": float(np.percentile(counts, 50)),
            "p95": float(np.percentile(counts, 95)),
            "p99": float(np.percentile(counts, 99)),
            "mean": M.rnd(float(counts.mean()), 4),
            "max_p50": M.rnd(float(np.percentile(maxes, 50)), 5),
            "max_p95": M.rnd(float(np.percentile(maxes, 95)), 5),
            "max_p99": M.rnd(float(np.percentile(maxes, 99)), 5),
            "n_mean_model_columns": int(Xm.shape[1]),
            "replications": int(n_rep)}


def m25(case):
    pan = case["panel"]
    qs, yR, yN = _series(pan)
    cands = [q for q in case["candidates"] if q in qs]
    prep = _prep(qs, cands, case["base_breaks"])
    D0 = (yR - yN)[:, None]
    cnt, mx, diffs = _scan_batch(D0, prep)
    obs = {"n_firing": int(cnt[0]), "max_abs_difference": M.rnd(float(mx[0]), 5),
           "max_quarter": cands[int(np.argmax(np.abs(diffs[:, 0])))]}
    nrep = case.get("n_rep", 2000)
    reg = _null(qs, yR, yN, prep, case["mean_model_breaks"], nrep)
    alt = _null(qs, yR, yN, prep,
                sorted(set(list(case["mean_model_breaks"]) + cands),
                       key=M.qidx), nrep)
    fired = []
    if obs["n_firing"] <= reg["p95"]:
        fired.append({"condition": "OVERTURNED: observed firing count at or "
                                   "below the registered null 95th percentile",
                      "value": [obs["n_firing"], reg["p95"]]})
    if obs["max_abs_difference"] <= reg["max_p95"]:
        fired.append({"condition": "OVERTURNED: observed maximum at or below "
                                   "the null 95th percentile of maxima",
                      "value": [obs["max_abs_difference"], reg["max_p95"]]})
    v = OVER if fired else SURV
    return res(v, fired=fired, n_candidates=len(cands), observed=obs,
               null_registered_mean_model=reg,
               null_candidate_dates_in_mean_model_diagnostic=alt,
               block_quarters=4, seed=0, replications=nrep,
               verdict_read_from="the registered null only")


PLANT_QUARTERS = ["2010Q2", "2011Q3", "2012Q4", "2013Q2", "2014Q4",
                  "2019Q2", "2022Q3", "2023Q4", "2024Q2"]
LADDER = [0.5, 1.0, 1.5, 2.0, 3.0]


def m25_ct_panel(S_size, seed=SEED):
    return S.to_panel(S.core("A0_plant", r_fall=1.0, relabel=False,
                             planted=[(q, S_size) for q in PLANT_QUARTERS],
                             seed=seed)[0])


def m25_ladder(cands, base, mm, n_rep=2000):
    """R4.2 M25 step 5: the smallest planted shift the scan can resolve."""
    rows = []
    for S_size in LADDER:
        pan = m25_ct_panel(S_size, seed=SEED)
        qs, yR, yN = _series(pan)
        cd = [q for q in cands if q in qs]
        prep = _prep(qs, cd, base)
        cnt, mx, _ = _scan_batch((yR - yN)[:, None], prep)
        reg = _null(qs, yR, yN, prep, mm, n_rep)
        clears = bool(int(cnt[0]) > reg["p99"])
        rows.append({"S": S_size, "seed0_firing_count": int(cnt[0]),
                     "seed0_max_abs_difference": M.rnd(float(mx[0]), 5),
                     "registered_null_p99": reg["p99"],
                     "registered_null_p95": reg["p95"],
                     "clears_p99": clears})
        if clears:
            return {"selected_S": S_size, "ladder": rows, "dropped": False}
    return {"selected_S": None, "ladder": rows, "dropped": True}


# ====================================================================
#  M29b. Denominator limb.
# ====================================================================
def m29b(case):
    rows = case["series"]
    ev = [r for r in rows if r.get("denominator_floor") is not None]
    tab = {"denominator_pass_width_pass": 0, "denominator_pass_width_fail": 0,
           "denominator_fail_width_pass": 0, "denominator_fail_width_fail": 0}
    for r in ev:
        d = "pass" if r["denominator_floor"] else "fail"
        w = "pass" if r["width_floor"] else "fail"
        tab[f"denominator_{d}_width_{w}"] += 1

    def fails(r):
        f = set()
        if not r["event_floor"]:
            f.add("event")
        if r.get("denominator_floor") is False:
            f.add("denominator")
        if not r["width_floor"]:
            f.add("width")
        return f
    fail_any = [r for r in rows if fails(r)]
    sole_width = [r for r in rows if fails(r) == {"width"}]
    fired = []
    if tab["denominator_fail_width_pass"] >= 1:
        fired.append({"condition": "OVERTURNED: the cell {denominator floor "
                                   "fails, width floor passes} is occupied",
                      "value": tab["denominator_fail_width_pass"]})
    if fail_any and len(sole_width) < 0.5 * len(fail_any):
        fired.append({"condition": "OVERTURNED: width-sole failures below half "
                                   "of all floor failures",
                      "value": [len(sole_width), len(fail_any)]})
    if not case.get("finer_grain_run", True):
        fired.append({"condition": "WEAKENED: the finer-grain extension was "
                                   "not run", "value": False})
    v = OVER if any(f["condition"].startswith("OVERTURNED") for f in fired) \
        else (WEAK if fired else SURV)
    return res(v, fired=fired, cross_tabulation=tab, n_series=len(rows),
               n_denominator_evaluable=len(ev),
               n_denominator_not_evaluable=len(rows) - len(ev),
               n_failing_any_floor=len(fail_any),
               n_width_floor_sole_failure=len(sole_width),
               finer_grain_run=bool(case.get("finer_grain_run", True)),
               denominator_evaluable_rows=ev,
               columns_carry="width_floor is H_screen_at_phi_screen >= 1.0; "
                             "denominator_floor is None where the publisher "
                             "publishes no arrears denominator beside the "
                             "count series")
