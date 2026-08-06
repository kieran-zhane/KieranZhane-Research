#!/usr/bin/env python3
"""Merge the six registered attacks plus the register's manuscript-versus-results
check into results/v2_results.json."""
from __future__ import annotations

import json

import v2lib as V


def load(name):
    return json.loads((V.SCRATCH / name).read_text())


def main():
    a0, a1, a2, a3, a3b, a4, a5, a6 = (load(f"a{n}.json") for n in
                                       ("0", "1", "2", "3", "3b", "4", "5", "6"))

    # A-1 restricted to the two survey estimators, excluding the unweighted pool
    g = [c for c in a1["real"]["grid"]
         if not c["homogeneity_band"] and c["estimator"] != "pool"]
    a1_restricted = {
        "note": "same grid with the unweighted in-window pool dropped",
        "min_hmrc_lower_bound": min(c["hmrc_lo95"] for c in g),
        "min_R_2p5": min(c["R_lo95"] for c in g),
        "R_point_spread": round(max(c["R_point"] for c in g)
                                - min(c["R_point"] for c in g), 4),
    }

    out = {
        "paper": "UK-18 petitioning creditors",
        "protocol": "adversarial protocol v2",
        "register": "attacks/ATTACK-REGISTER-V2.md",
        "seed": V.SEED,
        "run_date": "2026-08-06",
        "manuscript_versus_results_check": a0,
        "attacks": {
            "A-1_dominance_and_least_favourable_interval": {
                "admissible": a1["admissible"],
                "controls": a1["controls"],
                "band_on_subgrid_admissible": a1["band_on_admissible"],
                "band_on_control_check": a1["band_on_control_check"],
                "result": {k: v for k, v in a1["real"].items() if k != "grid"},
                "restricted_to_survey_estimators": a1_restricted,
                "verdict_least_favourable_interval":
                    a1["real"]["verdict_least_favourable_interval"],
                "verdict_dominance_factor": a1["real"]["verdict_dominance"],
            },
            "A-2_volume_decomposition_base_family": {
                "admissible": a2["admissible"],
                "controls": a2["controls"],
                "result": a2["real"],
                "verdict": a2["real"]["verdict"],
            },
            "A-3_census_recall_against_external_frame": {
                "admissible_recall_limbs": a3["admissible_recall_limbs"],
                "admissible_template_limb": a3["admissible_template_limb"],
                "controls": a3["controls"],
                "result": a3["real"],
                "verdict_orders_census": a3["real"]["verdict_orders"],
                "verdict_petition_census": a3["real"]["verdict_petitions"],
                "verdict_template_gap": "INADMISSIBLE (claim-true control fails)",
                "supplementary_by_window": a3b,
            },
            "A-4_repeat_advertisement": {
                "admissible": a4["admissible"],
                "controls": a4["controls"],
                "result": a4["real"],
                "verdict": a4["real"]["verdict"],
            },
            "A-5_lender_ceiling": {
                "admissible": a5["admissible"],
                "derived_rule": a5["derived_rule"],
                "controls": a5["controls"],
                "result": a5["real"],
                "verdict": a5["real"]["verdict"],
            },
            "A-6_advertised_versus_presented": {
                "admissible_direction_limb": a6["admissible_direction_limb"],
                "admissible_year_limb": a6["admissible_year_limb"],
                "controls": a6["controls"],
                "result": a6["real"],
                "verdict_direction": a6["real"]["verdict_direction_limb"],
                "verdict_year_profile": "INADMISSIBLE (claim-true control fails)",
            },
        },
    }
    p = V.RESULTS / "v2_results.json"
    p.write_text(json.dumps(out, indent=1))
    print("wrote", p, p.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
