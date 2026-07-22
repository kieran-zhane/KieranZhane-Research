"""UK27 / SUS-3 step 13: supporting findings for the redesign.

Run after the verdict, and reporting only things that stand on their own
regardless of it. Three questions:

  1. HOW COMPARABLE IS THE FIELD? The improvement and investigation activity
     columns of the EDM annual return are self-reported by ten operators. If
     they are not reported on a common standard then the field measures
     reporting practice as much as it measures remedial effort, and that is a
     caveat every future user of these columns needs. Reported here as a
     between-versus-within-operator variance decomposition and as the raw
     per-operator reporting rates.

  2. HOW MUCH IDENTIFYING VARIATION IS THERE? The headline is a bounded null.
     A null is only informative if the design could have seen an effect, so
     the amount of deprivation variation surviving the exact stratification is
     measured directly, not asserted.

  3. WHAT DOES THE RISK SET LOOK LIKE? Composition of the Environment Agency's
     own high-spill risk set by operator, settlement type and deprivation, so
     the estimand is legible.

Input : data/processed/regaction_panel.csv.gz
Output: results/supporting_alloc.json
Deterministic, SEED=0, no network.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fe import demean  # noqa: E402

_h = __import__("09_headline_alloc")
prep, strata_codes = _h.prep, _h.strata_codes

SEED = 0
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
KEYS = ["wasc", "ruc2", "spill_band"]


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 13  supporting findings for the redesign")
    print("=" * 78)
    panel = pd.read_csv(PROC / "regaction_panel.csv.gz", low_memory=False)
    d = prep(panel)
    d24 = prep(panel, year=2024)
    out = {"seed": SEED}

    # ------------------------------------------------ 1 comparability
    print("\n1  is the improvement field reported on a common standard?")
    rows = {}
    for co, g in d.groupby("wasc"):
        g24 = d24[d24["wasc"] == co]
        rows[str(co)] = {
            "n_risk_set_2025": int(len(g)),
            "improvement_rate_2025_pct": round(float(g["any_improvement"].mean() * 100), 2),
            "investigation_rate_2025_pct": round(float(g["any_investigation"].mean() * 100), 2),
            "statutory_improvement_pct": round(float(g["imp_statutory"].mean() * 100), 2),
            "operational_improvement_pct": round(float(g["imp_operational"].mean() * 100), 2),
            "n_risk_set_2024": int(len(g24)),
            "improvement_rate_2024_pct": round(float(g24["any_improvement"].mean() * 100), 2)
            if len(g24) else None,
            "mean_imd_5k": round(float(g["imd_5k"].mean()), 2),
            "mean_spill_count": round(float(g["spill_count"].mean()), 1),
        }
    out["by_operator"] = rows
    for k, v in sorted(rows.items(), key=lambda kv: -kv[1]["improvement_rate_2025_pct"]):
        print(f"  {k[:26]:<26} n={v['n_risk_set_2025']:>5,}  improvement "
              f"{v['improvement_rate_2025_pct']:>6.2f}% (2024 {v['improvement_rate_2024_pct'] or 0:>6.2f}%)  "
              f"investigation {v['investigation_rate_2025_pct']:>6.2f}%  "
              f"IMD {v['mean_imd_5k']:>5.1f}  spills {v['mean_spill_count']:>5.1f}")

    y = d["any_improvement"].to_numpy(float)
    gco, ngco = pd.factorize(d["wasc"].astype(str))[0], d["wasc"].nunique()
    within_co = demean(y, gco, ngco)
    ss_tot = float(((y - y.mean()) ** 2).sum())
    ss_within = float((within_co ** 2).sum())
    g, ng = strata_codes(d, KEYS)
    ss_within_strata = float((demean(y, g, ng) ** 2).sum())
    zero_co = [k for k, v in rows.items() if v["improvement_rate_2025_pct"] == 0.0]
    out["comparability"] = {
        "share_of_outcome_variance_between_operators": round(1 - ss_within / ss_tot, 4),
        "share_of_outcome_variance_between_headline_strata": round(1 - ss_within_strata / ss_tot, 4),
        "operator_improvement_rate_min_pct": min(v["improvement_rate_2025_pct"] for v in rows.values()),
        "operator_improvement_rate_max_pct": max(v["improvement_rate_2025_pct"] for v in rows.values()),
        "operators_reporting_zero_improvement": zero_co,
        "n_assets_under_zero_reporting_operators": int(
            sum(rows[k]["n_risk_set_2025"] for k in zero_co)),
    }
    c = out["comparability"]
    print(f"  between-operator share of outcome variance: "
          f"{c['share_of_outcome_variance_between_operators']:.1%}; "
          f"between headline strata: {c['share_of_outcome_variance_between_headline_strata']:.1%}")
    print(f"  operator rates span {c['operator_improvement_rate_min_pct']:.1f}% to "
          f"{c['operator_improvement_rate_max_pct']:.1f}%; "
          f"{len(zero_co)} operators report zero improvement on "
          f"{c['n_assets_under_zero_reporting_operators']:,} high-spill assets")

    # --------------------------------------- 2 identifying variation
    print("\n2  how much deprivation variation survives the stratification?")
    R = d["R"].to_numpy(float)
    Rw = demean(R, g, ng)
    Rco = demean(R, gco, ngco)
    out["identifying_variation"] = {
        "sd_R_raw": round(float(R.std(ddof=1)), 4),
        "sd_R_within_headline_strata": round(float(Rw.std(ddof=1)), 4),
        "share_of_R_variance_surviving_strata": round(float(Rw.var(ddof=1) / R.var(ddof=1)), 4),
        "share_of_R_variance_surviving_operator_only": round(
            float(Rco.var(ddof=1) / R.var(ddof=1)), 4),
        "imd_5k_p10": round(float(np.percentile(d["imd_5k"], 10)), 2),
        "imd_5k_p50": round(float(np.percentile(d["imd_5k"], 50)), 2),
        "imd_5k_p90": round(float(np.percentile(d["imd_5k"], 90)), 2),
    }
    iv = out["identifying_variation"]
    print(f"  sd of deprivation rank: raw {iv['sd_R_raw']:.4f}, within strata "
          f"{iv['sd_R_within_headline_strata']:.4f} "
          f"({iv['share_of_R_variance_surviving_strata']:.1%} of the variance survives)")
    print(f"  IMD of the 5 km surroundings, p10/p50/p90: "
          f"{iv['imd_5k_p10']}/{iv['imd_5k_p50']}/{iv['imd_5k_p90']}")

    # --------------------------------------------- 3 risk set composition
    print("\n3  composition of the EA high-spill risk set")
    comp = {}
    for lab, key in (("by_ruc2", "ruc2"), ("by_spill_band", "spill_band")):
        comp[lab] = {str(k): {
            "n": int(len(g2)),
            "improvement_rate_pct": round(float(g2["any_improvement"].mean() * 100), 2),
            "mean_imd_5k": round(float(g2["imd_5k"].mean()), 2),
            "mean_spill_count": round(float(g2["spill_count"].mean()), 1),
        } for k, g2 in d.groupby(key)}
    all25 = panel[panel["year"] == 2025]
    comp["risk_set_vs_all"] = {
        "n_geolocated_2025": int(len(all25)),
        "n_in_risk_set": int(len(d)),
        "share": round(float(len(d) / len(all25)), 4),
        "mean_imd_5k_risk_set": round(float(d["imd_5k"].mean()), 2),
        "mean_imd_5k_all": round(float(all25["imd_5k"].mean()), 2),
        "mean_spills_risk_set": round(float(d["spill_count"].mean()), 1),
        "mean_spills_all": round(float(all25["spill_count"].mean()), 1),
    }
    out["risk_set_composition"] = comp
    for lab in ("by_ruc2", "by_spill_band"):
        print(f"  {lab}:")
        for k, v in sorted(comp[lab].items()):
            print(f"    {k:<10} n={v['n']:>5,}  improvement {v['improvement_rate_pct']:>6.2f}%  "
                  f"IMD {v['mean_imd_5k']:>5.1f}  spills {v['mean_spill_count']:>5.1f}")
    rv = comp["risk_set_vs_all"]
    print(f"  risk set is {rv['n_in_risk_set']:,} of {rv['n_geolocated_2025']:,} "
          f"({rv['share']:.1%}); mean IMD {rv['mean_imd_5k_risk_set']} vs "
          f"{rv['mean_imd_5k_all']} for all overflows")

    with open(RESULTS / "supporting_alloc.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'supporting_alloc.json'}")


if __name__ == "__main__":
    main()
