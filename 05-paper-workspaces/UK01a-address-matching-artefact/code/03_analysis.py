#!/usr/bin/env python3
"""UK-1 stage 03: insolvency linkage, register attrition, descriptives, models.

Inputs
  data/processed/epc_premises.parquet          (stage 01)
  data/processed/ch_addresses.parquet          (stage 02)
  data/processed/epc_company_matches.parquet   (stage 02)
  _shared-infrastructure/data/processed/gazette_events_sample.parquet
  UK08-scenario-backtest/data/processed/energy_intensity_section.csv
      (ONS energy intensity by SIC section, 2019, TJ per GBP m; built and
       documented by UK-8 code/02_clean.py from ons_energy_intensity_by_industry.xlsx.
       Reused here as a cross-paper artefact, not rebuilt.)

Outputs
  data/processed/analysis_sample.parquet
  data/processed/03_analysis_stats.json

THE OBSERVATION-WINDOW AND ATTRITION PROBLEM (measured, not assumed):

  1. The Gazette sample is bounded 2022-2024, and NOT uniformly: winding-up
     orders and administrator appointments span 2022-01-01..2024-12-31, but both
     CVL notice types cover 2023 ONLY. CVL is the modal SME insolvency route, so
     a 2022-2024 hazard using all event types would mechanically show near-zero
     CVL hazard in 2022 and 2024. Two windows are therefore used, each internally
     consistent:
        Window A  2023 calendar year, ALL four event types.
        Window B  2022-2024, winding-up + administration only.

  2. The Companies House Basic snapshot (2026-07-01) carries NO dissolved
     companies: dissolution_date is populated for 0 of 5,734,779 rows and no
     'Dissolved' status exists. The snapshot is the ONLY source of registered
     addresses, so it is the only way to link an EPC premises to a company.
     Every firm dissolved before 2026-07-01 is therefore structurally absent
     from the risk set AND from the event count. Firms that failed in 2022-2024
     and completed liquidation are gone; those still visible are those whose
     proceedings remain open in July 2026. This is survivorship selection on the
     outcome, and it is not fixable with the data in hand. It is measured here
     (Gazette->register link rates by event type) and reported.

Run:  .venv/bin/python code/03_analysis.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (BANDS, NON_TRADING_CATEGORIES, PROC, SECTION_LABEL,  # noqa: E402
                    SHARED_PROC)

ROOT = Path(__file__).resolve().parents[1]
ENERGY_INTENSITY = (ROOT.parent / "UK08-scenario-backtest" / "data" / "processed"
                    / "energy_intensity_section.csv")

SNAPSHOT = pd.Timestamp("2026-07-01")

# CH statuses that mean a formal insolvency process is OPEN on the register.
INSOLVENT_STATUS = {
    "Liquidation", "In Administration", "In Administration/Administrative Receiver",
    "In Administration/Receiver Manager", "ADMINISTRATION ORDER",
    "RECEIVERSHIP", "ADMINISTRATIVE RECEIVER",
    "RECEIVER MANAGER / ADMINISTRATIVE RECEIVER",
    "Live but Receiver Manager on at least one charge",
    "VOLUNTARY ARRANGEMENT / RECEIVER MANAGER",
    "VOLUNTARY ARRANGEMENT / ADMINISTRATIVE RECEIVER",
    "Voluntary Arrangement",
}
# The strict definition: terminal insolvency only (excludes rescue/charge flags).
INSOLVENT_STRICT = {
    "Liquidation", "In Administration", "In Administration/Administrative Receiver",
    "In Administration/Receiver Manager", "ADMINISTRATION ORDER",
}


MIN_LEVEL_N = 100  # pre-specified, outcome-independent

# Co-registrant insolvency address signature (Rev 2, post-red-team).
# The variable name "IP" is retained for continuity with the published stats
# keys ONLY. It is a label of convenience, not a measurement.
#
# UNTESTED / WITHDRAWN as claims, under adversarial protocol v2 (see
# attacks/V2-ADJUDICATION.md). This code measures a co-registrant insolvency
# signature and nothing more. The following two statements appeared here in
# earlier revisions and are WITHDRAWN; they must not be reinstated, quoted, or
# treated as an output of this pipeline:
#   (i)  that the flagged addresses ARE insolvency practitioners' offices. No
#        occupier field exists on either side of the join, so nothing here
#        identifies who occupies a flagged address. UNTESTED.
#   (ii) that "the outcome moved the regressor (reverse causality), not the
#        reverse". The register is one snapshot (2026-07-01) with no address
#        history, so the temporal order of migration is not measurable here.
#        UNTESTED.
# Company law does allow an appointed office-holder to move a failed company's
# registered office to the practitioner's premises, and the manuscript reports
# that as the institutional reading of the pattern, cited to statute and
# guidance. It is not estimated by this file.
#
# What IS computed: a screen flagging an address that hosts at least
# IP_MIN_COREGISTRANTS companies of which at least IP_MIN_INSOLVENT_SHARE are
# in an open insolvency status. NOTE the screen conditions on an outcome-based
# address property, so leave-out fits that use it remove events mechanically;
# it is a diagnostic decomposition, not a recommended estimation filter.
IP_MIN_COREGISTRANTS = 3
IP_MIN_INSOLVENT_SHARE = 0.5

# Concentration strata for the event-rate-by-concentration curve (Rev 2).
CONC_BINS = [0, 1, 5, 20, 100, 1000, np.inf]
CONC_LABELS = ["1", "2-5", "6-20", "21-100", "101-1000", "1001+"]


def _pool_levels(s: pd.Series, y: pd.Series) -> pd.Series:
    """Pool categorical levels that cannot be identified in a logit.

    Two pre-specified rules, applied in order:
      (1) levels with fewer than MIN_LEVEL_N observations -> 'OTHER'. This is
          an outcome-independent size rule, fixed before estimation.
      (2) levels with ZERO events -> 'OTHER'. A level with no outcome variation
          contributes nothing to the likelihood and its coefficient diverges to
          -inf; pooling it is the same standard step as dropping no-variation
          groups from a fixed-effects model. Without this the optimiser reports
          non-convergence and every other coefficient becomes unreliable.
    """
    s = s.astype("object")
    n = s.value_counts()
    small = set(n[n < MIN_LEVEL_N].index)
    ev = y.groupby(s).sum()
    zero = set(ev[ev == 0].index)
    bad = small | zero
    return s.where(~s.isin(bad), "OTHER")


def fit_logit(df: pd.DataFrame, y: str, label: str, use_intensity: bool = False,
              interact: bool = False, sic_missing_category: bool = True,
              cluster_cols: tuple[str, ...] = ("premises_key", "reg_addr_key")) -> dict:
    """Logit of `y` on EPC band + controls, band C as reference.

    Controls: SIC section, log floor area (m^2), firm age (years), postcode
    area. Returns coefficients as odds ratios with 95% CIs. Reports the class
    balance, because insolvency is a rare event and that governs how the
    coefficients should be read.

    Band A+ is pooled into A: A+ holds 101 firms and zero events in the primary
    sample, which separates perfectly. The pooling is applied to every model so
    the band scale is identical throughout.

    Rev 2 (post-red-team) changes:
      * sic_missing_category=True (the default) retains firms with no SIC code
        via an explicit 'SIC_MISSING' level instead of listwise deletion.
        Rev 1's deletion was selection ON THE OUTCOME: the dropped firms'
        insolvency rate is ~14% (companies in liquidation disproportionately
        carry no SIC in the snapshot), and it removed 201 of the 1,332 primary
        events. Pass False only to reproduce the superseded Rev 1 numbers.
      * Cluster-robust standard errors are reported at the premises level and
        at the registered-address level (cluster_cols). The band regressor is
        constant within premises and thousands of firms share one premises, so
        iid standard errors are wrong by construction here -- that error is the
        subject of the paper, and Rev 1 committed it in its own inference.
        Point estimates are unaffected; every headline p-value must be read
        from the clustered columns.

    A model that does not converge is reported as NOT CONVERGED and its
    coefficients are withheld; a diverged optimiser's numbers are not results.
    """
    d = df.copy()
    if sic_missing_category:
        d["sic_section"] = d["sic_section"].astype("object").fillna("SIC_MISSING")
    d = d.dropna(subset=[y, "band", "sic_section", "floor_area", "age_years",
                         "postcode_area"])
    d = d[d["floor_area"] > 0]
    if use_intensity:
        d = d.dropna(subset=["log_intensity"])
    if len(d) == 0 or d[y].nunique() < 2:
        return {"model": label, "status": "not estimable", "n": int(len(d))}

    yv_s = d[y].astype(int)
    band = d["band"].astype("object").replace({"A+": "A"})
    band = _pool_levels(band, yv_s)
    sic = _pool_levels(d["sic_section"], yv_s)
    pca = _pool_levels(d["postcode_area"], yv_s)

    X = pd.get_dummies(band, prefix="band", drop_first=False)
    X = X.drop(columns=["band_C", "band_OTHER"], errors="ignore")  # C = reference
    parts = [X]
    # Energy intensity is measured AT SIC-SECTION level, so it is perfectly
    # collinear with section fixed effects. Including both leaves the intensity
    # main effect unidentified (it returns z=0, CI [0, inf]). Therefore:
    #   use_intensity + no interaction -> drop section FE, identify the main
    #       effect (sector composition is then NOT absorbed: read with care;
    #       with 20 sections there are too few clusters to cluster SEs on).
    #   interact -> keep section FE and identify only the band x intensity
    #       interactions, which vary WITHIN section across bands. The main
    #       effect is absorbed by the FE and is deliberately omitted.
    if not (use_intensity and not interact):
        parts.append(pd.get_dummies(sic, prefix="sic", drop_first=True))
    parts += [
        pd.get_dummies(pca, prefix="pca", drop_first=True),
        np.log(d["floor_area"]).rename("log_floor_area"),
        d["age_years"].rename("age_years"),
    ]
    X = pd.concat(parts, axis=1)
    if use_intensity and not interact:
        X["log_intensity"] = d["log_intensity"]
    if interact:
        band_cols = [c for c in X.columns if c.startswith("band_")]
        for b in band_cols:
            X[f"{b}_x_intensity"] = X[b].astype(float) * d["log_intensity"].to_numpy()
    X = X.astype(float)
    X = X.loc[:, X.std() > 0]
    X = sm.add_constant(X, has_constant="add")
    yv = yv_s.to_numpy()

    # IRLS (GLM Binomial) is markedly more robust here than lbfgs on Logit.
    try:
        res = sm.GLM(yv, X, family=sm.families.Binomial()).fit(maxiter=200)
        converged = bool(res.converged)
        if not converged:
            res = sm.Logit(yv, X).fit(disp=0, maxiter=500, method="newton")
            converged = bool(res.mle_retvals.get("converged", False))
    except Exception as e:  # noqa: BLE001
        return {"model": label, "status": f"failed: {e}", "n": int(len(d))}
    if not converged:
        return {"model": label, "status": "NOT CONVERGED - coefficients withheld",
                "n": int(len(d)), "events": int(yv.sum())}

    # McFadden pseudo-R2 (GLM results expose no .prsquared)
    ll0 = float(sm.GLM(yv, np.ones((len(yv), 1)), family=sm.families.Binomial()
                       ).fit().llf)
    out = {
        "model": label,
        "status": "converged",
        "n": int(len(d)),
        "events": int(yv.sum()),
        "event_rate_pct": round(float(yv.mean() * 100), 4),
        "pseudo_r2": round(1 - float(res.llf) / ll0, 5),
        "llf": round(float(res.llf), 3),
        "n_params": int(X.shape[1]),
        "terms": {},
    }
    # res.params is indexed by design-matrix column NAME (X is a DataFrame),
    # so index by label, never by position.
    def _terms(r) -> dict:
        ci = r.conf_int()
        t = {}
        for name in X.columns:
            if (name.startswith("band_") or name in ("log_floor_area", "age_years",
                                                     "log_intensity")):
                lo, hi = (ci.loc[name, 0], ci.loc[name, 1]) if hasattr(ci, "loc") \
                    else (np.nan, np.nan)
                t[name] = {
                    "coef": round(float(r.params[name]), 5),
                    "odds_ratio": round(float(np.exp(r.params[name])), 5),
                    "se": round(float(r.bse[name]), 5),
                    "z": round(float(r.tvalues[name]), 4),
                    "p": float(f"{r.pvalues[name]:.3e}"),
                    "or_ci_low": round(float(np.exp(lo)), 5),
                    "or_ci_high": round(float(np.exp(hi)), 5),
                }
        return t

    out["terms"] = _terms(res)

    # Cluster-robust inference (Rev 2). Same likelihood, same point estimates
    # (the refit starts at the converged optimum); only the covariance changes.
    out["clustered"] = {}
    for col in cluster_cols:
        if col not in d.columns:
            continue
        groups = d[col].astype("category").cat.codes.to_numpy()
        try:
            rc = sm.GLM(yv, X, family=sm.families.Binomial()).fit(
                maxiter=200, start_params=res.params,
                cov_type="cluster", cov_kwds={"groups": groups})
        except Exception as e:  # noqa: BLE001
            out["clustered"][col] = {"status": f"failed: {e}"}
            continue
        out["clustered"][col] = {
            "status": "ok",
            "n_clusters": int(len(np.unique(groups))),
            "terms": _terms(rc),
        }
    return out


def main() -> None:
    stats: dict = {}

    # ================================================== 4. Gazette linkage
    print("Linking Gazette insolvency events ...")
    gz = pd.read_parquet(SHARED_PROC / "gazette_events_sample.parquet")
    gz["published_date"] = pd.to_datetime(gz["published_date"], errors="coerce", utc=True
                                          ).dt.tz_localize(None)
    gz["company_number"] = gz["company_number"].astype("string").str.strip().str.upper()

    ch = pd.read_parquet(PROC / "ch_addresses.parquet", columns=[
        "company_number", "company_status", "company_category", "accounts_category",
        "incorporation_date", "dissolution_date", "sic_section", "postcode",
        "n_companies_at_address" if False else "reg_addr_key",
    ])
    # n_companies_at_address is derived in stage 02 from the concentration table
    conc = pd.read_parquet(PROC / "regoffice_concentration.parquet",
                           columns=["reg_addr_key", "n_companies"])
    ch = ch.merge(conc, on="reg_addr_key", how="left")
    ch["n_companies_at_address"] = ch["n_companies"].fillna(1).astype("int32")
    ch = ch.drop(columns=["n_companies"])

    reg_ids = set(ch["company_number"].dropna())
    stats["register_attrition"] = {
        "register_rows": int(len(ch)),
        "dissolution_date_populated": int(ch["dissolution_date"].notna().sum()),
        "dissolved_status_rows": 0,
        "note": ("The 2026-07-01 Basic snapshot carries only companies still on "
                 "the register. dissolution_date is populated for 0 rows and no "
                 "'Dissolved' status exists, so every company dissolved before "
                 "the snapshot is absent."),
    }

    g = gz[gz["company_number"].notna()].copy()
    g["on_register"] = g["company_number"].isin(reg_ids)
    link = []
    for et, sub in gz.groupby("event_type"):
        s2 = sub[sub["company_number"].notna()]
        on = s2["company_number"].isin(reg_ids).sum()
        link.append({
            "event_type": et,
            "notices": int(len(sub)),
            "with_company_number": int(len(s2)),
            "number_extraction_pct": round(len(s2) / len(sub) * 100, 4),
            "linked_to_2026_register": int(on),
            "link_rate_of_all_notices_pct": round(on / len(sub) * 100, 4),
            "link_rate_given_number_pct": round(on / len(s2) * 100, 4) if len(s2) else None,
            "window_min": str(sub["published_date"].min().date()),
            "window_max": str(sub["published_date"].max().date()),
        })
    tot_on = int(g["on_register"].sum())
    link.append({
        "event_type": "ALL",
        "notices": int(len(gz)),
        "with_company_number": int(len(g)),
        "number_extraction_pct": round(len(g) / len(gz) * 100, 4),
        "linked_to_2026_register": tot_on,
        "link_rate_of_all_notices_pct": round(tot_on / len(gz) * 100, 4),
        "link_rate_given_number_pct": round(tot_on / len(g) * 100, 4),
        "window_min": str(gz["published_date"].min().date()),
        "window_max": str(gz["published_date"].max().date()),
    })
    stats["gazette_linkage"] = link
    for r in link:
        print(f"  {r['event_type']:<28} n={r['notices']:>6,} "
              f"num={r['number_extraction_pct']:>6.2f}% "
              f"link|num={str(r['link_rate_given_number_pct']):>7}%")

    # ================================================== analysis sample
    print("\nBuilding analysis sample ...")
    matches = pd.read_parquet(PROC / "epc_company_matches.parquet")
    prem = pd.read_parquet(PROC / "epc_premises.parquet", columns=[
        "premises_key", "asset_rating_band", "floor_area", "property_type",
        "inspection_date", "local_authority_label", "postcode", "n_certificates",
        "transaction_type", "main_heating_fuel",
    ])

    t1 = matches[matches["tier"] == "T1_exact"].copy()
    # One company can T1-match several premises (multi-site or split floors);
    # keep the largest-floor-area premises so the unit is one row per company.
    t1 = t1.merge(prem, on="premises_key", how="left")
    t1 = t1.sort_values(["company_number", "floor_area"], ascending=[True, False])
    t1 = t1.drop_duplicates("company_number", keep="first")

    df = t1.merge(ch, on="company_number", how="left", suffixes=("", "_ch"))
    df["band"] = pd.Categorical(df["asset_rating_band"], categories=BANDS, ordered=True)
    df["age_years"] = (SNAPSHOT - df["incorporation_date"]).dt.days / 365.25
    df["postcode_area"] = df["postcode"].str.extract(r"^([A-Z]{1,2})", expand=False)
    df["open_insolvency"] = df["company_status"].isin(INSOLVENT_STATUS)
    df["open_insolvency_strict"] = df["company_status"].isin(INSOLVENT_STRICT)

    # Gazette outcomes
    ev = g[g["on_register"]].copy()
    ev["year"] = ev["published_date"].dt.year
    w_a = ev[ev["event_type"].isin(["winding_up_order", "administrator_appointment"])]
    y2023 = set(ev.loc[ev["year"] == 2023, "company_number"])
    wa_by_year = {yr: set(sub["company_number"]) for yr, sub in w_a.groupby("year")}
    df["gz_event_2023"] = df["company_number"].isin(y2023)
    for yr in [2022, 2023, 2024]:
        df[f"gz_wa_{yr}"] = df["company_number"].isin(wa_by_year.get(yr, set()))
    df["gz_wa_any"] = df[["gz_wa_2022", "gz_wa_2023", "gz_wa_2024"]].any(axis=1)

    # energy intensity by SIC section (UK-8 artefact)
    ei = pd.read_csv(ENERGY_INTENSITY)
    stats["energy_intensity_source"] = {
        "path": str(ENERGY_INTENSITY),
        "sections": int(len(ei)),
        "field": "intensity_2019_tj_per_gbp_m",
        "provenance": ("ONS energy intensity by industry; parsed by UK-8 "
                       "code/02_clean.py from ons_energy_intensity_by_industry.xlsx"),
    }
    df = df.merge(ei[["section", "intensity_2019_tj_per_gbp_m"]],
                  left_on="sic_section", right_on="section", how="left")
    df["log_intensity"] = np.log(df["intensity_2019_tj_per_gbp_m"])

    # Co-registrant insolvency flag (Rev 2, post-red-team): computed on the
    # FULL register so the screen sees the address's whole population, not only
    # the matched firms. The "ip" naming is retained for key continuity only;
    # the insolvency-practitioner label on these addresses is UNTESTED (no
    # occupier field exists on either side of the join). See the note at
    # IP_MIN_COREGISTRANTS.
    ch["is_insolvent"] = ch["company_status"].isin(INSOLVENT_STATUS)
    addr_pop = ch.groupby("reg_addr_key", observed=True)["is_insolvent"] \
                 .agg(n="size", k="sum")
    ip_addrs = addr_pop[(addr_pop["n"] >= IP_MIN_COREGISTRANTS)
                        & (addr_pop["k"] / addr_pop["n"] >= IP_MIN_INSOLVENT_SHARE)]
    ip_set = set(ip_addrs.index)
    df["at_ip_address"] = df["reg_addr_key"].isin(ip_set)

    prim = df[df["n_companies_at_address"] <= 5].copy()
    df.to_parquet(PROC / "analysis_sample.parquet", index=False)

    stats["sample"] = {
        "T1_companies_all": int(len(df)),
        "PRIMARY_T1_and_addr_le5": int(len(prim)),
        "primary_band_coverage_pct": round(float(prim["band"].notna().mean() * 100), 4),
        "primary_sic_coverage_pct": round(float(prim["sic_section"].notna().mean() * 100), 4),
        "primary_intensity_coverage_pct": round(
            float(prim["intensity_2019_tj_per_gbp_m"].notna().mean() * 100), 4),
        "primary_age_coverage_pct": round(float(prim["age_years"].notna().mean() * 100), 4),
    }
    print(f"  T1 companies: {len(df):,}; primary (addr<=5): {len(prim):,}")

    # Missing-SIC accounting (Rev 2). Rev 1's listwise deletion on SIC was
    # selection on the outcome; measure exactly what it removed.
    miss = prim[prim["sic_section"].isna()]
    miss_ev = miss[miss["open_insolvency"]]
    stats["sample"]["primary_missing_sic"] = {
        "firms": int(len(miss)),
        "events": int(len(miss_ev)),
        "event_rate_pct": round(float(miss["open_insolvency"].mean() * 100), 2)
        if len(miss) else None,
        "events_by_status": {str(k): int(v) for k, v in
                             miss_ev["company_status"].value_counts().items()},
        "events_by_band": {str(k): int(v) for k, v in
                           miss_ev["band"].value_counts().sort_index().items()},
        "note": ("Rev 1 dropped these firms by listwise deletion. Their event "
                 "rate is ~18x the retained sample's: companies in liquidation "
                 "disproportionately carry no SIC in the snapshot. Rev 2 retains "
                 "them via an explicit SIC_MISSING category in every model."),
    }
    print(f"  primary firms with missing SIC: {len(miss):,} "
          f"({int(miss['open_insolvency'].sum())} events, "
          f"{miss['open_insolvency'].mean() * 100:.1f}% event rate)")

    # ================================================== 5. class imbalance
    stats["class_imbalance"] = {}
    for y in ["open_insolvency", "open_insolvency_strict", "gz_event_2023", "gz_wa_any"]:
        stats["class_imbalance"][y] = {
            "n": int(len(prim)),
            "events": int(prim[y].sum()),
            "rate_pct": round(float(prim[y].mean() * 100), 5),
            "ratio_1_in": round(float(1 / prim[y].mean()), 1) if prim[y].sum() else None,
        }
    print("  class imbalance:", json.dumps(stats["class_imbalance"]["open_insolvency"]))

    # ================================================== 5. descriptives
    print("\nDescriptives ...")
    prem_all = prem.copy()
    stats["descriptive"] = {}
    stats["descriptive"]["band_distribution_all_premises"] = {
        str(k): int(v) for k, v in
        prem_all["asset_rating_band"].value_counts().reindex(BANDS).dropna().items()
    }
    # band x SIC section (matched primary sample)
    bs = pd.crosstab(prim["sic_section"], prim["band"])
    stats["descriptive"]["band_by_sic_section_counts"] = {
        str(k): {str(c): int(v) for c, v in row.items()} for k, row in bs.iterrows()
    }
    bs_pct = pd.crosstab(prim["sic_section"], prim["band"], normalize="index") * 100
    stats["descriptive"]["band_by_sic_section_rowpct"] = {
        str(k): {str(c): round(float(v), 3) for c, v in row.items()}
        for k, row in bs_pct.iterrows()
    }
    # band x property type (top 12), all premises
    top_pt = prem_all["property_type"].value_counts().head(12).index
    pt = pd.crosstab(prem_all.loc[prem_all["property_type"].isin(top_pt), "property_type"],
                     prem_all.loc[prem_all["property_type"].isin(top_pt), "asset_rating_band"],
                     normalize="index") * 100
    stats["descriptive"]["band_by_property_type_rowpct"] = {
        str(k): {str(c): round(float(v), 3) for c, v in row.items()} for k, row in pt.iterrows()
    }
    # floor area by band
    fa = prem_all.groupby("asset_rating_band", observed=True)["floor_area"].describe()
    stats["descriptive"]["floor_area_m2_by_band"] = {
        str(k): {kk: round(float(vv), 3) for kk, vv in row.items()} for k, row in fa.iterrows()
    }
    # region (postcode area) x band, primary
    ra = pd.crosstab(prim["postcode_area"], prim["band"], normalize="index") * 100
    stats["descriptive"]["band_by_postcode_area_rowpct_top20"] = {
        str(k): {str(c): round(float(v), 3) for c, v in row.items()}
        for k, row in ra.head(20).iterrows()
    }
    # insolvency rate by band (the headline descriptive)
    for y in ["open_insolvency", "gz_event_2023", "gz_wa_any"]:
        t = prim.groupby("band", observed=True)[y].agg(["size", "sum", "mean"])
        t["mean"] = t["mean"] * 100
        stats["descriptive"][f"{y}_rate_by_band"] = {
            str(k): {"n": int(r["size"]), "events": int(r["sum"]),
                     "rate_pct": round(float(r["mean"]), 4)} for k, r in t.iterrows()
        }
    print("  open_insolvency by band:",
          json.dumps(stats["descriptive"]["open_insolvency_rate_by_band"]))

    # ============================== Rev 2: the corrected mechanism, decomposed
    # The red team falsified the Rev 1 mechanism story ("agent offices are
    # well-rated A/B buildings full of high-insolvency shells"). WITHDRAWN, do
    # not reinstate. What this block actually measures:
    #   (a) the event rate by registered-office concentration is an INVERTED U,
    #       peaking at 101-1000 firms/address and COLLAPSING at 1001+;
    #   (b) at the peak stratum, most of the OTHER companies resident at the
    #       address are themselves in an open insolvency status. That, and only
    #       that, is measured. The earlier reading of (b), that "the peak
    #       stratum is insolvency practitioners' offices (reverse causality:
    #       failed firms' registered addresses migrate to the practitioner on
    #       appointment), not formation agents", is WITHDRAWN as an output of
    #       this pipeline: the institutional label is UNTESTED (there is no
    #       occupier field on either side of the join) and the temporal order
    #       is UNTESTED (one snapshot, no address history). See the note at
    #       IP_MIN_COREGISTRANTS above;
    #   (c) the mega-agents (1001+, the '75,522 companies' address) have the
    #       LOWEST event rate and dilute, not drive, the inversion;
    #   (d) the A/B band tilt of >5-firm addresses is ~3.5pp -- far too weak
    #       to reverse a sign on its own.
    print("\nMechanism decomposition (Rev 2, post-red-team) ...")
    mech: dict = {}
    cbin = pd.cut(df["n_companies_at_address"], bins=CONC_BINS, labels=CONC_LABELS)
    t1_events_total = int(df["open_insolvency"].sum())
    curve = {}
    for lab, sub in df.groupby(cbin, observed=True):
        n_, ev_ = len(sub), int(sub["open_insolvency"].sum())
        curve[str(lab)] = {
            "n": n_,
            "events": ev_,
            "rate_pct": round(ev_ / n_ * 100, 3) if n_ else None,
            "share_of_T1_events_pct": round(ev_ / t1_events_total * 100, 1),
            "band_AB_share_pct": round(
                float(sub["band"].isin(["A+", "A", "B"]).mean() * 100), 1),
            "events_at_ip_addresses": int(sub.loc[sub["open_insolvency"],
                                                  "at_ip_address"].sum()),
        }
    mech["event_rate_by_concentration_T1"] = curve
    for k, v in curve.items():
        print(f"  {k:>9}: n={v['n']:>7,} ev={v['events']:>6,} rate={v['rate_pct']}% "
              f"(ev at IP addr: {v['events_at_ip_addresses']:,})")

    mech["band_AB_tilt"] = {
        "primary_le5_AB_pct": round(
            float(prim["band"].isin(["A+", "A", "B"]).mean() * 100), 1),
        "gt5_AB_pct": round(float(
            df.loc[df["n_companies_at_address"] > 5, "band"]
              .isin(["A+", "A", "B"]).mean() * 100), 1),
        "note": ("The Rev 1 story required agent buildings to be strongly A/B-"
                 "tilted; the measured tilt is ~3.5pp, far too weak to reverse "
                 "a sign."),
    }

    ev_t1 = df[df["open_insolvency"]]
    prim_ev = prim[prim["open_insolvency"]]
    mech["ip_screen"] = {
        "definition": (f"register address hosting >= {IP_MIN_COREGISTRANTS} "
                       f"companies of which >= {IP_MIN_INSOLVENT_SHARE:.0%} are "
                       "in an open insolvency status; computed on the FULL "
                       "register. The screen conditions on an outcome-derived "
                       "address property, so leave-out fits remove events "
                       "mechanically: diagnostic decomposition, not an "
                       "estimation filter."),
        "register_addresses_flagged": int(len(ip_addrs)),
        "register_companies_at_flagged_addresses": int(ip_addrs["n"].sum()),
        "t1_events_total": t1_events_total,
        "t1_events_at_ip_addresses": int(ev_t1["at_ip_address"].sum()),
        "t1_events_at_ip_pct": round(
            float(ev_t1["at_ip_address"].mean() * 100), 1),
        "primary_firms_at_ip_addresses": int(prim["at_ip_address"].sum()),
        "primary_events_at_ip_addresses": int(prim_ev["at_ip_address"].sum()),
        "primary_events_at_ip_pct": round(
            float(prim_ev["at_ip_address"].mean() * 100), 1),
    }
    print(f"  IP-signature addresses on register: {len(ip_addrs):,}; "
          f"T1 events at them: {int(ev_t1['at_ip_address'].sum()):,} of "
          f"{t1_events_total:,} ({ev_t1['at_ip_address'].mean() * 100:.1f}%)")

    ip_matched = df[df["at_ip_address"]]
    grp = ip_matched.groupby("reg_addr_key", observed=True).agg(
        matched=("company_number", "size"),
        events=("open_insolvency", "sum"),
        band=("asset_rating_band", "first"))
    mech["largest_ip_addresses_T1"] = [
        {"address": str(k), "band": str(r["band"]), "matched_firms": int(r["matched"]),
         "events": int(r["events"])}
        for k, r in grp.nlargest(10, "matched").iterrows()]
    # WITHDRAWN, retained for reproducibility only. This hand-selected list of
    # three addresses is chosen on the outcome-derived signature, on address
    # size, and on the band whose coefficient it was used to move. The
    # decomposition it feeds (model M4x1 below) is withdrawn as evidence and is
    # cited nowhere in the manuscript. DO NOT REINSTATE.
    top3_band_a = list(grp[grp["band"] == "A"].nlargest(3, "matched").index)
    mech["three_largest_band_A_ip_addresses"] = [str(a) for a in top3_band_a]
    mech["three_largest_band_A_ip_addresses_note"] = (
        "WITHDRAWN as evidence under adversarial protocol v2; retained for "
        "reproducibility only. Hand-selected on the outcome-derived "
        "co-registrant signature, on address size, and on the band whose "
        "coefficient the resulting fit (M4x1) was used to move. Superseded by "
        "the leave-self-out screen and its event-matched placebo in "
        "code/v2/a3_leave_self_out.py. Do not reinstate.")
    stats["mechanism"] = mech

    # ================================================== 5. models
    print("\nModels ...")
    stats["models"] = []
    stats["models"].append(fit_logit(prim, "open_insolvency",
                                     "M1 open insolvency (2026 register status), PRIMARY"))
    stats["models"].append(fit_logit(prim, "open_insolvency_strict",
                                     "M1s open insolvency strict, PRIMARY"))
    stats["models"].append(fit_logit(prim, "gz_event_2023",
                                     "M2 Gazette insolvency notice 2023 (all types), PRIMARY"))
    stats["models"].append(fit_logit(prim, "gz_wa_any",
                                     "M3 Gazette winding-up/admin 2022-2024, PRIMARY"))
    stats["models"].append(fit_logit(df, "open_insolvency",
                                     "M4 open insolvency, ALL T1 (no concentration filter)"))
    # Dormant / non-trading shells cannot trade from premises at all; the CH
    # placeholder SIC codes identify them. Excluding them is a robustness check
    # on whether the gradient is a trading-firm phenomenon.
    trading = prim[~prim["sic_section"].isin(NON_TRADING_CATEGORIES)]
    stats["sample"]["primary_excl_dormant_nontrading"] = int(len(trading))
    stats["sample"]["primary_dormant_or_nontrading"] = int(len(prim) - len(trading))
    stats["models"].append(fit_logit(
        trading, "open_insolvency",
        "M4b open insolvency, PRIMARY excluding dormant/non-trading shells"))
    stats["models"].append(fit_logit(
        prim, "open_insolvency",
        "M5 open insolvency + sector energy intensity (NO section FE), PRIMARY",
        use_intensity=True))
    stats["models"].append(fit_logit(
        prim, "open_insolvency",
        "M6 band x sector energy intensity (section FE; main effect absorbed), PRIMARY",
        use_intensity=True, interact=True))

    # --- Rev 2 decomposition fits: the co-registrant channel, isolated.
    #
    # M4x1 is WITHDRAWN as evidence (adversarial protocol v2; see
    # attacks/V2-ADJUDICATION.md and the withdrawal note at the end of
    # MANUSCRIPT.md section 6.4). The arithmetic reproduces, but `top3_band_a`
    # is a hand-selected three-address list, chosen on the outcome-derived IP
    # signature, on address size, AND on the very band whose coefficient the
    # fit was used to move. It is therefore not a valid decomposition and its
    # result is cited nowhere in the manuscript. The fit is retained ONLY so
    # the superseded published number remains reproducible from the archive.
    # DO NOT REINSTATE IT AS EVIDENCE. It is superseded by the leave-self-out
    # co-registrant screen and its event-matched placebo (code/v2/
    # a3_leave_self_out.py, manuscript section 6.4).
    stats["models"].append(fit_logit(
        df[~df["reg_addr_key"].isin(top3_band_a)], "open_insolvency",
        "M4x1 [WITHDRAWN, retained for reproducibility only] open insolvency, "
        "ALL T1 minus the 3 largest band-A co-registrant-signature addresses"))
    stats["models"].append(fit_logit(
        df[~df["at_ip_address"]], "open_insolvency",
        "M4x2 open insolvency, ALL T1 minus all IP-signature addresses"))
    stats["models"].append(fit_logit(
        prim[~prim["at_ip_address"]], "open_insolvency",
        "M1x open insolvency, PRIMARY minus IP-signature addresses"))

    # --- Rev 1 specification (listwise SIC deletion), retained ONLY so the
    #     superseded published numbers remain reproducible and the clustering
    #     collapse is documented on the exact specification the red team refit.
    stats["models"].append(fit_logit(
        prim, "open_insolvency",
        "M1r1 open insolvency, PRIMARY (Rev 1 spec: listwise SIC deletion; superseded)",
        sic_missing_category=False))
    stats["models"].append(fit_logit(
        df, "open_insolvency",
        "M4r1 open insolvency, ALL T1 (Rev 1 spec: listwise SIC deletion; superseded)",
        sic_missing_category=False))

    for m in stats["models"]:
        print(f"  {m['model']}: {m.get('status')} n={m.get('n')} "
              f"events={m.get('events')}")

    # exclusion-threshold sensitivity of the band gradient. Band G is reported
    # alongside A and F: its converged path is genuinely erratic (Rev 1 §5.1
    # wrongly presented that as a cured non-convergence artefact and Rev 1's
    # Table 9 omitted the band; see RESULTS.md Rev 2 notes). Clustered p-values
    # (premises level) are carried so no threshold row invites iid inference.
    print("\nThreshold sensitivity of the band gradient ...")
    sens = []
    for n in [1, 2, 3, 5, 10, 25, 50, 100, 10**9]:
        sub = df[df["n_companies_at_address"] <= n]
        r = fit_logit(sub, "open_insolvency", f"open_insolvency | addr<= {n}",
                      cluster_cols=("premises_key",))
        clu = r.get("clustered", {}).get("premises_key", {}).get("terms", {})
        row = {
            "N": n if n < 10**9 else "no filter",
            "n": r.get("n"), "events": r.get("events"),
            "event_rate_pct": r.get("event_rate_pct"),
        }
        for b in ["A", "F", "G"]:
            t = r.get("terms", {}).get(f"band_{b}", {})
            row[f"band_{b}_or"] = t.get("odds_ratio")
            row[f"band_{b}_p"] = t.get("p")
            row[f"band_{b}_p_clustered"] = clu.get(f"band_{b}", {}).get("p")
        sens.append(row)
    stats["threshold_sensitivity_band_gradient"] = sens
    for s in sens:
        print(f"  N={str(s['N']):>9} n={s['n']:>7,} ev={s['events']:>6} "
              f"A_OR={s['band_A_or']} F_OR={s['band_F_or']} G_OR={s['band_G_or']}")

    # ================================================== 5. MEES feasibility
    print("\nMEES feasibility ...")
    certs = pd.read_parquet(PROC / "epc_certificates.parquet", columns=[
        "certificate_number", "asset_rating_band", "transaction_type",
        "lodgement_date", "inspection_date"])
    certs["let"] = certs["transaction_type"].str.contains("to let", case=False, na=False)
    certs["fg"] = certs["asset_rating_band"].isin(["F", "G"])
    certs["q"] = certs["lodgement_date"].dt.to_period("Q").astype(str)
    lets = certs[certs["let"]]
    fg_q = lets.groupby("q").agg(n=("fg", "size"), fg=("fg", "sum"))
    fg_q["fg_pct"] = fg_q["fg"] / fg_q["n"] * 100
    stats["mees"] = {
        "let_certificates": int(len(lets)),
        "all_certificates": int(len(certs)),
        "let_share_pct": round(len(lets) / len(certs) * 100, 4),
        "fg_share_by_quarter_let_transactions": {
            str(k): {"n": int(r["n"]), "fg": int(r["fg"]), "fg_pct": round(float(r["fg_pct"]), 4)}
            for k, r in fg_q.iterrows()
        },
    }
    fg_yr = lets.groupby(lets["lodgement_date"].dt.year).agg(n=("fg", "size"), fg=("fg", "sum"))
    fg_yr["fg_pct"] = fg_yr["fg"] / fg_yr["n"] * 100
    stats["mees"]["fg_share_by_year_let_transactions"] = {
        str(int(k)): {"n": int(r["n"]), "fg": int(r["fg"]), "fg_pct": round(float(r["fg_pct"]), 4)}
        for k, r in fg_yr.iterrows()
    }
    # all transaction types, for comparison
    fg_all = certs.groupby(certs["lodgement_date"].dt.year).agg(n=("fg", "size"), fg=("fg", "sum"))
    fg_all["fg_pct"] = fg_all["fg"] / fg_all["n"] * 100
    stats["mees"]["fg_share_by_year_all_transactions"] = {
        str(int(k)): {"n": int(r["n"]), "fg": int(r["fg"]), "fg_pct": round(float(r["fg_pct"]), 4)}
        for k, r in fg_all.iterrows()
    }

    with open(PROC / "03_analysis_stats.json", "w") as fh:
        json.dump(stats, fh, indent=2, default=str)
    print("\nWrote 03_analysis_stats.json")


if __name__ == "__main__":
    main()
