"""
UK-8 — step 4: figures (300 dpi PNG, colour-blind-safe Okabe-Ito palette).
Rev 2 (post-audit): all figures use the Insolvency Service's official
count definition (non-bulk, excl. Administration-to-CVL and Moratorium).

Figure_1: sectoral insolvency timeline (CBES climate-vulnerable sectors vs
          rest of economy) + non-domestic energy prices; crisis window shaded.
Figure_2: realised sectoral excess insolvency vs CBES Late Action
          scenario-implied sectoral stress (backtest scatter).
Figure_3: energy-intensity gradient across SIC sections.
Figure_4: Rev 4 — the bound on the claim. Spearman rho by baseline family:
          negative under every level-type baseline, positive under the
          sector-specific pre-trend counterfactuals (referee 2 MAJOR 1).
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
PROC = os.path.join(ROOT, "data", "processed")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

# Okabe-Ito
BLUE, ORANGE, GREEN, VERMIL, SKY, YELLOW, PURPLE = (
    "#0072B2", "#E69F00", "#009E73", "#D55E00", "#56B4E9", "#F0E442", "#CC79A7")
GREY = "#666666"

plt.rcParams.update({"font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 300})

CRISIS_START, CRISIS_END = "2021Q3", "2024Q4"


def qpos(qlabels, q):
    return list(qlabels).index(q)


def shade(ax, qlabels):
    ax.axvspan(qpos(qlabels, CRISIS_START) - 0.5,
               qpos(qlabels, CRISIS_END) + 0.5,
               color=GREY, alpha=0.15, zorder=0)


# ------------------------------------------------------------------ Figure 1
def figure_1():
    cb = pd.read_csv(os.path.join(PROC, "insolvency_cbes_sector_quarter.csv"))
    cb = cb[cb["quarter"] <= "2025Q4"]
    vuln = (cb[~cb["cbes_sector"].isin(["Rest of economy", "Unknown"])]
            .groupby("quarter")["n_official"].sum())
    rest = (cb[cb["cbes_sector"] == "Rest of economy"]
            .groupby("quarter")["n_official"].sum())
    qlab = vuln.index.tolist()

    def index100(s):
        return 100 * s / s.loc["2019Q1":"2019Q4"].mean()

    qep = pd.read_csv(os.path.join(PROC, "qep_prices_quarterly.csv"))
    qep = qep[(qep["quarter"] >= qlab[0]) & (qep["quarter"] <= qlab[-1])]
    qep = qep.set_index("quarter").reindex(qlab)

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(7.0, 5.6), sharex=True,
        gridspec_kw={"height_ratios": [3, 2], "hspace": 0.12})

    x = np.arange(len(qlab))
    ax1.plot(x, index100(vuln), color=VERMIL, lw=1.8,
             label="CBES climate-vulnerable sectors (7 sectors, Chart 4.4)")
    ax1.plot(x, index100(rest), color=BLUE, lw=1.8, label="Rest of economy")
    ax1.axhline(100, color=GREY, lw=0.8, ls=":")
    shade(ax1, qlab)
    ax1.set_ylabel("Company insolvencies, official definition\n"
                   "(index, 2019 quarterly avg = 100)")
    ax1.legend(frameon=False, loc="upper left", fontsize=8)
    ylo, yhi = ax1.get_ylim()
    ax1.annotate("energy-crisis window\n2021Q3–2024Q4",
                 xy=(qpos(qlab, "2023Q3"), ylo + 4),
                 fontsize=7.5, color=GREY, ha="center")
    ax1.annotate("CIGA insolvency\nrestrictions\nJun 2020–Mar 2022",
                 xy=(qpos(qlab, "2020Q2"), 118), fontsize=7, color=GREY,
                 ha="center")

    ax2.plot(x, qep["gas_avg_p_kwh"], color=GREEN, lw=1.8,
             label="Gas, non-domestic average")
    ax2.plot(x, qep["elec_avg_p_kwh"], color=PURPLE, lw=1.8,
             label="Electricity, non-domestic average")
    shade(ax2, qlab)
    ax2.set_ylabel("Price (pence per kWh,\nexcl. CCL)")
    ax2.legend(frameon=False, loc="upper left", fontsize=8)
    step = 4
    ax2.set_xticks(x[::step])
    ax2.set_xticklabels(qlab[::step], rotation=45, ha="right", fontsize=7.5)
    ax2.set_xlabel("Quarter")

    fig.align_ylabels()
    fig.savefig(os.path.join(FIG, "Figure_1_timeline.png"), dpi=300,
                bbox_inches="tight")
    plt.close(fig)
    print("Figure_1_timeline.png written")


# ------------------------------------------------------------------ Figure 2
SHORT = {
    "Manufacturing (coke and petrol)": "Manuf. (coke & petrol)",
    "Gas, steam, electricity and AC supply": "Gas, steam, electricity",
    "Petrol and gas extraction, mining and quarrying": "Oil & gas extr., mining",
    "Manufacturing (other)": "Manuf. (other)",
    "Manufacturing (food)": "Manuf. (food)",
    "Crop and animal production": "Crop & animal prod.",
    "Forestry and fishing": "Forestry & fishing",
}


# The chart's three printed risk-channel classes (recovered from the raster by
# code/v2/v2_chart_classes.py; dashed dividers on the chart itself). Marking
# them is required: the pooled statistic crosses this printed structure, and
# within every class the projected ordering matches the realised ordering
# exactly at this specification (manuscript section 6.2).
CLASS_OF = {
    "Manufacturing (coke and petrol)": "Transition-vulnerable",
    "Gas, steam, electricity and AC supply": "Transition-vulnerable",
    "Petrol and gas extraction, mining and quarrying": "Transition & physical",
    "Manufacturing (other)": "Transition & physical",
    "Manufacturing (food)": "Physical-vulnerable",
    "Crop and animal production": "Physical-vulnerable",
    "Forestry and fishing": "Physical-vulnerable",
}


def exact_perm_p(x, y):
    """Exact two-sided permutation p for Spearman rho (full enumeration,
    permutations attaining the observed value counted in the tail)."""
    from itertools import permutations
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    rho_obs = stats.spearmanr(x, y).statistic
    n = len(x)
    cnt = tot = 0
    for perm in permutations(range(n)):
        r = stats.spearmanr(x, y[list(perm)]).statistic
        tot += 1
        if abs(r) >= abs(rho_obs) - 1e-9:
            cnt += 1
    return rho_obs, cnt / tot


def figure_2():
    chart = pd.read_csv(os.path.join(PROC, "cbes_chart44_sectoral.csv"))
    ex = pd.read_csv(os.path.join(PROC, "excess_by_cbes_sector.csv"))
    m = chart.merge(ex, on="cbes_sector")
    rest = ex.loc[ex["cbes_sector"] == "Rest of economy", "pct_excess"].iloc[0]
    rho, p_exact = exact_perm_p(m["late_action_pp"], m["pct_excess"])

    class_colour = {"Transition-vulnerable": BLUE,
                    "Transition & physical": PURPLE,
                    "Physical-vulnerable": VERMIL}
    m["cls"] = m["cbes_sector"].map(CLASS_OF)
    # within-class orderings, computed (not asserted): all three are +1 here
    within = []
    for cname, g in m.groupby("cls"):
        within.append(stats.spearmanr(g["late_action_pp"],
                                      g["pct_excess"]).statistic)

    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    ax.axhline(rest, color=GREY, lw=1.0, ls="--")
    ax.annotate(f"rest of economy: +{rest:.0f}%", xy=(20, rest - 4),
                color=GREY, fontsize=8)
    for cname, colour in class_colour.items():
        g = m[m["cls"] == cname].sort_values("late_action_pp")
        ax.plot(g["late_action_pp"], g["pct_excess"], color=colour, lw=1.0,
                alpha=0.6, zorder=2)
        ax.scatter(g["late_action_pp"], g["pct_excess"], s=55, color=colour,
                   zorder=3, edgecolor="black", linewidth=0.4, label=cname)
    offsets = {"Manuf. (coke & petrol)": (0, 8, "center"),
               "Manuf. (food)": (10, -2, "left"),
               "Crop & animal prod.": (0, 8, "center"),
               "Forestry & fishing": (8, 6, "left"),
               "Gas, steam, electricity": (0, 8, "center"),
               "Oil & gas extr., mining": (-8, 10, "right"),
               "Manuf. (other)": (-8, -4, "right")}
    for _, r in m.iterrows():
        lbl = SHORT[r["cbes_sector"]]
        dx, dy, ha = offsets.get(lbl, (0, 8, "center"))
        ax.annotate(lbl, (r["late_action_pp"], r["pct_excess"]),
                    textcoords="offset points", xytext=(dx, dy),
                    ha=ha, fontsize=7.5)
    ax.set_xlabel("CBES Late Action scenario: projected change in cumulative\n"
                  "30-year bank impairment rate (percentage points, Chart 4.4)")
    ax.set_ylabel("Realised excess company insolvencies (official definition),\n"
                  "2021Q3-2024Q4 vs 2019 baseline (%)")
    ax.annotate(f"pooled Spearman ρ = {rho:.2f} (n = 7, exact p = {p_exact:.2f})\n"
                f"within each printed class: ρ = {min(within):+.2f}",
                xy=(0.97, 0.97), xycoords="axes fraction", ha="right",
                va="top", fontsize=8.5)
    ax.legend(frameon=False, loc="upper right", fontsize=7.5,
              bbox_to_anchor=(0.98, 0.72),
              title="risk-channel class (as printed on Chart 4.4)",
              title_fontsize=7.5)
    fig.savefig(os.path.join(FIG, "Figure_2_backtest_scatter.png"), dpi=300,
                bbox_inches="tight")
    plt.close(fig)
    print("Figure_2_backtest_scatter.png written "
          f"(pooled rho {rho:.3f}, exact p {p_exact:.3f}, "
          f"within-class {[f'{w:+.2f}' for w in within]})")


# ------------------------------------------------------------------ Figure 3
def figure_3():
    ex = pd.read_csv(os.path.join(PROC, "excess_by_section.csv"))
    ex = ex.dropna(subset=["intensity_2019_tj_per_gbp_m"])
    x = np.log10(ex["intensity_2019_tj_per_gbp_m"])
    y = ex["pct_excess"]
    rho, p = stats.spearmanr(ex["intensity_2019_tj_per_gbp_m"], y)
    b, a = np.polyfit(x, y, 1)

    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    ax.scatter(ex["intensity_2019_tj_per_gbp_m"], y, s=50, color=GREEN,
               zorder=3, edgecolor="black", linewidth=0.4)
    xs = np.linspace(x.min(), x.max(), 100)
    ax.plot(10**xs, a + b*xs, color=GREY, lw=1.2, ls="--",
            label=f"OLS on log10(intensity): slope {b:.1f} pp per decade")
    for _, r in ex.iterrows():
        ax.annotate(r["section"],
                    (r["intensity_2019_tj_per_gbp_m"], r["pct_excess"]),
                    textcoords="offset points", xytext=(0, 7), ha="center",
                    fontsize=8)
    ax.set_xscale("log")
    ax.set_xlabel("Energy intensity, 2019\n"
                  "(TJ per £ million GVA, reallocated to final consumer; log scale)")
    ax.set_ylabel("Realised excess company insolvencies (official definition),\n"
                  "2021Q3–2024Q4 vs 2019 baseline (%)")
    ax.annotate(f"Spearman ρ = {rho:.2f} (n = {len(ex)}, p = {p:.2f})",
                xy=(0.97, 0.96), xycoords="axes fraction", ha="right",
                fontsize=9, fontweight="bold")
    ax.legend(frameon=False, fontsize=8, loc="lower left")
    fig.savefig(os.path.join(FIG, "Figure_3_intensity_gradient.png"), dpi=300,
                bbox_inches="tight")
    plt.close(fig)
    print("Figure_3_intensity_gradient.png written")


# ------------------------------------------------------------------ Figure 4
SHORT_BASELINE = {
    "flat 2019 (headline)": "Flat 2019\n(headline)",
    "sector 2019 seasonal-matched": "2019\nseasonal-matched",
    "sector 2018-19 average": "2018–19\naverage",
    "sector 2017-19 average": "2017–19\naverage",
    "sector linear trend 2016-19 (degenerate dropped)":
        "Linear trend\n(degenerate dropped, n=6)",
    "sector linear trend 2016-19 (degenerate = max excess)":
        "Linear trend\n(degenerate = max excess)",
    "sector Poisson log-linear trend 2016-19":
        "Poisson log-linear\ntrend",
}


def figure_4():
    """The bound on the claim: rho by baseline family."""
    f = pd.read_csv(os.path.join(PROC, "redteam_baseline_family_rho.csv"))
    f["label"] = f["baseline"].map(SHORT_BASELINE)
    f = f.sort_values(["family", "spearman_rho"], ascending=[True, True])

    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    y = np.arange(len(f))
    colors = [BLUE if fam == "level" else VERMIL for fam in f["family"]]
    ax.barh(y, f["spearman_rho"], color=colors, edgecolor="black", linewidth=0.4)
    ax.axvline(0, color="black", lw=1.0)
    ax.set_yticks(y)
    ax.set_yticklabels(f["label"], fontsize=7.5)
    ax.set_xlabel("Spearman ρ: CBES Late Action ranking vs realised sectoral "
                  "excess insolvency")
    ax.set_xlim(-0.85, 0.42)
    for yi, v in zip(y, f["spearman_rho"]):
        ax.annotate(f"{v:+.2f}", (v, yi), xytext=(6 if v > 0 else -6, 0),
                    textcoords="offset points", va="center",
                    ha="left" if v > 0 else "right", fontsize=8)
    handles = [plt.Rectangle((0, 0), 1, 1, color=BLUE, ec="black", lw=0.4),
               plt.Rectangle((0, 0), 1, 1, color=VERMIL, ec="black", lw=0.4)]
    ax.legend(handles, ["Level-type baseline (vs pre-pandemic levels)",
                        "Sector-specific pre-trend counterfactual"],
              frameon=False, fontsize=8, loc="upper left",
              bbox_to_anchor=(0.0, 1.02))
    ax.annotate("no variant is significant at n = 7\n"
                "(exact null P(ρ ≤ −0.32) = 0.25)",
                xy=(0.02, 0.70), xycoords="axes fraction", fontsize=7.5,
                color=GREY)
    fig.savefig(os.path.join(FIG, "Figure_4_baseline_family_rho.png"), dpi=300,
                bbox_inches="tight")
    plt.close(fig)
    print("Figure_4_baseline_family_rho.png written")


if __name__ == "__main__":
    figure_1()
    figure_2()
    figure_3()
    figure_4()
