# UK36 G2 part 1: build the three national analysis panels and compute the
# NAMED STATISTIC before any attack. The statistic, fixed here before any
# control is added: the area-level label x distress gradient, the distress
# rate ratio per +10 percentage points of area share of certificates rated E
# or worse, estimated by Poisson quasi-maximum-likelihood with a log link,
# year fixed effects, a log population/household offset and standard errors
# clustered by area; one number per country (England and Wales, Scotland,
# France), pooled across countries by inverse-variance meta-analysis of the
# per-country log rate ratios (fixed effect and DerSimonian-Laird random
# effects; the cross-country comparison is a replication table, never a
# pooled regression). Ireland (no sub-national outcome) and the Netherlands
# (Ireland: no sub-national outcome) enters the matrix here as an audited
# as honestly absent. SEED=0; deterministic.

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2_common import norm, poisson_gradient, meta  # noqa: E402

SEED = 0
np.random.seed(SEED)

W = Path(__file__).resolve().parent.parent
ROOT = W.parent
PROC = W / "data" / "processed"
RES = W / "results"

EFG = ("E", "F", "G")


out = {"paper": "UK36", "step": "g2_headline", "seed": SEED,
       "named_statistic": ("Area-level distress rate ratio per +10pp share of EPC/DPE "
                           "certificates rated E or worse; Poisson QMLE, year FE, log "
                           "offset, cluster-robust by area; per country and IVW-pooled. "
                           "Named and computed BEFORE the pre-specified attacks (fuel "
                           "composition first, then deprivation conditioning).")}

# ---------------------------------------------------------------- E&W ------
def label_fuel_shares(df, area):
    """share E-or-worse (all certificates), within-mains-gas share E-or-worse
    (NaN where the area has no mains-gas stock), off-gas share of known-fuel
    certificates (1.0 where there is no mains-gas stock at all)."""
    tot = df.groupby(area).n.sum()
    efg = df[df.band.isin(EFG)].groupby(area).n.sum().reindex(tot.index).fillna(0)
    gas_tot = (df[df.fuel == "mains_gas"].groupby(area).n.sum()
               .reindex(tot.index).fillna(0))
    gas_efg = (df[(df.fuel == "mains_gas") & df.band.isin(EFG)]
               .groupby(area).n.sum().reindex(tot.index).fillna(0))
    known = (df[df.fuel != "unknown"].groupby(area).n.sum()
             .reindex(tot.index).fillna(0))
    return pd.DataFrame({
        "share_efg": efg / tot,
        "share_efg_gas": (gas_efg / gas_tot.where(gas_tot > 0)),
        "offgas_share": 1 - (gas_tot / known.where(known > 0)),
        "n_certs": tot,
        "n_certs_gas": gas_tot,
    }).reset_index()


epc = pd.read_csv(PROC / "ew_epc_la_year_band_fuel.csv", dtype={"ly": str})
ew_x = label_fuel_shares(epc, "local_authority").rename(
    columns={"local_authority": "la_code"})

poss = pd.read_parquet(ROOT / "UK04-green-redlining/data/processed/possessions_la_quarter.parquet")
poss["year"] = poss.quarter.astype(str).str[:4].astype(int)
pa = (poss[(poss.year >= 2015) & (poss.year <= 2025)]
      .groupby(["la_code", "year"], as_index=False)["mortgage_claims"].sum())

hh = pd.read_csv(ROOT / "UK16-arrears-without-possessions/data/raw/census2021-ts054/census2021-ts054-ltla.csv")
hh = hh.rename(columns={"geography code": "la_code",
                        [c for c in hh.columns if "Total" in c][0]: "households"})
hh = hh[["la_code", "households"]]

imd = pd.read_csv(ROOT / "UK04-green-redlining/data/processed/imd_lad_current.csv")
imd["depriv_pctile"] = imd.imd_score.rank(pct=True)          # within England
imd = imd[["la_code", "depriv_pctile"]]
wimd = pd.read_csv(PROC / "wales_wimd_la_composite.csv")
# WIMD mean_rank_pct: low = deprived; flip so high = deprived, within Wales
wimd["depriv_pctile"] = (1 - wimd.mean_rank_pct).rank(pct=True)
wimd = wimd[["la_code", "depriv_pctile"]]
depriv = pd.concat([imd, wimd], ignore_index=True)

ew = (pa.merge(ew_x, on="la_code")
        .merge(hh, on="la_code")
        .merge(depriv, on="la_code", how="left"))
ew["nation"] = np.where(ew.la_code.str.startswith("W"), 1.0, 0.0)
ew.to_csv(PROC / "panel_ew.csv", index=False)

# ------------------------------------------------------------ SCOTLAND -----
sc = pd.read_csv(PROC / "sc_epc_la_year_band_fuel.csv", dtype={"ly": str})
sc["la_name"] = sc.la_name.str.strip()
sc = sc[~sc.la_name.isin(["00EM", "16UD"])]
sc_x = label_fuel_shares(sc, "la_name")

aib = pd.read_csv(PROC / "sc_aib_insolvencies_la_fy.csv")
aib["adult_pop"] = 10000 * aib.insolvencies / aib.rate_per_10k_adults
aib["year"] = aib.fy.str[:4].astype(int)          # FY start year
simd = pd.read_csv(PROC / "sc_simd_la_composite.csv")

ALIAS = {"edinburghcity": "cityofedinburgh",
         # Western Isles: EPC says Eilean Siar, AiB Na h-Eileanan Siar,
         # SIMD Na h-Eileanan an Iar; one canonical key
         "eileansiar": "naheileanansiar",
         "naheileanananiar": "naheileanansiar",
         "naheileananiar": "naheileanansiar"}


def sckey(s):
    n = norm(s)
    return ALIAS.get(n, n)


for df in (sc_x, aib, simd):
    df["key"] = df.la_name.map(sckey)
scp = (aib.merge(sc_x.drop(columns="la_name"), on="key")
          .merge(simd.drop(columns="la_name"), on="key"))
scp.to_csv(PROC / "panel_scotland.csv", index=False)
out["scotland_join"] = {"aib_las": int(aib.la_name.nunique()),
                        "joined_las": int(scp.la_name.nunique())}

# -------------------------------------------------------------- FRANCE -----
lf = pd.read_csv(PROC / "fr_dep_label_fuel.csv")
# the ADEME fuel field has no unknown category at dep grain (closure 100 per
# cent), so known = all certificates here
fr_x = label_fuel_shares(lf, "dep_code")

sur = pd.read_csv(PROC / "fr_suren_dep_year.csv", dtype={"dep_code": str})
fil = pd.read_csv(PROC / "fr_dep_filosofi_2021.csv", dtype={"dep_code": str})
pop = pd.read_csv(W / "data/raw/france/FILO2021_DISP_DEP.csv", sep=";",
                  dtype=str, usecols=["CODGEO", "NBPERS21"])
pop = pop.rename(columns={"CODGEO": "dep_code", "NBPERS21": "pop21"})
pop["pop21"] = pd.to_numeric(pop.pop21.str.replace(",", "."), errors="coerce")

fr = (sur.merge(fr_x, on="dep_code")
         .merge(pop, on="dep_code", how="left")
         .merge(fil, on="dep_code", how="left"))
fr["income_z"] = ((fr.median_std_living_eur - fr.median_std_living_eur.mean())
                  / fr.median_std_living_eur.std())
fr["poverty_z"] = ((fr.poverty_rate_pct - fr.poverty_rate_pct.mean())
                   / fr.poverty_rate_pct.std())
fr.to_csv(PROC / "panel_france.csv", index=False)
out["france_join"] = {
    "suren_cells": int(len(sur)),
    "joined_cells": int(len(fr)),
    "cells_with_pop": int(fr.pop21.notna().sum()),
    "cells_with_filosofi": int(fr.median_std_living_eur.notna().sum()),
}

# ------------------------------------------------- the named statistic -----
# Complete-case MAIN analysis samples are FIXED here and reused unchanged by
# the attack script, so every rung of the ladder runs on the same rows. The
# within-mains-gas exposure is deliberately NOT a main-sample requirement:
# areas with no mains-gas stock (Orkney, Shetland, the Western Isles, and any
# departement without a gas network) are exactly the off-grid areas the fuel
# attack is about, so the gas-stratum rung runs on its own flagged subsample
# with its own same-rows baseline.
ew_s = ew.dropna(subset=["mortgage_claims", "households", "share_efg",
                         "offgas_share", "depriv_pctile"])
sc_s = scp.dropna(subset=["insolvencies", "adult_pop", "share_efg",
                          "offgas_share", "share_dz_most_deprived_quintile"])
fr_s = fr.dropna(subset=["dossiers_implied", "pop21", "share_efg",
                         "offgas_share", "income_z", "poverty_z"])
ew_s.to_csv(PROC / "sample_ew.csv", index=False)
sc_s.to_csv(PROC / "sample_scotland.csv", index=False)
fr_s.to_csv(PROC / "sample_france.csv", index=False)
out["gas_stratum_coverage"] = {
    "england_wales_areas_without_gas_stock":
        int(ew_s[ew_s.share_efg_gas.isna()].la_code.nunique()),
    "scotland_areas_without_gas_stock":
        sorted(sc_s[sc_s.share_efg_gas.isna()].la_name.unique().tolist()),
    "france_deps_without_gas_stock":
        sorted(fr_s[fr_s.share_efg_gas.isna()].dep_code.unique().tolist()),
}

res_ew = poisson_gradient(ew_s, "mortgage_claims", "households", "share_efg",
                          ["nation"], "la_code")
res_sc = poisson_gradient(sc_s, "insolvencies", "adult_pop", "share_efg",
                          [], "la_name")
res_fr = poisson_gradient(fr_s, "dossiers_implied", "pop21", "share_efg",
                          [], "dep_code")
out["S0_unconditional"] = {"england_wales": res_ew, "scotland": res_sc,
                           "france": res_fr,
                           "pooled": meta([res_ew, res_sc, res_fr])}

# descriptive Q5:Q1 contrast for context (not the named statistic)
def q5q1(df, y, offset, cluster):
    a = df.groupby(cluster).agg(share=("share_efg", "first"), yy=(y, "sum"),
                                den=(offset, "mean")).reset_index()
    a["rate"] = a.yy / a.den
    q = pd.qcut(a.share, 5, labels=False)
    return float(a[q == 4].yy.sum() / a[q == 4].den.sum()
                 / (a[q == 0].yy.sum() / a[q == 0].den.sum()))


out["descriptive_Q5_Q1_rate_ratio"] = {
    "england_wales": q5q1(ew_s, "mortgage_claims", "households", "la_code"),
    "scotland": q5q1(sc_s, "insolvencies", "adult_pop", "la_name"),
    "france": q5q1(fr_s, "dossiers_implied", "pop21", "dep_code"),
}

out["absent_legs"] = {
    "ireland": "county-grain outcome does not exist machine-readable "
               "(data.courts.ie audited at G1); leg is national-only",
    "netherlands": "no longer absent: computed as a fourth leg in 11_nl_g2_leg.py, results/nl_g2_leg.json",
}

for k, v in out["S0_unconditional"].items():
    if k != "pooled":
        print(f"S0 {k}: RR per 10pp = {v['rate_ratio_per10pp']:.3f} "
              f"[{v['ci95'][0]:.3f}, {v['ci95'][1]:.3f}], n={v['n_obs']}")
print("S0 pooled FE RR:", round(out["S0_unconditional"]["pooled"]["fixed"]["RR"], 3),
      "RE RR:", round(out["S0_unconditional"]["pooled"]["random"]["RR"], 3),
      "I2:", out["S0_unconditional"]["pooled"]["I2"])
print("Q5:Q1 descriptive:", {k: round(v, 2) for k, v in
                             out["descriptive_Q5_Q1_rate_ratio"].items()})

json.dump(out, open(RES / "headline.json", "w"), indent=2, ensure_ascii=False)
print("Wrote results/headline.json")
