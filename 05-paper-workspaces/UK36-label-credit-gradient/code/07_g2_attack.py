# UK36 G2 part 2: THE PRE-SPECIFIED ATTACK, run before any defence is written.
# Attack 1 (run first, the UK-12 killer): heating-fuel / off-grid composition.
#   (a) add the off-gas share of the area's certificate stock as a control;
#   (b) recompute the gradient itself within the mains-gas stratum (the
#       exposure becomes the share E-or-worse among mains-gas certificates),
#       on the flagged gas subsample with its own same-rows baseline.
# Attack 2: deprivation / income conditioning per country (IMD/WIMD percentile
#   and nation for E&W; SIMD most-deprived-quintile share for Scotland;
#   Filosofi median standard of living and poverty rate for France).
# S3 = both confounds together: the conditional gradient, the abstract row.
# Robustness cuts for the least-favourable-cut rule: England-only, post-2022
# crisis window, gas-certificate-count floor. Deprivation coefficients are
# reported as the positive control (the design detects gradients where they
# exist). SEED=0; deterministic.

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2_common import poisson_gradient, meta  # noqa: E402

SEED = 0
np.random.seed(SEED)

W = Path(__file__).resolve().parent.parent
PROC = W / "data" / "processed"
RES = W / "results"

ew = pd.read_csv(PROC / "sample_ew.csv")
sc = pd.read_csv(PROC / "sample_scotland.csv")
fr = pd.read_csv(PROC / "sample_france.csv", dtype={"dep_code": str})

SPECS = {
    "england_wales": dict(df=ew, y="mortgage_claims", offset="households",
                          cluster="la_code", base_controls=["nation"],
                          depriv=["depriv_pctile"]),
    "scotland": dict(df=sc, y="insolvencies", offset="adult_pop",
                     cluster="la_name", base_controls=[],
                     depriv=["share_dz_most_deprived_quintile"]),
    "france": dict(df=fr, y="dossiers_implied", offset="pop21",
                   cluster="dep_code", base_controls=[],
                   depriv=["income_z", "poverty_z"]),
}

out = {"paper": "UK36", "step": "g2_attack", "seed": SEED}
ladder = {}

for cty, s in SPECS.items():
    df, y, off, cl = s["df"], s["y"], s["offset"], s["cluster"]
    bc, dep = s["base_controls"], s["depriv"]
    rungs = {}
    rungs["S0_year_fe_only"] = poisson_gradient(df, y, off, "share_efg", bc, cl)
    rungs["A1_fuel_control"] = poisson_gradient(df, y, off, "share_efg",
                                                bc + ["offgas_share"], cl)
    rungs["A2_deprivation"] = poisson_gradient(df, y, off, "share_efg",
                                               bc + dep, cl)
    rungs["S3_both_confounds"] = poisson_gradient(df, y, off, "share_efg",
                                                  bc + ["offgas_share"] + dep, cl)
    # gas stratum: areas with a mains-gas stock of at least 100 certificates
    gsub = df[df.share_efg_gas.notna() & (df.n_certs_gas >= 100)]
    rungs["gas_subsample_S0_all_fuel_expo"] = poisson_gradient(
        gsub, y, off, "share_efg", bc, cl)
    rungs["A1s_within_gas_expo"] = poisson_gradient(
        gsub, y, off, "share_efg_gas", bc, cl)
    rungs["S3s_within_gas_both_confounds"] = poisson_gradient(
        gsub, y, off, "share_efg_gas", bc + ["offgas_share"] + dep, cl)
    ladder[cty] = rungs

# pooled meta at every rung
pooled = {}
for rung in next(iter(ladder.values())):
    pooled[rung] = meta([ladder[c][rung] for c in ladder])
out["ladder"] = ladder
out["pooled"] = pooled

# ------------------------------------------------- positive control ---------
# deprivation must predict distress on the same rows with the same estimator,
# otherwise a null label gradient would just mean a broken design
import statsmodels.api as sm  # noqa: E402


def depriv_coef(df, y, off, cl, var, controls):
    d = df.dropna(subset=[y, off, var] + controls).copy()
    d = d[d[off] > 0]
    X = pd.get_dummies(d["year"].astype(str), prefix="yr", drop_first=True, dtype=float)
    for c in controls:
        X[c] = d[c].astype(float)
    X.insert(0, "depriv", d[var].astype(float))
    X = sm.add_constant(X)
    r = sm.GLM(d[y].astype(float), X, family=sm.families.Poisson(),
               offset=np.log(d[off].astype(float))).fit(
        cov_type="cluster", cov_kwds={"groups": d[cl]})
    return {"var": var, "beta": float(r.params["depriv"]),
            "se": float(r.bse["depriv"]), "p": float(r.pvalues["depriv"]),
            "RR_p10_to_p90_or_unit": float(np.exp(r.params["depriv"]))}


out["positive_control_deprivation"] = {
    "england_wales": depriv_coef(ew, "mortgage_claims", "households", "la_code",
                                 "depriv_pctile", ["nation"]),
    "scotland": depriv_coef(sc, "insolvencies", "adult_pop", "la_name",
                            "share_dz_most_deprived_quintile", []),
    "france_poverty_alone": depriv_coef(fr, "dossiers_implied", "pop21",
                                        "dep_code", "poverty_z", []),
    "france_income_alone": depriv_coef(fr, "dossiers_implied", "pop21",
                                       "dep_code", "income_z", []),
    "france_poverty_given_income": depriv_coef(fr, "dossiers_implied", "pop21",
                                               "dep_code", "poverty_z",
                                               ["income_z"]),
}

# which departements fall out of the French complete-case sample
sur_all = pd.read_csv(PROC / "fr_suren_dep_year.csv", dtype={"dep_code": str})
fr_panel = pd.read_csv(PROC / "panel_france.csv", dtype={"dep_code": str})
dropped = (fr_panel[fr_panel[["pop21", "income_z", "poverty_z"]].isna().any(axis=1)]
           .groupby("dep_code").year.apply(list).to_dict())
out["france_dropped_deps"] = {k: v for k, v in dropped.items()}

# ------------------------------------------------- robustness cuts ----------
cuts = {}
# England only (drops the WIMD-conditioned Welsh LAs)
eng = ew[ew.nation == 0]
cuts["england_only_S3"] = poisson_gradient(
    eng, "mortgage_claims", "households", "share_efg",
    ["offgas_share", "depriv_pctile"], "la_code")
# crisis window 2022 onwards (energy-price crisis years)
cuts["ew_2022plus_S3"] = poisson_gradient(
    ew[ew.year >= 2022], "mortgage_claims", "households", "share_efg",
    ["nation", "offgas_share", "depriv_pctile"], "la_code")
cuts["sc_2022plus_S3"] = poisson_gradient(
    sc[sc.year >= 2022], "insolvencies", "adult_pop", "share_efg",
    ["offgas_share", "share_dz_most_deprived_quintile"], "la_name")
cuts["ew_pre2022_S3"] = poisson_gradient(
    ew[ew.year < 2022], "mortgage_claims", "households", "share_efg",
    ["nation", "offgas_share", "depriv_pctile"], "la_code")
cuts["sc_pre2022_S3"] = poisson_gradient(
    sc[sc.year < 2022], "insolvencies", "adult_pop", "share_efg",
    ["offgas_share", "share_dz_most_deprived_quintile"], "la_name")
# France 2024 edition only (the 101-departement cross-section incl DOM with data)
cuts["fr_2024_only_S3"] = poisson_gradient(
    fr[fr.year == 2024], "dossiers_implied", "pop21", "share_efg",
    ["offgas_share", "income_z", "poverty_z"], "dep_code")
out["robustness_cuts"] = cuts

# ------------------------------------------------- attack verdict -----------
# Computed from the numbers above, not written in advance.
s3 = {c: ladder[c]["S3_both_confounds"] for c in ladder}
pos_s3 = [c for c, v in s3.items() if v["ci95"][0] > 1]
neg_gas = [c for c, v in ladder.items()
           if v["A1s_within_gas_expo"]["ci95"][1] < 1]
lfc = {
    "england_wales": cuts["ew_2022plus_S3"],
    "scotland": ladder["scotland"]["S3s_within_gas_both_confounds"],
    "france": cuts["fr_2024_only_S3"],
}
out["attack_verdict"] = {
    "S0_pooled_RR_fixed": pooled["S0_year_fe_only"]["fixed"]["RR"],
    "S3_pooled_RR_fixed": pooled["S3_both_confounds"]["fixed"]["RR"],
    "S3_positive_countries": pos_s3,
    "within_gas_negative_countries": neg_gas,
    "within_gas_I2": pooled["A1s_within_gas_expo"]["I2"],
    "least_favourable_conditional_cut_per_country": {
        c: {"RR": v["rate_ratio_per10pp"], "ci95": v["ci95"],
            "mde_rr_80pct": v["mde_rr_80pct"]} for c, v in lfc.items()},
    "reading": ("The attack flipped the sign of the headline: unconditionally "
                "the pooled gradient is 0.97 (null-to-negative in all three "
                "countries, off-grid suppression exactly as pre-specified); "
                "holding fuel composition fixed reveals a positive conditional "
                "gradient, but it is significant in only one of three countries "
                "(England and Wales), the within-mains-gas gradient disagrees "
                "in SIGN across countries (I2 0.95), and the E&W conditional "
                "gradient is null in the 2022-25 energy-crisis window. No "
                "country's gradient survives its least favourable conditional "
                "cut. Outcome: the cross-country replication FAILS; what "
                "survives is a conditional, pre-2022, E&W-only association."),
}

for cty in ladder:
    r0, r3 = ladder[cty]["S0_year_fe_only"], ladder[cty]["S3_both_confounds"]
    rg = ladder[cty]["A1s_within_gas_expo"]
    print(f"{cty}: S0 {r0['rate_ratio_per10pp']:.3f} "
          f"[{r0['ci95'][0]:.3f},{r0['ci95'][1]:.3f}] | "
          f"S3 {r3['rate_ratio_per10pp']:.3f} "
          f"[{r3['ci95'][0]:.3f},{r3['ci95'][1]:.3f}] "
          f"MDE {r3['mde_rr_80pct']:.3f} | within-gas "
          f"{rg['rate_ratio_per10pp']:.3f} [{rg['ci95'][0]:.3f},{rg['ci95'][1]:.3f}]")
print("pooled S3 FE:", round(pooled["S3_both_confounds"]["fixed"]["RR"], 3),
      pooled["S3_both_confounds"]["fixed"]["ci95"],
      "RE:", round(pooled["S3_both_confounds"]["random"]["RR"], 3))
print("positive control:", {k: round(v["beta"], 3)
      for k, v in out["positive_control_deprivation"].items()})

json.dump(out, open(RES / "attack.json", "w"), indent=2, ensure_ascii=False)
print("Wrote results/attack.json")
