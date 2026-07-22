"""UK27 / SUS-3 step 09: THE NAMED STATISTIC (redesign).

This docstring was written before the script was run. It names the single
statistic that is intended to carry the abstract, in full, so that the attack in
`10_attack_alloc.py` has a fixed target and cannot be aimed after the fact.

------------------------------------------------------------------------------
THE STATISTIC
------------------------------------------------------------------------------
SII_2025, the WITHIN-STRATUM SLOPE INDEX OF INEQUALITY in remedial action on
high-spilling storm overflows in England in 2025.

    Unit                the individual EDM-monitored storm overflow.

    Risk set            the overflows the Environment Agency's own return
                        marks as breaching the high spill frequency threshold
                        on the long-term average, that is where the field
                        "High Spill Frequency - Operational Review - Long-term
                        average reason" is anything other than "High spill
                        threshold not met". This is the regulator's definition
                        of an asset that needs attention, not the analyst's.

    Outcome             1 if the operator reports any improvement activity for
                        the 2025 reporting period, 0 if it reports "No
                        improvement action in reporting period".

    Deprivation         R, the fractional rank across the risk set of the
                        population-weighted mean IMD 2019 score of the LSOAs
                        whose population-weighted centroid lies within 5 km of
                        the outlet. R = 1 is the most deprived surroundings.

    Strata, held fixed BY CONSTRUCTION, not by a nuisance regression:
                        water company (who makes the decision and holds the
                        capital programme)
                        x  urban / rural (ONS Rural-Urban Classification 2011
                           of the host LSOA)
                        x  counted-spill band, fixed a priori at
                           [0,10), [10,20), [20,40), [40,60), [60,inf),
                           the 20-per-year routine and 40-per-year
                           high-frequency thresholds already used by this
                           programme.

    Estimator           the within (fixed-effects) slope of the outcome on R,
                        reported in percentage points. SII = -10 means an
                        overflow at the most deprived extreme of the
                        deprivation distribution is 10 percentage points less
                        likely to be under improvement than one at the least
                        deprived extreme, comparing assets of the same operator,
                        the same settlement type and the same spill severity.

    Uncertainty         percentile cluster bootstrap over WFD waterbody
                        catchments, 2,000 replicates, stratification refitted
                        inside every replicate.

------------------------------------------------------------------------------
WHY THIS DESIGN AND NOT THE OLD ONE
------------------------------------------------------------------------------
The first design asked whether spill exposure falls on deprived populations and
was OVERTURNED, because the count of sewerage assets within a radius is a
settlement-density variable and rural England is less deprived on IMD. Every
confound there had to be removed by standardisation after the fact, and when it
was, nothing was left.

Here the comparison is between assets rather than between places, so rurality,
operator geography, catchment hydrology and rainfall cannot enter except
through how much the asset spills, and the spill band holds that fixed. The
question is no longer "where is the sewage" but "conditional on the regulator
saying this asset spills too much, does the operator's reported remedial
response depend on who lives around it".

A null here is a real finding and will be reported as one with an MDE.

------------------------------------------------------------------------------
PRE-SPECIFIED SECONDARY CUTS (robustness, NOT the attack)
------------------------------------------------------------------------------
Reported alongside so the headline is not a single arbitrary cut. The attack is
a separate script.
    unstratified SII (reference point only, this is NOT the headline)
    outcome = any investigation activity instead of improvement
    risk set = single-year high-spill trigger instead of long-term average
    deprivation = host LSOA IMD score instead of the 5 km surroundings
    deprivation = Income domain and Health domain instead of overall IMD
    weighted by the population within 5 km instead of equal asset weights
    2024 return instead of 2025

STANDING RULE: where a range appears, the least favourable cut is the one that
goes in the abstract.

Input : data/processed/regaction_panel.csv.gz
Output: results/headline_alloc.json
Deterministic, SEED=0, no network.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fe import (boot_summary, cluster_bootstrap, excludes_zero, fe_slope,  # noqa: E402
                frac_rank, strata_diag)

SEED = 0
N_BOOT = 2000
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"

SPILL_BANDS = [0, 10, 20, 40, 60, np.inf]
URBAN = ("A", "B", "C")


def prep(panel, year=2025, risk="lta", dep="imd_5k"):
    d = panel[panel["year"] == year].copy()
    trig = "hsf_lta_trigger" if risk == "lta" else "hsf_single_trigger"
    d = d[d[trig].astype(bool)]
    d = d.dropna(subset=["any_improvement", "any_investigation", dep, "spill_count"])
    d = d.reset_index(drop=True)
    d["ruc2"] = d["RUC11CD"].fillna("NA").str[0].map(
        lambda c: "urban" if c in URBAN else ("rural" if c in ("D", "E", "F") else "NA"))
    d["spill_band"] = pd.cut(d["spill_count"], bins=SPILL_BANDS, right=False,
                             labels=["0-9", "10-19", "20-39", "40-59", "60+"])
    d["spill_band"] = d["spill_band"].astype(str)
    d["cluster"] = np.where(d["catchment"].fillna("").astype(str).str.len() > 0,
                            "C:" + d["catchment"].astype(str),
                            "L:" + d["lad_code"].fillna("NA").astype(str))
    d["R"] = frac_rank(d[dep].to_numpy(float))
    return d


def strata_codes(d, keys):
    lab = d[keys[0]].astype(str)
    for k in keys[1:]:
        lab = lab + "|" + d[k].astype(str)
    g, uniq = pd.factorize(lab)
    return g, len(uniq)


def run_sii(d, outcome, keys, n_boot=N_BOOT, w=None, seed=SEED):
    y = d[outcome].to_numpy(float)
    r = d["R"].to_numpy(float)
    g, ng = strata_codes(d, keys) if keys else (np.zeros(len(d), int), 1)
    wv = None if w is None else d[w].to_numpy(float)

    def stat(rows):
        gg = g[rows]
        u, gi = np.unique(gg, return_inverse=True)
        return fe_slope(y[rows], r[rows], gi, len(u),
                        w=None if wv is None else wv[rows])

    point = fe_slope(y, r, g, ng, w=wv)
    vals = cluster_bootstrap(stat, d["cluster"].to_numpy(), n_boot=n_boot, seed=seed)
    res = boot_summary(point, vals)
    res["n"] = int(len(d))
    res["outcome_mean_pct"] = round(float(np.average(y, weights=wv) * 100), 3)
    res["strata"] = "x".join(keys) if keys else "none"
    res.update(strata_diag(g, ng, y))
    return res


def quintile_table(d, outcome, keys):
    """Raw and within-stratum-demeaned outcome rate by deprivation quintile."""
    from fe import demean
    y = d[outcome].to_numpy(float)
    g, ng = strata_codes(d, keys)
    yd = demean(y, g, ng)
    q = pd.qcut(d["R"], 5, labels=[1, 2, 3, 4, 5]).astype(int)
    out = {}
    for k in range(1, 6):
        m = q == k
        out[k] = {
            "n": int(m.sum()),
            "raw_rate_pct": round(float(y[m].mean() * 100), 2),
            "within_stratum_deviation_pp": round(float(yd[m].mean() * 100), 2),
            "mean_imd_5k": round(float(d.loc[m, "imd_5k"].mean()), 2),
            "mean_spill_count": round(float(d.loc[m, "spill_count"].mean()), 1),
            "pop_5k_total": int(d.loc[m, "pop_5k"].sum()),
        }
    out["Q5_minus_Q1_raw_pp"] = round(out[5]["raw_rate_pct"] - out[1]["raw_rate_pct"], 2)
    out["Q5_minus_Q1_within_stratum_pp"] = round(
        out[5]["within_stratum_deviation_pp"] - out[1]["within_stratum_deviation_pp"], 2)
    return out


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 09  THE NAMED STATISTIC: within-stratum SII in")
    print("                       remedial action on high-spilling overflows")
    print("=" * 78)
    panel = pd.read_csv(PROC / "regaction_panel.csv.gz", low_memory=False)
    d = prep(panel)
    KEYS = ["wasc", "ruc2", "spill_band"]
    print(f"risk set 2025 (EA long-term-average high-spill trigger): n = {len(d):,}")
    print(f"improvement reported: {d['any_improvement'].mean():.1%}   "
          f"investigation reported: {d['any_investigation'].mean():.1%}")
    print(f"clusters (WFD catchments): {d['cluster'].nunique():,}")

    out = {"seed": SEED, "n_boot": N_BOOT, "year": 2025,
           "risk_set": "EA long-term-average high spill frequency trigger",
           "outcome": "any improvement activity reported for the reporting period",
           "strata": "wasc x urban/rural x spill band",
           "spill_bands": ["0-9", "10-19", "20-39", "40-59", "60+"]}

    # -------------------------------------------------------- THE HEADLINE
    head = run_sii(d, "any_improvement", KEYS)
    out["HEADLINE_sii_improvement_2025"] = head
    print("\nHEADLINE  SII (percentage points, negative = deprived get less)")
    print(f"  SII = {head['point']:+.3f} pp  [{head['ci95_lo']:+.3f}, {head['ci95_hi']:+.3f}]  "
          f"se={head['boot_se']:.3f}  z={head['z']}  MDE={head['mde_80pct_power']:.3f}")
    print(f"  n={head['n']:,}  strata={head['n_strata']:,} "
          f"(informative {head['n_strata_with_outcome_variation']:,}, "
          f"rows in them {head['n_rows_in_informative_strata']:,})  "
          f"base rate {head['outcome_mean_pct']:.2f}%")

    # reference point: no strata at all. NOT the headline.
    ref = run_sii(d, "any_improvement", [])
    out["REFERENCE_sii_unstratified"] = ref
    print(f"\n  reference, no strata at all      SII = {ref['point']:+.3f} pp "
          f"[{ref['ci95_lo']:+.3f}, {ref['ci95_hi']:+.3f}]  (not the headline)")

    # ------------------------------------------------------- decomposition
    out["quintile_table"] = quintile_table(d, "any_improvement", KEYS)
    print("\n  improvement rate by deprivation quintile of the 5 km surroundings")
    print("  (Q5 = most deprived); deviation is within wasc x ruc x spill band")
    for k in range(1, 6):
        v = out["quintile_table"][k]
        print(f"    Q{k}  n={v['n']:>5,}  raw={v['raw_rate_pct']:>6.2f}%  "
              f"within-stratum dev={v['within_stratum_deviation_pp']:+6.2f} pp  "
              f"IMD={v['mean_imd_5k']:>5.1f}  spills={v['mean_spill_count']:>5.1f}")
    print(f"    Q5-Q1 raw {out['quintile_table']['Q5_minus_Q1_raw_pp']:+.2f} pp; "
          f"within stratum {out['quintile_table']['Q5_minus_Q1_within_stratum_pp']:+.2f} pp")

    # --------------------------------------------------- pre-specified cuts
    print("\nPre-specified secondary cuts (robustness, not the attack):")
    grid = {}
    grid["outcome_investigation"] = run_sii(d, "any_investigation", KEYS, n_boot=1000)
    d_single = prep(panel, risk="single")
    grid["risk_set_single_year_trigger"] = run_sii(d_single, "any_improvement", KEYS, n_boot=1000)
    d_host = prep(panel, dep="host_imd_score")
    grid["deprivation_host_lsoa"] = run_sii(d_host, "any_improvement", KEYS, n_boot=1000)
    for dom, lab in (("income_score_5k", "deprivation_income_domain"),
                     ("health_score_5k", "deprivation_health_domain"),
                     ("living_env_score_5k", "deprivation_living_env_domain")):
        grid[lab] = run_sii(prep(panel, dep=dom), "any_improvement", KEYS, n_boot=1000)
    grid["weighted_by_population_5k"] = run_sii(d, "any_improvement", KEYS,
                                                n_boot=1000, w="pop_5k")
    d24 = prep(panel, year=2024)
    grid["year_2024"] = run_sii(d24, "any_improvement", KEYS, n_boot=1000)
    out["robustness_grid"] = grid
    for k, v in grid.items():
        print(f"  {k:<34} n={v['n']:>6,}  SII={v['point']:+7.3f} pp "
              f"[{v['ci95_lo']:+7.3f}, {v['ci95_hi']:+7.3f}]  "
              f"excl0={excludes_zero(v)}")

    # least favourable among the headline plus the cuts that keep the same
    # estimand (outcome and risk set unchanged)
    same_estimand = ["deprivation_host_lsoa", "deprivation_income_domain",
                     "deprivation_health_domain", "deprivation_living_env_domain",
                     "weighted_by_population_5k"]
    cand = [head] + [grid[k] for k in same_estimand]
    least = min(cand, key=lambda r: abs(r["point"]))
    out["least_favourable_same_estimand"] = least
    print(f"\n  least favourable same-estimand cut: SII={least['point']:+.3f} pp "
          f"[{least['ci95_lo']:+.3f}, {least['ci95_hi']:+.3f}] "
          f"(strata {least['strata']}, n={least['n']:,})")

    out["headline_excludes_zero"] = bool(excludes_zero(head))
    with open(RESULTS / "headline_alloc.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'headline_alloc.json'}")


if __name__ == "__main__":
    main()
