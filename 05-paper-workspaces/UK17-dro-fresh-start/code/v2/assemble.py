"""Assemble results/v2_results.json from the attack fragments."""
import json

import v2common as V

OUT = V.RESULTS / "v2"
frag = {k: json.loads((OUT / f"{k}.json").read_text())
        for k in ("a1", "a2", "a3", "a4", "a5", "a6")}
mech = json.loads((OUT / "mechanical.json").read_text())


def head(a, keys):
    r = a.get("real", {})
    return {k: r.get(k) for k in keys if k in r}


out = {
    "paper": "UK-17 DRO fee abolition (JBF)",
    "protocol": "ADVERSARIAL-PROTOCOL-V2, register attacks/ATTACK-REGISTER-V2.md",
    "run_date": "2026-08-06", "seed": 0,
    "environment": "shared venv _shared-credit-data/.venv, deterministic",
    "attacks": {}}

for tag, claim in [("a1", "C2/C1 envelope"), ("a2", "C3 persistence"),
                   ("a3", "C4 ceiling"), ("a4", "C5 distress shock"),
                   ("a5", "C6 deprivation"), ("a6", "C1 placebo")]:
    f = frag[tag]
    out["attacks"][tag.upper()] = {
        "claim": claim,
        "control_false_verdict": f["control_false"]["verdict"],
        "control_false_required": "OVERTURNED",
        "control_true_verdict": f["control_true"]["verdict"],
        "control_true_required": "SURVIVES",
        "admissible": f["admissible"],
        "verdict": f["real"]["verdict"] if f["admissible"] else "UNTESTED",
    }

a1 = frag["a1"]["real"]
out["attacks"]["A1"]["evidence"] = {
    "dimensions_derived": a1["dimension_cardinality"],
    "cells_retained": a1["n_retained"], "cells_dropped": a1["n_dropped"],
    "m_min_excess": round(a1["m_min_excess"]), "argmin_cell": a1["argmin"]["cell"],
    "max_excess": round(a1["argmax"]["excess"]), "argmax_cell": a1["argmax"]["cell"],
    "z_share_spanning_zero": round(a1["z_share_spanning_zero"], 4),
    "thresholds": "OVERTURNED m<=0 or z>=0.25; WEAKENED m<2605 or z in [0.10,0.25)",
    "lowest_cells": a1["cells_sorted"][:6]}

a4 = frag["a4"]["real"]
out["attacks"]["A4"]["evidence"] = {
    "breathing_space": a4["breathing_space"],
    "ramp_test_admissible_windows": a4["admissible_windows"],
    "B_range": a4["B_range_across_admissible"],
    "northern_ireland": a4.get("northern_ireland"),
    "scotland": a4.get("scotland"),
    "thresholds": "OVERTURNED if B outside [0.893,1.12] or DiD* interval covers 1.00"}

out["attacks"]["A2"]["why_inadmissible"] = {
    "control_true_min_per_month": round(frag["a2"]["control_true"]["min_per_month"]),
    "control_true_orders_with_interval_covering_zero":
        frag["a2"]["control_true"]["spanning_orders"],
    "reason": ("with a genuine constant 1.247 level shift over all 27 months, the "
               "27-month interval covers zero at trend orders 4 and 5, which the "
               "registered condition number rule admits; the attack therefore "
               "cannot return SURVIVES on any case")}
out["attacks"]["A3"]["why_inadmissible"] = {
    "control_true_R3": round(frag["a3"]["control_true"]["R3"], 3),
    "control_true_R_by_h": {k: round(v["R"], 3)
                            for k, v in frag["a3"]["control_true"]["R_by_h"].items()},
    "reason": ("netting the whole March deferral off a three-month numerator and a "
               "twelve-month denominator costs the ratio more than the registered "
               "decay profile supplies, so R(3)=0.87<1.00 on a case where the claim "
               "is true by construction")}
out["attacks"]["A5"]["why_inadmissible"] = {
    "control_true_MDE_emp_pct_per_sd": round(frag["a5"]["control_true"]["MDE_emp_pct_per_sd"], 2),
    "control_true_F": frag["a5"]["control_true"]["F_firing_cells"],
    "control_true_z_delta": round(frag["a5"]["control_true"]["step1"]["z"], 2),
    "reason": ("on a panel with a zero gradient by construction the empirical MDE is "
               "3.32 per cent per SD, above the 2.97 the registered SURVIVES band "
               "requires, so the attack cannot acquit; the live-instrument scan does "
               "fire, 16 of 40 cells, so the instrument is not dead")}
out["attacks"]["A6"]["why_inadmissible"] = {
    "control_true_observed_pct": round(frag["a6"]["control_true"]["observed_pct"], 1),
    "control_true_q99": round(frag["a6"]["control_true"]["q99"], 1),
    "control_true_max": round(frag["a6"]["control_true"]["max"], 1),
    "n_placebos_derived": frag["a6"]["control_true"]["n_placebos"],
    "reason": ("on a series with a genuine 24.7 per cent step the derived placebo "
               "maximum is +20.3 per cent, above the registered 18.1 ceiling, so the "
               "attack returns WEAKENED on a case where the claim is true")}

out["mechanical"] = {
    "M_A": {"verdict": mech["M_A_withdrawal_sweep_code_and_results"]["verdict"],
            "live_instances": mech["M_A_withdrawal_sweep_code_and_results"]["live_json"]},
    "M_B": {"verdict": mech["M_B_methods_against_code"]["verdict"],
            "checks": mech["M_B_methods_against_code"]["checks"],
            "byte_identical_rerun": mech["M_B_methods_against_code"]["byte_identical_note"]},
    "M_C": mech["M_C_consistency"]}

out["claim_status"] = {
    "C1 headline 9,091 / +24.7 per cent": ("NOT DIRECTLY ATTACKED; supported "
                                           "indirectly by A1 SURVIVES; its placebo "
                                           "support is UNTESTED (A6 inadmissible)"),
    "C2 envelope 2,605 to 11,896": "SURVIVES (A1)",
    "C3 persistence 804 a month at 27 months": "UNTESTED (A2 inadmissible)",
    "C4 fee-attributable, ceiling adds nothing": "UNTESTED (A3 inadmissible)",
    "C5 distress shock rejected by Breathing Space": "OVERTURNED (A4)",
    "C6 deprivation null": "UNTESTED (A5 inadmissible)"}

(V.RESULTS / "v2_results.json").write_text(json.dumps(out, indent=2, default=str))
print(json.dumps({k: {"adm": v["admissible"], "verdict": v["verdict"]}
                  for k, v in out["attacks"].items()}, indent=2))
print("written", V.RESULTS / "v2_results.json")
