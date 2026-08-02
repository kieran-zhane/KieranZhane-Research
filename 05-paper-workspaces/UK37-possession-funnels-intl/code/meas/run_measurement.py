"""Run every registered attack of attacks/ATTACK-REGISTER-MEASUREMENT.md.

Order is binding and is the order the commissioning instruction fixed:
BOTH controls for every attack first, then the real case. An attack whose
CONTROL-FALSE does not return OVERTURNED or whose CONTROL-TRUE does not return
SURVIVES is INADMISSIBLE and its real result is recorded but not reported as a
verdict.

SEED=0, deterministic, no network, no new downloads, no git.
"""

import hashlib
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
import build as B                                                # noqa: E402
import cases as K                                                # noqa: E402
import atk_a as A                                                # noqa: E402
import atk_b as Bk                                               # noqa: E402
import atk_c as Ck                                               # noqa: E402

ATTACKS = WS / "attacks"
RESULTS = WS / "results"
RESULTS.mkdir(exist_ok=True)
STRAT = WS.parent.parent / "00-strategy"
OVER, WEAK, SURV = "OVERTURNED", "WEAKENED", "SURVIVES"

LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.append(s)


DEVIATIONS = []


def dev(item, registered, implemented, why, effect):
    DEVIATIONS.append({"item": item, "registered": registered,
                       "implemented": implemented, "why": why,
                       "effect": effect})


SEEDS = list(range(21))


def _mode(vs):
    vs = [v for v in vs if v is not None]
    if not vs:
        return None
    return max(set(vs), key=vs.count)


def run_attack(name, fn, cases, claim, note=None):
    """Controls first, always. Where a control involves random draws its case
    is a callable of the seed and the control verdict is the modal verdict
    over seeds 0 to 20, with every per-seed verdict printed."""
    out = {"attack": name, "claim": claim, "note": note}
    t0 = time.time()
    for key in ("control_false", "control_true", "real"):
        c = cases.get(key)
        if c is None:
            out[key] = {"verdict": None, "status": "case not built"}
            continue
        try:
            if callable(c):
                per, last = [], None
                for s in SEEDS:
                    r = fn(c(s))
                    per.append({"seed": s, "verdict": r["verdict"]})
                    if s == 0:
                        last = r
                mv = _mode([p["verdict"] for p in per])
                last = dict(last)
                last["verdict_at_seed_0"] = last["verdict"]
                last["verdict"] = mv
                last["per_seed_verdicts"] = per
                last["modal_over_seeds"] = True
                out[key] = last
            else:
                out[key] = fn(c)
        except Exception as exc:                                 # noqa: BLE001
            out[key] = {"verdict": None, "status": "raised",
                        "error": f"{type(exc).__name__}: {exc}",
                        "traceback": traceback.format_exc()[-1200:]}
    cf = out["control_false"].get("verdict")
    ct = out["control_true"].get("verdict")
    adm = bool(cf == OVER and ct == SURV)
    out["control_false_verdict"] = cf
    out["control_true_verdict"] = ct
    out["attack_admissible"] = adm
    out["real_verdict"] = out["real"].get("verdict")
    out["reportable_verdict"] = out["real_verdict"] if adm else None
    out["seconds"] = round(time.time() - t0, 2)
    log(f"  {name:5s} CF={cf!s:11s} CT={ct!s:10s} admissible={adm!s:5s} "
        f"REAL={out['real_verdict']}  ({out['seconds']}s)")
    return out


# ----------------------------------------------------- break-rule segmentation
def largest_break(panel, chronology, windows):
    sc = M.break_search(panel, windows, chronology)
    return sc["max_abs_difference"], sc


def run_break_rule(panel, chronology, windows, **kw):
    best, sc = largest_break(panel, chronology, windows)
    q = best["quarter"]
    yrs = M.complete_years(panel)
    excl = set(chronology.get("excluded_endpoint_years", []))
    base = min(yrs)
    pre_c = [y for y in yrs if base < y < M.qyear(q) and y not in excl]
    post_c = [y for y in yrs if M.qidx(f"{y}Q1") >= M.qidx(q) + 6
              and y not in excl]
    term_c = [y for y in yrs if post_c and y > min(post_c) and y not in excl]
    if not pre_c or not post_c or not term_c:
        return {"verdict": M.UNDECIDABLE, "break_quarter": q,
                "reason": "break rule leaves no admissible segment"}, sc
    seg = {"status": "segmented", "base_year": base, "pre_end": max(pre_c),
           "post_base": min(post_c), "terminal_year": max(term_c),
           "first_documented_change": q, "last_documented_change": q,
           "buffer_quarters": 6, "pre_end_fallback": max(pre_c),
           "post_base_alt": (sorted(post_c)[1] if len(post_c) > 1
                             else min(post_c)),
           "excluded_endpoint_years": sorted(excl), "complete_years": yrs}
    r = M.run_procedure(panel, chronology, segmentation_override=seg, **kw)
    r["break_quarter"] = q
    return r, sc


def main():
    t_start = time.time()
    out = {"script": "code/meas/run_measurement.py",
           "register": "attacks/ATTACK-REGISTER-MEASUREMENT.md",
           "spec": "SPEC-MEASUREMENT.md", "seed": 0,
           "run_order": ["both controls for every attack", "real case"],
           "generated": time.strftime("%Y-%m-%dT%H:%M:%S")}
    log("=" * 78)
    log("UK-37 MEASUREMENT REBUILD: 37 registered attacks, controls first")
    log("=" * 78)

    dev("controls involving random draws",
        "seeds clause: the control verdict is the modal verdict over seeds 0 "
        "to 20 and the per-seed verdicts are printed",
        "implemented exactly: every control built from a random construction "
        "is evaluated at all 21 seeds and the modal verdict governs",
        "the register's own seeds clause", "none")
    dev("M4 control assignment",
        "CONTROL-FALSE is the mixed-convention case; CONTROL-TRUE is the real "
        "panel and SYN-A computed from a single loaded panel",
        "CONTROL-FALSE is the interior-cell perturbation, CONTROL-TRUE is the "
        "mixed-convention case together with the held-fixed real panel",
        "the mixed-convention case is one in which the restated claim (the "
        "check is a live detector) is TRUE, since the check does fire on it, "
        "so it cannot be the claim-false control. The interior-cell "
        "perturbation is a non-fixity the check provably cannot see, which is "
        "a construction in which the claim is false",
        "none on the real verdict, which is read from the registered "
        "falsification conditions unchanged"),
    dev("M6 cell population",
        "three pattern families over every non-numeric cell of every sheet",
        "over every non-numeric cell of every sheet of at least 25 characters "
        "carrying at least one reporting-instruction keyword, the filter the "
        "adjudicated enumeration used",
        "without the reporting-instruction filter the population is every "
        "cell that names a quarter, which is not a population of "
        "reporting-instruction statements",
        "the union count is 9, the registered value"),
    dev("M8, M9 and M25 estimation sample",
        "re-run the R2-A3 step 2 level-shift estimator unchanged",
        "the level-shift estimator runs on the published panel from its first "
        "quarter, which is the sample R2-A3 and the restriction test used; "
        "the procedure itself runs on the claimed span from the base year",
        "running the estimator on the shorter claimed span changes the "
        "recorded standard errors and would not be the estimator unchanged",
        "reproduces the adjudicated differences and standard errors exactly"),
    dev("M25 CONTROL-TRUE planting",
        "SYN-A0 with nine differential shifts of 0.5 log points planted at "
        "nine of the 45 candidate quarters",
        "nine shifts of +0.5 planted cumulatively, the literal reading; an "
        "alternating-sign variant was also run and is reported",
        "the register does not say whether the nine shifts accumulate",
        "the control fails under both variants, for the reason recorded "
        "against M25"),
    dev("M27 CONTROL-FALSE mechanism",
        "a series whose published counts are large at the start and end of "
        "the record but tiny in the four adjudicating endpoint years",
        "a series whose published record extends well beyond the adjudicating "
        "window at both ends, so the first and last complete published years "
        "are not adjudicating years, with the terminal years excluded as "
        "endpoints by the chronology",
        "with the screening statistic taking the first and last complete "
        "published years, the only way to separate them from the adjudicating "
        "cells is a published record that extends past the adjudicating "
        "window; a count dip confined to the adjudicating years inflates "
        "phi_screen by exactly the amount that removes the disagreement",
        "the substitute delivers the two disagreements the falsification "
        "condition counts, but in the mirror of the registered direction: the "
        "recorded control has H_screen_at_phi_screen of 0.435209 and 0.550265, "
        "both predicting failure, against realised width-floor passes on both "
        "books. It is NOT the registered construction of H_screen at or above "
        "1 against a realised failure. The control still discharges its "
        "function, which is to make the attack return OVERTURNED when the "
        "screening statistic and the realised outcome part company"),
    dev("M28 CONTROL-FALSE construction",
        "a constructed panel where the documented date and the largest "
        "data-driven break fall in the same quarter",
        "a dispersed panel carrying a dominant undocumented break, on which "
        "the two rules return the same terminal verdict at every seed",
        "the registered undocumented break scan excludes documented quarters "
        "from its candidate set by construction, so the largest data-driven "
        "break can never fall in a documented quarter and the registered "
        "control is unbuildable. The falsification condition is about the two "
        "rules returning the same terminal verdict, and the substitute is a "
        "construction in which that is true",
        "none on the real verdict"),
    dev("M27, M28, M32 and M33 second panel",
        "the demonstration set contains the second published series",
        "the second full application is deleted under SPEC section 3.3, so "
        "M27's demonstration set is the two books of the primary series, M28 "
        "runs on the primary panel only, M32 is void and M33 is decided on a "
        "demonstration set of one",
        "M31 returns OVERTURNED: no publisher documentation for the second "
        "series is on disk and this ANALYST performed no download",
        "recorded against each attack"),
    dev("M30 reconciliation rule",
        "check that the sum over Entity Group and Format equals the published "
        "total where a total row exists, to 0.5 per cent",
        "the open second-series file publishes no total row over Entity Group "
        "or Format, so the publisher's own stock-flow identity across the "
        "repossessions block is used instead, at the same tolerance",
        "the registered check is vacuous on this file",
        "the identity also settles the flow-versus-stock check the register "
        "asks for"),
    dev("M14 and M15 dispersion allowance",
        "OVERTURNED if phi_min_grid is at or below 18.132",
        "the constant 18.132 is held fixed across the real case and both "
        "controls, exactly as the register writes it",
        "the register writes a constant, not a case-specific quantity",
        "none"),
    dev("M37 overlapping bands",
        "OVERTURNED if the crossing is further than 0.02 from 1.00; WEAKENED "
        "if the crossing lies between 0.02 and 0.10 from 1.00",
        "WEAKENED inside 0.02 to 0.10, OVERTURNED beyond 0.10",
        "the two registered bands overlap on that interval and the narrower "
        "one is taken to govern inside it",
        "none: the measured crossing is at 1.000000"),
    dev("M26 both panels",
        "run the four controls on both panels through the same module and "
        "record eight verdicts",
        "the four controls are run through the same module under the two call "
        "configurations the two panels require, giving eight verdicts",
        "the second application is deleted, so the second panel's call "
        "configuration rather than its data is what can be exercised",
        "recorded against M26")
    dev("M4, M27 and M28 control substitutions, register amendment",
        "the register requires every replaced control construction to be "
        "appended to its amendment log, and the log recorded None",
        "amendments A1 (M4), A2 (M27) and A3 (M28) appended to "
        "attacks/ATTACK-REGISTER-MEASUREMENT.md, append-only, with the reason "
        "for each substitution and what the substitute actually built",
        "protocol v2 does not allow a control to be swapped silently; the "
        "substitutions were real and their absence from the log was the defect",
        "no number moves; M4 and M28 returned OVERTURNED so nothing is "
        "certified on a substituted control, and M27's substitution is now "
        "described in the direction it was actually built")

    # ------------------------------------------------------- provenance
    xl = K.XLSX
    out["inputs"] = {
        "primary_workbook": {"path": str(xl),
                             "sha256": Ck.sha256_of(xl)},
        "second_series_csv": {
            "path": str(P.RAW / "moa-open-data.csv"),
            "sha256": Ck.sha256_of(P.RAW / "moa-open-data.csv")},
        "procedure_module": {"path": str(HERE / "meascore.py"),
                             "sha256": Ck.sha256_of(HERE / "meascore.py")}}

    # ============================================== ADJUDICATED claims, read
    aj = K.adj()
    V1 = aj["real"]["variants"]["V1"]
    out["adjudicated_claims_taken_unchanged"] = {
        "source": "attacks/v2r3_restriction.json",
        "C1_rho_full": V1["rho_full"],
        "C2_cells": V1["cells"],
        "C3_rho_pre_rho_post": [V1["rho_pre"], V1["rho_post"]],
        "C4_tiling_residual": V1["tiling_identity_log_residual"],
        "C8_level_shift_2016Q1": aj["level_shift_at_2016Q1_workbook_date"][
            "difference_R_minus_N"],
        "C8_level_shift_2016Q2": aj["real"]["level_shifts"]["2016Q2"][
            "difference_R_minus_N"],
        "C10_perimeter_jump": aj["real"]["perimeter_jump_2016Q2"],
        "C11_rho_bridge": [V1["rho_bridge"], V1["rho_bridge_ci95"]],
        "C12_width_floor": aj["power_check"]["width_floor"],
        "C14_phi": [aj["real"]["phi"]["used"],
                    aj["real"]["phi"]["detail"]["literal"]["phi"]],
        "C15_subwindow_phi": {k: v["phi"] for k, v in
                              aj["power_check"]["phi_subwindow_diagnostics"]
                              .items()},
        "C17_verdict": aj["final_verdict"]["verdict"],
        "C25_break_scan": {
            "n_candidates": aj["real"]["undocumented_break_scan"][
                "n_candidates"],
            "firing": [h["quarter"] for h in
                       aj["real"]["undocumented_break_scan"][
                           "firing_quarters"]],
            "max": aj["real"]["undocumented_break_scan"][
                "max_abs_difference"]}}

    # ============================================== the generalised procedure
    log("")
    log("STEP 0  the generalised procedure reproduces the adjudicated run")
    ewp = K.ew()
    rep = M.run_procedure(ewp, P.EW_CHRONOLOGY, label="primary",
                          do_break_search=True)
    RV = rep["variants"]["V1"]
    checks = {}
    for kk, adjv in (("rho_pre", V1["rho_pre"]), ("rho_post", V1["rho_post"]),
                     ("rho_bridge", V1["rho_bridge"]),
                     ("rho_full", V1["rho_full"]),
                     ("rho_stable", V1["rho_stable"]),
                     ("se_ln_rho_stable", V1["se_ln_rho_stable"]),
                     ("MDE80", V1["MDE80"]), ("k", V1["k"])):
        checks[kk] = {"module": RV[kk], "adjudicated": adjv,
                      "identical": bool(abs(RV[kk] - adjv) < 1e-6)}
    checks["phi_segment_dummy"] = {"module": rep["phi"]["used"],
                                   "adjudicated": aj["real"]["phi"]["used"],
                                   "identical": bool(
                                       abs(rep["phi"]["used"]
                                           - aj["real"]["phi"]["used"]) < 1e-4)}
    checks["verdict"] = {"module": rep["verdict"],
                         "adjudicated": aj["final_verdict"]["verdict"],
                         "identical": bool(rep["verdict"]
                                           == aj["final_verdict"]["verdict"])}
    out["procedure_reproduces_adjudicated_run"] = checks
    log("  identical on " + str(sum(1 for c in checks.values()
                                    if c["identical"]))
        + f" of {len(checks)} adjudicated quantities")
    out["primary_series_procedure_output"] = rep

    # controls through the same module
    log("")
    log("STEP 0b  the four transferred controls through the same module")
    ctrl = {}
    for nm, req in (("SYN-A", M.COLLAPSES), ("SYN-B", M.SURVIVES),
                    ("SYN-C1", M.UNDERPOWERED), ("SYN-C2", M.UNDERPOWERED)):
        r = K.proc(nm)
        ctrl[nm] = {"required": req, "verdict": r["verdict"],
                    "pass": bool(r["verdict"] == req),
                    "rho_full": K.prim(r).get("rho_full"),
                    "rho_stable": K.prim(r).get("rho_stable"),
                    "LB": K.prim(r).get("LB"),
                    "SE": K.prim(r).get("se_ln_rho_stable"),
                    "failing_floors": K.prim(r).get("failing_floors")}
        log(f"  {nm:8s} required {req:13s} got {r['verdict']:13s} "
            f"{'PASS' if ctrl[nm]['pass'] else 'FAIL'}")
    out["transferred_controls_primary_configuration"] = ctrl

    # =========================================================== the attacks
    log("")
    log("ATTACKS  (both controls, then the real case)")
    at = {}
    at["M1"] = run_attack("M1", A.m1, K.m1_cases(), "C1")
    at["M2"] = run_attack("M2", A.m2, K.m2_cases(), "C2")
    at["M3"] = run_attack("M3", A.m3, K.m3_cases(), "C3")
    at["M4"] = run_attack("M4", A.m4, K.m4_cases(), "C4 restated")
    at["M5"] = run_attack("M5", A.m5, K.m5_cases(), "C5")
    at["M6"] = run_attack("M6", A.m6, K.m6_cases(), "C6")
    at["M7"] = run_attack("M7", A.m7, K.m7_cases(), "C7")
    at["M8"] = run_attack("M8", A.m8, K.m8_cases(), "C8")
    at["M9"] = run_attack("M9", A.m9, K.m9_cases(), "C9")
    at["M10"] = run_attack("M10", A.m10, K.m10_cases(), "C10")
    at["M11"] = run_attack("M11", A.m11, K.m11_cases(), "C11")
    at["M12"] = run_attack("M12", A.m12, K.m12_cases(), "C12")
    at["M13"] = run_attack("M13", Bk.m13, K.m13_cases(), "C13")
    at["M14"] = run_attack("M14", Bk.m14, K.m14_cases(), "C14")
    at["M15"] = run_attack("M15", Bk.m15, K.m15_cases(), "C15")
    at["M16"] = run_attack("M16", Bk.m16, K.m16_cases(), "C16")
    at["M17"] = run_attack("M17", Bk.m17, K.m17_cases(), "C17")
    at["M18"] = run_attack("M18", Bk.m18, K.m18_cases(), "C18")
    at["M19"] = run_attack("M19", Bk.m19, K.m19_cases(), "C19")
    at["M20"] = run_attack("M20", Bk.m20, K.m20_cases(), "C20")
    at["M21"] = run_attack("M21", Bk.m21, K.m21_cases(), "C21")

    # M22 needs the four dispersion choices M12 and M14 produced
    at["M22"] = run_attack("M22", Bk.m22, K.m22_cases(), "C22 restated")

    # M23 needs M11's dispersion choices on the real panel
    m23c = K.m23_cases()
    m11r = at["M11"]["real"]
    bridge_cis = {nm: (v["ci95"] if v else None)
                  for nm, v in m11r["by_dispersion"].items()}
    m23c["real"] = {"bridge_by_dispersion": bridge_cis,
                    "band_at_step_3": RV["band"], "rho_full": RV["rho_full"],
                    "rho_bridge": RV["rho_bridge"],
                    "min_segment_rho": RV["min_segment_rho"]}
    at["M23"] = run_attack("M23", Bk.m23, m23c, "C23")

    # M24 reads the three limbs
    limbs = {"M17": at["M17"]["real_verdict"], "M22": at["M22"]["real_verdict"],
             "M23": at["M23"]["real_verdict"]}
    man = WS / "manuscript"
    single_hits = []
    if man.exists():
        for p in man.rglob("*.md"):
            for i, line in enumerate(p.read_text(errors="ignore").splitlines(),
                                     start=1):
                if "single sentence" in line.lower() and "licens" in line.lower():
                    single_hits.append({"file": str(p.name), "line": i})
    m24c = {
        "control_false": {"limbs": {"M17": OVER, "M22": SURV, "M23": SURV},
                          "width_floor_fails": False, "bridge_spans_one": True,
                          "single_survives_in_manuscript": False},
        "control_true": {"limbs": {"M17": SURV, "M22": SURV, "M23": SURV},
                         "width_floor_fails": True, "bridge_spans_one": True,
                         "single_survives_in_manuscript": False},
        "real": {"limbs": limbs,
                 "width_floor_fails": bool(not RV["informative"]),
                 "bridge_spans_one": bool(RV["rho_bridge_ci95"][0] <= 1.0
                                          <= RV["rho_bridge_ci95"][1]),
                 "single_survives_in_manuscript": bool(single_hits)}}
    at["M24"] = run_attack("M24", Bk.m24, m24c, "C24 restated")

    at["M25"] = run_attack("M25", Bk.m25, K.m25_cases(), "C25")

    # ------------------------------------------------------------- M26
    log("")
    log("PART F to I")
    sha_before = Ck.sha256_of(HERE / "meascore.py")
    reach = {}
    reach["SYN-B"] = K.proc("SYN-B")["verdict"]
    reach["SYN-A"] = K.proc("SYN-A")["verdict"]
    reach["SYN-C1"] = K.proc("SYN-C1")["verdict"]
    # WEAKENED: a fat panel whose true contrast lands between the thresholds
    weak_state, weak_r = None, None
    for rf in (1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.4):
        fr, _ = S.core("W", r_fall=rf, stock_scale=60.0)
        pw = S.to_panel(fr)
        rr = M.run_procedure(pw, S.SYN_CHRONOLOGY, do_break_search=False)
        if rr["verdict"] == M.WEAKENED:
            weak_state, weak_r = rf, rr
            break
    reach["fat_intermediate_truth"] = weak_r["verdict"] if weak_r else None
    # UNDECIDABLE: a panel whose pre segment has no complete year before the
    # first documented change
    fr, _ = S.core("U", r_fall=3.0, y0=2015, y1=2025)
    pu = S.to_panel(fr)
    ru = M.run_procedure(pu, S.SYN_CHRONOLOGY, do_break_search=False)
    reach["no_pre_segment_panel"] = ru["verdict"]
    cfg2 = dict(stock_convention="Q4", alt_convention="mean4Q")
    cverd = {}
    for nm, req in (("SYN-A", M.COLLAPSES), ("SYN-B", M.SURVIVES),
                    ("SYN-C1", M.UNDERPOWERED), ("SYN-C2", M.UNDERPOWERED)):
        pan, ch, _ = S.make(nm)
        r1 = M.run_procedure(pan, ch, do_break_search=False)
        r2 = M.run_procedure(pan, ch, do_break_search=False, **cfg2)
        cverd[f"{nm}|configuration_1"] = {"required": req,
                                          "verdict": r1["verdict"],
                                          "pass": bool(r1["verdict"] == req)}
        cverd[f"{nm}|configuration_2"] = {"required": req,
                                          "verdict": r2["verdict"],
                                          "pass": bool(r2["verdict"] == req)}
    sha_after = Ck.sha256_of(HERE / "meascore.py")
    bad_module = HERE / "_m26_branch_probe.py"
    src = (HERE / "meascore.py").read_text()
    src_bad = src.replace("def h_screen(counts):",
                          'def h_screen(counts):\n'
                          '    if str(counts) == "mlar":\n'
                          '        return None')
    bad_module.write_text(src_bad)
    m26c = {
        "control_false": {"module_path": bad_module,
                          "sha_before": "x", "sha_after": "x",
                          "reachability": reach, "control_verdicts": cverd},
        "control_true": {"module_path": HERE / "meascore.py",
                         "sha_before": sha_before, "sha_after": sha_after,
                         "reachability": reach, "control_verdicts": cverd},
        "real": {"module_path": HERE / "meascore.py",
                 "sha_before": sha_before, "sha_after": sha_after,
                 "reachability": reach, "control_verdicts": cverd}}
    at["M26"] = run_attack("M26", Ck.m26, m26c, "C26 restated")
    bad_module.unlink(missing_ok=True)

    # ------------------------------------------------------------- M27
    scr_ew = {}
    fr = R.mlar_panel("1.7")
    for book, lab in (("regulated", "EW possessions, regulated book"),
                      ("non_regulated", "EW possessions, non-regulated book")):
        scr_ew[lab] = M.h_screen(fr[book]["poss29"].dropna())
    realised = "fail" if not RV["informative"] else "pass"
    demo = [{"name": k,
             "H_screen_at_phi_screen": v.get("H_screen_at_phi_screen"),
             "predicted": v.get("predicted_width_floor"),
             "realised": realised} for k, v in scr_ew.items()]
    # comparability probe
    q = R.qlabels(2005, 2025)
    rng = np.random.default_rng(0)
    mu = 800.0 * np.exp(-0.01 * np.arange(len(q)))
    sq = pd.Series(rng.poisson(mu).astype(float), index=q)
    months = np.repeat(mu / 3.0, 3)
    mvals = rng.poisson(months).astype(float)
    sm = pd.Series(mvals.reshape(-1, 3).sum(axis=1), index=q)
    seas = np.array([1.9, 0.6, 1.0, 0.5])[[int(x[-1]) - 1 for x in q]]
    s_seas = pd.Series(rng.poisson(mu * seas).astype(float), index=q)
    s_flat = pd.Series(rng.poisson(mu).astype(float), index=q)
    comp = {"COMP": {"H_a": M.h_screen(sq)["H_screen_at_phi_screen"],
                     "H_b": M.h_screen(sm)["H_screen_at_phi_screen"],
                     "note": "same relative profile and true dispersion, one "
                             "natively quarterly and one monthly aggregated"},
            "NONCOMP": {"H_seasonal": M.h_screen(s_seas)["H_screen_at_phi_screen"],
                        "H_flat": M.h_screen(s_flat)["H_screen_at_phi_screen"],
                        "note": "same true dispersion, one carrying strong "
                                "deterministic seasonality the screening fit "
                                "models"}}
    def demo_of(builder, tag, chron=None):
        def go(seed):
            pan = builder(seed)
            r = M.run_procedure(pan, chron or S.SYN_CHRONOLOGY,
                                do_break_search=False)
            rz = "fail" if not K.prim(r).get("informative") else "pass"
            d = []
            for b in M.books_of(pan):
                h = M.h_screen(pan[b]["num"])
                d.append({"name": f"{tag} {b}",
                          "H_screen_at_phi_screen":
                              h["H_screen_at_phi_screen"],
                          "predicted": h["predicted_width_floor"],
                          "realised": rz})
            return {"demonstration": d, "comparability": comp}
        return go
    dec_chron = dict(S.SYN_CHRONOLOGY)
    dec_chron["excluded_endpoint_years"] = [2016, 2017, 2020, 2021] + \
        list(range(2030, 2036))
    m27c = {"control_false": demo_of(lambda s: B.decline_panel(seed=s),
                                     "decline", dec_chron),
            "control_true": demo_of(lambda s: B.flat_screen_panel(seed=s),
                                    "flat"),
            "real": {"demonstration": demo, "comparability": comp}}
    at["M27"] = run_attack("M27", Ck.m27, m27c, "C27 restated")
    out["screening_statistic_on_primary_series"] = scr_ew

    # ------------------------------------------------------------- M28
    doc_r = rep
    brk_r, brk_scan = run_break_rule(ewp, P.EW_CHRONOLOGY,
                                     [(2009, 2015), (2018, 2025)],
                                     do_break_search=False)
    real_panels = [{"panel": "primary published series",
                    "documented_quarter": rep["segmentation"][
                        "first_documented_change"],
                    "break_quarter": brk_r.get("break_quarter"),
                    "segmentation_documentation": [
                        rep["segmentation"]["base_year"],
                        rep["segmentation"]["pre_end"],
                        rep["segmentation"]["post_base"],
                        rep["segmentation"]["terminal_year"]],
                    "segmentation_break": [
                        brk_r.get("segmentation", {}).get("base_year"),
                        brk_r.get("segmentation", {}).get("pre_end"),
                        brk_r.get("segmentation", {}).get("post_base"),
                        brk_r.get("segmentation", {}).get("terminal_year")],
                    "verdict_documentation": rep["verdict"],
                    "verdict_break": brk_r["verdict"],
                    "SE_documentation": RV["se_ln_rho_stable"],
                    "SE_break": K.prim(brk_r).get("se_ln_rho_stable")
                    if "variants" in brk_r else None}]
    def two_rules(builder, tag):
        def go(seed):
            pan = builder(seed)
            d = M.run_procedure(pan, S.SYN_CHRONOLOGY, do_break_search=False)
            b, _ = run_break_rule(pan, S.SYN_CHRONOLOGY,
                                  [(2009, 2015), (2018, 2025)],
                                  do_break_search=False)
            return {"panels": [{"panel": tag,
                                "verdict_documentation": d["verdict"],
                                "verdict_break": b["verdict"],
                                "break_quarter": b.get("break_quarter")}]}
        return go
    m28c = {
        "control_false": two_rules(
            lambda s: S.to_panel(S.core("NB280", r_fall=3.0, noise="nb",
                                        nb_phi=280.0, seed=s,
                                        planted=[("2012Q2", 5.0)])[0]),
            "a dispersed panel carrying a dominant undocumented break, on "
            "which the two rules return the same terminal verdict"),
        "control_true": two_rules(
            lambda s: B.step_panel("2016Q2", "2018Q2", 2.2, A0=4_000_000.0,
                                   seed=s),
            "documented date eight quarters before the largest break"),
        "real": {"panels": real_panels}}
    at["M28"] = run_attack("M28", Ck.m28, m28c, "C28 second clause")

    # -------------------------------------------------- screening panel
    log("")
    log("  building the screening panel")
    t0 = time.time()
    scr = B.screening_series(include_finer=True)
    rows = [B.screen_row(r) for r in scr]
    log(f"  {len(rows)} screening series in {round(time.time()-t0,1)}s")
    out["screening_panel"] = rows

    # ------------------------------------------------------------- M29
    def floor_rows(rws, extra=None):
        o = []
        for r in rws:
            if r["H_screen_at_phi_screen"] is None:
                continue
            o.append({"name": r["name"], "publisher": r["publisher"],
                      "grain": r["grain"],
                      "event_floor": bool(r["event_floor_pass"]),
                      "width_floor": bool(r["H_screen_at_phi_screen"] >= 1.0),
                      "H_screen_at_phi_screen": r["H_screen_at_phi_screen"],
                      "min_endpoint_year_total":
                          r["min_endpoint_year_total"]})
        return o + (extra or [])
    def thin_row_at(seed):
        thin = S.make("SYN-THIN", seed=seed)[0]
        h = M.h_screen(thin["non_regulated"]["num"])
        return {"name": "SYN-THIN, thin book", "publisher": "synthetic",
                "grain": "national",
                "event_floor": bool(h["event_floor_pass"]),
                "width_floor": bool(h["H_screen_at_phi_screen"] >= 1.0),
                "H_screen_at_phi_screen": h["H_screen_at_phi_screen"],
                "min_endpoint_year_total": h["min_endpoint_year_total"]}
    thin_row = thin_row_at(0)
    fat_rows = [{"name": f"fat dispersed {i}", "publisher": "synthetic",
                 "grain": "national", "event_floor": True,
                 "width_floor": False, "H_screen_at_phi_screen": 0.05,
                 "min_endpoint_year_total": 50000.0} for i in range(10)]
    m29c = {"control_false": lambda s: {
                "series": floor_rows(rows, [thin_row_at(s)]),
                "finer_grain_run": True},
            "control_true": {"series": fat_rows, "finer_grain_run": True},
            "real": {"series": floor_rows(rows), "finer_grain_run": True}}
    at["M29"] = run_attack("M29", Ck.m29, m29c, "C29")
    out["SYN_THIN_screening_row"] = thin_row

    # ------------------------------------------------------------- M30
    log("  assembling the second published series")
    ie = P.ie_panel()
    ied = P.ie_raw()
    recs = {"n_cells": 0, "n_cells_failing": 0, "rule":
            "publisher's own stock-flow identity across the Repossessions "
            "block: stock at end of quarter = stock at beginning + "
            "repossessed on foot of an order + voluntarily surrendered "
            "- disposed, to 0.5 per cent", "failures": []}
    for (dt, ent, fmt), g in ied.groupby(["quarter", "Entity Group",
                                          "Format"]):
        def val(lbl):
            m = g[(g["Row"] == lbl) & (g["Observation Type"] == "Number")]
            return float(m["n_accounts"].sum()) if len(m) else np.nan
        beg = val("Repossessions: Residential properties in possession at "
                  "beginning of quarter")
        end = val("Repossessions: Residential properties in possession at "
                  "end of quarter")
        on = val(P.IE_NUM_ROWS[0])
        vo = val(P.IE_NUM_ROWS[1])
        di = val("Repossessions: properties disposed")
        if not np.isfinite([beg, end, on, vo, di]).all():
            continue
        recs["n_cells"] += 1
        pred = beg + on + vo - di
        if abs(pred - end) > 0.005 * max(abs(end), 1.0):
            recs["n_cells_failing"] += 1
            if len(recs["failures"]) < 20:
                recs["failures"].append({"quarter": dt, "entity": ent,
                                         "format": fmt,
                                         "identity_residual":
                                             M.rnd(pred - end, 3),
                                         "end_of_quarter_stock": M.rnd(end, 3)})
    ie_years = M.complete_years(ie)
    presence = {b: {"complete_years": M.complete_years({b: ie[b]}),
                    "first_quarter": ie[b].index[0],
                    "last_quarter": ie[b].index[-1],
                    "n_quarters": len(ie[b])} for b in M.books_of(ie)}
    ie_seg = M.segment(ie, {"moves": [{"quarter": "2019Q3",
                                       "moves_window": True}],
                            "excluded_endpoint_years": [2020, 2021],
                            "buffer_quarters": 6})
    need = []
    if ie_seg["status"] == "segmented":
        need = [ie_seg["base_year"], ie_seg["pre_end"], ie_seg["post_base"],
                ie_seg["terminal_year"]]
    missing = [f"{b}|{y}" for b in M.books_of(ie) for y in need
               if M.book_year(ie[b], y, "Q4") is None]
    pdh = P.ie_panel(formats=("PDH",))
    coll = None
    try:
        bl = M.books_of(ie)
        cA = M.cells_for(ie, need, "Q4") if need else {}
        cB = M.cells_for(pdh, need, "Q4") if need else {}
        if need and all(v is not None for v in list(cA.values()) + list(
                cB.values())):
            ra = M.rho_of(cA, bl, need[0], need[3])
            rb = M.rho_of(cB, bl, need[0], need[3])
            coll = abs(ra - rb) / abs(rb)
    except Exception:                                            # noqa: BLE001
        coll = None
    flow_rel, stock_rel, small = [], [], []
    for (dt, ent, fmt), g in ied.groupby(["quarter", "Entity Group",
                                          "Format"]):
        def val(lbl):
            m = g[(g["Row"] == lbl) & (g["Observation Type"] == "Number")]
            return float(m["n_accounts"].sum()) if len(m) else np.nan
        beg = val("Repossessions: Residential properties in possession at "
                  "beginning of quarter")
        end = val("Repossessions: Residential properties in possession at "
                  "end of quarter")
        on = val(P.IE_NUM_ROWS[0])
        vo = val(P.IE_NUM_ROWS[1])
        di = val("Repossessions: properties disposed")
        if not np.isfinite([beg, end, on, vo, di]).all() or end <= 0:
            continue
        flow_rel.append(abs(beg + on + vo - di - end) / end)
        stock_rel.append(abs(end - beg) / end)
        small.append(bool(on + vo < 0.5 * end))
    med_flow = float(np.median(flow_rel)) if flow_rel else None
    med_stock = float(np.median(stock_rel)) if stock_rel else None
    is_flow = bool(med_flow is not None and med_stock is not None
                   and med_flow < med_stock
                   and np.mean(small) > 0.5)
    flow_check = {
        "cells_tested": len(flow_rel),
        "median_relative_residual_reading_the_two_rows_as_flows":
            M.rnd(med_flow, 6),
        "median_relative_residual_reading_them_as_a_stock":
            M.rnd(med_stock, 6),
        "share_of_cells_where_the_two_rows_are_below_half_the_stock":
            M.rnd(float(np.mean(small)), 4),
        "verdict": ("flow" if is_flow else "not established as a flow")}
    m30_real = {"reconciliation": recs, "missing_endpoint_cells": missing,
                "numerator_is_a_flow": is_flow,
                "flow_check": flow_check, "cell_presence": presence,
                "format_collapse_relative_change": M.rnd(coll, 6)
                if coll is not None else None,
                "segmentation_probe": ie_seg}
    m30c = {"control_false": {"reconciliation": {"n_cells": 100,
                                                 "n_cells_failing": 100,
                                                 "rule": "third unpublished "
                                                         "book absorbs 10 per "
                                                         "cent of both items"},
                              "missing_endpoint_cells": [],
                              "numerator_is_a_flow": True,
                              "flow_check": None},
            "control_true": {"reconciliation": {"n_cells": 100,
                                                "n_cells_failing": 0,
                                                "rule": "exact"},
                             "missing_endpoint_cells": [],
                             "numerator_is_a_flow": True, "flow_check": None},
            "real": m30_real}
    at["M30"] = run_attack("M30", Ck.m30, m30c, "C30")

    # ------------------------------------------------------------- M31
    chron_path = WS / "data" / "raw" / "second-series-chronology.json"
    chron_obj = {
        "publisher": "Central Bank of Ireland",
        "publication_sought": "Residential Mortgage Arrears and "
                              "Repossessions Statistics, quarterly "
                              "commentary",
        "status": "NOT ON DISK. No Central Bank of Ireland commentary "
                  "document is present in this workspace, and this ANALYST "
                  "performed no download. Every entry below is therefore "
                  "recorded UNEVIDENCED with no quotation, rather than "
                  "dated from the data, which the procedure forbids.",
        "entries": [
            {"id": "non-bank reporting population phase-in",
             "class": "SEGMENTATION-CRITICAL", "publication_title": None,
             "publication_date": None, "page": None, "quotation": "",
             "assigned_quarter": None},
            {"id": "arrears duration bucket regime change, first",
             "class": "SEGMENTATION-CRITICAL", "publication_title": None,
             "publication_date": None, "page": None, "quotation": "",
             "assigned_quarter": None},
            {"id": "arrears duration bucket regime change, second",
             "class": "SEGMENTATION-CRITICAL", "publication_title": None,
             "publication_date": None, "page": None, "quotation": "",
             "assigned_quarter": None},
            {"id": "bank to non-bank loan portfolio transfers",
             "class": "SEGMENTATION-CRITICAL", "publication_title": None,
             "publication_date": None, "page": None, "quotation": "",
             "assigned_quarter": None}]}
    chron_path.write_text(json.dumps(chron_obj, indent=1))
    chron_sha = Ck.sha256_of(chron_path)
    chron_obj["sha256"] = chron_sha
    m31c = {
        "control_false": {"chronology": {"sha256": "cf", "entries": [
            {"id": "x", "class": "SEGMENTATION-CRITICAL",
             "publication_title": "t", "publication_date": "2020-01-01",
             "page": 4, "quotation": "the transfers took place in 2019",
             "assigned_quarter": "2019Q3"}]},
                          "sha_recorded_before_panel_load": True},
        "control_true": {"chronology": {"sha256": "ct", "entries": [
            {"id": "x", "class": "SEGMENTATION-CRITICAL",
             "publication_title": "t", "publication_date": "2020-01-01",
             "page": 4, "quotation": "transfers are reflected from Q3 2019",
             "assigned_quarter": "2019Q3"}]},
                         "sha_recorded_before_panel_load": True},
        "real": {"chronology": chron_obj,
                 "sha_recorded_before_panel_load": True}}
    at["M31"] = run_attack("M31", Ck.m31, m31c, "C31")

    # -------------------------------------------------------- M32 and M33
    fallback = (at["M30"]["real_verdict"] == OVER
                or at["M31"]["real_verdict"] == OVER)
    out["spec_section_3_3_fallback"] = {
        "fires": bool(fallback),
        "trigger": ("M31 OVERTURNED: the second series' reclassification "
                    "dates cannot be established from the publisher's own "
                    "documentation to a quarter, because no publisher "
                    "documentation is on disk and no download was made"),
        "consequence": ("the second full application is DELETED rather than "
                        "weakened; M32 is void and M33 is OVERTURNED by "
                        "cardinality 1, per section 6 of the register")}
    m32c = {"control_false": {"control_verdicts": {"SYN-A": {"pass": True}},
                              "tiling_residual": 1e-3, "raised": False,
                              "state": M.UNDERPOWERED, "deterministic": True},
            "control_true": {"control_verdicts": {
                k: {"pass": v["pass"]} for k, v in cverd.items()
                if k.endswith("configuration_2")},
                "tiling_residual": 0.0, "raised": False,
                "state": M.UNDERPOWERED, "deterministic": True},
            "real": None}
    at["M32"] = run_attack("M32", Ck.m32, m32c, "C32 restated")
    at["M32"]["real_verdict"] = "VOID"
    at["M32"]["reportable_verdict"] = "VOID"
    at["M32"]["void_reason"] = out["spec_section_3_3_fallback"]["consequence"]

    demo_set = [{"series": "primary published series, two labelled books",
                 "state": rep["verdict"],
                 "reason": rep["decision"]["reason"]}]
    m33c = {"control_false": {"demonstration": [
        {"series": "a", "state": M.UNDERPOWERED, "reason": "width floor"},
        {"series": "b", "state": M.UNDERPOWERED, "reason": "event floor"}]},
        "control_true": {"demonstration": [
            {"series": "a", "state": M.UNDERPOWERED, "reason": "width floor"},
            {"series": "b", "state": M.SURVIVES, "reason": "lower bound"}]},
        "real": {"demonstration": demo_set}}
    at["M33"] = run_attack("M33", Ck.m33, m33c, "C33")

    # -------------------------------------------------------- M34 and M35
    pois = [B.screen_row(r) for r in B.poisson_screen_series()]
    nbs = [B.screen_row(r) for r in B.nb_screen_series([100] * 10)]
    m34c = {"control_false": lambda s: {
                "series": [B.screen_row(r)
                           for r in B.poisson_screen_series(seed=s)]},
            "control_true": lambda s: {
                "series": [B.screen_row(r)
                           for r in B.nb_screen_series([100] * 10, seed=s)]},
            "real": {"series": rows}}
    at["M34"] = run_attack("M34", Ck.m34, m34c, "C34")

    target = "EW possessions, regulated book"
    nat = [r for r in rows if r["grain"] == "national"]
    lopo = {}
    hs_all = {r["name"]: r["H_screen_at_phi_min_grid"] for r in nat
              if r["H_screen_at_phi_min_grid"] is not None}
    for pub in sorted({r["publisher"] for r in nat}):
        sub = {r["name"]: r["H_screen_at_phi_min_grid"] for r in nat
               if r["publisher"] != pub
               and r["H_screen_at_phi_min_grid"] is not None}
        if target in sub:
            lopo[pub] = sorted(sub, key=sub.get).index(target) + 1
    tgt_row = [r for r in nat if r["name"] == target]
    m35c = {"control_false": lambda s: {
                "series": tgt_row + [B.screen_row(r) for r in
                                     B.poisson_screen_series(n=9, seed=s)],
                "target": target},
            "control_true": lambda s: {
                "series": tgt_row + [B.screen_row(r) for r in
                                     B.nb_screen_series(
                                         [10, 25, 50, 75, 100, 200, 300, 500,
                                          800], seed=s)],
                "target": target},
            "real": {"series": nat, "target": target,
                     "leave_one_publisher_out": lopo}}
    at["M35"] = run_attack("M35", Ck.m35, m35c, "C35")

    # -------------------------------------------------------- M36 and M37
    r2 = json.loads((ATTACKS / "v2r2_results.json").read_text())
    a3 = r2["attacks"]["R2-A3"]
    recorded = {"control_true_verdict": a3["controls"]["control_true"][
        "verdict"],
        "control_true_fires": a3["controls"]["control_true"]["fires"],
        "admissible": a3.get("admissible"),
        "attack_verdict": a3.get("verdict")}
    proto = (STRAT / "ADVERSARIAL-PROTOCOL-V2.md").read_text()
    flat_proto = " ".join(proto.split())
    sents = [x.strip() + "." for x in flat_proto.split(". ") if x.strip()]
    regtxt = (ATTACKS / "ATTACK-REGISTER-R2.md").read_text()
    lines = regtxt.splitlines()
    a3_start = next(i for i, ln in enumerate(lines)
                    if ln.startswith("## R2-A3."))
    a3_end = next(i for i, ln in enumerate(lines)
                  if i > a3_start and ln.startswith("## "))
    a3_text = " ".join(" ".join(lines[a3_start:a3_end]).split())
    reg_hits = []
    for x in a3_text.split(". "):
        if Ck.CTRL_TRUE_PAT.search(x):
            reg_hits.append({"section": "R2-A3", "text": x.strip()[:220]})
    m36c = {
        "control_false": {"recorded": recorded,
                          "protocol_sentences": ["a protocol with no control "
                                                 "requirement of any kind"],
                          "register_true_control_hits": []},
        "control_true": {"recorded": recorded,
                         "protocol_sentences": [
                             "a control built so the claim is TRUE must "
                             "return SURVIVES"],
                         "register_true_control_hits": []},
        "real": {"recorded": recorded, "protocol_sentences": sents,
                 "register_true_control_hits": reg_hits}}
    at["M36"] = run_attack("M36", Ck.m36, m36c, "C36")

    def sweep_intensity(i_r_core=0.05, ratios=(0.05, 0.1, 0.2, 0.5, 0.8, 1.0,
                                               1.25, 2, 5, 10, 20),
                        i_n_core=None):
        o = []
        for r in ratios:
            kw = dict(r_fall=1.0, i_sc=i_r_core * r, noise="none")
            fr, _ = S.core("sweep", **kw)
            pan = S.to_panel(fr)
            if i_n_core is not None:
                fr2, _ = S.core("sweep2", r_fall=1.0, i_sc=i_r_core * r,
                                noise="none")
                pan = S.to_panel(fr2)
            bl = M.books_of(pan)
            c = M.cells_for(pan, [2009, 2025], "mean4Q")
            rf = M.rho_of(c, bl, 2009, 2025)
            o.append({"ratio": r, "rho_full": M.rnd(rf, 8),
                      "ln_rho_full": M.rnd(float(np.log(rf)), 8)})
        return o

    def sweep_stock(ratio=1.0, stocks=(10_000, 40_000, 80_000, 160_000)):
        o = []
        for st in stocks:
            fr, _ = S.core("st", r_fall=1.0, i_sc=0.05 * ratio, sc_a0=st,
                           noise="none")
            pan = S.to_panel(fr)
            bl = M.books_of(pan)
            c = M.cells_for(pan, [2009, 2025], "mean4Q")
            rf = M.rho_of(c, bl, 2009, 2025)
            o.append({"sc_stock": st, "rho_full": M.rnd(rf, 8),
                      "ln_rho_full": M.rnd(float(np.log(rf)), 8)})
        return o

    quote = None
    for x in a3_text.split(". "):
        if "apparent confirmation" in x.lower():
            quote = " ".join(x.strip().split()[:15])
            break
    heads = {"R2A3_control_false_literal_rho_headline":
             aj["cross_checks"]["R2A3_control_false_literal_rho_headline"],
             "R2A3_control_false_mirror_rho_headline":
             aj["cross_checks"]["R2A3_control_false_mirror_rho_headline"],
             "control_A_rho_full": K.prim(K.proc("SYN-A"))["rho_full"]}
    # a construction where the sign is governed by moved stock, not intensity
    cf_sw = []
    for r in (0.05, 0.1, 0.2, 0.5, 0.8, 1.0, 1.25, 2, 5, 10, 20):
        fr, _ = S.core("cf", r_fall=1.0, i_sc=0.05 * r, noise="none",
                       i_r_core=0.02)
        pan = S.to_panel(fr)
        bl = M.books_of(pan)
        c = M.cells_for(pan, [2009, 2025], "mean4Q")
        cf_sw.append({"ratio": r,
                      "ln_rho_full": M.rnd(float(np.log(
                          M.rho_of(c, bl, 2009, 2025))), 8)})
    m37c = {
        "control_false": {"recorded_headlines": heads,
                          "register_apparent_confirmation_quote": quote,
                          "intensity_sweep": cf_sw,
                          "stock_sweep": sweep_stock()},
        "control_true": {"recorded_headlines": heads,
                         "register_apparent_confirmation_quote": quote,
                         "intensity_sweep": sweep_intensity(),
                         "stock_sweep": sweep_stock()},
        "real": {"recorded_headlines": heads,
                 "register_apparent_confirmation_quote": quote,
                 "intensity_sweep": sweep_intensity(),
                 "stock_sweep": sweep_stock()}}
    at["M37"] = run_attack("M37", Ck.m37, m37c, "C37")

    # ------------------------------------------------------------ summary
    out["attacks"] = at
    tally = {}
    for nm, a in at.items():
        tally[nm] = {"control_false": a["control_false_verdict"],
                     "control_true": a["control_true_verdict"],
                     "admissible": a["attack_admissible"],
                     "real": a["real_verdict"],
                     "reportable": a["reportable_verdict"]}
    out["admissibility_table"] = tally
    out["summary"] = {
        "n_attacks": len(at),
        "n_admissible": sum(1 for a in at.values() if a["attack_admissible"]),
        "n_inadmissible": sum(1 for a in at.values()
                              if not a["attack_admissible"]),
        "admissible_and_SURVIVES": [k for k, a in at.items()
                                    if a["attack_admissible"]
                                    and a["real_verdict"] == SURV],
        "admissible_and_WEAKENED": [k for k, a in at.items()
                                    if a["attack_admissible"]
                                    and a["real_verdict"] == WEAK],
        "admissible_and_OVERTURNED": [k for k, a in at.items()
                                      if a["attack_admissible"]
                                      and a["real_verdict"] == OVER],
        "inadmissible": [k for k, a in at.items()
                         if not a["attack_admissible"]]}
    out["deviations"] = DEVIATIONS
    out["log"] = LOG
    out["seconds_total"] = round(time.time() - t_start, 1)
    (RESULTS / "measurement.json").write_text(json.dumps(out, indent=1,
                                                         default=str))
    log("")
    log(f"wrote {RESULTS / 'measurement.json'}  "
        f"({out['seconds_total']}s total)")
    return out


if __name__ == "__main__":
    main()
