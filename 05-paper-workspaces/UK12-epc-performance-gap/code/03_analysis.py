#!/usr/bin/env python3
"""
UK-12 03_analysis.py — computed results for the area-level EPC performance gap.

Everything printed here is written to data/processed/analysis_output.txt and is
the sole source for numbers in RESULTS.md.

Design notes (ecological, stated wherever results are reported):
 - modelled: MHCLG live table D3, certificates LODGED 2020Q1-2024Q4 (flow of
   transacted/newly-let/new dwellings, not the stock), mean EPC "energy
   consumption current" (kWh/m2/yr, SAP: space + water heating + lighting under
   standard occupancy) x mean certificate floor area (m2) -> kWh per dwelling.
 - metered: DESNZ annual domestic gas + electricity (all end uses, actual
   occupancy/behaviour/prices) per electricity meter (household proxy).
 - the LEVEL of the ratio mixes definitional wedge (appliances in metered,
   standard occupancy in modelled) with behaviour; cross-area and cross-decile
   PATTERNS are the estimand.

Run:  .venv/bin/python code/03_analysis.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"

out_lines = []


def emit(msg=""):
    print(msg)
    out_lines.append(str(msg))


def zscore(s):
    return (s - s.mean()) / s.std()


def wq(x, w, q):
    """weighted quantile"""
    x, w = np.asarray(x, float), np.asarray(w, float)
    i = np.argsort(x)
    cw = np.cumsum(w[i])
    return np.interp(q * cw[-1], cw, x[i])


def main():
    la = pd.read_csv(PROC / "la_panel.csv")
    lsoa = pd.read_parquet(PROC / "lsoa_panel.parquet")

    emit("=" * 78)
    emit("UK-12 ANALYSIS OUTPUT (all numbers computed from data/processed/*)")
    emit("=" * 78)

    # ---------------------------------------------------------------- 1. gap
    emit("\n[1] MODELLED vs METERED, national aggregates (England & Wales LAs)")
    for yr in [2019, 2022, 2023, 2024]:
        d = la[(la.Year == yr) & la.gap_ratio.notna()]
        tot_met = (d.elec_kwh + d.gas_kwh.fillna(0)).sum()
        tot_hh = d.elec_meters.sum()
        met = tot_met / tot_hh
        mod = np.average(d.epc_modelled_kwh_per_dwelling_recent, weights=d.elec_meters)
        emit(f"  {yr}: metered {met:,.0f} kWh/hh | modelled (EPC 2020Q1-2024Q4 lodgements, "
             f"hh-weighted) {mod:,.0f} kWh/dw | national ratio {met/mod:.3f}")

    emit("\n[1b] Distribution of LA-level gap ratio (metered/modelled), by year")
    for yr in [2019, 2022, 2023, 2024]:
        d = la[(la.Year == yr) & la.gap_ratio.notna()]
        emit(f"  {yr}: n={len(d)}  median={d.gap_ratio.median():.3f}  "
             f"p10={d.gap_ratio.quantile(.10):.3f}  p90={d.gap_ratio.quantile(.90):.3f}  "
             f"share of LAs metered<modelled: {(d.gap_ratio < 1).mean():.3f}")

    d24 = la[(la.Year == 2024) & la.gap_ratio.notna()].copy()
    emit(f"\n[1c] 2024 cross-section: n={len(d24)} LAs; "
         f"min gap {d24.gap_ratio.min():.3f} ({d24.loc[d24.gap_ratio.idxmin(), 'la_nm']}), "
         f"max gap {d24.gap_ratio.max():.3f} ({d24.loc[d24.gap_ratio.idxmax(), 'la_nm']})")
    emit(f"     EPC modelled intensity, mean of LAs: "
         f"{d24.epc_mean_kwh_m2_recent.mean():.1f} kWh/m2/yr; "
         f"metered intensity (per EPC mean floor area): "
         f"{d24.metered_kwh_per_m2.mean():.1f} kWh/m2/yr")

    # correlation between modelled and metered levels across LAs
    from scipy.stats import spearmanr
    for yr in [2019, 2024]:
        d = la[(la.Year == yr) & la.gap_ratio.notna()]
        r = np.corrcoef(d.epc_modelled_kwh_per_dwelling_recent, d.metered_kwh_per_hh)[0, 1]
        rho = spearmanr(d.epc_modelled_kwh_per_dwelling_recent, d.metered_kwh_per_hh).statistic
        ri = np.corrcoef(d.epc_mean_kwh_m2_recent, d.metered_kwh_per_m2)[0, 1]
        rhoi = spearmanr(d.epc_mean_kwh_m2_recent, d.metered_kwh_per_m2).statistic
        emit(f"     corr(modelled, metered) across LAs, {yr}: per-dwelling r={r:.3f} "
             f"(Spearman {rho:.3f}); intensity kWh/m2 r={ri:.3f} (Spearman {rhoi:.3f})")

    # 2019 gap against the contemporaneous pre-crisis EPC window (2015Q1-2019Q4)
    d19 = la[(la.Year == 2019) & la.epc_modelled_kwh_per_dwelling_pre.notna()]
    gap19pre = d19.metered_kwh_per_hh / d19.epc_modelled_kwh_per_dwelling_pre
    met19 = (d19.elec_kwh + d19.gas_kwh.fillna(0)).sum() / d19.elec_meters.sum()
    mod19 = np.average(d19.epc_modelled_kwh_per_dwelling_pre, weights=d19.elec_meters)
    emit(f"     2019 vs pre-crisis EPC window (2015Q1-2019Q4 lodgements): national ratio "
         f"{met19/mod19:.3f}; LA median {gap19pre.median():.3f}; "
         f"share metered<modelled {(gap19pre < 1).mean():.3f}")

    # robustness: off-gas areas use unmetered oil/LPG invisible to meter data
    emit("\n[1d] Robustness to off-gas mismeasurement (unmetered oil/LPG):")
    for thr in [0.0, 0.7, 0.85]:
        d = d24[d24.gas_share_meters >= thr]
        emit(f"     LAs with gas meters >= {thr:.0%} of electricity meters: n={len(d)}, "
             f"median gap {d.gap_ratio.median():.3f}, p10 {d.gap_ratio.quantile(.1):.3f}, "
             f"p90 {d.gap_ratio.quantile(.9):.3f}")
    e = lsoa[(lsoa.Year == 2024) & lsoa.imd_decile.notna() & lsoa.on_gas].copy()
    lam0 = la[la.Year == 2024].set_index("la_cd")["epc_modelled_kwh_per_dwelling_recent"]
    e["gap"] = e.metered_kwh_per_hh / e.la_cd.map(lam0)
    g = (e[e.gap.notna()].groupby("imd_decile")
         .apply(lambda d: np.average(d.gap, weights=d.elec_meters), include_groups=False))
    emit(f"     on-gas LSOAs only, 2024 decile gradient: D1={g[1]:.3f} D10={g[10]:.3f} "
         f"(D1/D10={g[1]/g[10]:.3f})")

    # ---------------------------------------------- 1e. scope & denominator
    # (post-audit corrections #1 and #2: the SAP scope wedge makes the headline
    # CONSERVATIVE, and the meter denominator deflates it; both quantified here)
    emit("\n[1e] Scope and denominator sensitivity (audit corrections #1, #2):")
    emit("  EPC 'energy consumption current' covers SAP scope only (space heating +")
    emit("  hot water + lighting, standard occupancy); metered gas+electricity also")
    emit("  covers appliances + cooking. The wedge inflates METERED, so the headline")
    emit("  ratio OVERSTATES how much of the label is realized: scope cannot explain")
    emit("  the gap - it deepens it. Like-for-like (metered restricted to SAP scope")
    emit("  using ECUK Table U3 end-use shares, UK, all fuels):")
    u3 = pd.read_excel(RAW / "ECUK_2025_End_Use_tables.xlsx", sheet_name="Table U3",
                       skiprows=4)
    u3 = u3[pd.to_numeric(u3["Year"], errors="coerce").notna()]
    u3cols = {c: c.split("\n")[0].strip() for c in u3.columns}
    u3 = u3.rename(columns=u3cols)
    for yr in [2019, 2022, 2023, 2024]:
        r = u3[u3.Year == yr].iloc[0]
        tot = float(r["Total - domestic"])
        appcook = float(r["Total - appliances"]) + float(r["Total - cooking"])
        sap_share = 1 - appcook / tot
        d = la[(la.Year == yr) & la.gap_ratio.notna()]
        met = (d.elec_kwh + d.gas_kwh.fillna(0)).sum() / d.elec_meters.sum()
        mod = np.average(d.epc_modelled_kwh_per_dwelling_recent, weights=d.elec_meters)
        emit(f"    {yr}: appliances+cooking = {appcook/tot:.1%} of domestic end-use (ECUK U3)"
             f" -> SAP-scope metered {met*sap_share:,.0f} kWh/hh -> like-for-like ratio "
             f"{met*sap_share/mod:.3f} (headline {met/mod:.3f})")
    # denominator: electricity meters vs Census 2021 households
    d = la[(la.Year == 2024) & la.gap_ratio.notna() & la.census_households.notna()]
    meters = d.elec_meters.sum()
    cens = d.census_households.sum()
    met_c = (d.elec_kwh + d.gas_kwh.fillna(0)).sum() / cens
    mod = np.average(d.epc_modelled_kwh_per_dwelling_recent, weights=d.elec_meters)
    emit(f"  Denominator: 2024 electricity meters {meters:,.0f} vs Census 2021 households "
         f"{cens:,.0f} (meters {meters/cens - 1:+.1%}); on a Census-household basis the "
         f"2024 national ratio is {met_c/mod:.3f} (headline {met_c*cens/meters/mod:.3f}).")
    emit("  Pattern claims (cross-LA r, 100% below the line, decile gradient) are")
    emit("  invariant to these level rescalings.")

    # --------------------------------------------------- 2. gap x deprivation
    emit("\n[2] PERFORMANCE GAP x IMD 2019 (England)")
    emit("  LSOA construction: gap_i = LSOA metered kWh/hh / its LA's EPC-modelled")
    emit("  kWh/dwelling (modelled only open at LA level); household-weighted.")
    lam = la[la.Year == 2024].set_index("la_cd")["epc_modelled_kwh_per_dwelling_recent"]
    for yr in [2019, 2024]:
        e = lsoa[(lsoa.Year == yr) & lsoa.imd_decile.notna()].copy()
        e["modelled"] = e.la_cd.map(lam)
        e = e[e.modelled.notna() & e.metered_kwh_per_hh.notna()]
        e["gap"] = e.metered_kwh_per_hh / e.modelled
        g = (e.groupby("imd_decile")
             .apply(lambda d: np.average(d.gap, weights=d.elec_meters), include_groups=False))
        emit(f"  {yr}: household-weighted mean gap by IMD decile (1=most deprived):")
        emit("    " + "  ".join(f"D{int(k)}:{v:.3f}" for k, v in g.items()))
        emit(f"    decile1/decile10 ratio: {g[1]/g[10]:.3f}")
        # metered consumption itself by decile
        m = (e.groupby("imd_decile")
             .apply(lambda d: np.average(d.metered_kwh_per_hh, weights=d.elec_meters),
                    include_groups=False))
        emit(f"    metered kWh/hh D1={m[1]:,.0f} D10={m[10]:,.0f} (D1/D10={m[1]/m[10]:.3f})")

    # LA-level regression of log gap on deprivation
    e24 = d24[d24.imd_score_popw.notna()].copy()
    X = sm.add_constant(zscore(e24.imd_score_popw))
    r_ols = sm.WLS(np.log(e24.gap_ratio), X, weights=e24.elec_meters).fit(cov_type="HC1")
    emit(f"\n  WLS (weights=households): log gap_ratio ~ z(IMD score), England LAs, 2024")
    emit(f"    n={int(r_ols.nobs)}  beta={r_ols.params.iloc[1]:.4f} "
         f"(HC1 se {r_ols.bse.iloc[1]:.4f}, p={r_ols.pvalues.iloc[1]:.2e}); "
         f"1 sd higher deprivation -> {100*(np.exp(r_ols.params.iloc[1])-1):.1f}% change in gap ratio")

    # label vs realized consumption by deprivation: do labels say deprived areas
    # are less efficient while meters say they use less?
    emit("\n[2b] The label-vs-meter inversion across deprivation (England LAs, 2024):")
    for v, lab in [("share_EFG_recent", "EPC share E-G (label: worse)"),
                   ("epc_mean_kwh_m2_recent", "EPC modelled kWh/m2/yr (label)"),
                   ("metered_kwh_per_hh", "metered kWh/hh (realized)"),
                   ("metered_kwh_per_m2", "metered kWh/m2 (realized)")]:
        X = sm.add_constant(zscore(e24.imd_score_popw))
        rr = sm.WLS(zscore(e24[v]), X, weights=e24.elec_meters).fit(cov_type="HC1")
        emit(f"    z({lab}) ~ z(IMD): beta={rr.params.iloc[1]:+.3f} "
             f"(se {rr.bse.iloc[1]:.3f}, p={rr.pvalues.iloc[1]:.2e})")

    # ------------------------------------------------ 3. distress regressions
    emit("\n[3] DISTRESS GRADIENTS: label vs metered (England LAs, cross-section)")
    emit("  Outcomes: fuel poverty rate 2024 (LILEE, %); MoJ possession claims 2025")
    emit("  per 1,000 households. All regressors z-scored; HC1 robust SEs;")
    emit("  weights = households (WLS). CAVEAT: LILEE fuel poverty embeds an")
    emit("  EPC-based efficiency component by construction (mechanical link to label).")

    reg = e24.copy()
    reg["z_label"] = zscore(reg.epc_mean_kwh_m2_recent)
    reg["z_labelEFG"] = zscore(reg.share_EFG_recent)
    reg["z_met"] = zscore(reg.metered_kwh_per_hh)
    reg["z_inc"] = zscore(reg.income_score_popw)

    outcomes = {
        "fuel poverty rate 2024 (%)": reg.fp_rate_la,
        "landlord claims 2025 /1000hh": reg.landlord_claims_2025_per1000,
        "mortgage claims 2025 /1000hh": reg.mortgage_claims_2025_per1000,
        "repossessions 2025 /1000hh": reg.repossessions_2025_per1000,
    }

    results_for_fig = {}
    for name, y in outcomes.items():
        ok = y.notna() & reg[["z_label", "z_met", "z_inc"]].notna().all(axis=1)
        d = reg[ok]
        yv = y[ok]
        emit(f"\n  --- {name} (n={ok.sum()}, mean={yv.mean():.2f}) ---")
        specs = {
            "label only": ["z_label", "z_inc"],
            "metered only": ["z_met", "z_inc"],
            "both": ["z_label", "z_met", "z_inc"],
        }
        row = {}
        for sname, xs in specs.items():
            X = sm.add_constant(d[xs])
            m = sm.WLS(yv, X, weights=d.elec_meters).fit(cov_type="HC1")
            coefs = "  ".join(
                f"{x}={m.params[x]:+.3f} (se {m.bse[x]:.3f}, p={m.pvalues[x]:.1e})"
                for x in xs)
            emit(f"    [{sname:12s}] {coefs}  R2={m.rsquared:.3f}")
            for x in xs:
                row[(sname, x)] = (m.params[x], m.bse[x])
        results_for_fig[name] = row
        b1 = row[("label only", "z_label")][0]
        b3 = row[("both", "z_label")][0]
        emit(f"    label coefficient: {b1:+.3f} alone -> {b3:+.3f} with metered "
             f"({'SURVIVES' if abs(b3) > 1.96 * row[('both','z_label')][1] else 'DOES NOT SURVIVE'} at 5%)")

    # robustness: label as share E-G instead of modelled intensity
    emit("\n[3b] Robustness: label measured as EPC share E-G")
    for name, y in outcomes.items():
        ok = y.notna() & reg[["z_labelEFG", "z_met", "z_inc"]].notna().all(axis=1)
        d = reg[ok]
        X = sm.add_constant(d[["z_labelEFG", "z_met", "z_inc"]])
        m = sm.WLS(y[ok], X, weights=d.elec_meters).fit(cov_type="HC1")
        emit(f"    {name}: z_labelEFG={m.params['z_labelEFG']:+.3f} "
             f"(se {m.bse['z_labelEFG']:.3f}, p={m.pvalues['z_labelEFG']:.1e}), "
             f"z_met={m.params['z_met']:+.3f} (se {m.bse['z_met']:.3f})  R2={m.rsquared:.3f}")

    # robustness: unweighted OLS
    emit("\n[3c] Robustness: unweighted OLS, 'both' spec, label=modelled intensity")
    for name, y in outcomes.items():
        ok = y.notna() & reg[["z_label", "z_met", "z_inc"]].notna().all(axis=1)
        d = reg[ok]
        X = sm.add_constant(d[["z_label", "z_met", "z_inc"]])
        m = sm.OLS(y[ok], X).fit(cov_type="HC1")
        emit(f"    {name}: z_label={m.params['z_label']:+.3f} (p={m.pvalues['z_label']:.1e}), "
             f"z_met={m.params['z_met']:+.3f} (p={m.pvalues['z_met']:.1e})")

    # tenure-exposure robustness on the possession results (audit correction #3)
    emit("\n[3e] Tenure-exposure robustness (Census 2021 TS054; audit correction #3)")
    emit("  The possession denominators above are ALL-TENURE households (electricity")
    emit("  meters); mortgage claims are not per mortgaged household. Two fixes:")
    emit("  (i) control for the mortgaged-household share; (ii) rebase the rate to")
    emit("  per 1,000 mortgaged (rented) households.")
    reg2 = reg[reg.share_mortgaged.notna()].copy()
    reg2["z_mort"] = zscore(reg2.share_mortgaged)
    reg2["z_rent"] = zscore(reg2.share_rented)

    def run(dep, xs, d, wcol="elec_meters", note=""):
        ok = d[dep].notna() & d[xs].notna().all(axis=1)
        dd = d[ok]
        m = sm.WLS(dd[dep], sm.add_constant(dd[xs]), weights=dd[wcol]).fit(cov_type="HC1")
        coefs = "  ".join(f"{x}={m.params[x]:+.3f} (se {m.bse[x]:.3f}, p={m.pvalues[x]:.1e})"
                          for x in xs)
        emit(f"    {note} n={int(m.nobs)}: {coefs}  R2={m.rsquared:.3f}")
        return m

    emit("  Mortgage claims 2025 per 1,000 all-tenure hh, + tenure control:")
    run("mortgage_claims_2025_per1000", ["z_label", "z_met", "z_inc", "z_mort"], reg2,
        note="[all-tenure + mort-share ctrl]")
    emit("  Mortgage claims 2025 per 1,000 MORTGAGED households (TS054 denominator):")
    run("mortgage_claims_2025_per1000mort", ["z_label", "z_met", "z_inc"], reg2,
        note="[per-mortgaged-hh        ]")
    run("mortgage_claims_2025_per1000mort", ["z_label", "z_met", "z_inc", "z_mort"], reg2,
        note="[per-mortgaged-hh + ctrl ]")
    emit("  Landlord claims 2025 per 1,000 all-tenure hh, + rented-share control:")
    run("landlord_claims_2025_per1000", ["z_label", "z_met", "z_inc", "z_rent"], reg2,
        note="[all-tenure + rent-share ctrl]")
    emit("  Landlord claims 2025 per 1,000 RENTED households (TS054 denominator):")
    run("landlord_claims_2025_per1000rent", ["z_label", "z_met", "z_inc"], reg2,
        note="[per-rented-hh           ]")

    # LSOA-level supplementary: fuel poverty on metered consumption
    emit("\n[3d] LSOA-level supplementary (England, 2024): fp_rate ~ z(metered kWh/hh)")
    e = lsoa[(lsoa.Year == 2024) & lsoa.fp_rate.notna() & lsoa.metered_kwh_per_hh.notna()
             & lsoa.income_score.notna()].copy()
    X = sm.add_constant(pd.DataFrame({
        "z_met": zscore(e.metered_kwh_per_hh), "z_inc": zscore(e.income_score)}))
    m = sm.WLS(e.fp_rate, X, weights=e.elec_meters).fit(cov_type="HC1")
    emit(f"    n={int(m.nobs):,}: z_met={m.params['z_met']:+.3f} (se {m.bse['z_met']:.3f}), "
         f"z_inc={m.params['z_inc']:+.3f}  R2={m.rsquared:.3f}")

    # persist coefficient table for Figure 3
    rows = []
    for name, row in results_for_fig.items():
        for (spec, x), (b, se) in row.items():
            rows.append({"outcome": name, "spec": spec, "var": x, "beta": b, "se": se})
    pd.DataFrame(rows).to_csv(PROC / "fig3_coefficients.csv", index=False)
    emit(f"\nwrote {PROC / 'fig3_coefficients.csv'}")

    (PROC / "analysis_output.txt").write_text("\n".join(out_lines) + "\n")
    emit(f"wrote {PROC / 'analysis_output.txt'}")


if __name__ == "__main__":
    main()
