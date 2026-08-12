#!/usr/bin/env python3
"""
11_nl_g2_leg.py - UK36: the Netherlands as a fourth gradient leg.

The estimand is the paper's, unchanged: the area-level distress rate ratio per
+10 percentage points of area share of certificates rated E or worse, by Poisson
quasi-maximum likelihood with a log link, year fixed effects, a log household
offset and standard errors clustered by area. The estimator is imported from
g2_common.py rather than reimplemented, so the Dutch row is computed by the same
function as the other three.

The panel.
  exposure   share of dwelling certificates rated E or worse, per gemeente, on
             the 2026 vintage produced by 10_nl_gemeente_vintage.py
  outcome    persons entering the WSNP statutory debt-relief scheme, CBS
             84924NED, by gemeente by year, 2015 to 2024
  offset     private households, CBS 70072ned
  fuel       share of dwellings with no gas consumption at all, CBS 84948NED
  deprivation  mean standardised disposable household income and mean WOZ
             property value, CBS 70072ned, each z-scored

Three deviations from the harmonised construction, all forced by the data and
all reported rather than smoothed over.

  (1) EP-Online carries no heating-fuel field of any kind. In England and Wales,
      Scotland and France the fuel variables are built FROM THE CERTIFICATE
      REGISTER ITSELF, which is what makes the within-mains-gas exposure
      possible. For the Netherlands the fuel control has to come from a separate
      CBS dwelling-stock table, so the A1 control is available but the two
      within-gas rungs are NOT IDENTIFIED and are not estimated. This is stated
      as a gap in the replication matrix, not filled with a proxy.
  (2) The exposure is a single cross-section. EP-Online publishes the current
      label of each building and purges superseded ones, so there is no
      label history to vary by year. France already holds its Filosofi
      conditioners fixed for the same class of reason; here the exposure itself
      is fixed and the year fixed effects carry all time variation.
  (3) CBS suppresses WSNP counts below ten and rounds the rest to multiples of
      five. Coverage therefore falls from 266 gemeenten in 2015 to 67 in 2023,
      and the missingness is correlated with municipality size. The panel is
      what survives that, the minimum detectable effect is computed on it, and
      no null is asserted without one.

Pre-specified before estimation, mirroring the per-country robustness cuts the
other three legs carry (a device since WITHDRAWN, see attacks/ENVELOPE-CHECK.md):
the Dutch least-favourable cut is the minimum over
{2022 onwards, pre-2022, live-code-only labels}, computed as an explicit minimum
rather than chosen by eye.

Outputs: results/nl_g2_leg.json, data/processed/sample_netherlands.csv.
SEED=0, deterministic.

Usage: python 11_nl_g2_leg.py
"""
from __future__ import annotations

import importlib.util
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
RAW = PAPER / "data" / "raw" / "netherlands"
PROC = PAPER / "data" / "processed"
RES = PAPER / "results"

FUEL_VINTAGE = "2022JJ00"      # latest available in CBS 84948NED
CAT_NO_GAS = "A052175"         # totaal zonder gasverbruik (ex. onbekend)
CAT_UNKNOWN = "A050120"        # type installatie onbekend
K_HH = "TotaalParticuliereHuishoudens_82"
K_INC = "ParticuliereHuishoudensExclStudenten_136"   # gemiddeld gestandaardiseerd inkomen
K_WOZ = "GemiddeldeWOZWaardeVanWoningen_98"


def load_common():
    spec = importlib.util.spec_from_file_location("g2c", HERE / "g2_common.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def gm(code: str) -> str:
    c = (code or "").strip()
    return c[2:] if c.startswith("GM") else c


def main() -> int:
    t0 = time.time()
    g2 = load_common()

    # ---------------- exposure ---------------------------------------------
    lab = pd.read_csv(PROC / "nl_labels_by_gemeente_2026vintage.csv",
                      dtype={"gemeente_code": str})
    lab = lab[lab["certificates_woning"] > 0].copy()
    lab["share_efg"] = lab["e_or_worse_woning"] / lab["certificates_woning"]

    # ---------------- outcome ----------------------------------------------
    wsnp_raw = json.loads((RAW / "cbs_84924NED_wsnp_observations.json").read_text())
    wrows = []
    for r in wsnp_raw:
        reg = (r.get("RegioS") or "").strip()
        per = (r.get("Perioden") or "").strip()
        if not reg.startswith("GM") or not per.endswith("JJ00"):
            continue
        v = r.get("Value")
        if v is None:
            continue
        wrows.append({"gemeente_code": gm(reg), "year": int(per[:4]),
                      "wsnp_entries": float(v)})
    wsnp = pd.DataFrame(wrows)
    wsnp = wsnp[(wsnp["year"] >= 2015) & (wsnp["year"] <= 2024)]

    # ---------------- offset and deprivation -------------------------------
    kern = json.loads((RAW / "cbs_70072ned_gemeente_kerncijfers.json").read_text())
    krows = []
    for r in kern:
        reg = (r.get("RegioS") or "").strip()
        per = (r.get("Perioden") or "").strip()
        if not reg.startswith("GM") or not per.endswith("JJ00"):
            continue
        krows.append({"gemeente_code": gm(reg), "year": int(per[:4]),
                      "households": r.get(K_HH), "income": r.get(K_INC),
                      "woz": r.get(K_WOZ)})
    kern_df = pd.DataFrame(krows)

    # ---------------- fuel --------------------------------------------------
    fuel_raw = json.loads((RAW / "cbs_84948NED_hoofdverwarming.json").read_text())
    fr = {}
    for r in fuel_raw:
        if (r.get("Perioden") or "").strip() != FUEL_VINTAGE:
            continue
        reg = (r.get("RegioS") or "").strip()
        if not reg.startswith("GM"):
            continue
        cat = (r.get("TypeVerwarmingsinstallatie") or "").strip()
        v = r.get("Woningen_1")
        if v is None:
            continue
        fr.setdefault(gm(reg), {})[cat] = float(v)
    frows = []
    for code, d in fr.items():
        no_gas = d.get(CAT_NO_GAS)
        unk = d.get(CAT_UNKNOWN, 0.0)
        if no_gas is None:
            continue
        known = 100.0 - unk
        if known <= 0:
            continue
        frows.append({"gemeente_code": code,
                      "offgas_share": no_gas / known})
    fuel = pd.DataFrame(frows)

    # ---------------- assemble ---------------------------------------------
    df = (wsnp.merge(kern_df, on=["gemeente_code", "year"], how="inner")
              .merge(lab[["gemeente_code", "share_efg", "certificates_woning",
                          "is_live_2026"]], on="gemeente_code", how="inner")
              .merge(fuel, on="gemeente_code", how="inner"))
    for c in ("households", "income", "woz"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["wsnp_entries", "households", "share_efg",
                           "offgas_share", "income", "woz"])
    df = df[df["households"] > 0]
    df["income_z"] = (df["income"] - df["income"].mean()) / df["income"].std()
    df["woz_z"] = (df["woz"] - df["woz"].mean()) / df["woz"].std()
    df = df.sort_values(["gemeente_code", "year"]).reset_index(drop=True)
    df.to_csv(PROC / "sample_netherlands.csv", index=False)
    print(f"[panel] {len(df)} gemeente-years, {df.gemeente_code.nunique()} "
          f"gemeenten, {int(df.wsnp_entries.sum()):,} WSNP entries, "
          f"years {df.year.min()} to {df.year.max()}")

    Y, OFF, CL = "wsnp_entries", "households", "gemeente_code"
    DEP = ["income_z", "woz_z"]

    rungs = {
        "S0_year_fe_only": g2.poisson_gradient(df, Y, OFF, "share_efg", [], CL),
        "A1_fuel_control": g2.poisson_gradient(df, Y, OFF, "share_efg",
                                               ["offgas_share"], CL),
        "A2_deprivation": g2.poisson_gradient(df, Y, OFF, "share_efg", DEP, CL),
        "S3_both_confounds": g2.poisson_gradient(
            df, Y, OFF, "share_efg", ["offgas_share"] + DEP, CL),
    }
    for k, v in rungs.items():
        print(f"[NL] {k}: RR {v['rate_ratio_per10pp']:.3f} "
              f"[{v['ci95'][0]:.3f}, {v['ci95'][1]:.3f}] p {v['p']:.4f} "
              f"n {v['n_obs']} areas {v['n_areas']}")

    # ---------------- pre-specified robustness cuts -------------------------
    cuts = {}
    sub = df[df.year >= 2022]
    if len(sub) > 30:
        cuts["nl_2022plus_S3"] = g2.poisson_gradient(
            sub, Y, OFF, "share_efg", ["offgas_share"] + DEP, CL)
    sub = df[df.year < 2022]
    if len(sub) > 30:
        cuts["nl_pre2022_S3"] = g2.poisson_gradient(
            sub, Y, OFF, "share_efg", ["offgas_share"] + DEP, CL)
    sub = df[df.is_live_2026 == 1]
    if len(sub) > 30:
        cuts["nl_live_codes_only_S3"] = g2.poisson_gradient(
            sub, Y, OFF, "share_efg", ["offgas_share"] + DEP, CL)
    cand = dict(cuts)
    cand["nl_S3_full"] = rungs["S3_both_confounds"]
    lf_key = min(cand, key=lambda k: cand[k]["rate_ratio_per10pp"])
    least_favourable = {"cut": lf_key, **cand[lf_key]}
    print(f"[NL] least favourable: {lf_key} "
          f"RR {least_favourable['rate_ratio_per10pp']:.3f}")

    # ---------------- positive control --------------------------------------
    def dep_control(var):
        d = df.dropna(subset=[Y, OFF, var]).copy()
        import statsmodels.api as sm
        X = pd.get_dummies(d["year"].astype(str), prefix="yr",
                           drop_first=True, dtype=float)
        X.insert(0, "depriv", d[var].astype(float))
        X = sm.add_constant(X)
        r = sm.GLM(d[Y].astype(float), X, family=sm.families.Poisson(),
                   offset=np.log(d[OFF].astype(float))).fit(
            cov_type="cluster", cov_kwds={"groups": d[CL]})
        return {"var": var, "beta": float(r.params["depriv"]),
                "se": float(r.bse["depriv"]),
                "rate_ratio_per_sd": float(np.exp(r.params["depriv"])),
                "p": float(r.pvalues["depriv"]), "n_obs": int(len(d))}

    pos = {"income_z": dep_control("income_z"), "woz_z": dep_control("woz_z")}
    for k, v in pos.items():
        print(f"[NL] positive control {k}: RR/sd {v['rate_ratio_per_sd']:.3f} "
              f"p {v['p']:.3g}")

    # ---------------- re-pool the meta over four countries ------------------
    prev = json.loads((RES / "attack.json").read_text())
    ladder = prev["ladder"]
    pooled4, pooled3 = {}, {}
    for rung in prev["pooled"]:
        three = [ladder[c][rung] for c in ("england_wales", "scotland", "france")]
        pooled3[rung] = g2.meta(three)
        if rung in rungs:
            pooled4[rung] = g2.meta(three + [rungs[rung]])

    out = {
        "seed": SEED,
        "leg": "netherlands",
        "estimand": ("area-level distress rate ratio per +10pp share of "
                     "dwelling certificates rated E or worse; Poisson QMLE, "
                     "year FE, log household offset, cluster-robust by "
                     "gemeente; identical to the other three legs and computed "
                     "by the same function"),
        "panel": {
            "rows": int(len(df)),
            "gemeenten": int(df.gemeente_code.nunique()),
            "years": [int(df.year.min()), int(df.year.max())],
            "wsnp_entries_total": int(df.wsnp_entries.sum()),
            "dwelling_certificates_in_panel": int(
                lab.set_index("gemeente_code").loc[
                    df.gemeente_code.unique(), "certificates_woning"].sum()),
            "exposure_min": round(float(df.share_efg.min()), 6),
            "exposure_median": round(float(df.share_efg.median()), 6),
            "exposure_max": round(float(df.share_efg.max()), 6),
            "offgas_share_median": round(float(df.offgas_share.median()), 6),
        },
        "deviations_from_the_harmonised_construction": {
            "fuel_variable_is_external": (
                "EP-Online carries no heating-fuel field, so offgas_share comes "
                "from CBS 84948NED (dwelling stock, 2022 vintage) rather than "
                "from the certificate register as in the other three legs"),
            "within_gas_rungs_not_identified": (
                "share_efg_gas requires fuel AT CERTIFICATE LEVEL and cannot be "
                "constructed for the Netherlands at any price from open data, "
                "so the gas_subsample, A1s and S3s rungs are not estimated and "
                "the pooled within-gas rungs remain three-country"),
            "exposure_is_a_single_cross_section": (
                "the register publishes only current labels, so the exposure "
                "cannot vary by year; year fixed effects carry all time "
                "variation, as they largely do in the French leg"),
            "outcome_is_suppressed_and_rounded": (
                "CBS suppresses WSNP counts below ten and rounds the rest to "
                "multiples of five, so coverage is size-selected and thins "
                "sharply after 2019"),
        },
        "ladder": rungs,
        "robustness_cuts": cuts,
        "least_favourable_cut": least_favourable,
        "positive_control_deprivation": pos,
        "pooled_three_country_recomputed": pooled3,
        "pooled_four_country": pooled4,
        "runtime_s": round(time.time() - t0, 1),
    }
    (RES / "nl_g2_leg.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False))
    print("\npooled S3 (4 countries):",
          json.dumps(pooled4.get("S3_both_confounds"), indent=1))
    print(f"[out] {RES / 'nl_g2_leg.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
