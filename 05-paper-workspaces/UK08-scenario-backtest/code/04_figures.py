"""
UK-8 — step 4: figures (300 dpi PNG, colour-blind-safe Okabe-Ito palette).
Rev 2 (post-audit): all figures use the Insolvency Service's official
count definition (non-bulk, excl. Administration-to-CVL and Moratorium).

Figure_1: sectoral insolvency timeline (CBES climate-vulnerable sectors vs
          rest of economy) + non-domestic energy prices; crisis window shaded.
Figure_2: realised sectoral excess insolvency vs CBES Late Action
          scenario-implied sectoral stress (backtest scatter).
Figure_3: energy-intensity gradient across SIC sections.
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


def figure_2():
    chart = pd.read_csv(os.path.join(PROC, "cbes_chart44_sectoral.csv"))
    ex = pd.read_csv(os.path.join(PROC, "excess_by_cbes_sector.csv"))
    m = chart.merge(ex, on="cbes_sector")
    rest = ex.loc[ex["cbes_sector"] == "Rest of economy", "pct_excess"].iloc[0]
    rho, p = stats.spearmanr(m["late_action_pp"], m["pct_excess"])

    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    ax.axhline(rest, color=BLUE, lw=1.0, ls="--")
    ax.annotate(f"rest of economy: +{rest:.0f}%", xy=(20, rest - 4),
                color=BLUE, fontsize=8)
    ax.scatter(m["late_action_pp"], m["pct_excess"], s=55, color=VERMIL,
               zorder=3, edgecolor="black", linewidth=0.4)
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
                  "2021Q3–2024Q4 vs 2019 baseline (%)")
    ax.annotate(f"Spearman ρ = {rho:.2f} (n = 7, p = {p:.2f})",
                xy=(0.97, 0.96), xycoords="axes fraction", ha="right",
                fontsize=9, fontweight="bold")
    fig.savefig(os.path.join(FIG, "Figure_2_backtest_scatter.png"), dpi=300,
                bbox_inches="tight")
    plt.close(fig)
    print("Figure_2_backtest_scatter.png written")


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


if __name__ == "__main__":
    figure_1()
    figure_2()
    figure_3()
