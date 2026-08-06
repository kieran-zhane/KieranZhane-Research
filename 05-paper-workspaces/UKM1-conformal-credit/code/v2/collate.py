"""Collate the seven protocol-v2 attack runs into results/v2_results.json."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import PAPER, SCRATCH  # noqa: E402

ATTACKS = {
    "A1": ("a1", "Abstract clause 1: split-conformal marginal coverage 0.90 to 0.99 "
                 "across every regime boundary"),
    "A2": ("a2", "Abstract clause 2: default-class coverage collapses by 14 to 45 points"),
    "A3": ("a3", "Sections 3/5.1/7.4: the 60-month fixed-horizon label spill biases the "
                 "collapse conservatively"),
    "A4": ("a4", "Abstract clause 3: the mechanism is covariate shift in P(x|Y=1), "
                 "repaired by reweighting the defaulter calibration"),
    "A5": ("a5", "Highlight 4: Mondrian calibration equalises default-class coverage "
                 "across credit-score bands (0.617 to 0.064)"),
    "A6": ("a6", "Highlight 3 / Table 5: about 2,000 in-regime loans suffice"),
    "A7": ("a7", "Section 5.1: the shared Freddie panel is roughly 4.2 million loans "
                 "(backbone of M1 to M4)"),
}


def main():
    out = {"paper": "UK-M1", "protocol": "adversarial-v2", "seed": 0,
           "register": "attacks/ATTACK-REGISTER-V2.md", "attacks": {}}
    for name, (stem, claim) in ATTACKS.items():
        p = SCRATCH / f"{stem}.json"
        if not p.exists():
            out["attacks"][name] = {"claim": claim, "status": "NOT RUN"}
            continue
        d = json.loads(p.read_text())
        ct = d.get("controls", {}).get("claim_true", {})
        cf = d.get("controls", {}).get("claim_false", {})
        cf2 = d.get("controls", {}).get("claim_false_20q_removed", {})
        cf3 = d.get("controls", {}).get("claim_false_regime_rotated", {})
        rec = {"claim": claim,
               "control_claim_true_verdict": ct.get("verdict"),
               "control_claim_false_verdict": cf.get("verdict") or
               f"{cf2.get('verdict')}/{cf3.get('verdict')}",
               "admissible": d.get("admissible"),
               "adjudicated_verdict": None, "detail": {}}
        real = d.get("real")
        if d.get("admissible") and real:
            rec["adjudicated_verdict"] = (real.get("verdict") if isinstance(real, dict)
                                          else None)
        if name == "A1":
            rec["detail"] = {"claim_true_cells": ct.get("cells"),
                             "claim_false_m": cf.get("m"),
                             "inadmissible_reason": (
                                 "the registered SURVIVES limb requires realised marginal "
                                 "coverage >= nominal in every cell with no Monte-Carlo "
                                 "allowance; on an exchangeable-by-construction pre-crisis "
                                 "split two of four cells land 0.001 to 0.003 below nominal")}
        if name == "A2":
            rec["detail"] = {k: real.get(k) for k in (
                "range_i_as_printed", "range_ii_screened",
                "range_iii_control_referenced", "confounded_screened")}
            rec["detail"]["cells_alpha_0.1"] = [
                c for c in real.get("cells", []) if c["alpha"] == 0.1]
        if name == "A3":
            rec["detail"] = {"real_not_adjudicated": {
                k: {kk: v[kk] for kk in ("c60", "ctrl60", "verdict", "ordering_holds")}
                for k, v in d.get("real", {}).items()},
                "vintage_spans": {k: v["meta"] for k, v in d.get("real", {}).items()},
                "control_claim_true_c60": ct.get("c60"),
                "inadmissible_reason": (
                    "the registered 30 per cent hard-tail claim-true control moves crisis "
                    "coverage 0.045 down, which trips the register's own WEAKENED limb "
                    "(|c60 - 0.779| > 0.020 in the conservative direction), so no case in "
                    "which the claim is true can return SURVIVES")}
        if name == "A4":
            rec["detail"] = {
                "claim_false_concept_only": {k: cf["detail"]["0.1"][k] for k in (
                    "split_defcov", "weighted_defcov", "inregime_defcov",
                    "placebo_defcov", "ess_frac", "abstention_gap", "plus_inf_fraction")},
                "claim_true_covariate_only": {k: ct["detail"]["0.1"][k] for k in (
                    "split_defcov", "weighted_defcov", "inregime_defcov",
                    "placebo_defcov", "ess_frac", "abstention_gap", "plus_inf_fraction")},
                "inadmissible_reason": (
                    "both gates fail and they invert: on a PURE CONCEPT SHIFT panel, where "
                    "the covariate-shift claim is false by construction, the weighted "
                    "defaulter arm repairs coverage 0.748 to 0.909 with a healthy ESS and "
                    "a placebo that does not repair, and A4 returns SURVIVES; on a PURE "
                    "COVARIATE SHIFT panel there is no collapse to repair (split coverage "
                    "0.996) and A4 returns OVERTURNED")}
        if name == "A5":
            rec["detail"] = {k: (real or {}).get(k) for k in (
                "pooled_spread", "mondrian_spread", "reduction_ratio",
                "pct_pooled_spread", "pct_ratio", "null_spread_p95", "null_ratio_p95",
                "cov_pooled", "cov_mondrian", "B")}
        if name == "A6":
            rec["detail"] = {"real_not_adjudicated": {
                k: real.get(k) for k in ("p10_2000", "med_2000", "med_1000", "p10_1000",
                                         "first_budget_p10_ge_0880",
                                         "mean_defaults_at_2000", "verdict")},
                "curve_alpha_0.1": real.get("curve", {}).get("0.1"),
                "claim_true_constructibility_scan": d.get(
                    "claim_true_constructibility_scan"),
                "inadmissible_reason": (
                    "the registered OVERTURNED trigger med(1000) >= 0.890 fires on every "
                    "exchangeable in-regime recalibration, because the finite-sample "
                    "conformal quantile has expected coverage ceil((n+1)(1-alpha))/(n+1) "
                    ">= 1 - alpha at any budget with a finite quantile; a scan over crisis "
                    "base rates 0.05 to 0.50 returns OVERTURNED at every point, so no "
                    "claim-true case can return SURVIVES")}
        if name == "A7":
            t = ct
            rec["detail"] = {"manifest_measurement": {
                "part_files": t.get("n_files"), "rows": t.get("rows"),
                "defaults": t.get("defaults"),
                "rows_per_quarter_min": t.get("min_rows_per_quarter"),
                "rows_per_quarter_max": t.get("max_rows_per_quarter"),
                "manuscript_stated_size": d.get("claims_parsed", {}).get("stated_size"),
                "size_overstatement_pct": round(
                    100.0 * (t.get("rows", 0) - d["claims_parsed"]["stated_size"])
                    / d["claims_parsed"]["stated_size"], 2),
                "rows_regime_inconsistent_with_orig_year": t.get("bad_regime_rows"),
                "rows_outside_own_part_file_quarter": t.get("bad_quarter_rows"),
                "any_regime_crosses_section_4_8_bin": t.get("any_regime_crosses_bin")},
                "inadmissible_reason": (
                    "the registered SURVIVES limb requires BOTH integrity counts to be "
                    "exactly zero; the untouched panel carries 4 rows (0.000075 per cent) "
                    "whose origination quarter disagrees with their own part file, which "
                    "the register did not know about, and no WEAKENED trigger covers that "
                    "case, so the claim-true control cannot return SURVIVES")}
        out["attacks"][name] = rec

    n_adm = sum(1 for a in out["attacks"].values() if a.get("admissible"))
    out["summary"] = {
        "admissible": n_adm, "inadmissible": 7 - n_adm,
        "adjudicated": {k: v["adjudicated_verdict"] for k, v in out["attacks"].items()
                        if v.get("admissible")},
        "untested": sorted(k for k, v in out["attacks"].items() if not v.get("admissible"))}
    (PAPER / "results").mkdir(exist_ok=True)
    (PAPER / "results/v2_results.json").write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out["summary"], indent=2))


if __name__ == "__main__":
    main()
