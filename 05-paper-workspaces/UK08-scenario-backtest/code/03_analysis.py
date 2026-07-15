"""
UK-8 — step 3: core analysis.

Computes (all England & Wales, from Insolvency Service record-level data):
 1. Excess insolvencies in the energy-crisis window 2021Q3-2024Q4 vs the
    2019 quarterly baseline, by SIC section and by CBES Chart 4.4 sector.
 2. Rank correlation (Spearman) between realised sectoral excess
    insolvency and (i) CBES scenario-implied sectoral stress (Chart 4.4
    percentage-point impairment-rate changes; Late Action = disorderly
    transition, NGFS-calibrated) and (ii) ONS sectoral energy intensity.
 3. Difference-in-differences event framing: high- vs low-energy-intensity
    SIC sections, log insolvency counts, section and quarter fixed
    effects, post = 2021Q3 onwards, cluster-robust by section.
 4. Dating of the energy price shock from DESNZ QEP 3.4.1.

Robustness: excluding bulk-processed cases; alternative window
2022Q2-2024Q4 (fully outside the Corporate Insolvency and Governance Act
winding-up restrictions that expired 31 March 2022).

Outputs: data/processed/excess_by_section.csv, excess_by_cbes_sector.csv,
rank_correlations.csv, did_estimates.csv, shock_dating.csv (+ stdout log).
"""
import os

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
PROC = os.path.join(ROOT, "data", "processed")

CRISIS_Q = [f"{y}Q{q}" for y in range(2021, 2025) for q in range(1, 5)]
CRISIS_Q = [q for q in CRISIS_Q if q >= "2021Q3"]          # 2021Q3..2024Q4 (14)
ROBUST_Q = [q for q in CRISIS_Q if q >= "2022Q2"]          # 2022Q2..2024Q4 (11)
BASE_Q = ["2019Q1", "2019Q2", "2019Q3", "2019Q4"]

EXCLUDE_SECTIONS = {"T", "U", "V", "O"}  # tiny/na sections: households,
# extraterritorial, industry-not-captured, public administration


def excess_table(df, key, count_col, window):
    base = (df[df["quarter"].isin(BASE_Q)]
            .groupby(key)[count_col].sum() / len(BASE_Q))
    crisis = df[df["quarter"].isin(window)].groupby(key)[count_col].sum()
    out = pd.DataFrame({
        "baseline_2019_per_q": base,
        f"actual_{window[0]}_{window[-1]}": crisis,
    })
    out["expected"] = out["baseline_2019_per_q"] * len(window)
    out["excess"] = out[f"actual_{window[0]}_{window[-1]}"] - out["expected"]
    out["pct_excess"] = 100 * out["excess"] / out["expected"]
    return out


def spearman(x, y):
    rho, p = stats.spearmanr(x, y)
    return round(float(rho), 3), round(float(p), 4)


def main():
    sec = pd.read_csv(os.path.join(PROC, "insolvency_section_quarter.csv"))
    cbes_q = pd.read_csv(os.path.join(PROC, "insolvency_cbes_sector_quarter.csv"))
    chart = pd.read_csv(os.path.join(PROC, "cbes_chart44_sectoral.csv"))
    inten = pd.read_csv(os.path.join(PROC, "energy_intensity_section.csv"))
    qep = pd.read_csv(os.path.join(PROC, "qep_prices_quarterly.csv"))

    # ------------------------------------------------ 1. excess by section
    sec_a = sec[~sec["section"].isin(EXCLUDE_SECTIONS)]
    ex_sec = excess_table(sec_a, "section", "n_all", CRISIS_Q)
    ex_sec["pct_excess_ex_bulk"] = excess_table(
        sec_a, "section", "n_ex_bulk", CRISIS_Q)["pct_excess"]
    ex_sec["pct_excess_2022Q2on"] = excess_table(
        sec_a, "section", "n_all", ROBUST_Q)["pct_excess"]
    ex_sec = ex_sec.join(inten.set_index("section")[
        ["section_name", "intensity_2019_tj_per_gbp_m"]])
    ex_sec = ex_sec.sort_values("pct_excess", ascending=False).round(2)
    ex_sec.to_csv(os.path.join(PROC, "excess_by_section.csv"))
    print("=== Excess insolvencies by SIC section, 2021Q3-2024Q4 vs 2019 baseline ===")
    print(ex_sec.to_string())
    tot = ex_sec[["expected", "actual_2021Q3_2024Q4", "excess"]].sum()
    print(f"\nTOTAL (sections incl.): expected {tot['expected']:.0f}, "
          f"actual {tot['actual_2021Q3_2024Q4']:.0f}, "
          f"excess {tot['excess']:.0f} "
          f"({100*tot['excess']/tot['expected']:.1f}%)\n")

    # ----------------------------------------- 2a. CBES-sector level excess
    ex_cbes = excess_table(cbes_q[cbes_q["cbes_sector"] != "Unknown"],
                           "cbes_sector", "n_all", CRISIS_Q)
    ex_cbes["pct_excess_ex_bulk"] = excess_table(
        cbes_q[cbes_q["cbes_sector"] != "Unknown"],
        "cbes_sector", "n_ex_bulk", CRISIS_Q)["pct_excess"]
    ex_cbes["pct_excess_2022Q2on"] = excess_table(
        cbes_q[cbes_q["cbes_sector"] != "Unknown"],
        "cbes_sector", "n_all", ROBUST_Q)["pct_excess"]
    ex_cbes = ex_cbes.round(2)
    ex_cbes.to_csv(os.path.join(PROC, "excess_by_cbes_sector.csv"))
    print("=== Excess insolvencies by CBES Chart 4.4 sector ===")
    print(ex_cbes.to_string(), "\n")

    # ---------------------------------------------- 2b. rank correlations
    m = chart.merge(ex_cbes.reset_index(), on="cbes_sector")
    assert len(m) == 7
    rows = []
    for pred in ["late_action_pp", "early_action_pp", "no_additional_action_pp"]:
        for real in ["pct_excess", "pct_excess_ex_bulk", "pct_excess_2022Q2on"]:
            rho, p = spearman(m[pred], m[real])
            rows.append(["CBES " + pred, real, 7, rho, p])
    # energy intensity vs section excess
    es = ex_sec.dropna(subset=["intensity_2019_tj_per_gbp_m"])
    for real in ["pct_excess", "pct_excess_ex_bulk", "pct_excess_2022Q2on"]:
        rho, p = spearman(es["intensity_2019_tj_per_gbp_m"], es[real])
        rows.append(["ONS energy intensity 2019", real, len(es), rho, p])
    rc = pd.DataFrame(rows, columns=["predictor", "realised_measure",
                                     "n", "spearman_rho", "p_value"])
    rc.to_csv(os.path.join(PROC, "rank_correlations.csv"), index=False)
    print("=== Spearman rank correlations: realised excess vs predicted stress ===")
    print(rc.to_string(index=False), "\n")

    # Pearson on the headline pairing, for completeness
    pr, pp = stats.pearsonr(m["late_action_pp"], m["pct_excess"])
    print(f"Pearson r (Late Action pp vs pct_excess, n=7): "
          f"{pr:.3f} (p={pp:.3f})\n")

    # ------------------------------------------------------- 3. DiD event study
    med = inten.set_index("section")["intensity_2019_tj_per_gbp_m"]
    panel = sec_a.copy()
    panel["intensity"] = panel["section"].map(med)
    panel = panel.dropna(subset=["intensity"])
    terciles = panel.groupby("section")["intensity"].first().quantile([1/3, 2/3])
    hi_cut, lo_cut = terciles.iloc[1], terciles.iloc[0]
    panel["group"] = np.where(panel["intensity"] >= hi_cut, "high",
                              np.where(panel["intensity"] <= lo_cut, "low", "mid"))
    print("High-intensity sections:",
          sorted(panel.loc[panel.group == 'high', 'section'].unique()))
    print("Low-intensity sections:",
          sorted(panel.loc[panel.group == 'low', 'section'].unique()))
    dd = panel[panel["group"].isin(["high", "low"])].copy()
    dd = dd[(dd["quarter"] >= "2019Q1") & (dd["quarter"] <= "2024Q4")]
    dd["post"] = (dd["quarter"] >= "2021Q3").astype(int)
    dd["high"] = (dd["group"] == "high").astype(int)
    dd["logn"] = np.log(dd["n_all"] + 1)
    res = smf.ols("logn ~ high:post + C(section) + C(quarter)", data=dd).fit(
        cov_type="cluster", cov_kwds={"groups": dd["section"]})
    est = res.params["high:post"]
    se = res.bse["high:post"]
    pv = res.pvalues["high:post"]
    did_rows = [["high x post (log points)", est, se, pv, int(res.nobs)]]
    # robustness: ex-bulk counts
    dd["logn_xb"] = np.log(dd["n_ex_bulk"] + 1)
    res2 = smf.ols("logn_xb ~ high:post + C(section) + C(quarter)", data=dd).fit(
        cov_type="cluster", cov_kwds={"groups": dd["section"]})
    did_rows.append(["high x post, ex-bulk (log points)",
                     res2.params["high:post"], res2.bse["high:post"],
                     res2.pvalues["high:post"], int(res2.nobs)])
    did = pd.DataFrame(did_rows, columns=["spec", "coef", "se", "p", "nobs"]).round(4)
    did.to_csv(os.path.join(PROC, "did_estimates.csv"), index=False)
    print("\n=== DiD: high vs low energy-intensity sections, "
          "post=2021Q3+, section & quarter FE, SE clustered by section ===")
    print(did.to_string(index=False), "\n")

    # ------------------------------------------------------ 4. shock dating
    qep19 = qep[qep["quarter"].str.startswith("2019")]
    g19 = qep19["gas_avg_p_kwh"].mean()
    e19 = qep19["elec_avg_p_kwh"].mean()
    peak_g = qep.loc[qep["gas_avg_p_kwh"].idxmax()]
    peak_e = qep.loc[qep["elec_avg_p_kwh"].idxmax()]
    first_double = qep[(qep["quarter"] >= "2021Q1")
                       & (qep["gas_avg_p_kwh"] >= 2 * g19)]["quarter"].iloc[0]
    sd = pd.DataFrame([
        ["gas avg 2019 (p/kWh)", round(g19, 3)],
        ["elec avg 2019 (p/kWh)", round(e19, 3)],
        ["gas peak", f"{peak_g['quarter']}: {peak_g['gas_avg_p_kwh']:.3f} p/kWh"],
        ["elec peak", f"{peak_e['quarter']}: {peak_e['elec_avg_p_kwh']:.3f} p/kWh"],
        ["gas peak / 2019 avg", round(peak_g["gas_avg_p_kwh"] / g19, 2)],
        ["elec peak / 2019 avg", round(peak_e["elec_avg_p_kwh"] / e19, 2)],
        ["first quarter gas >= 2x 2019 avg", first_double],
    ], columns=["metric", "value"])
    sd.to_csv(os.path.join(PROC, "shock_dating.csv"), index=False)
    print("=== Energy price shock dating (DESNZ QEP 3.4.1, non-domestic, excl CCL) ===")
    print(sd.to_string(index=False))


if __name__ == "__main__":
    main()
