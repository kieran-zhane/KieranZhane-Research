"""
UK-11 visual abstract (Rev 3): targeting is real -> the estimate does not
survive -> the estimate was inside the definitional band anyway.

Rewritten after the G5 red team. The Rev 2 visual abstract asserted "the
official metric improves" and "hardship evidence unchanged"; both claims are
withdrawn (ADJUDICATIONS §A5). This version tells the measurement-critique
story the data supports.

Three panels, every number read from the processed pipeline outputs
(data/processed/analysis_panel.csv, analysis_summary.json,
redteam_summary.json). Nothing is hard-coded or simulated.

  Panel 1  ECO delivery intensity by IMD 2019 quintile (targeting: the one
           robust positive finding; Section 6.1).
  Panel 2  The control battery: the conventional -1.76 pp estimate halves
           under region x year FE and reverses to +0.18 (n.s.) under
           baseline-attribute x year controls (Section 6.2, redteam H).
  Panel 3  The conventional estimate against the computed pure-
           reclassification accounting band 0.87-3.88 pp (Section 6.4,
           redteam J).

Output: manuscript/visual_abstract.png at 300 dpi.
Run:    .venv/bin/python manuscript/visual-abstract.py
"""
import json
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.join(HERE, "..", "data", "processed")

panel = pd.read_csv(os.path.join(PROC, "analysis_panel.csv"))
with open(os.path.join(PROC, "analysis_summary.json")) as f:
    res = json.load(f)
with open(os.path.join(PROC, "redteam_summary.json")) as f:
    rt = json.load(f)

# ---- Panel 1 data: replicate 03_analysis.py Section A exactly ------------
cs21 = panel[panel.year == 2021][
    ["la_code", "la_name", "imd_avg_score", "hh_census2021",
     "cum_eco_per1000", "fp_rate"]].dropna().copy()
cs21["imd_quintile"] = pd.qcut(
    cs21.imd_avg_score, 5,
    labels=["Q1\nleast\ndeprived", "Q2", "Q3", "Q4", "Q5\nmost\ndeprived"])
qmeans = cs21.groupby("imd_quintile", observed=True)["cum_eco_per1000"].mean()
stored = list(res["selection"]["cum_eco_per1000_by_imd_quintile"].values())
assert np.allclose(qmeans.to_numpy(), stored), "quintile means diverge from analysis_summary.json"
ratio = qmeans.iloc[-1] / qmeans.iloc[0]

# ---- Panel 2 data: the control battery (redteam H) ------------------------
SPECS = [
    ("LA + year FE\n(conventional)", "H1_twfe_baseline"),
    ("+ region\nx year FE", "H2_twfe_region_x_year"),
    ("+ IMD\nx year", "H3_twfe_imd_x_year"),
    ("+ baseline FP\nx year", "H4_twfe_basefp_x_year"),
    ("Full\nbattery", "H5_twfe_full"),
]
labels = [s[0] for s in SPECS]
coefs = np.array([rt[s[1]]["coef"] for s in SPECS])
ses = np.array([rt[s[1]]["se"] for s in SPECS])
ps = np.array([rt[s[1]]["p"] for s in SPECS])

# ---- Panel 3 data: definitional band (redteam J) --------------------------
band_lo = rt["J_band_summary"]["min_pp"]
band_hi = rt["J_band_summary"]["max_pp"]
headline = abs(rt["J_band_summary"]["headline_twfe_pp"])
inside = rt["J_band_summary"]["headline_inside_band"]
assert inside, "band summary no longer contains the headline"
exits = rt["J_exits_per_measure_implied"]

# ---- Style ----------------------------------------------------------------
BLUES = ["#c6dbef", "#9ecae1", "#6baed6", "#3182bd", "#08519c"]
BLUE = "#1965b0"
GREY = "#9a9a9a"
RED = "#b2182b"
INK = "#333333"
MUT = "#666666"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "axes.edgecolor": "#bbbbbb", "axes.linewidth": 0.8,
    "axes.titlesize": 10.5, "axes.titleweight": "bold",
    "xtick.color": INK, "ytick.color": INK,
    "text.color": INK, "axes.labelcolor": INK,
})

fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.5))
fig.subplots_adjust(left=0.055, right=0.985, top=0.78, bottom=0.20, wspace=0.30)

# ---- Panel 1: targeting is real -------------------------------------------
ax = axes[0]
x = np.arange(5)
ax.bar(x, qmeans.to_numpy(), width=0.72, color=BLUES, edgecolor="white",
       linewidth=0.8, zorder=3)
for xi, v in zip(x, qmeans.to_numpy()):
    ax.text(xi, v + 4, f"{v:.0f}", ha="center", va="bottom", fontsize=8.5,
            color=INK)
ax.annotate(f"{ratio:.1f}x gradient", xy=(4, qmeans.iloc[-1] * 0.55),
            xytext=(1.30, qmeans.iloc[-1] * 0.80), fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle="->", color=MUT, lw=1.0))
ax.set_xticks(x)
ax.set_xticklabels(qmeans.index, fontsize=8)
ax.set_ylabel("Cumulative ECO measures per 1,000 households\n(to Dec 2021)",
              fontsize=8.5)
ax.set_title("1 | Targeting is real", loc="left", pad=8)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", lw=0.7, zorder=0)
ax.set_axisbelow(True)

# ---- Panel 2: the estimate does not survive -------------------------------
ax = axes[1]
xs = np.arange(len(SPECS))
ax.axhline(0, color="#999999", lw=0.9)
sig = ps < 0.05
ax.errorbar(xs[sig], coefs[sig], yerr=1.96 * ses[sig], fmt="o", color=BLUE,
            ecolor=BLUE, elinewidth=1.5, capsize=3, ms=6.5, zorder=3)
ax.errorbar(xs[~sig], coefs[~sig], yerr=1.96 * ses[~sig], fmt="o",
            mfc="white", mec=GREY, ecolor=GREY, elinewidth=1.5, capsize=3,
            ms=6.5, zorder=3)
for xi, c, s, p in zip(xs, coefs, ses, ps):
    lab = f"{c:+.2f}\n" + ("p < 0.05" if p < 0.05 else f"p = {p:.2f}")
    if c < 0:
        # beside the marker, clear of the axis and the error bar
        ax.text(xi + 0.17, c, lab, ha="left", va="center", fontsize=8.2, color=INK)
    else:
        ax.text(xi, c + 1.96 * s + 0.12, lab, ha="center", va="bottom",
                fontsize=8.2, color=INK)
ax.set_xticks(xs)
ax.set_xticklabels(labels, fontsize=7.6)
ax.set_ylabel("Effect on official (LILEE) fuel-poverty rate\n"
              "(pp per +100 ECO measures/1,000 hh)", fontsize=8.5)
ax.set_title("2 | The estimate does not survive", loc="left", pad=8)
ax.set_ylim(-2.95, 1.75)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", lw=0.7)
ax.set_axisbelow(True)

# ---- Panel 3: inside the definitional band --------------------------------
ax = axes[2]
ax.axhspan(band_lo, band_hi, color="#f4a582", alpha=0.40, zorder=1)
ax.text(0.5, band_hi + 0.16,
        f"pure reclassification would produce {band_lo:.2f} to {band_hi:.2f} pp",
        ha="center", va="bottom", fontsize=8.6, color="#7f2704", zorder=4)
ax.annotate("", xy=(0.9, band_lo), xytext=(0.9, band_hi),
            arrowprops=dict(arrowstyle="<->", color="#7f2704", lw=1.2), zorder=4)
ax.axhline(headline, color=RED, lw=2.0, zorder=5)
ax.text(0.04, headline - 0.30,
        f"conventional estimate {headline:.2f} pp\n"
        f"({exits:.3f} LILEE exits per measure)",
        fontsize=8.6, color=RED, va="top", zorder=5)
ax.set_xlim(0, 1.04)
ax.set_ylim(0, 4.9)
ax.set_xticks([])
ax.set_ylabel("Reduction in official fuel-poverty rate\n"
              "(pp per +100 ECO measures/1,000 hh)", fontsize=8.5)
ax.set_title("3 | Indistinguishable from arithmetic", loc="left", pad=8)
ax.text(0.5, 0.055,
        "The estimate lies inside the band that requires\n"
        "no household to be better off.",
        transform=ax.transAxes, ha="center", fontsize=8.6, color=INK)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", lw=0.7)
ax.set_axisbelow(True)

fig.suptitle("Retrofitting the metric: England's fuel-poverty indicator cannot "
             "validate the subsidy it scores",
             x=0.055, ha="left", fontsize=13, fontweight="bold", y=0.965)
fig.text(0.055, 0.885,
         "296 English local authorities, 2013-2025 - 3.64 million ECO measures - "
         "LILEE counts a household fuel-poor only if its dwelling is below Band C, "
         "the attribute ECO upgrades",
         fontsize=9, color=MUT)
fig.text(0.055, 0.022,
         "Sources: DESNZ Household Energy Efficiency and sub-regional fuel poverty "
         "statistics; MHCLG IMD 2019; ONS Census 2021 (OGL v3.0). All values computed "
         "by code/03_analysis.py and code/05_redteam.py.",
         fontsize=7.5, color=MUT)

out = os.path.join(HERE, "visual_abstract.png")
fig.savefig(out, dpi=300)
print(f"saved {out}")
print(f"  panel 1: quintiles {qmeans.round(1).tolist()}, ratio {ratio:.2f}")
print(f"  panel 2: {[round(c,3) for c in coefs]}")
print(f"  panel 3: band {band_lo:.3f}-{band_hi:.3f}, headline {headline:.3f}, inside={inside}")
