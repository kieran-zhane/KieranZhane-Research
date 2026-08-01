"""Run the UK-37 restriction test exactly as registered.

  attacks/RESTRICTION-TEST-REGISTER.md  ->  attacks/v2r3_restriction.json
                                            attacks/restriction_test_results.json
                                            attacks/V2-RESTRICTION-RUN.md (by hand)

Order is binding: controls first, then the power check, then the real verdict.
SEED=0, deterministic, no network, no new downloads.
"""

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import r2common as R                                             # noqa: E402
import r3core as K                                               # noqa: E402
import r3controls as C                                           # noqa: E402

ATTACKS = WS / "attacks"
INTER = ATTACKS / "v2r3_intermediate"
INTER.mkdir(parents=True, exist_ok=True)
LOG = K.Tee if hasattr(K, "Tee") else None


class Tee:
    def __init__(self, path):
        self.f = open(path, "w")

    def __call__(self, *a):
        s = " ".join(str(x) for x in a)
        print(s)
        self.f.write(s + "\n")
        self.f.flush()

    def close(self):
        self.f.close()


# ------------------------------------------------ documentary perimeter dates
PERIMETER_DATES = [
    {"date": "2004-10-31", "quarter": "2004Q4", "event":
     "Mortgage Day. First-charge owner-occupier loans originated before this "
     "date are not regulated mortgage contracts and sit in the non-regulated "
     "book for their whole life. Continuous runoff, not a dated break.",
     "used_to_move_a_window": False,
     "source": "FSMA 2000 (Regulated Activities) Order 2001, art. 61; "
               "commencement 31 October 2004"},
    {"date": "2014-04-01", "quarter": "2014Q2", "event":
     "Consumer credit regulation transfers from the OFT to the FCA. Candidate "
     "perimeter and reporting-population date.",
     "used_to_move_a_window": "only via the mechanical integrity branch",
     "source": "Financial Services Act 2012; FCA CONC"},
    {"date": "2015-03-21", "quarter": "2015Q2", "event":
     "Opening of the MCD early-adoption period. Candidate smearing date.",
     "used_to_move_a_window": "only via the mechanical integrity branch",
     "source": "Mortgage Credit Directive Order 2015 (SI 2015/910)"},
    {"date": "2016-03-21", "quarter": "2016Q2", "event":
     "MCD implementation. Second charge into MCOB; consumer buy-to-let regime "
     "begins. Break treated as smeared across 2016Q1 to 2016Q3.",
     "used_to_move_a_window": True,
     "source": "Directive 2014/17/EU; SI 2015/910"},
    {"date": "2016-04-01", "quarter": "2016Q2", "event":
     "SDLT surcharge on additional properties. Not a perimeter move but a "
     "genuine buy-to-let shock on the same date, so 2016 may not be treated "
     "as clean.",
     "used_to_move_a_window": True,
     "source": "Finance Act 2016, s.128 and Sch.11"},
    {"date": "2017-04-06", "quarter": "2017Q2", "event":
     "Section 24 phase-in: restriction of buy-to-let finance cost relief. A "
     "real non-regulated-book shock inside the early post window. Reported as "
     "a limitation, not used to move a window.",
     "used_to_move_a_window": False,
     "source": "Finance (No. 2) Act 2015, s.24"},
    {"date": "2020-03-26", "quarter": "2020Q1", "event":
     "COVID stay on possession proceedings begins in England and Wales; FCA "
     "payment deferrals suppress recorded arrears asymmetrically.",
     "used_to_move_a_window": "no endpoint may be 2020 or 2021",
     "source": "CPR PD 51Z; FCA mortgage payment deferral guidance"},
    {"date": "2021-05-31", "quarter": "2021Q2", "event":
     "End of the COVID stay on possession proceedings in England and Wales.",
     "used_to_move_a_window": "no endpoint may be 2020 or 2021",
     "source": "CPR 55.29 as amended"},
    {"date": "2023-06-26", "quarter": "2023Q2", "event":
     "Mortgage Charter. A conduct event INSIDE the claimed mechanism; it must "
     "NOT be excluded by any window.",
     "used_to_move_a_window": False,
     "source": "HM Treasury Mortgage Charter, June 2023"},
]


DEVIATIONS = [
    {"item": "phi regression, level break between the two blocks of the union",
     "registered": "quasi-Poisson fit of log P_b,q on trend plus quarter "
                   "seasonals over the union of the adjudicating windows",
     "implemented": "the same fit plus ONE indicator for the post-bridge "
                    "block. Both specifications are computed, both are "
                    "printed, and the ladder is re-run under the literal one "
                    "as a downgrade-only sensitivity.",
     "why": "the union is 2009Q1-2015Q4 joined to 2018Q1-TQ4 with the bridge "
            "excised, so a single trend across the gap charges the excised "
            "relabelling step to dispersion. On the registered controls the "
            "literal fit returns phi of 2.2 (A), 2.3 (B), 10.3 (C1) and 13.8 "
            "(C2), against the register's own statement that on the controls "
            "'estimated phi is near 1 and the power floor is exercised by "
            "cell size rather than by dispersion'. The segment indicator "
            "absorbs exactly that step and nothing else.",
     "effect_on_the_verdict": "none. On the real panel phi is 280.05 with the "
                              "indicator and 292.77 without it; both are far "
                              "above the 18.13 the width floor allows at "
                              "these counts, and both give UNDERPOWERED."},
    {"item": "the bridge window in the non-primary variants",
     "registered": "BRIDGE, excised: 2015 to 2018 (or 2013 to 2018 under the "
                   "fallback). No bridge is stated for V3.",
     "implemented": "each variant's bridge is the gap between its own pre end "
                    "and its own post base: V1 and V4 2015-2018, V2 "
                    "2013-2018, V3 2015-2019.",
     "why": "that is the only definition under which the register's required "
            "tiling identity rho_full = rho_pre x rho_bridge x rho_post holds "
            "for every variant. It reproduces the registered bridge exactly "
            "for V1, V2 and V4.",
     "effect_on_the_verdict": "none; the reclassification finding is read off "
                              "the primary variant, whose bridge is the "
                              "registered 2015-2018."},
    {"item": "the break set for the R2-A3 step 2 estimator at 2015Q2",
     "registered": "run the R2-A3 step 2 level-shift estimator unchanged at "
                   "2014Q2 and 2015Q2, with the break set at the tested date",
     "implemented": "at 2014Q2, R2-A3's registered break set exactly, "
                    "['2014Q2','2016Q2','2020Q1'], target 2014Q2. At 2015Q2, "
                    "the same set with the tested pre-window date substituted "
                    "for the other pre-window candidate, "
                    "['2015Q2','2016Q2','2020Q1'], target 2015Q2. Four "
                    "further specifications (single-break and joint) are "
                    "computed and printed as supplementary.",
     "why": "2015Q2 is not in R2-A3's break set, and 2014Q2 and 2015Q2 are "
            "four quarters apart, so carrying both dummies alongside a linear "
            "trend is near-collinear. Substitution keeps exactly one "
            "pre-window break dummy in the model, as R2-A3 had.",
     "effect_on_the_verdict": "none. The integrity branch does not fire under "
                              "the primary specification (|gamma_R - gamma_N| "
                              "= 0.245 at 2014Q2 and 0.277 at 2015Q2, both "
                              "below 0.35), nor under three of the four "
                              "supplementary ones; and because step 3(c) "
                              "makes the worse informative variant govern "
                              "regardless, the branch can only change which "
                              "variant is allowed to be BETTER."},
    {"item": "width floor read on the governing interval as well as on SE",
     "registered": "SE(ln rho_stable) <= 0.20, equivalently the ratio of "
                   "upper to lower 95 per cent bound is at or below 2.20",
     "implemented": "the floor fails if the analytic SE exceeds 0.20 OR if "
                    "the governing (wider of analytic and Monte Carlo) "
                    "interval ratio exceeds 2.20.",
     "why": "the register gives the two as equivalent; they separate only "
            "when register rule 2 makes a Monte Carlo interval govern. Taking "
            "both is the conservative reading.",
     "effect_on_the_verdict": "none on the real panel, where no cell is below "
                              "50 possessions and no Monte Carlo interval is "
                              "computed."},
    {"item": "control arrears stocks are not redrawn",
     "registered": "all control counts are Poisson draws about the stated "
                   "means with SEED = 0",
     "implemented": "quarterly POSSESSION counts are Poisson draws with "
                    "SEED = 0; arrears stocks are the construction's exact "
                    "means.",
     "why": "the register's inference section fixes arrears stocks as fixed "
            "administrative counts, and its control section says "
            "'quarterly possession counts are generated as Poisson draws'. "
            "Redrawing the denominator would contradict the stated variance "
            "model.",
     "effect_on_the_verdict": "none; all four controls return their required "
                              "verdicts."},
]


def mlar_note_changes(log):
    """MLAR reporting-instruction changes, enumerated from the workbook notes
    rather than hand-listed (register: 'from that source')."""
    xl = pd.ExcelFile(R.V.MLAR_XLSX)
    pat = re.compile(r"(20\d\d)\s*Q\s*([1-4])|Q\s*([1-4])\s*(20\d\d)", re.I)
    hits, seen = [], set()
    for sh in xl.sheet_names:
        t = pd.read_excel(R.V.MLAR_XLSX, sheet_name=sh, header=None)
        for i in range(len(t)):
            for j in range(min(t.shape[1], 4)):
                v = t.iloc[i, j]
                if not isinstance(v, str) or len(v) < 25 or not pat.search(v):
                    continue
                low = v.lower()
                if not any(w in low for w in ["report", "revis", "included in",
                                              "moved", "category", "sale",
                                              "correction", "improvement"]):
                    continue
                qs = sorted({(f"{m.group(1)}Q{m.group(2)}" if m.group(1)
                              else f"{m.group(4)}Q{m.group(3)}")
                             for m in pat.finditer(v)})
                key = (v.strip()[:120], tuple(qs))
                if key in seen:
                    continue
                seen.add(key)
                hits.append({"sheet": sh, "row": int(i), "quarters": qs,
                             "text": v.strip()[:300]})
    log("  MLAR reporting-instruction changes recorded in the workbook notes "
        f"({len(hits)} distinct):")
    for h in hits:
        log(f"    [{h['sheet']}] {','.join(h['quarters']):18s} {h['text'][:140]}")
    return hits


def main():
    log = Tee(INTER / "run_restriction.log")
    out = {"script": "code/v2r3/run_restriction.py",
           "register": "attacks/RESTRICTION-TEST-REGISTER.md",
           "seed": K.SEED, "monte_carlo_draws": K.NB_DRAWS,
           "run_order": ["positive controls", "power check", "real verdict"],
           "deviations": DEVIATIONS}

    # ---------------------------------------------------------- provenance
    log("=" * 78)
    log("UK-37 RESTRICTION TEST  (adversarial protocol v2, round three)")
    log("=" * 78)
    path = R.V.MLAR_XLSX
    out["panel"] = {
        "path": str(path),
        "sha256": K.sha256_of(path),
        "sheet": "1.7 (arrears in detail, unsecuritised and securitised)",
        "loader": "code/v2r2/r2common.py mlar_panel() -- the headline's own "
                  "assembly; no re-derivation of books, arrears or possessions",
        "sub_tables": {"regulated": "section A", "non_regulated": "section B"},
        "items": {"possessions": "item 29, new possessions in quarter",
                  "arrears_cases": "item 5, accounts in arrears >= 1.5 per "
                                   "cent of balance"}}
    log(f"panel  {path}")
    log(f"sha256 {out['panel']['sha256']}")

    # ------------------------------------------- documentary perimeter dates
    log("")
    log("PERIMETER AND REPORTING-BASIS DATES, from documentation not data")
    for d in PERIMETER_DATES:
        log(f"  {d['date']}  {d['quarter']}  {d['event'][:110]}")
    out["perimeter_dates"] = PERIMETER_DATES
    out["mlar_note_changes"] = mlar_note_changes(log)

    # ------------------------------------------------------------- CONTROLS
    log("")
    log("=" * 78)
    log("STEP 0  POSITIVE CONTROLS, run through the same code path unchanged")
    log("=" * 78)
    controls = {}
    for nm, kw, required, desc in C.CONTROLS:
        log("")
        log(f"--- {nm}: {desc}")
        log(f"    required verdict: {required}")
        panel, truth = C.build(**kw)
        res = K.run_test(panel, nm, log=log, do_break_search=False)
        got = res["decision"]["verdict"]
        ok = (got == required)
        log(f"    RESULT {got}   required {required}   {'PASS' if ok else 'FAIL'}")
        controls[nm] = {"required": required, "verdict": got, "pass": bool(ok),
                        "description": desc, "construction": truth,
                        "result": res}
        if nm == "control_C2":
            floors = res["decision"].get("failing_floors", [])
            named = any(f.startswith("event floor") for f in floors)
            controls[nm]["event_floor_named"] = bool(named)
            log(f"    event floor named as a failing floor: {named}")

    # noiseless audit of the registered arithmetic
    audit = {}
    for kind, rfall, pred in [
            ("A", 1.0, {"rho_pre": 1.000, "rho_post": 1.000,
                        "rho_bridge": 2.9904, "rho_full": 2.9904,
                        "rho_stable": 1.000}),
            ("B", 3.0, {"rho_pre": 1.5098, "rho_post": 1.5177,
                        "rho_bridge": 3.4947, "rho_full": 8.0079,
                        "rho_stable": 2.7747})]:
        p, _ = C.build(kind=kind, r_fall=rfall, noise=False)
        c = K.cells_for(p, [2009, 2015, 2018, 2025], "mean4Q")
        rp, rb = K.rho_of(c, 2009, 2015), K.rho_of(c, 2015, 2018)
        rq, rf = K.rho_of(c, 2018, 2025), K.rho_of(c, 2009, 2025)
        rs = float(np.exp((16 / 13.0) * (np.log(rp) + np.log(rq))))
        audit[f"control_{kind}"] = {
            "computed": {"rho_pre": K.r(rp, 5), "rho_post": K.r(rq, 5),
                         "rho_bridge": K.r(rb, 5), "rho_full": K.r(rf, 5),
                         "rho_stable": K.r(rs, 5)},
            "register_states": pred,
            "max_abs_rel_diff_pct": K.r(max(
                abs(100 * (g - pred[kk]) / pred[kk]) for kk, g in
                [("rho_pre", rp), ("rho_post", rq), ("rho_bridge", rb),
                 ("rho_full", rf), ("rho_stable", rs)]), 4)}
    out["control_construction_audit_noiseless"] = audit
    log("")
    log("  noiseless audit of the registered control arithmetic:")
    for kk, vv in audit.items():
        log(f"    {kk}: max |rel diff| vs the register's own figures "
            f"{vv['max_abs_rel_diff_pct']:.3f} per cent")

    out["controls"] = controls
    a_ok = controls["control_A"]["pass"]
    b_not_collapsed = controls["control_B"]["verdict"] != K.COLLAPSES
    c_ok = (controls["control_C1"]["pass"] and controls["control_C2"]["pass"]
            and controls["control_C2"].get("event_floor_named", False))
    admissible = bool(a_ok and b_not_collapsed and c_ok)
    out["admissibility"] = {
        "control_A_returns_COLLAPSES": bool(a_ok),
        "control_B_returns_SURVIVES": bool(controls["control_B"]["pass"]),
        "control_B_not_COLLAPSES": bool(b_not_collapsed),
        "control_C1_UNDERPOWERED": bool(controls["control_C1"]["pass"]),
        "control_C2_UNDERPOWERED_with_event_floor_named": bool(c_ok),
        "test_admissible": admissible,
        "rule": ("register: control A must return COLLAPSES or the test is "
                 "deleted; a test returning COLLAPSES on control B is broken "
                 "the other way and equally inadmissible; C1 and C2 must "
                 "return UNDERPOWERED or the power floor is not implemented "
                 "as registered and the run is void")}
    log("")
    log(f"  ADMISSIBLE: {admissible}")
    if not admissible:
        log("  the test is INADMISSIBLE; the real-data result is not reported")
        (ATTACKS / "v2r3_restriction.json").write_text(
            json.dumps(out, indent=1, default=str))
        log.close()
        return out

    # ------------------------------------------------------------ REAL DATA
    log("")
    log("=" * 78)
    log("STEP 1-4  THE REAL PANEL")
    log("=" * 78)
    panel = R.mlar_panel("1.7")
    real = K.run_test(panel, "real_MLAR_1.7", log=log, do_break_search=True)
    out["real"] = real
    pre_qs_g = [q for q in R.qlabels(2009, 2015) if q in panel["regulated"].index]
    post_qs_g = [q for q in R.qlabels(2018, real["T"])
                 if q in panel["regulated"].index]

    # ------------------- where do the enumerated MLAR notes land on the windows?
    V1w = real["variants"]["V1"]
    endpoints = {2009, 2015, 2018, real["T"]}
    win = [(2009, 2015), (2018, real["T"])]
    landing = []
    for h in out["mlar_note_changes"]:
        for q in h["quarters"]:
            yr = int(q[:4])
            inside = any(a <= yr <= b for a, b in win)
            landing.append({
                "sheet": h["sheet"], "quarter": q,
                "inside_an_adjudicating_window": bool(inside),
                "is_an_endpoint_year": bool(yr in endpoints),
                "on_the_headline_sheet_1.7": bool(h["sheet"] in ("1.7", "Notes")),
                "text": h["text"][:220]})
    out["mlar_note_landing"] = {
        "notes": landing,
        "material": [x for x in landing
                     if x["is_an_endpoint_year"] and x["on_the_headline_sheet_1.7"]],
        "reading": ("the workbook's own Notes sheet dates the second-charge "
                    "move to 2016Q1 ('most 2nd charge loans go into a separate "
                    "reporting category (non-regulated) up to Q4 2015'; 'From "
                    "Q1 2016 2nd charge lending is included in the regulated "
                    "section'), one quarter earlier than the 2016Q2 the "
                    "register assumed. Both registered segments sit further "
                    "from the documented date than the register supposed, so "
                    "no window moves and the buffers are if anything larger. "
                    "The sheet 1.7 note at 2025Q2, arrears cases reclassified "
                    "as possessions, lands inside the terminal endpoint year "
                    "and is a documented contamination of the T endpoint.")}
    # descriptive: the estimator at the workbook's own 2016Q1 date
    out["level_shift_at_2016Q1_workbook_date"] = K.level_shift(
        panel, ["2014Q2", "2016Q1", "2020Q1"], "2016Q1")

    # ---------------------------------------------------- power check, explicit
    V1 = real["variants"]["V1"]
    Ps = [v["P"] for v in V1["cells"].values()]
    As = [v["A"] for v in V1["cells"].values()]
    sum_inv = V1["sum_inverse_P_8cells"]
    k = V1["k"]
    allowed_phi = ((K.WIDTH_FLOOR_SE / k) ** 2) / sum_inv
    # is the width failure an artefact of COVID sitting inside the post block?
    sub = {}
    for nm, qs in [("pre_2009_2015", pre_qs_g), ("post_2018_T", post_qs_g),
                   ("post_2018_T_excluding_2020_2021",
                    [q for q in post_qs_g if q[:4] not in ("2020", "2021")])]:
        sub[nm] = K.phi_block(panel, qs, num="poss29")
    out["power_check"] = {
        "event_floor": {"threshold": K.EVENT_FLOOR,
                        "cell_P": {kk: v["P"] for kk, v in V1["cells"].items()},
                        "min": min(Ps), "passes": bool(min(Ps) >= K.EVENT_FLOOR)},
        "denominator_floor": {"threshold": K.DENOM_FLOOR,
                              "cell_A": {kk: v["A"] for kk, v in V1["cells"].items()},
                              "min": min(As),
                              "passes": bool(min(As) >= K.DENOM_FLOOR)},
        "width_floor": {
            "threshold_SE": K.WIDTH_FLOOR_SE,
            "threshold_interval_ratio": K.WIDTH_FLOOR_RATIO,
            "k": k, "sum_inverse_P_8cells": sum_inv,
            "phi_times_sum_inverse_P": K.r(V1["phi_used"] * sum_inv, 6),
            "allowed_by_register": K.r((K.WIDTH_FLOOR_SE / k) ** 2, 6),
            "SE": V1["se_ln_rho_stable"],
            "interval_ratio": V1["interval_ratio_hi_over_lo"],
            "MDE80": V1["MDE80"],
            "MDE80_implied_by_the_floor": K.r(float(np.exp(2.802 * 0.20)), 4),
            "max_phi_the_floor_allows_at_these_counts": K.r(allowed_phi, 3),
            "passes": bool(V1["se_ln_rho_stable"] <= K.WIDTH_FLOOR_SE)},
        "phi_subwindow_diagnostics": sub,
        "reading": ("the event and denominator floors pass by one to three "
                    "orders of magnitude; the width floor fails only because "
                    "the estimated quasi-Poisson dispersion exceeds the "
                    "largest phi these counts can carry. The sub-window fits "
                    "show the excess is not a COVID artefact: it is already "
                    "far above the allowance in the 2009-2015 pre segment, "
                    "which contains no COVID quarter.")}

    # ------------------------------------------------------------ cross-checks
    xc = {}
    try:
        wp = json.loads((WS / "results" / "within_perimeter.json").read_text())
        q2025 = [row for row in wp["part2_Q_panel_base_spec"]
                 if row["year"] == real["T"]]
        q2015 = [row for row in wp["part2_Q_panel_base_spec"]
                 if row["year"] == 2015]
        xc["headline_Q_at_T"] = q2025[0]["Q"] if q2025 else None
        xc["rho_full_recomputed"] = V1["rho_full"]
        xc["rho_full_matches_headline"] = bool(
            q2025 and abs(V1["rho_full"] - q2025[0]["Q"]) < 0.005)
        xc["headline_Q_2015"] = q2015[0]["Q"] if q2015 else None
        xc["rho_pre_recomputed"] = V1["rho_pre"]
    except Exception as exc:                                     # noqa: BLE001
        xc["headline_cross_check_error"] = str(exc)
    try:
        r2 = json.loads((ATTACKS / "v2r2_results.json").read_text())
        a3 = r2["attacks"]["R2-A3"]
        xc["R2A3_adjudicating_value"] = a3["adjudicating_value"]
        xc["R2A3_2016Q2_difference"] = a3["detail"]["real"]["level_shift"][
            "difference"] if "level_shift" in a3["detail"].get("real", {}) else \
            a3["adjudicating_value"][1]
        xc["my_2016Q2_difference"] = real["level_shifts"]["2016Q2"][
            "difference_R_minus_N"]
        xc["estimator_run_unchanged"] = bool(
            abs(xc["my_2016Q2_difference"] - a3["adjudicating_value"][1]) < 1e-4)
        xc["R2A3_control_verdicts"] = a3["controls"]
        xc["R2A3_control_false_literal_rho_headline"] = a3["detail"][
            "control_false_literal"]["rho_headline"]
        xc["R2A3_control_false_mirror_rho_headline"] = a3["detail"][
            "control_false_mirror"]["rho_headline"]
        xc["R2A3_control_true_rho_headline"] = a3["detail"][
            "control_true"]["rho_headline"]
        xc["adversary_note_2_direction_error_confirmed"] = bool(
            a3["detail"]["control_false_literal"]["rho_headline"] < 1.0)
        xc["adversary_note_2_reading"] = (
            "R2-A3's register claims its literal false-by-construction control "
            "makes the straddling window 'return rho above 2.2, an apparent "
            "confirmation'. As actually run it returns "
            f"{a3['detail']['control_false_literal']['rho_headline']}, below "
            "1.00, because the relabelled segment in that construction is HIGH "
            "intensity. The ADVERSARY's note (2) is confirmed. The controls in "
            "this register use the opposite and documentarily correct "
            "direction (a LOW-intensity second-charge segment) and control A "
            "does manufacture an apparent confirmation of 2.98.")
    except Exception as exc:                                     # noqa: BLE001
        xc["r2a3_cross_check_error"] = str(exc)
    out["cross_checks"] = xc

    # literal-phi sensitivity, downgrade only
    phi_lit = real["phi"]["detail"]["literal"]["phi"]
    log("")
    log(f"  sensitivity: the LITERAL phi specification gives phi = {phi_lit:.4f}")
    real_lit = K.run_test(panel, "real_MLAR_1.7_literal_phi", log=log,
                          phi_spec="literal", do_break_search=False)
    out["real_literal_phi_sensitivity"] = real_lit
    order = {K.COLLAPSES: 0, K.WEAKENED: 1, K.SURVIVES: 2, K.UNDERPOWERED: -1}
    v_main, v_lit = real["decision"]["verdict"], real_lit["decision"]["verdict"]
    final, why = v_main, "primary phi specification (segment_dummy)"
    if v_lit != v_main and order.get(v_lit, 9) < order.get(v_main, 9):
        final, why = v_lit, ("the literal phi specification returns a worse "
                             "band and downgrades govern")
    out["final_verdict"] = {
        "verdict": final,
        "governing_specification": why,
        "verdict_segment_dummy_phi": v_main,
        "verdict_literal_phi": v_lit,
        "step": real["decision"]["step"],
        "primary_variant": real["decision"]["primary_variant"],
        "LB": real["decision"]["LB"],
        "downgrades_applied": real["decision"]["downgrades_applied"],
        "reason": real["decision"]["reason"]}
    log("")
    log(f"FINAL VERDICT {final}   ({why})")

    for p in (ATTACKS / "v2r3_restriction.json",
              ATTACKS / "restriction_test_results.json"):
        p.write_text(json.dumps(out, indent=1, default=str))
        log(f"wrote {p}")
    log.close()
    return out


if __name__ == "__main__":
    main()
