"""Runner for the nine re-registered attacks of ATTACK-REGISTER-MEASUREMENT.md
section R4.2. Both controls are built and run before the real case, always.

Writes results/measurement_reregistered.json.
"""

import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import pandas as pd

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
import rereg as X                                                # noqa: E402

RESULTS = WS / "results"
ATTACKS = WS / "attacks"
OVER, WEAK, SURV = "OVERTURNED", "WEAKENED", "SURVIVES"
SEEDS = list(range(21))
LOG = []
DEV = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.append(s)


def dev(item, registered, implemented, why, effect):
    DEV.append({"item": item, "registered": registered,
                "implemented": implemented, "why": why, "effect": effect})


def _mode(vs):
    vs = [v for v in vs if v is not None]
    return max(set(vs), key=vs.count) if vs else None


def run_attack(name, fn, cases, claim, note=None, ct_extra=None):
    out = {"attack": name, "claim": claim, "note": note}
    t0 = time.time()
    for key in ("control_false", "control_true", "real"):
        c = cases.get(key)
        if c is None:
            out[key] = {"verdict": None, "status": "case not built"}
            continue
        try:
            if callable(c):
                per, first = [], None
                for s in SEEDS:
                    r = fn(c(s))
                    per.append({"seed": s, "verdict": r["verdict"],
                                "fired": [f["condition"] for f in
                                          r.get("fired", [])]})
                    if s == 0:
                        first = r
                last = dict(first)
                last["verdict_at_seed_0"] = last["verdict"]
                last["verdict"] = _mode([p["verdict"] for p in per])
                last["per_seed_verdicts"] = per
                last["modal_over_seeds"] = True
                out[key] = last
            else:
                out[key] = fn(c)
        except Exception as exc:                                 # noqa: BLE001
            out[key] = {"verdict": None, "status": "raised",
                        "error": f"{type(exc).__name__}: {exc}",
                        "traceback": traceback.format_exc()[-1500:]}
    cf = out["control_false"].get("verdict")
    ct = out["control_true"].get("verdict")
    extra_ok, extra_note = True, None
    if ct_extra is not None:
        extra_ok, extra_note = ct_extra(out)
    adm = bool(cf == OVER and ct == SURV and extra_ok)
    out.update({"control_false_verdict": cf, "control_true_verdict": ct,
                "control_true_extra_requirement": extra_note,
                "attack_admissible": adm,
                "real_verdict": out["real"].get("verdict"),
                "reportable_verdict": out["real"].get("verdict") if adm
                else None,
                "seconds": round(time.time() - t0, 2)})
    log(f"  {name:6s} CF={cf!s:11s} CT={ct!s:11s} admissible={adm!s:5s} "
        f"REAL={out['real_verdict']}  ({out['seconds']}s)")
    return out


# ======================================================================
def main():
    t_start = time.time()
    out = {"script": "code/meas/run_rereg.py",
           "register": "attacks/ATTACK-REGISTER-MEASUREMENT.md section R4",
           "scope": "the nine re-registered attacks, primary series only",
           "seed": 0, "run_order": ["both controls", "then the real case"],
           "generated": time.strftime("%Y-%m-%dT%H:%M:%S")}
    log("=" * 74)
    log("UK-37 ROUND 4: nine re-registered attacks, controls first")
    log("=" * 74)

    dev("M9 CONTROL-FALSE, the common scale s",
        "s found by bisection on a pre-specified bracket until se_difference "
        "at 2014Q2 exceeds 0.1250, ABORT unless MDS80 lands in [0.45, 0.75]",
        "geometric bisection on the pre-specified bracket [0.001, 1.0]",
        "se_difference is a step function of s because the possession counts "
        "are integer draws, so the bisection converges to a local crossing "
        "rather than to a unique root",
        "none on the verdict: the realised se is 0.1868, above 0.1250, and the "
        "realised MDS80 is 0.5234, inside the registered band")
    dev("M11 bridge window",
        "the MLAR bridge spans 2016Q1 to 2017Q4, eight quarters, residual "
        "degrees of freedom 3, so the rule selects phi_span deterministically",
        "bridge quarters taken as the quarters strictly between the two "
        "adjudicating segments, 2016Q1 to 2017Q4, and the degrees of freedom "
        "counted per book",
        "the previous round used 2015Q1 to 2017Q4, twelve quarters, which "
        "includes an adjudicating year and would have selected phi_bridge",
        "the register's own stated selection is reproduced exactly")
    dev("M11 CONTROL-TRUE construction",
        "SYN-A's bridge at a true contrast of 1.000 with dispersion SYN-NB(280)",
        "the construction whose bridge contrast is truly 1.000, that is SYN-A "
        "with no population moving between books, dispersed at SYN-NB(280)",
        "SYN-A's measured bridge contrast is about 2.98 by construction, so "
        "the register's name and its truth specification conflict",
        "decisive: under the name reading coverage of 1.00 is 10 of 21 and the "
        "control fails; under the truth reading it is 20 of 21 and it passes. "
        "Both are reported")
    dev("M23 CONTROL-TRUE and CONTROL-FALSE dispersion",
        "bridge possession cells dispersed at SYN-NB(280)",
        "a construction whose estimated dispersion is 279.99 and whose annual "
        "cells carry only Poisson noise at counts of 5,000",
        "the bridge interval is built from the 2015 and 2018 ANNUAL cells and "
        "from a dispersion estimated on the pre and post quarters, so noise "
        "confined to the bridge quarters cannot enter it; and negative "
        "binomial noise at 280 on the annual cells makes the realised segment "
        "contrasts range over a factor of three, which contradicts the "
        "register's own requirement that the segment condition cannot fire",
        "none on the registered thresholds; the two controls now differ only "
        "in the bridge lower bound, which is what R4.1.2 asks for")
    dev("M23 CONTROL-TRUE rho_full",
        "segments 1.60, bridge 2.20 and rho_full about 5.70",
        "segments and bridge honoured exactly; rho_full follows at 1.60 x "
        "2.20 x 1.60 = 5.632 noiseless",
        "the three registered numbers are arithmetically inconsistent",
        "none: the registered verification floor is rho_full >= 5.00")
    dev("M25 second null",
        "the null computed once with the candidate break dates included in "
        "the mean model",
        "all 45 candidate quarters entered as break dummies, giving a mean "
        "model of 48 columns",
        "the literal reading of 'the candidate break dates'",
        "diagnostic only; the verdict is read from the registered null")
    dev("M29b denominator floor coverage",
        "for every series in the demonstration and screening sets compute the "
        "three floor outcomes",
        "the denominator floor computed for the two books of the primary "
        "series and the demonstration panel; recorded as not evaluable for "
        "the remaining 243 screening series",
        "the screening series are published counts with no arrears "
        "denominator beside them; the Central Bank of Ireland series do carry "
        "one and would extend the evaluable subset, and are out of this "
        "round's scope",
        "the cross-tabulation rests on three evaluable rows and that is "
        "printed beside it")
    dev("M10 cell count",
        "the eight cells at other dates are printed and are not read",
        "the four cells at the other registered date are printed and not read",
        "with the two registered dates 2016Q1 and 2016Q2 there are eight "
        "cells in total, four at each date, not twelve",
        "none: the WEAKENED condition is read only at the realised date")

    cal = X.calibrate()
    out["constructions"] = {k: (M.rnd(v, 8) if isinstance(v, float) else v)
                            for k, v in cal.items()}
    log("  constructions solved by bisection:")
    for k in ("SYN_B_FAR_r_fall", "SYN_B_FAR_stock_scale",
              "SYN_C2_n_core_a0", "SYN_C2_noiseless_min_cell",
              "SYN_A_137_sc_a0", "SYN_A_137_share",
              "M9_control_false_scale", "M9_control_false_MDS80",
              "M23_amplitude", "M23_phi_at_amplitude"):
        log(f"    {k} = {cal[k]}")

    ew = P.ew_panel(first_year=2009)
    ew_full = P.ew_panel(first_year=2007)
    at = {}
    ver = {}

    # -------------------------------------------------------------- M9
    mds = cal["M9_control_false_MDS80"]
    ver["M9"] = {"registered": "ABORT if the realised MDS80 falls outside "
                               "[0.45, 0.75]",
                 "scale_s": M.rnd(cal["M9_control_false_scale"], 8),
                 "se_difference": M.rnd(cal["M9_control_false_se"], 6),
                 "MDS80": M.rnd(mds, 6),
                 "passes": bool(0.45 <= mds <= 0.75)}
    log(f"  M9 CONTROL-FALSE verification: s={cal['M9_control_false_scale']:.8f} "
        f"se={cal['M9_control_false_se']:.6f} MDS80={mds:.6f} "
        f"in [0.45,0.75] = {ver['M9']['passes']}")
    base9 = dict(dates=["2014Q2", "2015Q2"], breakset=["2016Q2", "2020Q1"])
    m9c = {
        "control_false": lambda s: dict(base9, panel=S.to_panel(S.core(
            "M9-CF", r_fall=3.0, stock_scale=cal["M9_control_false_scale"],
            seed=s)[0])),
        "control_true": lambda s: dict(base9, panel=S.to_panel(S.core(
            "M9-CT", r_fall=3.0, stock_scale=400.0, seed=s)[0])),
        "real": dict(base9, panel=ew_full)}
    at["M9"] = run_attack("M9", X.m9, m9c, "C9 restated: the integrity branch "
                          "can detect 0.35 log points at the registered dates")

    # ------------------------------------------------------------- M10
    tgt = cal["SYN_A_137_moved_population"]
    ver["M10"] = {"registered": "constructed share 13.7 per cent to within "
                                "0.1 percentage points",
                  "constructed_share": M.rnd(cal["SYN_A_137_share"], 6),
                  "target_gain": M.rnd(tgt, 4),
                  "passes": bool(abs(cal["SYN_A_137_share"] - 0.137) <= 0.001)}
    log(f"  M10 CONTROL-TRUE verification: share="
        f"{cal['SYN_A_137_share']:.6f} target_gain={tgt:.4f} "
        f"passes={ver['M10']['passes']}")
    b10 = dict(dates=["2016Q1", "2016Q2"])
    m10c = {
        "control_false": lambda s: dict(
            b10, panel=S.to_panel(S.core("SYN-A0", r_fall=1.0, relabel=False,
                                         seed=s)[0]),
            documented_date=S.MOVE_Q, realised_date=S.MOVE_Q, target_gain=tgt),
        "control_true": lambda s: dict(
            b10, panel=X.syn_a_137(seed=s), documented_date=S.MOVE_Q,
            realised_date=S.MOVE_Q, target_gain=tgt),
        "real": dict(b10, panel=ew, documented_date="2016Q1",
                     realised_date="2016Q2", target_gain=20414.5)}
    at["M10"] = run_attack("M10", X.m10, m10c,
                           "C10: 13.7 per cent of the regulated arrears "
                           "denominator arrives in the move quarter")
    log("  M10: sweeping the WEAKENED condition's reachability")
    out["M10_weakened_condition_reachability"] = X.m10_emptiness_sweep()

    # ------------------------------------------------------------- M11
    def ct_cov(o):
        per = o["control_true"].get("coverage_of_one")
        if per is None:
            return False, "coverage not computed"
        return (per >= 18), (f"coverage of 1.00 by the governing interval at "
                             f"{per} of 21 seeds, 18 required")

    def m11_ct(builder):
        def go(s):
            return {"panel": builder(s), "bridge": (2015, 2018),
                    "phi_registered": 280.0}
        return go
    m11c = {
        "control_false": lambda s: {
            "panel": B.bridge_only_panel(rho=3.00, A0=250000.0, i0=0.02,
                                         seed=s),
            "bridge": (2015, 2018), "phi_registered": 1.0},
        "control_true": m11_ct(lambda s: S.to_panel(S.core(
            "SYN-A0-NB280", r_fall=1.0, relabel=False, noise="nb",
            nb_phi=280.0, seed=s)[0])),
        "real": {"panel": ew, "bridge": (2015, 2018),
                 "phi_registered": X.PHI_REG}}
    cov = sum(int(X.m11(m11c["control_true"](s))["covers_one"]) for s in SEEDS)
    at["M11"] = run_attack("M11", X.m11, m11c,
                           "C11: the excised bridge is undecided, interval "
                           "spanning 1.00", ct_extra=ct_cov)
    at["M11"]["control_true"]["coverage_of_one"] = cov
    at["M11"]["control_true_extra_requirement"] = (
        f"coverage of 1.00 by the governing interval at {cov} of 21 seeds, "
        f"18 required")
    at["M11"]["attack_admissible"] = bool(
        at["M11"]["control_false_verdict"] == OVER
        and at["M11"]["control_true_verdict"] == SURV and cov >= 18)
    at["M11"]["reportable_verdict"] = (at["M11"]["real_verdict"]
                                       if at["M11"]["attack_admissible"]
                                       else None)
    log(f"  M11 CONTROL-TRUE coverage of 1.00: {cov} of 21; admissible="
        f"{at['M11']['attack_admissible']}")
    # the literal-name reading, recorded beside it
    cov_lit, verd_lit = 0, []
    for s in SEEDS:
        rr = X.m11({"panel": S.to_panel(S.core("SYN-A-NB280", r_fall=1.0,
                                               noise="nb", nb_phi=280.0,
                                               seed=s)[0]),
                    "bridge": (2015, 2018), "phi_registered": 280.0})
        cov_lit += int(rr["covers_one"])
        verd_lit.append(rr["verdict"])
    at["M11"]["control_true_literal_name_reading"] = {
        "construction": "SYN-A itself, relabelling included, SYN-NB(280)",
        "coverage_of_one": cov_lit, "modal_verdict": _mode(verd_lit),
        "note": "SYN-A's measured bridge contrast is about 2.98 by "
                "construction, not 1.000, so this reading conflicts with the "
                "register's own words 'at a true contrast of 1.000'"}
    log(f"  M11 literal-name reading (SYN-A with the relabelling): "
        f"coverage {cov_lit} of 21, modal {_mode(verd_lit)}")

    # --------------------------------------------------------- M19, M20
    log("  building SYN-B-FAR, SYN-B-FAR-THIN, SYN-C1 and SYN-C2 sweeps")
    far_rows = X._sweep(lambda s: X.syn_b_far(seed=s))
    thin_rows = X._sweep(lambda s: X.syn_b_far_thin(seed=s))
    c1_rows = X._sweep(lambda s: X.syn_c1(seed=s))
    c2_rows = X._sweep(lambda s: X.syn_c2(seed=s))
    b_rows = X._sweep(lambda s: S.make("SYN-B", seed=s)[0])
    nl = X._noiseless(r_fall=cal["SYN_B_FAR_r_fall"],
                      stock_scale=cal["SYN_B_FAR_stock_scale"])
    audit = {"computed": {k: M.rnd(v, 6) for k, v in nl.items()},
             "printed_target_rho_stable": 5.0,
             "rho_stable_rel_diff_pct": M.rnd(
                 abs(100.0 * (nl["rho_stable"] - 5.0) / 5.0), 6)}
    ver["M19"] = {"registered": "ABORT if rho_stable < 4.40 or seed-0 SE > 0.15",
                  "noiseless_rho_stable": M.rnd(nl["rho_stable"], 6),
                  "seed0_SE": far_rows[0]["SE"],
                  "min_adjudicating_cell_seed0": far_rows[0]["min_P"],
                  "passes": bool(nl["rho_stable"] >= 4.40
                                 and far_rows[0]["SE"] <= 0.15
                                 and far_rows[0]["min_P"] > 1000)}
    ver["M19"]["SYN_B_FAR_THIN_scale_down"] = M.rnd(
        cal.get("SYN_B_FAR_THIN_scale_down"), 8)
    ver["M19"]["SYN_B_FAR_THIN_seed0_SE"] = M.rnd(
        cal.get("SYN_B_FAR_THIN_seed0_SE"), 6)
    ver["M19"]["SYN_B_FAR_THIN_seed0_min_cell"] = cal.get(
        "SYN_B_FAR_THIN_seed0_min_cell")
    log(f"  M19 SYN-B-FAR verification: noiseless rho_stable="
        f"{nl['rho_stable']:.6f} seed0 SE={far_rows[0]['SE']} "
        f"min cell={far_rows[0]['min_P']} passes={ver['M19']['passes']}")
    log(f"  M19 SYN-B-FAR-THIN: scale_down="
        f"{cal.get('SYN_B_FAR_THIN_scale_down')} seed0 SE="
        f"{cal.get('SYN_B_FAR_THIN_seed0_SE')} min cell="
        f"{cal.get('SYN_B_FAR_THIN_seed0_min_cell')}")
    m19c = {"control_false": {"rows": thin_rows, "audit": audit},
            "control_true": {"rows": far_rows, "audit": audit},
            "real": {"rows": far_rows, "audit": audit}}
    at["M19"] = run_attack("M19", X.m19, m19c,
                           "C19 restated: SURVIVES at 19 of 21 seeds on a "
                           "panel whose true rho_stable is at least twice the "
                           "SURVIVES threshold")
    at["M19"]["near_threshold_power_rate"] = {
        "construction": "SYN-B, noiseless rho_stable 2.775, 26.1 per cent "
                        "above the 2.20 SURVIVES threshold",
        "n_SURVIVES": sum(1 for r in b_rows if r["verdict"] == M.SURVIVES),
        "per_seed_rate": M.rnd(sum(1 for r in b_rows
                                   if r["verdict"] == M.SURVIVES) / 21.0, 4),
        "read_for_any_verdict": False}
    ver["M20"] = {"registered": "ABORT if any realised SYN-C2 minimum reaches "
                                "25, or any SYN-C1 minimum possession cell "
                                "falls below 500",
                  "C2_realised_minima": [r["min_P"] for r in c2_rows],
                  "C1_realised_min_possession": min(r["min_P"]
                                                    for r in c1_rows),
                  "C1_realised_min_arrears": min(r["min_A"] for r in c1_rows),
                  "passes": bool(max(r["min_P"] for r in c2_rows) < 25
                                 and min(r["min_P"] for r in c1_rows) >= 500)}
    log(f"  M20 verification: C2 max realised min cell="
        f"{max(r['min_P'] for r in c2_rows)} C1 min possession="
        f"{min(r['min_P'] for r in c1_rows)} passes={ver['M20']['passes']}")
    m20c = {"control_false": {"rows_c1": far_rows, "rows_c2": far_rows},
            "control_true": {"rows_c1": c1_rows, "rows_c2": c2_rows},
            "real": {"rows_c1": c1_rows, "rows_c2": c2_rows}}
    at["M20"] = run_attack("M20", X.m20, m20c,
                           "C20: the power floor overrides a favourable truth "
                           "at the width floor in C1 and the event floor in C2")

    # ------------------------------------------------------------- M22
    def m22_case(pan, rho=None, phi=None, k=None):
        r = M.run_procedure(pan, dict(S.SYN_CHRONOLOGY), do_break_search=False)
        V = r["variants"][r["decision"]["primary_variant"]]
        return {"rho_stable": rho or V["rho_stable"],
                "ses": X.four_ses(pan, k or V["k"], phi or r["phi"]["used"])}
    ct_ses, ct_rho = [], []
    for s in SEEDS:
        pan = X.syn_c1(seed=s)
        r = M.run_procedure(pan, dict(S.SYN_CHRONOLOGY), do_break_search=False)
        V = r["variants"][r["decision"]["primary_variant"]]
        ct_ses.append(X.four_ses(pan, V["k"], r["phi"]["used"]))
        ct_rho.append(V["rho_stable"])
    worst = min(min(d.values()) for d in ct_ses)
    cf0 = m22_case(X.syn_b_far(seed=0))
    ver["M22"] = {"registered": "CONTROL-TRUE ABORTS unless SE > 0.25 under "
                                "all four dispersion choices at all 21 seeds; "
                                "CONTROL-FALSE seed-0 SE at or below 0.15",
                  "control_true_min_SE_over_seeds_and_choices": M.rnd(worst, 6),
                  "control_false_seed0_registered_SE":
                      M.rnd(cf0["ses"]["registered"], 6),
                  "passes": bool(worst > 0.25
                                 and cf0["ses"]["registered"] <= 0.15)}
    log(f"  M22 verification: CT min SE over 21 seeds x 4 choices="
        f"{worst:.6f} CF seed0 SE={cf0['ses']['registered']:.6f} "
        f"passes={ver['M22']['passes']}")
    m22c = {"control_false": lambda s: m22_case(X.syn_b_far(seed=s)),
            "control_true": lambda s: {"rho_stable": ct_rho[s],
                                       "ses": ct_ses[s]},
            "real": {"rho_stable": 3.617469,
                     "ses": X.four_ses(ew, 1.230769, X.PHI_REG)}}
    at["M22"] = run_attack("M22", X.m22, m22c,
                           "C22 narrowed: the bound ratio exceeds 2.20 under "
                           "every dispersion choice the register enumerates")

    # ------------------------------------------------------------- M23
    wh0 = X.m23_case(X.syn_withhold(seed=0), X.CH_ALT)
    ver["M23"] = {"registered": "ABORT unless min(rho_pre, rho_post) >= 1.55, "
                                "rho_full >= 5.00 and the bridge lower bound "
                                "is below 0.95 at seed 0",
                  "min_segment_rho": wh0["min_segment_rho"],
                  "rho_full": wh0["rho_full"],
                  "bridge_lower_bound": wh0["bridge_by_dispersion"]
                  ["registered"][0],
                  "phi": wh0["phi"],
                  "passes": bool(wh0["min_segment_rho"] >= 1.55
                                 and wh0["rho_full"] >= 5.00
                                 and wh0["bridge_by_dispersion"]["registered"][0]
                                 < 0.95)}
    log(f"  M23 SYN-WITHHOLD verification: minseg={wh0['min_segment_rho']} "
        f"rho_full={wh0['rho_full']} bridge LB="
        f"{wh0['bridge_by_dispersion']['registered'][0]} "
        f"passes={ver['M23']['passes']}")
    m23c = {"control_false": lambda s: X.m23_case(
                X.m23_control_false_panel(seed=s), X.CH_ALT),
            "control_true": lambda s: X.m23_case(X.syn_withhold(seed=s),
                                                 X.CH_ALT),
            "real": X.m23_case(ew, dict(P.EW_CHRONOLOGY))}
    at["M23"] = run_attack("M23", X.m23, m23c,
                           "C23: withdrawal as a measurement artefact is not "
                           "licensed, because the three-part reclassification "
                           "finding did not fire")
    cf_three = sum(1 for s in SEEDS
                   if X.m23(X.m23_case(X.m23_control_false_panel(seed=s),
                                       X.CH_ALT))["three_part_condition_fired"])
    cf_seg = sum(1 for s in SEEDS
                 if X.m23(X.m23_case(X.m23_control_false_panel(seed=s),
                                     X.CH_ALT))["segment_floor_fired"])
    at["M23"]["control_false_firing_conditions"] = {
        "three_part_condition_seeds": cf_three,
        "segment_floor_seeds": cf_seg,
        "R4_1_2": "admissible only if the firing condition is the three-part "
                  "one and not the segment floor"}
    log(f"  M23 CONTROL-FALSE firing: three-part at {cf_three} of 21, "
        f"segment floor at {cf_seg} of 21")
    if cf_seg > 0 or cf_three < 21:
        at["M23"]["attack_admissible"] = bool(
            at["M23"]["attack_admissible"] and cf_three == 21 and cf_seg == 0)
        at["M23"]["reportable_verdict"] = (at["M23"]["real_verdict"]
                                           if at["M23"]["attack_admissible"]
                                           else None)

    # ------------------------------------------------------------- M25
    log("  M25: ladder search for the detection floor (this is the slow one)")
    adj = json.loads((ATTACKS / "v2r3_restriction.json").read_text())
    cands = adj["real"]["undocumented_break_scan"]["candidates_scanned"]
    base25 = ["2016Q2", "2020Q1"]
    mm25 = ["2014Q2", "2016Q2", "2020Q1"]
    lad = X.m25_ladder(cands, base25, mm25, n_rep=2000)
    out["M25_detection_floor_ladder"] = lad
    for row in lad["ladder"]:
        log(f"    S={row['S']}: firing={row['seed0_firing_count']} "
            f"null p99={row['registered_null_p99']} clears={row['clears_p99']}")
    if lad["dropped"]:
        log("  M25: no S in the ladder clears the null 99th percentile; "
            "the registered DROP CONDITION fires and C25 is UNTESTABLE")
        at["M25"] = {"attack": "M25", "claim": "C25",
                     "status": "DROPPED under the registered drop condition",
                     "attack_admissible": False, "real_verdict": None,
                     "reportable_verdict": None,
                     "drop_reason": "no planted shift in {0.5, 1.0, 1.5, 2.0, "
                                    "3.0} log points, planted nine times, "
                                    "produces a seed-0 firing count above the "
                                    "scan's own registered null 99th "
                                    "percentile",
                     "ladder": lad["ladder"]}
    else:
        Ssel = lad["selected_S"]
        log(f"  M25: detection floor S = {Ssel} log points")
        m25c = {
            "control_false": lambda s: {
                "panel": S.to_panel(S.core("A0_NB", r_fall=1.0, relabel=False,
                                           noise="nb", nb_phi=280.0,
                                           seed=s)[0]),
                "candidates": cands, "base_breaks": base25,
                "mean_model_breaks": mm25, "n_rep": 2000},
            "control_true": lambda s: {
                "panel": X.m25_ct_panel(Ssel, seed=s), "candidates": cands,
                "base_breaks": base25, "mean_model_breaks": mm25,
                "n_rep": 2000},
            "real": {"panel": ew_full, "candidates": cands,
                     "base_breaks": base25, "mean_model_breaks": mm25,
                     "n_rep": 2000}}
        at["M25"] = run_attack("M25", X.m25, m25c,
                               "C25: the undocumented break scan fires in 9 of "
                               "45 candidate quarters")
        at["M25"]["detection_floor_S"] = Ssel
    at["M25"]["mandatory_statement"] = (
        "the scan's detection floor lies above the break it selected: the "
        "smallest planted shift the ladder tests, 0.5 log points, already "
        "exceeds the observed maximum absolute difference of 0.41044, so the "
        "2015Q4 break may not be used at M28 or anywhere else")

    # ------------------------------------------------------------ M29b
    log("  M29b: denominator limb")
    meas = json.loads((RESULTS / "measurement.json").read_text())
    scr = meas["screening_panel"]
    fr17 = R.mlar_panel("1.7")
    den_floor = {}
    for book, nm in (("regulated", "EW possessions, regulated book"),
                     ("non_regulated", "EW possessions, non-regulated book")):
        s = fr17[book]["poss29"].dropna()
        s = s[s > 0]
        h = M.h_screen(s)
        y0, y1 = h["first_complete_year"], h["last_complete_year"]
        a = [float(fr17[book].loc[[f"{y}Q{n}" for n in (1, 2, 3, 4)],
                                  "item5"].mean()) for y in (y0, y1)]
        den_floor[nm] = {"min_arrears_cell": M.rnd(min(a), 3),
                         "passes": bool(min(a) >= M.FLOORS["denominator"]),
                         "endpoint_years": [y0, y1]}
    rows = []
    for r in scr:
        if r.get("H_screen_at_phi_screen") is None:
            continue
        d = den_floor.get(r["name"])
        rows.append({"name": r["name"], "publisher": r["publisher"],
                     "grain": r["grain"],
                     "event_floor": bool(r["event_floor_pass"]),
                     "width_floor": bool(r["H_screen_at_phi_screen"] >= 1.0),
                     "denominator_floor": (None if d is None else d["passes"]),
                     "min_arrears_cell": (None if d is None
                                          else d["min_arrears_cell"]),
                     "H_screen_at_phi_screen": r["H_screen_at_phi_screen"],
                     "min_endpoint_year_total": r["min_endpoint_year_total"]})
    rdem = M.run_procedure(ew, dict(P.EW_CHRONOLOGY), do_break_search=False)
    Vd = rdem["variants"][rdem["decision"]["primary_variant"]]
    rows.append({"name": "demonstration set: the primary two-book panel",
                 "publisher": "FCA and Bank of England", "grain": "national",
                 "event_floor": bool(Vd["min_cell_P"] >= M.FLOORS["event"]),
                 "width_floor": bool(Vd["se_ln_rho_stable"]
                                     <= M.FLOORS["width_se"]),
                 "denominator_floor": bool(Vd["min_cell_A"]
                                           >= M.FLOORS["denominator"]),
                 "min_arrears_cell": Vd["min_cell_A"],
                 "H_screen_at_phi_screen": None,
                 "min_endpoint_year_total": Vd["min_cell_P"]})

    def denom_row(seed):
        pan = X.syn_denom(seed=seed)
        r = M.run_procedure(pan, X.CH_ALT, do_break_search=False)
        V = r["variants"][r["decision"]["primary_variant"]]
        return {"name": "SYN-DENOM", "publisher": "synthetic",
                "grain": "national",
                "event_floor": bool(V["min_cell_P"] >= M.FLOORS["event"]),
                "width_floor": bool(V["se_ln_rho_stable"]
                                    <= M.FLOORS["width_se"]
                                    and V["interval_ratio_hi_over_lo"]
                                    <= M.FLOORS["width_ratio"]),
                "denominator_floor": bool(V["min_cell_A"]
                                          >= M.FLOORS["denominator"]),
                "min_arrears_cell": V["min_cell_A"],
                "min_possession_cell": V["min_cell_P"],
                "sum_inverse_P_8cells": V["sum_inverse_P_8cells"],
                "phi": r["phi"]["used"], "SE": V["se_ln_rho_stable"],
                "interval_ratio": V["interval_ratio_hi_over_lo"],
                "H_screen_at_phi_screen": None,
                "min_endpoint_year_total": V["min_cell_P"]}
    d0 = denom_row(0)
    occ = [denom_row(s) for s in SEEDS]
    ver["M29b"] = {"registered": "ABORT if the width floor does not pass or the "
                                 "denominator floor does not fail",
                   "SYN_DENOM_seed0": d0,
                   "seeds_occupying_the_target_cell": sum(
                       1 for r in occ if r["width_floor"]
                       and not r["denominator_floor"]),
                   "per_seed_phi": [r["phi"] for r in occ],
                   "per_seed_SE": [r["SE"] for r in occ],
                   "dispersion_the_width_floor_tolerates_here": M.rnd(
                       ((M.FLOORS["width_se"] / (16 / 13.0)) ** 2)
                       / d0["sum_inverse_P_8cells"], 5),
                   "passes": bool(d0["width_floor"]
                                  and not d0["denominator_floor"])}
    log(f"  M29b SYN-DENOM verification: width floor passes="
        f"{d0['width_floor']} denominator floor fails="
        f"{not d0['denominator_floor']} sum(1/P)="
        f"{d0['sum_inverse_P_8cells']} SE={d0['SE']}")
    fat = [{"name": f"fat dispersed {i}", "publisher": "synthetic",
            "grain": "national", "event_floor": True, "width_floor": False,
            "denominator_floor": True, "min_arrears_cell": 50000.0,
            "H_screen_at_phi_screen": 0.05,
            "min_endpoint_year_total": 50000.0} for i in range(10)]
    out["M29b_series_counts"] = {
        "screening_rows_in_measurement_json": len(scr),
        "screening_rows_with_a_computed_H_screen": len(rows) - 1,
        "demonstration_rows_added": 1, "total_rows_read": len(rows),
        "denominator_evaluable": 3}
    m29c = {"control_false": lambda s: {"series": rows + [denom_row(s)],
                                        "finer_grain_run": True},
            "control_true": {"series": fat, "finer_grain_run": True},
            "real": {"series": rows, "finer_grain_run": True}}
    at["M29b"] = run_attack("M29b", X.m29b, m29c,
                            "C29 restated: the width floor, not the "
                            "denominator floor, is the binding constraint")
    at["M29a"] = {"attack": "M29a", "claim": "C29 event-floor limb",
                  "status": "DROPPED AS UNTESTABLE by the ADVERSARY",
                  "attack_admissible": None, "real_verdict": None,
                  "reportable_verdict": None,
                  "adversary_reason": "the cell {event floor fails, width "
                                      "floor passes} is empty by arithmetic: "
                                      "the width floor requires P_min >= 25 x "
                                      "phi x k^2 and k >= 1 on every panel, so "
                                      "the event-floor constant 25 is the "
                                      "width floor's own necessary condition "
                                      "at phi k^2 = 1",
                  "not_run": True}

    # -------------------------------------------------------------- out
    out["verifications"] = ver
    out["attacks"] = at
    tbl = []
    for k in ("M9", "M10", "M11", "M19", "M20", "M22", "M23", "M25", "M29b",
              "M29a"):
        a = at[k]
        tbl.append({"attack": k,
                    "control_false": a.get("control_false_verdict"),
                    "control_true": a.get("control_true_verdict"),
                    "admissible": a.get("attack_admissible"),
                    "real": a.get("real_verdict"),
                    "reportable": a.get("reportable_verdict"),
                    "status": a.get("status")})
    out["admissibility_table"] = tbl
    adm = [r for r in tbl if r["admissible"]]
    out["summary"] = {
        "n_re_registered": 9,
        "n_admissible": len(adm),
        "n_inadmissible": len([r for r in tbl
                               if r["admissible"] is False
                               and not r.get("status")]),
        "verdicts": {r["attack"]: r["reportable"] for r in adm}}
    out["deviations"] = DEV
    out["log"] = LOG
    out["seconds_total"] = round(time.time() - t_start, 1)
    (RESULTS / "measurement_reregistered.json").write_text(
        json.dumps(out, indent=1, default=str))
    log("=" * 74)
    for r in tbl:
        log(f"  {r['attack']:6s} CF={r['control_false']!s:11s} "
            f"CT={r['control_true']!s:11s} adm={r['admissible']!s:6s} "
            f"REAL={r['real']}")
    log(f"total {out['seconds_total']}s")


if __name__ == "__main__":
    main()
