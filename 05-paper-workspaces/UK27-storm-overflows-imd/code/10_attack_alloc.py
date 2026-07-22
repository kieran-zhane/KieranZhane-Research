"""UK27 / SUS-3 step 10: THE ATTACK on the redesigned headline.

This docstring was written BEFORE `09_headline_alloc.py` was run, so the two
confounds below were chosen without seeing the number they are aimed at. No
defence, robustness appendix or interpretation is written until this script has
produced its verdict.

The target is SII_2025 from step 09: the within-stratum slope index of
inequality in reported improvement activity across the Environment Agency's
long-term-average high-spill risk set, with water company, urban/rural class
and counted-spill band already held fixed by exact stratification.

------------------------------------------------------------------------------
CONFOUND 1: NEED. The gradient could be a severity gradient in disguise.
------------------------------------------------------------------------------
A company plans work against how bad the asset is, and the five coarse spill
bands in the headline are a blunt instrument. If overflows near deprived
populations sit systematically lower inside their band, or spill for fewer
hours, or have a shorter monitoring record, or are a different class of asset
(a pumping-station overflow is a different capital proposition from a storm
tank at a treatment works), then what looks like an allocation gradient is
simply the company doing more where there is objectively more to do.

    N1  spill band refined from 5 a-priori bands to deciles of counted spills.
    N2  add the long-term average spill count in deciles as a further stratum,
        since the risk set is defined on the long-term average and assets
        differ a lot in how far above the threshold they sit.
    N3  add continuous need controls inside the strata: log(1+counted spills),
        log(1+total spill hours), long-term average spill count, per cent of
        the reporting period the monitor was operational, and years of EDM
        record.
    N4  add asset type as an exact stratum.
    N5  narrow-band restriction: only overflows with 20 to 59 counted spills in
        2025, so severity is nearly constant by construction rather than
        modelled.
    N6  add the operator's OWN stated reason for the high spill frequency as an
        exact stratum, so only assets the company itself classified the same
        way (hydraulic capacity, infiltration, groundwater inundation, and so
        on) are compared.
    NEED-JOINT: N1 + N2 + N4 + N6 strata with the N3 continuous controls.

------------------------------------------------------------------------------
CONFOUND 2: STATUTORY DRIVER GEOGRAPHY. The gradient could be policy, not bias.
------------------------------------------------------------------------------
Improvement at storm overflows is not allocated freely. The Storm Overflows
Discharge Reduction Plan requires companies to improve every overflow
discharging into or near a designated bathing water by 2035 and 75 per cent of
those at high priority nature sites first; the Urban Waste Water Treatment
Regulations drive work at sensitive areas. Designated bathing and shellfish
waters are coastal amenity sites, and coastal amenity England is not neutral
with respect to deprivation. A deprivation gradient in improvement could be
entirely the map of statutory designations, in which case the finding is about
where Parliament pointed the money, not about how operators treat deprived
communities.

    S1  add bathing-water designation x shellfish-water designation as exact
        strata.
    S2  restrict to overflows carrying neither designation.
    S3  split the outcome: statutory improvement (Environment Act SODRP,
        UWWTR, bathing or shellfish water) versus purely operational
        improvement, which is the discretionary margin, and estimate the SII
        in each separately.
    S4  add WFD waterbody catchment as an exact stratum on top of the headline
        strata, which absorbs coastal versus inland, receiving-water
        designation and local hydrology together.

------------------------------------------------------------------------------
JOINT and VERDICT RULE, fixed before any number is seen
------------------------------------------------------------------------------
JOINT = headline strata refined by N1 spill deciles, N2 long-term-average
deciles, N4 asset type, N6 stated reason, S1 designation, plus the N3
continuous need controls. FULL = JOINT plus S4 catchment strata.

    OVERTURNED  if the JOINT estimate flips sign against the headline, or its
                95 per cent interval covers zero while the headline's does not,
                or |SII_joint| < 0.33 |SII_headline|.
    WEAKENED    if the ratio is in [0.33, 0.67), sign unchanged, interval still
                excluding zero.
    SURVIVES    if the ratio is >= 0.67, sign unchanged, interval still
                excluding zero.

If the headline itself does not exclude zero, the result is a NULL and is
reported as such with its minimum detectable effect. No repair is permitted in
either case.

Input : data/processed/regaction_panel.csv.gz, results/headline_alloc.json
Output: results/attack_alloc.json
Deterministic, SEED=0, no network.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fe import (boot_summary, cluster_bootstrap, excludes_zero, fe_slope,  # noqa: E402
                strata_diag)

importlib_path = Path(__file__).resolve().parent
sys.path.insert(0, str(importlib_path))
_head_mod = __import__("09_headline_alloc")
prep, strata_codes = _head_mod.prep, _head_mod.strata_codes

SEED = 0
N_BOOT = 1000
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
KEYS = ["wasc", "ruc2", "spill_band"]

NEED_CONT = ["log1p_spills", "log1p_hours", "lta_spill_count",
             "pct_operational", "edm_years"]


def add_derived(d):
    d = d.copy()
    d["log1p_spills"] = np.log1p(d["spill_count"].astype(float))
    d["log1p_hours"] = np.log1p(d["duration_hours"].astype(float).fillna(0.0))
    d["lta_spill_count"] = d["lta_spill_count"].astype(float).fillna(
        d["lta_spill_count"].astype(float).median())
    d["pct_operational"] = d["pct_operational"].astype(float).fillna(
        d["pct_operational"].astype(float).median())
    d["edm_years"] = d["edm_years"].astype(float).fillna(
        d["edm_years"].astype(float).median())
    d["spill_decile"] = pd.qcut(d["spill_count"].rank(method="first"), 10,
                                labels=False).astype(str)
    d["lta_decile"] = pd.qcut(d["lta_spill_count"].rank(method="first"), 10,
                              labels=False).astype(str)
    # the operator's own stated reason, case-normalised (the return mixes case)
    d["hsf_reason"] = d["hsf_lta"].astype(str).str.strip().str.lower()
    d["asset_type_s"] = d["asset_type"].astype(str).str.strip().str.lower()
    d["designation"] = (d["bathing_designated"].astype(int).astype(str) + "_" +
                        d["shellfish_designated"].astype(int).astype(str))
    d["catch_s"] = d["catchment"].astype(str).str.strip()
    return d


def run(d, outcome, keys, controls=None, n_boot=N_BOOT, seed=SEED, label=""):
    dd = d.dropna(subset=[outcome]).reset_index(drop=True)
    y = dd[outcome].to_numpy(float)
    r = dd["R"].to_numpy(float)
    g, ng = strata_codes(dd, keys) if keys else (np.zeros(len(dd), int), 1)
    X = (dd[controls].to_numpy(float) if controls else None)

    def stat(rows):
        gg = g[rows]
        u, gi = np.unique(gg, return_inverse=True)
        return fe_slope(y[rows], r[rows], gi, len(u),
                        X=None if X is None else X[rows])

    point = fe_slope(y, r, g, ng, X=X)
    vals = cluster_bootstrap(stat, dd["cluster"].to_numpy(), n_boot=n_boot, seed=seed)
    res = boot_summary(point, vals)
    res["n"] = int(len(dd))
    res["outcome_mean_pct"] = round(float(y.mean() * 100), 3)
    res["strata"] = "x".join(keys) if keys else "none"
    res["controls"] = controls or []
    res["label"] = label
    res.update(strata_diag(g, ng, y))
    return res


def show(tag, r):
    print(f"  {tag:<52} n={r['n']:>6,} SII={r['point']:+7.3f} pp "
          f"[{r['ci95_lo']:+7.3f}, {r['ci95_hi']:+7.3f}] excl0={excludes_zero(r)}")


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 10  THE ATTACK on the redesigned headline")
    print("=" * 78)
    panel = pd.read_csv(PROC / "regaction_panel.csv.gz", low_memory=False)
    d = add_derived(prep(panel))
    head = json.loads((RESULTS / "headline_alloc.json").read_text())
    H = head["HEADLINE_sii_improvement_2025"]
    print(f"target headline SII = {H['point']:+.3f} pp "
          f"[{H['ci95_lo']:+.3f}, {H['ci95_hi']:+.3f}]  n={H['n']:,}")

    out = {"seed": SEED, "n_boot": N_BOOT, "headline": H}

    print("\nCONFOUND 1  NEED: is this a severity gradient wearing a deprivation label?")
    n1 = run(d, "any_improvement", ["wasc", "ruc2", "spill_decile"], label="N1")
    n2 = run(d, "any_improvement", ["wasc", "ruc2", "spill_decile", "lta_decile"], label="N2")
    n3 = run(d, "any_improvement", KEYS, controls=NEED_CONT, label="N3")
    n4 = run(d, "any_improvement", KEYS + ["asset_type_s"], label="N4")
    narrow = d[(d["spill_count"] >= 20) & (d["spill_count"] < 60)].reset_index(drop=True)
    n5 = run(narrow, "any_improvement", ["wasc", "ruc2"], label="N5")
    n6 = run(d, "any_improvement", KEYS + ["hsf_reason"], label="N6")
    need_joint = run(d, "any_improvement",
                     ["wasc", "ruc2", "spill_decile", "lta_decile", "asset_type_s",
                      "hsf_reason"], controls=NEED_CONT, label="NEED-JOINT")
    for tag, r in [("N1 spill deciles", n1), ("N2 + long-term-average deciles", n2),
                   ("N3 + continuous need controls", n3), ("N4 + asset type", n4),
                   ("N5 narrow band 20-59 spills only", n5),
                   ("N6 + operator's own stated reason", n6),
                   ("NEED-JOINT", need_joint)]:
        show(tag, r)
    out["confound1_need"] = {"N1": n1, "N2": n2, "N3": n3, "N4": n4, "N5": n5,
                             "N6": n6, "NEED_JOINT": need_joint}

    print("\nCONFOUND 2  STATUTORY DRIVER GEOGRAPHY: is this the designation map?")
    s1 = run(d, "any_improvement", KEYS + ["designation"], label="S1")
    undes = d[(d["bathing_designated"] == 0) & (d["shellfish_designated"] == 0)].reset_index(drop=True)
    s2 = run(undes, "any_improvement", KEYS, label="S2")
    s3a = run(d, "imp_statutory", KEYS, label="S3-statutory")
    s3b = run(d, "imp_operational", KEYS, label="S3-operational")
    sizes = d.groupby("catch_s")["any_improvement"].transform("size")
    dcatch = d[sizes >= 5].reset_index(drop=True)
    s4 = run(dcatch, "any_improvement", KEYS + ["catch_s"], label="S4")
    for tag, r in [("S1 + bathing x shellfish designation", s1),
                   ("S2 undesignated overflows only", s2),
                   ("S3 outcome = statutory improvement only", s3a),
                   ("S3 outcome = operational improvement only", s3b),
                   ("S4 + WFD catchment strata", s4)]:
        show(tag, r)
    out["confound2_statutory"] = {"S1": s1, "S2": s2, "S3_statutory": s3a,
                                  "S3_operational": s3b, "S4": s4}

    print("\nJOINT and FULL")
    joint_keys = ["wasc", "ruc2", "spill_decile", "lta_decile", "asset_type_s",
                  "hsf_reason", "designation"]
    joint = run(d, "any_improvement", joint_keys, controls=NEED_CONT, label="JOINT")
    full = run(dcatch, "any_improvement", joint_keys + ["catch_s"],
               controls=NEED_CONT, label="FULL")
    show("JOINT need + designation", joint)
    show("FULL joint + WFD catchment strata", full)
    out["JOINT"] = joint
    out["FULL"] = full

    # ------------------------------------------------------------- verdict
    ratio = abs(joint["point"]) / abs(H["point"]) if H["point"] else float("nan")
    same_sign = np.sign(joint["point"]) == np.sign(H["point"])
    h_sig, j_sig = excludes_zero(H), excludes_zero(joint)
    if not h_sig:
        verdict = "HEADLINE_NULL"
    elif (not same_sign) or (h_sig and not j_sig) or ratio < 0.33:
        verdict = "OVERTURNED"
    elif ratio < 0.67:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    out["attack_verdict"] = {
        "verdict": verdict,
        "ratio_joint_to_headline": round(float(ratio), 4),
        "same_sign": bool(same_sign),
        "headline_excludes_zero": bool(h_sig),
        "joint_excludes_zero": bool(j_sig),
        "full_excludes_zero": bool(excludes_zero(full)),
        "ratio_full_to_headline": round(abs(full["point"]) / abs(H["point"]), 4)
        if H["point"] else None,
        "rule": "OVERTURNED if sign flips, or JOINT covers zero while headline "
                "did not, or |JOINT|<0.33|headline|; WEAKENED if ratio in "
                "[0.33,0.67); else SURVIVES; HEADLINE_NULL if the headline "
                "itself covers zero",
    }
    print(f"\nATTACK VERDICT: {verdict}   |JOINT|/|headline| = {ratio:.3f}, "
          f"same sign {same_sign}, headline excl 0 {h_sig}, JOINT excl 0 {j_sig}")

    # ------------------------------- least favourable surviving cut, for abstract
    allcuts = {**out["confound1_need"], **out["confound2_statutory"],
               "JOINT": joint, "FULL": full}
    keep = {k: v for k, v in allcuts.items()
            if k not in ("S3_statutory", "S3_operational")}
    least = min(keep.items(), key=lambda kv: abs(kv[1]["point"]))
    out["least_favourable_cut"] = {"which": least[0], **least[1]}
    print(f"least favourable cut for the abstract: {least[0]} "
          f"SII={least[1]['point']:+.3f} pp "
          f"[{least[1]['ci95_lo']:+.3f}, {least[1]['ci95_hi']:+.3f}] "
          f"MDE={least[1]['mde_80pct_power']:.3f}")

    with open(RESULTS / "attack_alloc.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'attack_alloc.json'}")


if __name__ == "__main__":
    main()
