"""
UK-8 — step 3: core analysis. Rev 2 (post-audit corrections, 2026-07-15).

Headline count definition is the Insolvency Service's recommended one
(record_level/README.txt): non-bulk, excluding 'Administration to CVL'
and 'Moratorium' ("official"). The broader all-records definition
("broad") is dual-reported as a robustness variant.

Computes (England & Wales):
 1. Excess insolvencies 2021Q3-2024Q4 vs 2019 baseline, by SIC section
    and CBES Chart 4.4 sector, official + broad definitions.
 2. Spearman rank correlations between realised sectoral excess and
    (i) CBES Chart 4.4 scenario stress (Late Action = NGFS Delayed
    Transition as operationalised by the Bank) and (ii) ONS energy
    intensity — across definition/window/composition variants.
 3. Baseline sensitivity of the aggregate excess: flat 2019,
    seasonal-matched 2019, 2017-19 average, linear 2016-19 pre-trend.
 4. DiD high- vs low-energy-intensity sections (official headline).
 5. Energy price shock dating (DESNZ QEP 3.4.1).

Outputs: data/processed/excess_by_section.csv, excess_by_cbes_sector.csv,
rank_correlations.csv, baseline_sensitivity.csv, did_estimates.csv,
shock_dating.csv (+ stdout log).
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
        "actual": crisis,
    })
    out["expected"] = out["baseline_2019_per_q"] * len(window)
    out["excess"] = out["actual"] - out["expected"]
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
    ex_sec = excess_table(sec_a, "section", "n_official", CRISIS_Q)
    ex_sec["pct_excess_2022Q2on"] = excess_table(
        sec_a, "section", "n_official", ROBUST_Q)["pct_excess"]
    ex_sec["pct_excess_broad"] = excess_table(
        sec_a, "section", "n_all", CRISIS_Q)["pct_excess"]
    ex_sec["pct_excess_broad_2022Q2on"] = excess_table(
        sec_a, "section", "n_all", ROBUST_Q)["pct_excess"]
    ex_sec = ex_sec.join(inten.set_index("section")[
        ["section_name", "intensity_2019_tj_per_gbp_m"]])
    ex_sec = ex_sec.sort_values("pct_excess", ascending=False).round(2)
    ex_sec.to_csv(os.path.join(PROC, "excess_by_section.csv"))
    print("=== Excess insolvencies by SIC section, 2021Q3-2024Q4 vs 2019 "
          "baseline (OFFICIAL definition; broad as variant) ===")
    print(ex_sec.to_string())
    for defn, col in [("official", "n_official"), ("broad", "n_all")]:
        t = excess_table(sec_a, "section", col, CRISIS_Q)[
            ["expected", "actual", "excess"]].sum()
        print(f"TOTAL 18 analysed sections ({defn}): expected {t['expected']:.0f}, "
              f"actual {t['actual']:.0f}, excess {t['excess']:+.0f} "
              f"({100*t['excess']/t['expected']:+.1f}%)")
    # Rev 4 (referee 2 MAJOR 3): the filtered total is not the E&W total.
    for defn, col in [("official", "n_official"), ("broad", "n_all")]:
        t = excess_table(sec, "section", col, CRISIS_Q)[
            ["expected", "actual", "excess"]].sum()
        print(f"MEMO  all 22 sections  ({defn}): expected {t['expected']:.0f}, "
              f"actual {t['actual']:.0f} <- this, not the 18-section figure, "
              f"is the E&W total")
    otu = excess_table(sec[sec["section"].isin(["O", "T", "U"])], "section",
                       "n_official", CRISIS_Q)[["expected", "actual"]].sum()
    print(f"MEMO  sections O/T/U (official): expected {otu['expected']:.0f}, "
          f"actual {otu['actual']:.0f} <- the Table 3 vs Table A1 gap")
    print()

    # ----------------------------------------- 2a. CBES-sector level excess
    # Rev 4: 'Excluded section' (O/T/U) and 'Unknown' (V) are dropped so this
    # table reconciles exactly with the 18-section aggregate above.
    cb = cbes_q[~cbes_q["cbes_sector"].isin(["Unknown", "Excluded section"])]
    ex_cbes = excess_table(cb, "cbes_sector", "n_official", CRISIS_Q)
    ex_cbes["pct_excess_2022Q2on"] = excess_table(
        cb, "cbes_sector", "n_official", ROBUST_Q)["pct_excess"]
    ex_cbes["pct_excess_broad"] = excess_table(
        cb, "cbes_sector", "n_all", CRISIS_Q)["pct_excess"]
    ex_cbes["pct_excess_broad_2022Q2on"] = excess_table(
        cb, "cbes_sector", "n_all", ROBUST_Q)["pct_excess"]
    ex_cbes["pct_excess_cvl_only"] = excess_table(
        cb, "cbes_sector", "n_cvl", CRISIS_Q)["pct_excess"]
    # compulsory-only over the post-CIGA recovery window (petitions resume
    # from 2022Q2; 2023Q1-2024Q4 is the settled window)
    comp_win = [q for q in CRISIS_Q if q >= "2023Q1"]
    ex_cbes["pct_excess_comp_2023on"] = excess_table(
        cb, "cbes_sector", "n_compulsory", comp_win)["pct_excess"]
    # Rev 4 (referee 1 M3): the administration margin — where secured bank
    # creditors actually appear, and the margin closest to CBES's object.
    ex_cbes["pct_excess_admin"] = excess_table(
        cb, "cbes_sector", "n_admin", CRISIS_Q)["pct_excess"]
    ex_cbes = ex_cbes.round(2)
    ex_cbes.to_csv(os.path.join(PROC, "excess_by_cbes_sector.csv"))
    print("=== Excess insolvencies by CBES Chart 4.4 sector (official headline) ===")
    print(ex_cbes.to_string(), "\n")

    # ---------------------------------------------- 2b. rank correlations
    m = chart.merge(ex_cbes.reset_index(), on="cbes_sector")
    assert len(m) == 7
    variants = [
        ("official, 2021Q3-2024Q4 [HEADLINE]", "pct_excess"),
        ("official, 2022Q2-2024Q4 (post-CIGA)", "pct_excess_2022Q2on"),
        ("broad def, 2021Q3-2024Q4", "pct_excess_broad"),
        ("broad def, 2022Q2-2024Q4", "pct_excess_broad_2022Q2on"),
        ("official CVL-only, 2021Q3-2024Q4", "pct_excess_cvl_only"),
        ("official compulsory-only, 2023Q1-2024Q4", "pct_excess_comp_2023on"),
        ("official administration-only, 2021Q3-2024Q4", "pct_excess_admin"),
    ]
    rows = []
    for pred in ["late_action_pp", "early_action_pp", "no_additional_action_pp"]:
        for vname, col in variants:
            mm = m.replace([np.inf, -np.inf], np.nan).dropna(subset=[col])
            rho, p = spearman(mm[pred], mm[col])
            rows.append(["CBES " + pred, vname, len(mm), rho, p])
    es = ex_sec.dropna(subset=["intensity_2019_tj_per_gbp_m"])
    for vname, col in [("official, 2021Q3-2024Q4 [HEADLINE]", "pct_excess"),
                       ("official, 2022Q2-2024Q4 (post-CIGA)", "pct_excess_2022Q2on"),
                       ("broad def, 2021Q3-2024Q4", "pct_excess_broad")]:
        rho, p = spearman(es["intensity_2019_tj_per_gbp_m"], es[col])
        rows.append(["ONS energy intensity 2019", vname, len(es), rho, p])
    rc = pd.DataFrame(rows, columns=["predictor", "variant", "n",
                                     "spearman_rho", "p_value"])
    rc.to_csv(os.path.join(PROC, "rank_correlations.csv"), index=False)
    print("=== Spearman rank correlations: realised excess vs predicted stress ===")
    print(rc.to_string(index=False), "\n")
    la = rc[rc["predictor"] == "CBES late_action_pp"]
    print(f"Late Action rho range across variants: "
          f"{la['spearman_rho'].min():.3f} to {la['spearman_rho'].max():.3f}\n")
    pr, pp = stats.pearsonr(m["late_action_pp"], m["pct_excess"])
    print(f"Pearson r (Late Action pp vs official pct_excess, n=7): "
          f"{pr:.3f} (p={pp:.3f})\n")

    # -------------------------------------- 3. baseline sensitivity (aggregate)
    print("=== Baseline sensitivity: aggregate E&W excess 2021Q3-2024Q4 ===")
    bs_rows = []
    for defn, col in [("official", "n_official"), ("broad", "n_all")]:
        tot = sec_a.groupby("quarter")[col].sum().sort_index()
        actual = tot.loc[CRISIS_Q].sum()
        # (a) flat 2019
        exp_flat = tot.loc[BASE_Q].mean() * len(CRISIS_Q)
        # (b) seasonal-matched 2019 (same quarter-of-year)
        q19 = {q[-2:]: tot.loc[q] for q in BASE_Q}
        exp_seas = sum(q19[q[-2:]] for q in CRISIS_Q)
        # (c) 2017-19 average
        pre3 = [f"{y}Q{q}" for y in (2017, 2018, 2019) for q in (1, 2, 3, 4)]
        exp_avg3 = tot.loc[pre3].mean() * len(CRISIS_Q)
        # (d) linear trend fitted on 2016Q1-2019Q4, extrapolated
        pre = tot.loc["2016Q1":"2019Q4"]
        xs = np.arange(len(pre))
        b, a = np.polyfit(xs, pre.values, 1)
        all_q = tot.index.tolist()
        exp_trend = sum(a + b * all_q.index(q) for q in CRISIS_Q)
        for bname, exp in [("flat 2019 [HEADLINE]", exp_flat),
                           ("2019 seasonal-matched", exp_seas),
                           ("2017-19 average", exp_avg3),
                           ("linear pre-trend 2016-19", exp_trend)]:
            bs_rows.append([defn, bname, round(exp), int(actual),
                            round(actual - exp),
                            round(100 * (actual - exp) / exp, 1)])
    bs = pd.DataFrame(bs_rows, columns=["definition", "baseline", "expected",
                                        "actual", "excess", "pct_excess"])
    bs.to_csv(os.path.join(PROC, "baseline_sensitivity.csv"), index=False)
    print(bs.to_string(index=False), "\n")

    # ------------------------------------------------------- 4. DiD event study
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
    did_rows = []
    for spec, col in [("high x post, official (log points)", "n_official"),
                      ("high x post, broad def (log points)", "n_all")]:
        dd["logn"] = np.log(dd[col] + 1)
        res = smf.ols("logn ~ high:post + C(section) + C(quarter)", data=dd).fit(
            cov_type="cluster", cov_kwds={"groups": dd["section"]})
        did_rows.append([spec, res.params["high:post"], res.bse["high:post"],
                         res.pvalues["high:post"], int(res.nobs)])
    did = pd.DataFrame(did_rows, columns=["spec", "coef", "se", "p", "nobs"]).round(4)
    did.to_csv(os.path.join(PROC, "did_estimates.csv"), index=False)
    print("\n=== DiD: high vs low energy-intensity sections, post=2021Q3+, "
          "section & quarter FE, SE clustered by section (12 clusters — "
          "inference indicative only) ===")
    print(did.to_string(index=False), "\n")

    # ------------------------------------------------------ 5. shock dating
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

    # ------------------------------------------- 6. missing-industry shares
    tot_off = sec["n_official"].sum()
    v_off = sec.loc[sec.section == "V", "n_official"].sum()
    win = sec[sec["quarter"].isin(CRISIS_Q)]
    v_win = win.loc[win.section == "V", "n_official"].sum()
    tot_all = sec["n_all"].sum()
    v_all = sec.loc[sec.section == "V", "n_all"].sum()
    print(f"\nMissing-industry (section V) share: "
          f"{100*v_off/tot_off:.2f}% official / {100*v_all/tot_all:.2f}% broad "
          f"(full panel); {100*v_win/win['n_official'].sum():.2f}% official "
          f"within 2021Q3-2024Q4")


if __name__ == "__main__":
    main()
