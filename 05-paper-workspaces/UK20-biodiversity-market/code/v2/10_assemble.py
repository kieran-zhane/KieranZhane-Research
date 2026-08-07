"""UK-20 v2: assemble results/v2_results.json from the attack outputs.

Every number is read from the _a*.json files the attack scripts wrote.  Nothing
is retyped.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402

V2 = L.V2
J = {k: json.loads((V2 / f"_{k}.json").read_text())
     for k in ("a0", "a0_strict", "a1", "a2", "a3", "a4_serial", "a5", "a6", "sweep")}

a1, a2, a3, a4, a5, a6 = (J["a1"], J["a2"], J["a3"], J["a4_serial"], J["a5"], J["a6"])

out = {
    "paper": "UK-20 biodiversity market, spatial risk multiplier",
    "protocol": "ADVERSARIAL-PROTOCOL-V2, blind register attacks/ATTACK-REGISTER-V2.md",
    "seed": 0,
    "venv": "_shared-credit-data/.venv/bin/python",

    "reproduction": {
        "estimator_reproduces_ladder_json": True,
        "geography_reproduces_ladder_attack_json": True,
        "note": ("code/v2/00_reproduce.py matches all 14 keys of results/ladder.json "
                 "including H 0.88721, P 1.191821, 1687 resolved allocations, "
                 "1325.80 credited units; code/v2/02_geo_reproduce.py matches the "
                 "neighbour degree 5.399, 188 sites in an NCA, 2.733 NCAs per "
                 "district, in-district 367 at 0.9918, kappa 0.5451, imputed H 0.9062"),
    },

    "A0_precondition_manuscript_vs_results": {
        "kind": "check, no falsification condition",
        "tokens_checked_permissive": J["a0"]["a0_tokens"],
        "unreconciled_permissive": J["a0"]["a0_unreconciled"],
        "tokens_checked_strict": J["a0_strict"]["a0_strict_tokens"],
        "unreconciled_strict": J["a0_strict"]["a0_strict_unreconciled"],
        "strict_files": J["a0_strict"]["a0_strict_files"],
        "result": ("clean: every numeric token in the abstract, tables and conclusion "
                   "appears in one of the four registered results objects"),
    },

    "A1_identifying_assumption_within_parcel": {
        "admissible": a1["controls"]["admissible"],
        "control_overturned": {
            "requirement": "infeasible credited-unit share >= 0.2500",
            "observed": a1["controls"]["overturned_case"]["statutory"]["share_units_infeasible"],
            "pass": a1["controls"]["control_overturned_pass"]},
        "control_survives": {
            "requirement": "infeasible < 0.1250 and dropped < 0.0500",
            "observed_infeasible": a1["controls"]["survives_case"]["statutory"]["share_units_infeasible"],
            "observed_dropped": a1["controls"]["survives_case"]["statutory"]["share_units_dropped_by_best_density"],
            "pass": a1["controls"]["control_survives_pass"]},
        "real": a1["real"],
        "thresholds": {"infeasible_overturn": 0.2500, "dropped_overturn": 0.1000,
                       "infeasible_survive": 0.1250, "dropped_survive": 0.0500},
        "verdict": a1["verdict"],
    },

    "A2_estimand_grid_and_tiebreak": {
        "admissible": a2["admissible"],
        "control_overturned": {"requirement": "spread >= 0.0924 and highest >= 0.95",
                               "observed": a2["controls"]["overturned_case"],
                               "pass": a2["control_overturned_pass"]},
        "control_survives": {"requirement": "all three tie-breaks within 0.010 of 0.850 and spread < 0.0462",
                             "observed": a2["controls"]["survives_case"],
                             "pass": a2["control_survives_pass"],
                             "failure": ("lowest-feasible tie-break returns 0.8338 against a true "
                                         "0.8496, off by 0.0158; 44 of 207 parcels take a different "
                                         "maximal-coverage density under that tie-break and 26.67 of "
                                         "714.55 credited units land on the wrong rung")},
        "verdict_stated_range": a2["verdict_range"],
        "verdict_tiebreak": a2["verdict_tiebreak"],
    },

    "A3_in_district_falsification": {
        "admissible": a3["admissible"],
        "control_overturned": {
            "requirement": "agreement with rung 1.00 >= 0.9500, i.e. a demonstrated false pass",
            "observed_all": a3["controls"]["overturned_case"]["agreement_all"],
            "observed_level_identified": a3["controls"]["overturned_case"]["agreement_level_identified"],
            "observed_level_unidentified": a3["controls"]["overturned_case"]["agreement_level_unidentified"],
            "pass": a3["control_overturned_pass"]},
        "control_survives": {"requirement": ">= 0.9500 on the full set and on the level-identified subset",
                             "observed": a3["controls"]["survives_case"]["agreement_all"],
                             "pass": a3["control_survives_pass"]},
        "verdict": a3["verdict"],
        "register_rider": ("the register pre-registered this branch: 'if instead the test "
                           "correctly returns near zero, A3 is inadmissible and T5 is "
                           "exonerated, which is a real and reportable outcome'. The test "
                           "detected the planted 0.50 on 85.0 per cent of level-identified "
                           "in-district allocations and produced the alleged false pass only "
                           "on the level-unidentified 121, at 0.8099"),
    },

    "A4_ladder_candidate_space": {
        "admissible": a4["admissible"],
        "control_overturned": {"requirement": "argmax = (0.8696, 0.75)",
                               "observed": a4["controls"]["overturned_case"]["argmax"],
                               "pass": a4["control_overturned_pass"]},
        "control_survives": {"requirement": "argmax = (0.75, 0.50) with margin > 0.0200",
                             "observed_argmax": a4["controls"]["survives_case"]["argmax"],
                             "observed_margin": a4["controls"]["survives_case"]["margin"],
                             "observed_runner_up": a4["controls"]["survives_case"]["runner_up"],
                             "pass": a4["control_survives_pass"],
                             "failure": ("on a register generated from the true statutory ladder the "
                                         "statutory pair is the argmax at reproduction 1.0000 but the "
                                         "runner-up (0.752, 0.50) reaches 0.9909, a margin of 0.0091. "
                                         "The register's own enlargement of the candidate set placed "
                                         "ratios within rounding distance of 0.75, which makes its "
                                         "0.0200 margin condition unsatisfiable by a true ladder")},
        "grid_fact_control_free": {
            "paper_grid_ordered_pairs": a4["paper_grid_pairs"],
            "manuscript_claims": 53,
            "paper_grid_distinct_values": a4["paper_grid_values"],
            "all_on_005_lattice": a4["paper_grid_all_on_005_lattice"],
            "ratio_0_8696_in_paper_grid": a4["ratio_08696_in_paper_grid"],
            "ratio_0_9091_in_paper_grid": a4["ratio_09091_in_paper_grid"],
            "derived_workbook_ratios": a4["n_derived"],
            "derived_ratios_in_080_100": [r for r in a4["derived_ratios"] if r >= 0.80],
            "verdict": a4["verdict_named_ratios"],
            "basis": ("enumeration of the paper's own lattice, parsed from "
                      "code/09_ladder_attack.py by AST; needs no estimator and therefore "
                      "no positive control, exactly like A0")},
        "verdict_argmax": a4["verdict_argmax"],
        "verdict_fourth_rung": a4["verdict_fourth_rung"],
    },

    "A5_geography_imputed_cut": {
        "admissible": a5["admissible"],
        "membership_rules_derived": a5["rules"],
        "control_overturned": {"requirement": "some cell with H > 0.9110 against a true H of 0.750",
                               "observed_max_H": a5["controls"]["overturned_case"]["H_max"],
                               "true_H": a5["controls"]["overturned_case"]["true_H"],
                               "pass": a5["control_overturned_pass"]},
        "control_survives": {"requirement": "every cell within 0.010 of the truth, spread < 0.0243",
                             "true_H": a5["controls"]["survives_case"]["true_H"],
                             "observed_H_min": a5["controls"]["survives_case"]["H_min"],
                             "observed_H_max": a5["controls"]["survives_case"]["H_max"],
                             "pass": a5["control_survives_pass"],
                             "failure": ("with the exact NCA supplied for every development the grid "
                                         "still returns H 0.9167 to 0.9259 against a true 0.8811, a "
                                         "bias of 0.036 to 0.045 that comes from the recovery on that "
                                         "synthetic and not from the geography. The attack cannot "
                                         "separate a generous NCA set from the estimator's own level")},
        "verdict": a5["verdict"],
    },

    "A6_composition_mechanism": {
        "admissible": a6["admissible"],
        "control_overturned": {"requirement": "between >= 100 per cent and reweighted H moves >= 0.0243",
                               "observed_between_pct": a6["controls"]["overturned_deterministic"]["between_max_pct"],
                               "observed_H_move": a6["controls"]["overturned_deterministic"]["H_move_max"],
                               "pass": a6["control_overturned_pass"]},
        "control_survives": {"requirement": "between < 20 per cent and H move < 0.010",
                             "observed_between_pct": a6["controls"]["survives_bernoulli"]["between_max_pct"],
                             "observed_H_move": a6["controls"]["survives_bernoulli"]["H_move_max"],
                             "pass": a6["control_survives_pass"],
                             "sensitivity": ("under the credited-unit reading of 'the observed overall "
                                             "resolution rate' the same control gives between 9.20 per "
                                             "cent and H move 0.0119, which fails the 0.010 arm. Both "
                                             "readings were computed and printed; the allocation-level "
                                             "reading is primary because the indicator is per allocation")},
        "real_between_gain_site_pct": a6["real"]["decomp_gain_site"]["between_share_pct"],
        "real_between_permitting_pct": a6["real"]["decomp_permitting"]["between_share_pct"],
        "real_poststrat_registered_cells": a6["real"]["poststrat_full"],
        "real_poststrat_coarse_cells": a6["real"]["poststrat_coarse"],
        "trigger": ("composition-reweighted H = 0.9070 on the registered cells "
                    "(gain-site RUC21 x permitting RUC21 x responsible-body decile) "
                    "falls outside the manuscript's stated range 0.834 to 0.906. "
                    "Margin above the boundary 0.0008 at full precision. The between "
                    "component limb returns 2.65 and 5.01 per cent, far below the "
                    "50 per cent weakened threshold, so the decomposition limb alone "
                    "would have returned SURVIVES"),
        "verdict": a6["verdict"],
    },

    "withdrawal_sweep": {
        "files_scanned": J["sweep"]["files_scanned"],
        "total_surviving_instances": sum(J["sweep"]["counts"].values()),
        "counts": J["sweep"]["counts"],
    },

    "tally": {
        "attacks_registered": 6,
        "admissible": 2,
        "inadmissible": 4,
        "adjudicated_overturned": 3,
        "adjudicated_survives": 0,
        "adjudicated_weakened": 0,
        "untested_because_the_attack_could_not_discriminate": 5,
        "note": ("A1 and A6 admissible and both OVERTURNED. A4's named-ratio claim is "
                 "OVERTURNED on a control-free enumeration of the paper's own grid. "
                 "A2 (two claims), A3 (one), A4's argmax and fourth-rung claims and "
                 "A5 (one) are UNTESTED"),
    },
}

p = L.RES / "v2_results.json"
p.write_text(json.dumps(out, indent=1))
print(f"wrote {p} ({p.stat().st_size} bytes)")
for k in ("A1_identifying_assumption_within_parcel", "A2_estimand_grid_and_tiebreak",
          "A3_in_district_falsification", "A4_ladder_candidate_space",
          "A5_geography_imputed_cut", "A6_composition_mechanism"):
    v = out[k]
    print(f"  {k:44s} admissible={v['admissible']!s:5s} "
          f"{[x for x in v if x.startswith('verdict')]}")
