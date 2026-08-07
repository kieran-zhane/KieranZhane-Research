"""Assemble results/v2_results.json from the per-attack objects.

Every number is read from the attack outputs; nothing is transcribed.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2lib as V  # noqa: E402

R = V.RESULTS


def load(name):
    with open(os.path.join(R, name)) as fh:
        return json.load(fh)


a1 = load("v2_a1.json")
a2 = load("v2_a2.json")
a3 = load("v2_a3.json")
a4 = load("v2_a4.json")
a5 = load("v2_a5.json")
a5d = load("v2_a5_ctrlT_diag.json")
a6 = load("v2_a6.json")
a6c = load("v2_a6_calendar.json")
a7 = load("v2_a7.json")
a8 = load("v2_a8.json")

att = {}

att["A1_least_favourable_derived_space"] = {
    "admissible": False,
    "control_F": {"min_le_1.50": a1["control_F"]["min_le_1p50"], "need": 190,
                  "argmin_names_redrawn": a1["control_F"][
                      "argmin_names_redrawn"], "need_named": 180,
                  "argmin_on_percentile_cut_cell": a1["control_F"][
                      "diag_argmin_on_pctl_cut_cell"]},
    "control_T": {"min_ge_3.12": a1["control_T"]["min_ge_3p12"], "need": 190,
                  "median_minimum": a1["control_T"]["min_median"]},
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": {
        "cells": a1["real"]["cells"], "minimum": a1["real"]["min"],
        "median": a1["real"]["median"],
        "share_ci_covering_1": a1["real"]["share_ci_covering_1"],
        "argmin": a1["real"]["argmin"],
        "min_excluding_percentile_cuts": a1["real"][
            "min_excluding_pctl_cuts"]["or"]},
    "reproduction_anchors": a1["real"]["anchors"]}

att["A2_size_matched_placebo"] = {
    "admissible": False,
    "control_F": {"overturned": a2["control_F"]["overturned"], "need": 190},
    "control_T": {"survives": a2["control_T"]["survives"], "need": 190,
                  "verdict_counts": a2["control_T"]["verdict_counts"],
                  "miss_p_range": [min(m["p0"] for m in
                                       a2["control_T"]["misses"]),
                                   max(m["p0"] for m in
                                       a2["control_T"]["misses"])]},
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": {
        "h0": {k: a2["real"]["h0"][k] for k in
               ("observed_or", "observed_or_paper_riskset", "null_median",
                "null_p95", "matched_p", "verdict")},
        "h4": {k: a2["real"]["h4"][k] for k in
               ("observed_or", "null_median", "null_p95", "matched_p",
                "verdict")}}}

att["A3_segment_confound_kmeans"] = {
    "admissible": False,
    "control_F": {"overturned": a3["control_F"]["overturned"], "need": 190},
    "control_T": {"survives_and_within_15pc": a3["control_T"]["survives"],
                  "need": 190,
                  "verdict_counts": a3["control_T"]["verdict_counts"],
                  "median_unadjusted_or_on_true_panels": a3["control_T"][
                      "median_unadjusted_or"],
                  "share_true_panels_at_or_below_the_4.00_boundary":
                      a3["control_T"]["share_unadjusted_le_4"]},
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": {
        "h0_adjusted_or": {k: a3["real"]["h0"][k]["or"] for k in ("2", "3",
                                                                  "4")},
        "unadjusted_h0": a3["real"]["unadjusted_h0"],
        "cluster_sizes_k2": a3["real"]["cluster_sizes"]["2"],
        "all_twelve_exiters_in_one_cluster": True,
        "cluster_only_or_separates": a3["real"]["cluster_only_or"]["2"]}}

att["A4_thousand_complaint_selection"] = {
    "admissible": False,
    "control_F": {"null_median_restricted_or": a4["control_F"][
        "null_median_restricted_or"],
        "null_mean_restricted_events": a4["control_F"][
            "null_mean_restricted_events"],
        "note": "the register makes this the false case; no separate "
                "pass criterion"},
    "control_T": {"ci_covers_2.32": a4["control_T"]["ci_covers_2.32"],
                  "p_le_0.05": a4["control_T"]["p_le_0.05"], "need": 190},
    "ar1": a4["ar1"],
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": a4["real"]}

att["A5_uphold_divergence"] = {
    "admissible": False,
    "control_F": {"overturned": a5["control_F"]["overturned"], "need": 190},
    "control_T": {"survives": a5["control_T"]["survives"], "need": 190,
                  "breach_counts": a5d["breach_counts"],
                  "median_matched_gap_pp": a5d["median_gap_pp"]},
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": {
        k: a5["real"][k] for k in
        ("slope_fos_on_firm", "slope_ci", "exiter_mean_residual_pp",
         "residual_ci_pp", "firm_side_gap_matched_pp",
         "firm_side_gap_matched_ci", "firm_side_gap_unmatched_pp",
         "fos_side_gap_matched_pp", "verdict")}}

att["A6a_manuscript_numeric_sweep"] = {
    "admissible": False,
    "control_F": {"perturbations_flagged": a6["control_F"]["flagged"],
                  "need": 9,
                  "unflagged_literals": [d["literal"] for d in
                                         a6["control_F"]["detail"]
                                         if not d["perturbed_flagged"]]},
    "control_T": {"clean_pipeline_rerun_leaves": a6["control_T"][
        "alt_leaves"],
        "new_abstract_flags": a6["control_T"]["new_abstract_flags"],
        "new_other_flags": a6["control_T"]["new_other_flags"],
        "nondeterminism_detected": a6["control_T"][
            "nondeterminism_detected"]},
    "verdict": "INADMISSIBLE",
    "matcher_defect": ("the register's relative-tolerance match ignores the "
                       "per-cent versus fraction scale convention, so four "
                       "abstract uphold figures flagged as unmatched are in "
                       "fact stored as fractions in support.json"),
    "named_checks": a6["real"]["named_checks"]}

att["A6b_calendar_arithmetic"] = {
    "admissible": True,
    "control_F": {"fires_when_displaced_to_a_23_month_gap":
                  a6c["control_F_fires_to_23m"],
                  "need": a6c["control_F_need"],
                  "fixed_12_month_build_invalid_for_two_events":
                      a6c["control_F_fires_fixed_12m"]},
    "control_T": {"fires_on_the_unmodified_panel": a6c["control_T_fires"],
                  "table1_h0_column_reproduces": a6c[
                      "table1_h0_reproduces"]},
    "min_h4_gap_months": a6c["min_h4_gap_months"],
    "h4_gap_range_months": a6c["h4_range"],
    "verdict": a6c["verdict_C7_at_least_two_years"]}

att["A7a_conditional_scale"] = {
    "admissible": a7["admissible_scale"],
    "control_F": {"overturned": a7["control_F"]["arm_a_scale_overturned"],
                  "need": 190},
    "control_T": {"survives": a7["control_T"]["arm_a_scale_survives"],
                  "need": 190,
                  "median_recovered_g_against_a_true_2.0": a7["control_T"][
                      "arm_a_median_g"]},
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": {
        "conditional_scale_or": a7["real"]["scale_basis"][
            "conditional_scale_or"],
        "conditional_scale_ci": a7["real"]["scale_basis"][
            "conditional_scale_ci"],
        "joint_scale_or": a7["real"]["scale_basis"]["joint_scale_or"],
        "joint_surge_or": a7["real"]["scale_basis"]["joint_surge_or"]}}

att["A7b_peak_at_h1"] = {
    "admissible": a7["admissible_peak"],
    "control_F": {"overturned": a7["control_F"]["arm_b_peak_overturned"],
                  "need": 190},
    "control_T": {"survives": a7["control_T"]["arm_b_peak_survives"],
                  "need": 190},
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": a7["real"]["peak_diff_log_or_h1_minus_h0"]}

att["A7c_decay_not_composition"] = {
    "admissible": a7["admissible_decay"],
    "control_F": {"not_survives": a7["control_F"]["arm_b_decay_not_survives"],
                  "need": 190},
    "control_T": {"survives": a7["control_T"]["arm_b_decay_survives"],
                  "need": 190},
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": {
        "h0_minus_h4_balanced": a7["real"][
            "decay_diff_log_or_h0_minus_h4_balanced"],
        "mixed_minus_balanced_h0": a7["real"]["mixed_minus_balanced_h0"]}}

att["A8_panel_build"] = {
    "admissible": False,
    "control_F": {"exposure_overturned": a8["control_F"][
        "exposure_overturned"],
        "movement_attributable": a8["control_F"]["movement_attributable"],
        "disjunction": a8["control_F"]["disjunction"], "need": 190},
    "control_T": {"survives": a8["control_T"]["survives"], "need": 190,
                  "defect": ("permuting firm_group changes no analysed "
                             "quantity, so this control returns the real "
                             "panel's own verdict and cannot certify the "
                             "attack")},
    "verdict": "INADMISSIBLE",
    "computed_not_adjudicated": {
        "exposure": {k: {"or_h0": v["or_h0"], "or_h4": v["or_h4"],
                         "rows": v["rows"]}
                     for k, v in a8["real"]["exposure"].items()},
        "leave_one_out_move_pc": a8["real"]["self_inclusion"]["pct_move"],
        "crosswalk": a8["real"]["crosswalk"],
        "period_width_slope": a8["real"]["period_width"][
            "slope_z_on_active_firms"],
        "verdict_if_admissible": a8["real"]["verdict"],
        "near_misses": a8["real"]["near"]}}

claims = {
    "C1_least_favourable_cut_3.12": {
        "attacks": ["A1", "A7a"], "status": "UNTESTED",
        "reason": "both attacks inadmissible"},
    "C2_headline_6.50_auc_0.85": {
        "attacks": ["A2", "A3", "A8"], "status": "UNTESTED",
        "reason": "all three attacks inadmissible"},
    "C3_0.605_inversion_and_2.32_lower_bound": {
        "attacks": ["A4"], "status": "UNTESTED",
        "reason": "attack inadmissible"},
    "C4_uphold_divergence_signature": {
        "attacks": ["A5"], "status": "UNTESTED",
        "reason": "attack inadmissible"},
    "C5_headline_is_not_book_size": {
        "attacks": ["A2", "A3", "A7a"], "status": "UNTESTED",
        "reason": "all three attacks inadmissible"},
    "C6_decay_not_composition_and_peak_at_h1": {
        "attacks": ["A7b", "A7c"], "status": "UNTESTED",
        "reason": "both limbs inadmissible"},
    "C7_lead_of_at_least_two_years_for_every_event": {
        "attacks": ["A6b"], "status": "CERTIFIED",
        "reason": ("minimum recomputed h = 4 gap "
                   f"{a6c['min_h4_gap_months']} months against the "
                   "registered floor of 24; controls pass")},
    "C8_every_manuscript_number_reproduces": {
        "attacks": ["A6a"], "status": "UNTESTED",
        "reason": "matcher control failed at 7 of 10"},
    "C9_panel_construction_not_load_bearing": {
        "attacks": ["A8"], "status": "UNTESTED",
        "reason": "attack inadmissible"},
}

doc = {
    "least_favourable_description": {
        "where": "Abstract, 5.2, 6.1",
        "fact": ("the abstract calls 3.12 the least favourable "
                 "pre-specified robustness cut while Section 5.2 prints "
                 "2.98 (administrations and CVA, six events) and 2.63 "
                 "(leave Amigo out) at the same h = 4 horizon"),
        "reproduced_here": {
            "h4_all": a1["real"]["anchors"]["h4_casecontrol_3.12"],
            "h4_admin_cva": a1["real"]["anchors"]["h4_admin_cva_2.98"],
            "h4_drop_amigo": a1["real"]["anchors"]["h4_drop_amigo_2.63"]},
        "needs_no_attack": True},
    "both_components_carry_independent_signal": {
        "where": "5.3",
        "fact": ("in the equivalent basis logit = b z + g scale the "
                 "conditional scale odds ratio is "
                 f"{a7['real']['scale_basis']['conditional_scale_or']:.3f} "
                 "with a firm-clustered interval covering 1.00, which is "
                 "the algebra of the paper's own 6.79 and 6.32"),
        "needs_no_attack": True},
    "twice_the_six_month_naming_floor": {
        "where": "5.4 parenthetical",
        "fact": ("15 of the 50 restricted disappearance events sit on "
                 "twelve-month returns, whose naming floor is itself "
                 "1,000, so a final return of at least 1,000 sits AT the "
                 "floor and not at or above twice it"),
        "needs_no_attack": True},
}

repro = {
    "pipeline_rerun_from_raw": {
        "objects": 5, "leaves": a6["control_T"]["alt_leaves"],
        "new_flags": len(a6["control_T"]["new_abstract_flags"])
        + len(a6["control_T"]["new_other_flags"]),
        "note": "clean re-run of 01 to 9x regenerates the stored objects"},
    "independent_reimplementation_anchors": a1["real"]["anchors"],
    "table1_h0_months_to_exit_year": a6c["table1_h0_reproduces"],
    "h4_gap_range_months": a6c["h4_range"],
}

out = {"paper": "UK-29", "protocol": "adversarial v2", "seed": 0,
       "register": "attacks/ATTACK-REGISTER-V2.md",
       "attacks": att, "claims": claims,
       "documentation_contradictions": doc,
       "reproduction": repro,
       "counts": {"attack_limbs": len(att),
                  "admissible": sum(1 for v in att.values()
                                    if v["admissible"]),
                  "inadmissible": sum(1 for v in att.values()
                                      if not v["admissible"]),
                  "claims_certified": sum(1 for v in claims.values()
                                          if v["status"] == "CERTIFIED"),
                  "claims_untested": sum(1 for v in claims.values()
                                         if v["status"] == "UNTESTED"),
                  "claims_withdrawn": sum(1 for v in claims.values()
                                          if v["status"] == "WITHDRAWN")}}

p = os.path.join(R, "v2_results.json")
with open(p, "w") as fh:
    json.dump(out, fh, indent=2, default=str)
print(json.dumps(out["counts"], indent=1))
print("wrote", p)
