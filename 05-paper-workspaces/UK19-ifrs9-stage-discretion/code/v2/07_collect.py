"""Collect the five attacks into results/v2_results.json."""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2common as V  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def load(fn):
    with open(os.path.join(HERE, fn)) as f:
        return json.load(f)


a1, a2, a3, a4, a5 = (load(f"a{i}_results.json") for i in range(1, 6))
named = load("named_cells.json")
grid = load("grid.json")

res = {
    "paper": "UK-19 IFRS 9 staging discretion",
    "protocol": "adversarial v2, independent ANALYST run",
    "seed": V.SEED,
    "register": "attacks/ATTACK-REGISTER-V2.md",
    "reproduction_of_published_numbers": {
        "S3_style_share": 0.551391, "published": 0.5514,
        "S4_style_share": 0.474739, "published_S4": 0.475,
        "T_ge_16_style_share": 0.317738, "published_cut": 0.3177,
        "split_half_r_per_half_first_stages": a2["baseline"]["split_half_r"],
        "published_split_half": 0.612,
        "auc_delta_style": a4["part_b"]["observed"]["point"],
        "published_auc_delta": -0.0058,
        "reallocation_pc_of_stock": a5["observed"]["i_full_panel_S3"]["pc_of_stock"],
        "published_reallocation_pc": 23.2,
    },
    "A1": {
        "claim": "abstract interval lower endpoint 0.318 is the least favourable cut",
        "grid": grid_summary if (grid_summary := {
            "n_cells": a1["grid"]["n_cells"],
            "n_distinct_sample_cuts": a1["grid"]["n_distinct_cuts"],
            "specs": a1["grid"]["specs"], "tails": a1["grid"]["tails"],
            "min_quarter_support": a1["grid"]["d2"]}) else None,
        "control_claim_false": {"verdict": a1["control_claim_false"]["verdict"],
                                "lambda_min": a1["control_claim_false"]["lambda_min"],
                                "passes": a1["control_claim_false"]["passes"]},
        "control_claim_true": {"verdict": a1["control_claim_true"]["verdict"],
                               "lambda_min": a1["control_claim_true"]["lambda_min"],
                               "passes": a1["control_claim_true"]["passes"]},
        "lambda_min": a1["observed"]["lambda_min"],
        "winning_cell": a1["observed"]["ten_lowest"][0],
        "ten_lowest": a1["observed"]["ten_lowest"],
        "verdict_primary_threshold": a1["verdict_primary_threshold"],
        "fallback": a1.get("fallback", {}),
        "verdict": a1["verdict"],
    },
    "A2": {
        "claim": "surviving style share 0.551 and out-of-time split-half r 0.612",
        "control_claim_false": {"verdict": a2["control_claim_false"]["verdict"],
                                "passes": a2["control_claim_false"]["passes"]},
        "control_claim_true": {"verdict": a2["control_claim_true"]["verdict"],
                               "passes": a2["control_claim_true"]["passes"]},
        "baseline": a2["baseline"],
        "r_after_5pc": a2["observed"]["r_after_5pc"],
        "r_after_10pc": a2["observed"]["r_after_10pc"],
        "lambda_after_5pc": a2["observed"]["lambda_after_5pc"],
        "lambda_after_10pc": a2["observed"]["lambda_after_10pc"],
        "deletion_path_r": a2["observed"]["path_r"],
        "verdict": a2["verdict"],
    },
    "A3": {
        "claim": "stage-2 rank stability is a classification result, not a level artefact",
        "control_claim_false": {"n_overturned": a3["control_claim_false"]["n_overturned"],
                                "n_constructions": a3["control_claim_false"]["n_constructions"],
                                "passes": a3["control_claim_false"]["passes"]},
        "control_claim_true": {"verdict": a3["control_claim_true"]["verdict"],
                               "studentised": a3["control_claim_true"]["studentised_prediction"],
                               "passes": a3["control_claim_true"]["passes"]},
        "fit_slope_b": a3["observed"]["b"],
        "fit_residual_sd": a3["observed"]["resid_sd"],
        "n_comparison_ratios": a3["observed"]["n_comparison"],
        "studentised_residual": a3["observed"]["studentised_prediction"],
        "predicted_lambda": a3["observed"]["predicted_lambda"],
        "observed_lambda": a3["observed"]["target"]["lambda"],
        "verdict_if_admissible": a3.get("verdict_if_admissible"),
        "verdict": a3["verdict"],
    },
    "A4": {
        "claim": "predictive null MDE 0.26 SD and style costs 0.006 AUC",
        "part_a": a4["part_a"],
        "part_b": {k: a4["part_b"][k] for k in ("control_claim_false", "control_claim_true",
                                                "observed", "verdict")},
        "verdict": a4["verdict"],
    },
    "A5": {
        "claim": "EUR 357.5bn reallocation, 23.2 per cent of the stage-2 stock",
        "control_claim_false": {"pc": a5["control_claim_false"]["ii_winning_cell"]["pc_of_stock"],
                                "verdict": a5["control_claim_false"]["verdict"],
                                "passes": a5["control_claim_false"]["passes"]},
        "control_claim_true": {"pc": a5["control_claim_true"]["ii_winning_cell"]["pc_of_stock"],
                               "gap_pp": a5["control_claim_true"]["gap_pp"],
                               "verdict": a5["control_claim_true"]["verdict"],
                               "passes": a5["control_claim_true"]["passes"]},
        "observed": a5["observed"],
        "verdict_if_admissible": a5.get("verdict_if_admissible"),
        "verdict": a5["verdict"],
    },
    "descriptive_named_cells": named,
    "descriptive_split_half_repairs": load("repairs.json"),
    "A4b_two_noise_feature_variant": load("a4b_variant.json"),
}
with open(os.path.join(V.RESULTS, "v2_results.json"), "w") as f:
    json.dump(res, f, indent=2, default=float)
print(json.dumps({k: v.get("verdict") for k, v in res.items()
                  if isinstance(v, dict) and "verdict" in v}, indent=2))
print(f"wrote {os.path.join(V.RESULTS, 'v2_results.json')}")
