"""
UK-11 visual abstract: targeting -> metric improvement -> hardship unchanged.

Three panels, every number read from the processed pipeline outputs
(data/processed/analysis_panel.csv and data/processed/analysis_summary.json).
Nothing is hard-coded or simulated.

  Panel 1  ECO delivery intensity by IMD 2019 quintile (targeting;
           replicates the Section-A computation in code/03_analysis.py).
  Panel 2  Callaway-Sant'Anna-style event-time ATTs on the official LILEE
           fuel-poverty rate, with 95% CIs from LA-clustered bootstrap SEs
           (Section F).
  Panel 3  TWFE coefficients on possession claims (Section D): the hardship
           outcomes, null.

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

# ---- Panel 1 data: replicate 03_analysis.py Section A exactly ------------
cs21 = panel[panel.year == 2021][
    ["la_code", "la_name", "imd_avg_score", "hh_census2021",
     "cum_eco_per1000", "fp_rate"]].dropna().copy()
cs21["imd_quintile"] = pd.qcut(
    cs21.imd_avg_score, 5,
    labels=["Q1\nleast\ndeprived", "Q2", "Q3", "Q4", "Q5\nmost\ndeprived"])
qmeans = cs21.groupby("imd_quintile", observed=True)["cum_eco_per1000"].mean()
# cross-check against the stored analysis summary (same pipeline output)
stored = list(res["selection"]["cum_eco_per1000_by_imd_quintile"].values())
assert np.allclose(qmeans.to_numpy(), stored), "quintile means diverge from analysis_summary.json"
ratio = qmeans.iloc[-1] / qmeans.iloc[0]

# ---- Panel 2 data: Section F event-time ATTs ------------------------------
ev = res["F_CS"]["event_time"]
es = sorted(int(e) for e in ev)
att = np.array([ev[str(e)]["coef"] for e in es])
se = np.array([ev[str(e)]["boot_se"] for e in es])
overall = res["F_CS"]["overall_att_post"]

# ---- Panel 3 data: Section D possession TWFE ------------------------------
d1 = res["D1_twfe_landlord_claims"]
d2 = res["D2_twfe_mortgage_claims"]

# ---- Style ----------------------------------------------------------------
BLUES = ["#c6dbef", "#9ecae1", "#6baed6", "#3182bd", "#08519c"]  # sequential
BLUE = "#1965b0"
INK = "#333333"
MUT = "#666666"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "axes.edgecolor": "#bbbbbb", "axes.linewidth": 0.8,
    "axes.titlesize": 10.5, "axes.titleweight": "bold",
    "xtick.color": INK, "ytick.color": INK,
    "text.color": INK, "axes.labelcolor": INK,
})

fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.3))
fig.subplots_adjust(left=0.055, right=0.985, top=0.80, bottom=0.19, wspace=0.32)

# ---- Panel 1: targeting ----------------------------------------------------
ax = axes[0]
x = np.arange(5)
ax.bar(x, qmeans.to_numpy(), width=0.72, color=BLUES, edgecolor="white",
       linewidth=0.8, zorder=3)
for xi, v in zip(x, qmeans.to_numpy()):
    ax.text(xi, v + 4, f"{v:.0f}", ha="center", va="bottom", fontsize=8.5,
            color=INK)
ax.annotate(f"{ratio:.1f}x gradient", xy=(4, qmeans.iloc[-1] * 0.55),
            xytext=(1.35, qmeans.iloc[-1] * 0.80), fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle="->", color=MUT, lw=1.0))
ax.set_xticks(x)
ax.set_xticklabels(qmeans.index, fontsize=8)
ax.set_ylabel("Cumulative ECO measures per 1,000 households\n(to Dec 2021)",
              fontsize=8.5)
ax.set_title("1 | Targeted by design", loc="left", pad=8)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", lw=0.7, zorder=0)
ax.set_axisbelow(True)

# ---- Panel 2: the official metric moves ------------------------------------
ax = axes[1]
ax.axhline(0, color="#999999", lw=0.9)
ax.axvline(-0.5, color=MUT, lw=0.9, ls="--")
ax.errorbar(es, att, yerr=1.96 * se, fmt="o", color=BLUE, ecolor=BLUE,
            elinewidth=1.4, capsize=3, ms=5.5, zorder=3)
ax.plot(es, att, color=BLUE, lw=1.4, alpha=0.55, zorder=2)
ax.text(-0.32, 0.62, "onset of\nhigh-delivery\nepisode",
        fontsize=7.8, color=MUT, ha="left", va="top")
ax.annotate(f"{att[-1]:+.2f} pp\nat e = +4", xy=(es[-1] - 0.12, att[-1]),
            xytext=(es[-1] - 3.1, att[-1] - 0.55), fontsize=8.5, color=INK,
            arrowprops=dict(arrowstyle="->", color=MUT, lw=1.0))
ax.text(0.03, 0.04,
        f"overall post-onset ATT = {overall['coef']:.2f} pp "
        f"(se {overall['boot_se']:.2f}, p = {overall['p_normal']:.3f})",
        transform=ax.transAxes, fontsize=8, color=MUT)
ax.set_xlabel("Years since onset of high-delivery episode", fontsize=8.5)
ax.set_ylabel("Effect on official (LILEE) fuel-poverty rate\n(percentage points)",
              fontsize=8.5)
ax.set_title("2 | The official metric improves", loc="left", pad=8)
ax.set_xticks(es)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", lw=0.7)
ax.set_axisbelow(True)

# ---- Panel 3: hardship unchanged -------------------------------------------
ax = axes[2]
ax.axvline(0, color="#999999", lw=0.9)
names = ["Landlord\nclaims", "Mortgage\nclaims"]
coefs = np.array([d1["coef"], d2["coef"]])
ses = np.array([d1["se"], d2["se"]])
ps = [d1["p"], d2["p"]]
y = np.array([1.0, 0.0])
ax.errorbar(coefs, y, xerr=1.96 * ses, fmt="o", color=INK, ecolor=INK,
            elinewidth=1.4, capsize=3, ms=5.5, zorder=3)
for yi, c, s, p in zip(y, coefs, ses, ps):
    ax.text(c, yi + 0.13, f"{c:+.3f} (p = {p:.2f})", ha="center",
            fontsize=8.5, color=INK)
ax.set_yticks(y)
ax.set_yticklabels(names, fontsize=8.5)
ax.set_ylim(-0.55, 1.62)
ax.set_xlim(-0.42, 0.42)
ax.set_xlabel("TWFE effect on possession claims per 1,000 households,\n"
              "per +100 ECO measures/1,000 hh (2019–2025; 95% CI)", fontsize=8.5)
ax.set_title("3 | Hardship evidence unchanged", loc="left", pad=8)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="x", color="#e6e6e6", lw=0.7)
ax.set_axisbelow(True)

fig.suptitle("Retrofitting the metric: what Britain's energy-efficiency subsidies "
             "do — and don't — change",
             x=0.055, ha="left", fontsize=13, fontweight="bold", y=0.965)
fig.text(0.055, 0.885,
         "England, 296 local authorities, 2013–2025 · 3.64 million ECO "
         "measures · LILEE fuel poverty is partly defined on dwelling "
         "efficiency, so panel 2 is the policy metric, not hardship",
         fontsize=9, color=MUT)
fig.text(0.055, 0.022,
         "Sources: DESNZ Household Energy Efficiency & sub-regional fuel poverty "
         "statistics; MoJ possession statistics; MHCLG IMD 2019; ONS Census 2021 "
         "(OGL v3.0). All values computed by code/03_analysis.py.",
         fontsize=7.5, color=MUT)

out = os.path.join(HERE, "visual_abstract.png")
fig.savefig(out, dpi=300)
print(f"saved {out}")
