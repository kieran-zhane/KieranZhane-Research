#!/usr/bin/env python3
"""
05_attack.py - UK-15 G2 pipeline, step 5: THE ATTACK (run before any defence).

The headline named in 04_headline.py is the pair of BUS-era incidence indices,
C_IMD (deprivation) and C_value (property value). The two most obvious
confounds in this data, and therefore the two attacks:

ATTACK A - OBSERVABILITY. The numerator is not installations, it is
  certificate lodgements. Lodgement is compulsory only on sale, on new letting
  and for some grant routes, so the geography measured may be the geography of
  certificate lodgement rather than of installation. If lodgement propensity
  correlates with deprivation, both indices are contaminated. Tests: swap the
  denominator for two lodgement-based ones, restrict the numerator to
  properties that demonstrably lodge (observed switchers), strip detector false
  positives (properties whose previous certificate already showed a heat pump),
  and measure the lodgement-propensity gradient itself so the direction of the
  bias is known rather than assumed.

ATTACK B - GAS GRID AND RURALITY. Heat pumps are installed where there is no
  mains gas, off-gas areas are rural, and rural England is neither the most nor
  the least deprived. Both indices may be nothing but the geography of the gas
  grid. Tests: stratify by register-derived LSOA mains-gas prevalence and by
  ONSPD rural/urban, decompose the index into within-stratum and between-
  stratum components, indirectly standardise the rate on gas prevalence and
  rurality (and on dwelling mix as an extension), and check the property-level
  pre-install fuel of observed switchers by deprivation decile.

Writes results/attack.json.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

from common import SEED, ci_bootstrap, concentration_index, gini

np.random.seed(SEED)
WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"


def add_composition(f: pd.DataFrame) -> pd.DataFrame:
    comp = pd.read_parquet(PROC / "pc_composition.parquet")
    pcl = pd.read_parquet(PROC / "postcode_lookup.parquet")[
        ["postcode", "lsoa11cd"]]
    c = comp.merge(pcl, on="postcode", how="inner")
    g = c.groupby("lsoa11cd").sum(numeric_only=True).reset_index()
    g["flat_share"] = (g["n_flat"] + g["n_maisonette"]) / (
        g["n_flat"] + g["n_house"] + g["n_bungalow"] + g["n_maisonette"])
    g["social_share"] = g["n_social"] / (
        g["n_social"] + g["n_private_rent"] + g["n_owner"]).replace(0, np.nan)
    g["gasflag_share"] = np.where(g["n_gasflag_known"] > 0,
                                  g["n_gasflag_y"] / g["n_gasflag_known"],
                                  np.nan)
    g["mean_floor_area"] = np.where(g["floor_area_n"] > 0,
                                    g["floor_area_sum"] / g["floor_area_n"],
                                    np.nan)
    return f.merge(g[["lsoa11cd", "flat_share", "social_share",
                      "gasflag_share", "mean_floor_area"]],
                   on="lsoa11cd", how="left")


def wq(x: pd.Series, w: pd.Series, k: int = 5) -> pd.Series:
    """Population-weighted quantile group (1..k) of x."""
    o = np.argsort(x.to_numpy(), kind="stable")
    cw = np.cumsum(w.to_numpy()[o]) / w.sum()
    grp = np.minimum((cw * k).astype(int) + 1, k)
    out = np.empty(len(x), dtype=int)
    out[o] = grp
    return pd.Series(out, index=x.index)


def stratified(f: pd.DataFrame, ncol: str, popcol: str, rankcol: str,
               gcol: str) -> dict:
    total = ci_bootstrap(f[ncol].to_numpy(), f[popcol].to_numpy(),
                         f[rankcol].to_numpy(), seed=SEED)
    mu = f[ncol].sum() / f[popcol].sum()
    rows, within = [], 0.0
    for k, d in f.groupby(gcol):
        if d[ncol].sum() < 30 or len(d) < 50:
            continue
        b = ci_bootstrap(d[ncol].to_numpy(), d[popcol].to_numpy(),
                         d[rankcol].to_numpy(), reps=400, seed=SEED)
        wk = d[popcol].sum() / f[popcol].sum()
        muk = d[ncol].sum() / d[popcol].sum()
        within += wk * (muk / mu) * b["ci"]
        rows.append({"group": str(k), "lsoas": int(len(d)),
                     "installs": int(d[ncol].sum()),
                     "households": float(d[popcol].sum()),
                     "rate_per_1000": round(1000 * muk, 3),
                     "C": b["ci"], "lo95": b["lo95"], "hi95": b["hi95"],
                     "mde_80pct": b["mde_80pct"]})
    return {"C_total": total, "strata": rows,
            "within_component": round(float(within), 4),
            "between_residual": round(float(total["ci"] - within), 4)}


def standardised(f: pd.DataFrame, ncol: str, popcol: str, rankcol: str,
                 covars: list[str], tag: str) -> dict:
    d = f.dropna(subset=covars + [ncol, popcol, rankcol]).copy()
    d = d[d[popcol] > 0]
    X = sm.add_constant(d[covars].astype(float))
    m = sm.GLM(d[ncol].astype(float), X, family=sm.families.Poisson(),
               offset=np.log(d[popcol].astype(float))).fit()
    d["expected"] = m.predict(X, offset=np.log(d[popcol].astype(float)))
    d = d[d["expected"] > 0]
    b = ci_bootstrap(d[ncol].to_numpy(), d["expected"].to_numpy(),
                     d[rankcol].to_numpy(), seed=SEED)
    return {"tag": tag, "covariates": covars, "lsoas": int(len(d)),
            "C_standardised": b,
            "deviance_explained": round(
                float(1 - m.deviance / m.null_deviance), 4)}


def main() -> None:
    RES.mkdir(parents=True, exist_ok=True)
    out: dict = {"seed": SEED}

    f = pd.read_parquet(PROC / "lsoa_analysis.parquet")
    f = add_composition(f)
    inst = pd.read_parquet(PROC / "bus_installs.parquet")
    prior = pd.read_parquet(PROC / "prior_cert.parquet")
    eng = set(f["lsoa11cd"])

    base = ci_bootstrap(f["installs"].to_numpy(), f["households"].to_numpy(),
                        f["imd_rank"].to_numpy(), seed=SEED)
    base_v = ci_bootstrap(
        f.loc[f["median_price"].notna(), "installs"].to_numpy(),
        f.loc[f["median_price"].notna(), "households"].to_numpy(),
        f.loc[f["median_price"].notna(), "median_price"].to_numpy(), seed=SEED)
    out["baseline"] = {"C_IMD": base, "C_value": base_v}
    print(f"baseline  C_IMD = {base['ci']:+.4f} "
          f"[{base['lo95']:+.4f}, {base['hi95']:+.4f}]  "
          f"C_value = {base_v['ci']:+.4f} "
          f"[{base_v['lo95']:+.4f}, {base_v['hi95']:+.4f}]")

    # =================================================================
    # ATTACK A - observability
    # =================================================================
    print("\n=== ATTACK A: the numerator is lodgements, not installations ===")
    A: dict = {}

    A["denominator_swap"] = {
        "households_dwelling_stock": base,
        "epc_covered_uprn_stock": ci_bootstrap(
            f["installs"].to_numpy(), f["n_uprn_distinct"].to_numpy(),
            f["imd_rank"].to_numpy(), seed=SEED),
        "bus_window_lodgements": ci_bootstrap(
            f["installs"].to_numpy(), f["n_cert_bus"].to_numpy(),
            f["imd_rank"].to_numpy(), seed=SEED),
    }
    for k, v in A["denominator_swap"].items():
        print(f"  denominator {k:28s} C_IMD = {v['ci']:+.4f} "
              f"[{v['lo95']:+.4f}, {v['hi95']:+.4f}]")

    A["lodgement_propensity_gradient"] = {
        "all_bus_window_lodgements_per_household": ci_bootstrap(
            f["n_cert_bus"].to_numpy(), f["households"].to_numpy(),
            f["imd_rank"].to_numpy(), seed=SEED),
        "epc_covered_stock_per_household": ci_bootstrap(
            f["n_uprn_distinct"].to_numpy(), f["households"].to_numpy(),
            f["imd_rank"].to_numpy(), seed=SEED),
    }
    for k, v in A["lodgement_propensity_gradient"].items():
        print(f"  propensity {k:44s} C = {v['ci']:+.4f}")

    # numerator variants driven by the prior certificate
    p = prior.rename(columns={"uprn_i": "uprn_key"})
    inst["uprn_key"] = pd.to_numeric(inst["uprn"], errors="coerce")
    m = inst.merge(p[["uprn_key", "prior_date", "prior_is_hp",
                      "prior_main_fuel", "prior_band"]],
                   on="uprn_key", how="left")
    m = m[m["lsoa11cd"].isin(eng)].copy()
    m["prior_is_hp_b"] = m["prior_is_hp"].astype("object")
    switch = m[m["prior_is_hp_b"] == False]                      # noqa: E712
    already = m[m["prior_is_hp_b"] == True]                      # noqa: E712
    noprior = m[m["prior_date"].isna()]
    A["numerator_composition"] = {
        "england_bus_properties": int(len(m)),
        "observed_switchers_prior_non_hp": int(len(switch)),
        "prior_certificate_already_heat_pump": int(len(already)),
        "no_prior_certificate": int(len(noprior)),
        "false_positive_share_prior_hp": round(len(already) / len(m), 4),
    }
    print(f"  numerator: {len(m):,} English properties = "
          f"{len(switch):,} observed switchers + {len(already):,} already had "
          f"a heat pump + {len(noprior):,} no prior certificate")

    def cnt(d: pd.DataFrame, name: str) -> pd.DataFrame:
        c = d.groupby("lsoa11cd").size().rename(name)
        g = f.merge(c, on="lsoa11cd", how="left")
        g[name] = g[name].fillna(0)
        return g

    variants = {}
    for tag, d in [("observed_switchers_only", switch),
                   ("excluding_prior_heat_pump", m[m["prior_is_hp_b"] != True]),
                   ("no_prior_certificate_only", noprior)]:
        g = cnt(d, "n")
        variants[tag] = ci_bootstrap(g["n"].to_numpy(),
                                     g["households"].to_numpy(),
                                     g["imd_rank"].to_numpy(), seed=SEED)
        gv = g[g["median_price"].notna()]
        variants[tag + "__value"] = ci_bootstrap(
            gv["n"].to_numpy(), gv["households"].to_numpy(),
            gv["median_price"].to_numpy(), seed=SEED)
        print(f"  numerator variant {tag:28s} C_IMD = "
              f"{variants[tag]['ci']:+.4f} "
              f"[{variants[tag]['lo95']:+.4f}, {variants[tag]['hi95']:+.4f}]  "
              f"C_value = {variants[tag + '__value']['ci']:+.4f}  "
              f"n = {variants[tag]['n_events']:,}")
    A["numerator_variants"] = variants

    # the numerator mixes funding routes: BUS is one of several programmes
    # that produce a heat-pump lodgement in this window
    m["ten"] = m["tenure"].fillna("unknown").str.lower()
    tenv = {}
    for tag, sel in [("owner_occupied", m["ten"].str.contains("owner")),
                     ("social_rented", m["ten"].str.contains("social")),
                     ("private_rented", m["ten"].str.contains("private"))]:
        g = cnt(m[sel], "n")
        gv = g[g["median_price"].notna()]
        tenv[tag] = {
            "properties": int(sel.sum()),
            "share_of_numerator": round(float(sel.mean()), 4),
            "C_IMD": ci_bootstrap(g["n"].to_numpy(), g["households"].to_numpy(),
                                  g["imd_rank"].to_numpy(), seed=SEED),
            "C_value": ci_bootstrap(gv["n"].to_numpy(),
                                    gv["households"].to_numpy(),
                                    gv["median_price"].to_numpy(), seed=SEED),
        }
        print(f"  tenure {tag:16s} n={int(sel.sum()):6,} "
              f"({sel.mean():.1%})  C_IMD = {tenv[tag]['C_IMD']['ci']:+.4f} "
              f"[{tenv[tag]['C_IMD']['lo95']:+.4f}, "
              f"{tenv[tag]['C_IMD']['hi95']:+.4f}]  "
              f"C_value = {tenv[tag]['C_value']['ci']:+.4f}")
    A["numerator_by_tenure"] = tenv
    out["attack_A_observability"] = A

    # =================================================================
    # ATTACK B - gas grid and rurality
    # =================================================================
    print("\n=== ATTACK B: the gas grid and rurality ===")
    B: dict = {}
    f = f.copy()
    f["gas_q"] = wq(f["gas_share"].fillna(f["gas_share"].median()),
                    f["households"], 5)
    f["rural"] = np.where(f["rural_share"] >= 0.5, "rural", "urban")
    f["gas_rural"] = f["rural"] + "_q" + f["gas_q"].astype(str)

    for tag, gcol, rankcol in [
            ("imd_by_gas_quintile", "gas_q", "imd_rank"),
            ("imd_by_rural_urban", "rural", "imd_rank"),
            ("imd_by_rural_x_gas", "gas_rural", "imd_rank")]:
        B[tag] = stratified(f, "installs", "households", rankcol, gcol)
        print(f"\n  {tag}: total C = {B[tag]['C_total']['ci']:+.4f}, "
              f"within = {B[tag]['within_component']:+.4f}, "
              f"between = {B[tag]['between_residual']:+.4f}")
        for r in B[tag]["strata"]:
            print(f"    {r['group']:14s} n={r['installs']:6,} "
                  f"rate={r['rate_per_1000']:6.3f}  C={r['C']:+.4f} "
                  f"[{r['lo95']:+.4f}, {r['hi95']:+.4f}]")

    fv = f[f["median_price"].notna()].copy()
    for tag, gcol in [("value_by_gas_quintile", "gas_q"),
                      ("value_by_rural_urban", "rural")]:
        B[tag] = stratified(fv, "installs", "households", "median_price", gcol)
        print(f"\n  {tag}: total C = {B[tag]['C_total']['ci']:+.4f}, "
              f"within = {B[tag]['within_component']:+.4f}, "
              f"between = {B[tag]['between_residual']:+.4f}")
        for r in B[tag]["strata"]:
            print(f"    {r['group']:14s} n={r['installs']:6,} "
                  f"rate={r['rate_per_1000']:6.3f}  C={r['C']:+.4f} "
                  f"[{r['lo95']:+.4f}, {r['hi95']:+.4f}]")

    std = {}
    std["imd_gas_rural"] = standardised(
        f, "installs", "households", "imd_rank",
        ["gas_share", "rural_share"], "IMD, standardised on gas and rurality")
    f["gas_share2"] = f["gas_share"] ** 2
    std["imd_gas_rural_flex"] = standardised(
        f, "installs", "households", "imd_rank",
        ["gas_share", "gas_share2", "rural_share"],
        "IMD, standardised on gas (quadratic) and rurality")
    std["imd_gas_rural_stock"] = standardised(
        f, "installs", "households", "imd_rank",
        ["gas_share", "gas_share2", "rural_share", "flat_share",
         "mean_floor_area"],
        "IMD, standardised on gas, rurality, flat share and floor area")
    std["imd_gasflag_rural"] = standardised(
        f, "installs", "households", "imd_rank",
        ["gasflag_share", "rural_share"],
        "IMD, standardised on the certificate mains-gas flag and rurality")
    std["value_gas_rural"] = standardised(
        fv, "installs", "households", "median_price",
        ["gas_share", "rural_share"],
        "value, standardised on gas and rurality")
    std["value_gasflag_rural"] = standardised(
        fv, "installs", "households", "median_price",
        ["gasflag_share", "rural_share"],
        "value, standardised on the certificate mains-gas flag and rurality")
    fv2 = fv.copy()
    fv2["gas_share2"] = fv2["gas_share"] ** 2
    std["value_gas_rural_stock"] = standardised(
        fv2, "installs", "households", "median_price",
        ["gas_share", "gas_share2", "rural_share", "flat_share",
         "mean_floor_area"],
        "value, standardised on gas, rurality, flat share and floor area")
    B["indirect_standardisation"] = std
    ok = f["gas_share"].notna() & f["gasflag_share"].notna()
    B["gas_measure_agreement"] = {
        "pearson_gas_share_vs_gasflag_share": round(float(
            np.corrcoef(f.loc[ok, "gas_share"],
                        f.loc[ok, "gasflag_share"])[0, 1]), 4),
        "lsoas": int(ok.sum()),
        "note": ("gas_share is the share of an LSOA's 2012-2026 certificates "
                 "whose main_fuel is mains gas; gasflag_share is the share of "
                 "those with a readable mains_gas_flag that carry Y"),
    }
    print(f"  gas measures agree at r = "
          f"{B['gas_measure_agreement']['pearson_gas_share_vs_gasflag_share']}")
    print("\n  indirect standardisation (Poisson, household offset):")
    for k, v in std.items():
        c = v["C_standardised"]
        print(f"    {k:26s} C* = {c['ci']:+.4f} "
              f"[{c['lo95']:+.4f}, {c['hi95']:+.4f}]  "
              f"(MDE {c['mde_80pct']:.4f})")

    # property-level pre-install fuel by deprivation decile
    sw = switch.merge(f[["lsoa11cd", "imd_decile", "gas_q", "rural"]],
                      on="lsoa11cd", how="left")
    sw["prev_gas"] = sw["prior_main_fuel"].fillna("").str.lower().str.contains(
        "mains gas")
    tab = (sw.groupby("imd_decile")
           .agg(n=("prev_gas", "size"), on_gas=("prev_gas", "sum"))
           .reset_index())
    tab["share_prev_mains_gas"] = (tab["on_gas"] / tab["n"]).round(4)
    B["pre_install_fuel_by_imd_decile"] = tab.to_dict("records")
    B["pre_install_mains_gas_share_overall"] = round(
        float(sw["prev_gas"].mean()), 4)
    print(f"\n  observed switchers previously on mains gas: "
          f"{sw['prev_gas'].mean():.3f} overall")
    print(tab.to_string(index=False))

    out["attack_B_gas_rurality"] = B

    with open(RES / "attack.json", "w") as fh:
        json.dump(out, fh, indent=2, default=float)
    f.to_parquet(PROC / "lsoa_analysis_plus.parquet", index=False)
    print(f"\nwrote {RES / 'attack.json'}")


if __name__ == "__main__":
    main()
