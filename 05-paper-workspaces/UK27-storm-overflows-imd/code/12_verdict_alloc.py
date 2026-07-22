"""UK27 / SUS-3 step 12: the verdict, at the correct clustering level.

Step 10's pre-registered confound attack returned SURVIVES. Step 11 then
attacked the inference rather than the point estimate and found three things
that the step-10 rule was not built to catch:

  * clustering the bootstrap on 300 local authority districts rather than on
    2,338 WFD catchments widens the headline interval to cover zero;
  * a permutation null that permutes WHOLE CATCHMENTS, and so preserves the
    spatial correlation of deprivation under H0, gives p = 0.102, against
    p = 0.0002 for a free within-stratum permutation that destroys it;
  * the within-stratum pattern across deprivation deciles is not monotone and
    linear-in-rank explains 0.1 per cent of the within-stratum variance.

The catchment clustering used in steps 09 and 10 was the wrong choice, and it
was wrong against this programme's own precedent: the first design clustered on
local authority district precisely because deprivation is strongly spatially
autocorrelated and a finer cluster understates the standard error. Deprivation
does not vary independently across the catchments inside a district, so a
catchment bootstrap treats correlated observations as fresh draws.

This script therefore re-runs the ENTIRE headline and attack table at the
conservative level and settles the verdict there. This moves against the
headline, not toward it. Nothing is re-specified except the clustering, and the
estimates themselves are unchanged by construction; only the intervals move.

VERDICT RULE, unchanged from step 10 and applied at LAD clustering:
    OVERTURNED  if the JOINT estimate flips sign, or its 95 per cent interval
                covers zero while the headline's does not, or
                |SII_joint| < 0.33 |SII_headline|; also OVERTURNED, by the
                step-09 pre-registration, if the headline itself covers zero,
                in which case the result is a bounded null reported with its
                minimum detectable effect.

STANDING RULE: where the cuts give a range, the least favourable is the one
that goes in the abstract.

A post-hoc contrast is also computed and is labelled as post-hoc: the shape
work in step 11 showed whatever signal exists is concentrated in the most
deprived tenth. That contrast was selected after seeing the data and carries no
inferential status; it is reported so the record is complete and so the next
design knows where to look.

Input : data/processed/regaction_panel.csv.gz, results/{headline,attack,
        fragility}_alloc.json
Output: results/verdict_alloc.json
Deterministic, SEED=0, no network.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fe import (Z_ALPHA, Z_POWER, boot_summary, cluster_bootstrap, demean,  # noqa: E402
                excludes_zero, fe_slope, strata_diag)

_h = __import__("09_headline_alloc")
_a = __import__("10_attack_alloc")
prep, strata_codes = _h.prep, _h.strata_codes
add_derived, NEED_CONT = _a.add_derived, _a.NEED_CONT

SEED = 0
N_BOOT = 2000
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
KEYS = ["wasc", "ruc2", "spill_band"]
CLUSTER = "lad"          # local authority district, the programme precedent


def mk(panel, **kw):
    """prep + derived columns + the LAD cluster key, in one place."""
    d = add_derived(prep(panel, **kw))
    d["lad"] = d["lad_code"].fillna("NA").astype(str)
    return d


def run(d, outcome, keys, controls=None, n_boot=N_BOOT, seed=SEED, w=None):
    dd = d.dropna(subset=[outcome]).reset_index(drop=True)
    y = dd[outcome].to_numpy(float)
    r = dd["R"].to_numpy(float)
    g, ng = strata_codes(dd, keys) if keys else (np.zeros(len(dd), int), 1)
    X = dd[controls].to_numpy(float) if controls else None
    wv = dd[w].to_numpy(float) if w else None

    def stat(rows):
        u, gi = np.unique(g[rows], return_inverse=True)
        return fe_slope(y[rows], r[rows], gi, len(u),
                        X=None if X is None else X[rows],
                        w=None if wv is None else wv[rows])

    point = fe_slope(y, r, g, ng, X=X, w=wv)
    vals = cluster_bootstrap(stat, dd[CLUSTER].to_numpy(), n_boot=n_boot, seed=seed)
    res = boot_summary(point, vals)
    res["n"] = int(len(dd))
    res["strata"] = "x".join(keys) if keys else "none"
    res["controls"] = controls or []
    res["outcome"] = outcome
    res.update(strata_diag(g, ng, y))
    return res


def show(tag, r):
    print(f"  {tag:<50} n={r['n']:>6,} SII={r['point']:+7.3f} pp "
          f"[{r['ci95_lo']:+7.3f}, {r['ci95_hi']:+7.3f}] "
          f"MDE={r['mde_80pct_power']:>5.2f} excl0={excludes_zero(r)}")


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 12  VERDICT at local-authority-district clustering")
    print("=" * 78)
    panel = pd.read_csv(PROC / "regaction_panel.csv.gz", low_memory=False)
    d = mk(panel)
    print(f"n = {len(d):,} assets; clusters = {d['lad'].nunique():,} local authority districts "
          f"(step 09/10 used {d['cluster'].nunique():,} WFD catchments)")

    out = {"seed": SEED, "n_boot": N_BOOT, "cluster_level": "local authority district",
           "n_clusters": int(d["lad"].nunique()),
           "why": "deprivation is strongly spatially autocorrelated; a catchment "
                  "bootstrap treats correlated assets within a district as "
                  "independent draws and understates the standard error"}

    print("\nHEADLINE and the two named confounds, all at LAD clustering")
    head = run(d, "any_improvement", KEYS)
    out["HEADLINE"] = head
    show("HEADLINE wasc x urban/rural x spill band", head)

    specs = {}
    specs["N1_spill_deciles"] = run(d, "any_improvement", ["wasc", "ruc2", "spill_decile"], n_boot=1000)
    specs["N2_plus_lta_deciles"] = run(d, "any_improvement",
                                       ["wasc", "ruc2", "spill_decile", "lta_decile"], n_boot=1000)
    specs["N3_continuous_need_controls"] = run(d, "any_improvement", KEYS,
                                               controls=NEED_CONT, n_boot=1000)
    specs["N4_plus_asset_type"] = run(d, "any_improvement", KEYS + ["asset_type_s"], n_boot=1000)
    narrow = d[(d["spill_count"] >= 20) & (d["spill_count"] < 60)].reset_index(drop=True)
    specs["N5_narrow_band_20_59"] = run(narrow, "any_improvement", ["wasc", "ruc2"], n_boot=1000)
    specs["N6_plus_stated_reason"] = run(d, "any_improvement", KEYS + ["hsf_reason"], n_boot=1000)
    specs["S1_plus_designation"] = run(d, "any_improvement", KEYS + ["designation"], n_boot=1000)
    undes = d[(d["bathing_designated"] == 0) & (d["shellfish_designated"] == 0)].reset_index(drop=True)
    specs["S2_undesignated_only"] = run(undes, "any_improvement", KEYS, n_boot=1000)
    specs["S3_statutory_outcome"] = run(d, "imp_statutory", KEYS, n_boot=1000)
    specs["S3_operational_outcome"] = run(d, "imp_operational", KEYS, n_boot=1000)
    sizes = d.groupby("catch_s")["any_improvement"].transform("size")
    dcatch = d[sizes >= 5].reset_index(drop=True)
    specs["S4_plus_catchment_strata"] = run(dcatch, "any_improvement", KEYS + ["catch_s"], n_boot=1000)
    joint_keys = ["wasc", "ruc2", "spill_decile", "lta_decile", "asset_type_s",
                  "hsf_reason", "designation"]
    specs["JOINT"] = run(d, "any_improvement", joint_keys, controls=NEED_CONT, n_boot=1000)
    specs["FULL"] = run(dcatch, "any_improvement", joint_keys + ["catch_s"],
                        controls=NEED_CONT, n_boot=1000)
    for k, v in specs.items():
        show(k, v)
    out["attack_specs_lad_clustered"] = specs

    print("\nPre-specified robustness, all at LAD clustering")
    rob = {}
    rob["outcome_investigation"] = run(d, "any_investigation", KEYS, n_boot=1000)
    rob["deprivation_income_domain"] = run(mk(panel, dep="income_score_5k"),
                                           "any_improvement", KEYS, n_boot=1000)
    rob["deprivation_health_domain"] = run(mk(panel, dep="health_score_5k"),
                                           "any_improvement", KEYS, n_boot=1000)
    rob["deprivation_living_env_domain"] = run(mk(panel, dep="living_env_score_5k"),
                                               "any_improvement", KEYS, n_boot=1000)
    rob["deprivation_host_lsoa"] = run(mk(panel, dep="host_imd_score"),
                                       "any_improvement", KEYS, n_boot=1000)
    rob["radius_2km"] = run(mk(panel, dep="imd_2k"), "any_improvement", KEYS, n_boot=1000)
    rob["radius_10km"] = run(mk(panel, dep="imd_10k"), "any_improvement", KEYS, n_boot=1000)
    rob["risk_set_single_year"] = run(mk(panel, risk="single"),
                                      "any_improvement", KEYS, n_boot=1000)
    rob["year_2024"] = run(mk(panel, year=2024), "any_improvement", KEYS, n_boot=1000)
    rob["weighted_by_population_5k"] = run(d, "any_improvement", KEYS, n_boot=1000, w="pop_5k")
    for k, v in rob.items():
        show(k, v)
    out["robustness_lad_clustered"] = rob

    # --------------------------------------------------------------- verdict
    H, J = head, specs["JOINT"]
    ratio = abs(J["point"]) / abs(H["point"]) if H["point"] else float("nan")
    h_sig, j_sig = excludes_zero(H), excludes_zero(J)
    if not h_sig:
        verdict = "OVERTURNED"
        reason = ("the headline itself does not exclude zero once the bootstrap is "
                  "clustered at the level at which deprivation actually varies")
    elif (np.sign(J["point"]) != np.sign(H["point"])) or (h_sig and not j_sig) or ratio < 0.33:
        verdict = "OVERTURNED"
        reason = "the JOINT specification breaks the pre-registered condition"
    elif ratio < 0.67:
        verdict = "WEAKENED"
        reason = "sign and significance hold but under two thirds of the effect survives"
    else:
        verdict = "SURVIVES"
        reason = "sign, significance and two thirds of the magnitude all hold"

    allcuts = {"HEADLINE": H, **{k: v for k, v in specs.items()
                                 if k not in ("S3_statutory_outcome", "S3_operational_outcome")},
               **{k: v for k, v in rob.items() if k != "outcome_investigation"}}
    n_excl = sum(excludes_zero(v) for v in allcuts.values())
    least = min(allcuts.items(), key=lambda kv: abs(kv[1]["point"]))
    out["verdict"] = {
        "verdict": verdict,
        "reason": reason,
        "headline_point_pp": H["point"],
        "headline_ci95": [H["ci95_lo"], H["ci95_hi"]],
        "headline_mde_pp": H["mde_80pct_power"],
        "joint_point_pp": J["point"],
        "joint_ci95": [J["ci95_lo"], J["ci95_hi"]],
        "ratio_joint_to_headline": round(float(ratio), 4),
        "n_specifications": len(allcuts),
        "n_specifications_excluding_zero": int(n_excl),
        "least_favourable_cut": least[0],
        "least_favourable_point_pp": least[1]["point"],
        "least_favourable_ci95": [least[1]["ci95_lo"], least[1]["ci95_hi"]],
    }
    print(f"\nVERDICT: {verdict}")
    print(f"  reason: {reason}")
    print(f"  {n_excl} of {len(allcuts)} specifications exclude zero at LAD clustering")
    print(f"  least favourable cut: {least[0]} SII={least[1]['point']:+.3f} pp "
          f"[{least[1]['ci95_lo']:+.3f}, {least[1]['ci95_hi']:+.3f}]")
    print(f"  headline MDE at 80% power = {H['mde_80pct_power']:.3f} pp against a "
          f"base rate of {d['any_improvement'].mean()*100:.2f}%")

    # ------------------------------------------------- post-hoc, labelled
    print("\nPOST HOC (selected after seeing the data; NO inferential status)")
    y = d["any_improvement"].to_numpy(float)
    g, ng = strata_codes(d, KEYS)
    dec = pd.qcut(d["R"], 10, labels=False).to_numpy()
    top = (dec == 9).astype(float)

    def top_stat(rows):
        u, gi = np.unique(g[rows], return_inverse=True)
        return fe_slope(y[rows], top[rows], gi, len(u))

    pt = fe_slope(y, top, g, ng)
    vals = cluster_bootstrap(top_stat, d["lad"].to_numpy(), n_boot=2000, seed=SEED)
    ph = boot_summary(pt, vals)
    ph["contrast"] = "most deprived tenth of surroundings vs the other nine tenths"
    ph["status"] = ("POST HOC: this decile was chosen after step 11 showed the "
                    "gradient is concentrated there. One of ten contrasts was "
                    "selected, so the nominal interval is anti-conservative and "
                    "no claim is made from it.")
    out["post_hoc_top_decile_contrast"] = ph
    print(f"  top decile vs rest: {ph['point']:+.3f} pp "
          f"[{ph['ci95_lo']:+.3f}, {ph['ci95_hi']:+.3f}]  (post hoc, not a finding)")

    with open(RESULTS / "verdict_alloc.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'verdict_alloc.json'}")


if __name__ == "__main__":
    main()
