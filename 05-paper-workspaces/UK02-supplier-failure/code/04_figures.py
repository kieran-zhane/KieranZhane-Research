#!/usr/bin/env python3
"""04_figures.py -- paper figures (300 dpi PNG, colour-blind-safe, single y-axis per panel).

Palette: Okabe-Ito subset, CVD-validated by code/05_palette_check.py (Machado
protan/deutan simulation; per-figure minima reported in RESULTS.md section 6).
Figure_1  failures timeline vs wholesale prices vs cap squeeze (stacked panels, shared x)
Figure_2  Kaplan-Meier survival by entry cohort (named subsample)
Figure_3  cap-squeeze margin vs realised quarterly failure hazard + Poisson fit
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from lifelines import KaplanMeierFitter

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

BLUE, VERM, GREEN, PURP, BAR = "#0072B2", "#D55E00", "#009E73", "#CC79A7", "#444444"
plt.rcParams.update({
    "figure.dpi": 300, "savefig.dpi": 300, "font.size": 8.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.4,
    "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlelocation": "left",
})

panel = pd.read_csv(PROC / "monthly_panel.csv")
panel["month"] = pd.PeriodIndex(panel["month"], freq="M")
panel["t"] = panel["month"].dt.to_timestamp()
p = panel[(panel["t"] >= "2015-01-01") & (panel["t"] <= "2026-01-01")].copy()

WIN_LO, WIN_HI = pd.Timestamp("2021-08-01"), pd.Timestamp("2022-02-28")

# ============================================================== Figure 1
fig, axes = plt.subplots(3, 1, figsize=(6.5, 7.0), sharex=True,
                         gridspec_kw={"height_ratios": [1.0, 1.1, 1.0], "hspace": 0.28})

for ax in axes:
    ax.axvspan(WIN_LO, WIN_HI, color="#e8b7a0", alpha=0.35, zorder=0, lw=0)

ax = axes[0]
ax.bar(p["t"], p["n_failures"], width=26, color=BAR, zorder=3)
ax.set_ylabel("failures per month")
ax.set_title("a  Domestic supplier failures (SoLR appointments + Bulb special administration)")
ax.annotate("Bulb\n(1.6 to 1.7m customers)", xy=(pd.Timestamp("2021-11-15"), 9),
            xytext=(pd.Timestamp("2023-02-01"), 7.6),
            arrowprops=dict(arrowstyle="-", lw=0.6, color="0.3"), fontsize=7.5, color="0.15")
ax.annotate("Rebel /\nTomato", xy=(pd.Timestamp("2025-04-01"), 1),
            xytext=(pd.Timestamp("2024-06-01"), 4.2),
            arrowprops=dict(arrowstyle="-", lw=0.6, color="0.3"), fontsize=7.5, color="0.15")
ax.set_ylim(0, 10.5)

ax = axes[1]
ax.plot(p["t"], p["elec_gbp_mwh"], color=BLUE, lw=1.4, label="electricity, day-ahead baseload", zorder=3)
ax.plot(p["t"], p["gas_gbp_mwh"], color=VERM, lw=1.4, ls="--", label="gas, day-ahead NBP", zorder=3)
ax.set_ylabel("£/MWh")
ax.set_title("b  GB wholesale day-ahead prices (monthly average)")
ax.legend(frameon=False, loc="upper left", fontsize=7.5)

ax = axes[2]
sq = p.dropna(subset=["cap_squeeze_gbp"])
ax.axhline(0, color="0.2", lw=0.7)
ax.fill_between(sq["t"], sq["cap_squeeze_gbp"], 0, where=sq["cap_squeeze_gbp"] < 0,
                color=VERM, alpha=0.55, lw=0, label="allowance shortfall (squeeze)")
ax.fill_between(sq["t"], sq["cap_squeeze_gbp"], 0, where=sq["cap_squeeze_gbp"] >= 0,
                color=BLUE, alpha=0.45, lw=0, label="allowance surplus")
ax.plot(sq["t"], sq["cap_squeeze_gbp"], color="0.25", lw=0.9, zorder=3)
ax.set_ylabel("£/year, typical dual-fuel customer")
ax.set_title("c  Price-cap wholesale allowance minus market wholesale cost (Direct Debit cap)")
ax.legend(frameon=False, loc="upper left", fontsize=7.5)
ax.set_ylim(-1750, 2400)
cq_ann = pd.read_csv(PROC / "census_quarterly.csv")
sq_2021q4 = float(cq_ann.loc[cq_ann["quarter"] == "2021Q4", "cap_squeeze_gbp"].iat[0])
ax.annotate(f"cap period lags market:\n−£{abs(sq_2021q4):,.0f}/customer-yr (2021 Q4)",
            xy=(pd.Timestamp("2021-11-01"), sq_2021q4), xytext=(pd.Timestamp("2016-01-01"), -1350),
            arrowprops=dict(arrowstyle="-", lw=0.6, color="0.3"), fontsize=7.5, color="0.15")

axes[2].xaxis.set_major_locator(mdates.YearLocator())
axes[2].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
for lab in axes[2].get_xticklabels():
    lab.set_rotation(0)
fig.align_ylabels(axes)
fig.savefig(FIG / "Figure_1.png", bbox_inches="tight")
plt.close(fig)
print("Figure_1.png written")

# ============================================================== Figure 2
km = pd.read_csv(PROC / "km_spells.csv")
fig, ax = plt.subplots(figsize=(5.2, 3.8))
colors = {"pre-2010 incumbent": BLUE, "2010-2014 entrant": GREEN, "2015+ entrant": VERM}
styles = {"pre-2010 incumbent": "-", "2010-2014 entrant": "-.", "2015+ entrant": "--"}
kmf = KaplanMeierFitter()
for c in ["pre-2010 incumbent", "2010-2014 entrant", "2015+ entrant"]:
    g = km[km["cohort"] == c]
    kmf.fit(g["duration_years"], g["event"], label=f"{c} (n={len(g)}, events={g['event'].sum()})")
    kmf.plot_survival_function(ax=ax, color=colors[c], ls=styles[c], lw=1.6,
                               ci_alpha=0.12, censor_styles={"ms": 5, "marker": "|"})
ax.set_xlabel("years since market entry")
ax.set_ylabel("survival probability (no SoLR / administration)")
ax.set_ylim(0, 1.02)
ax.set_xlim(0, 30)
ax.legend(frameon=False, fontsize=7.2, loc="lower left")
ax.set_title("Kaplan-Meier survival of GB domestic energy suppliers by entry cohort")
ax.text(0.99, 0.42, "log-rank $\\chi^2$=12.6, p=0.002\nnamed subsample: 29 suppliers, 9 failures",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=7, color="0.3")
fig.savefig(FIG / "Figure_2.png", bbox_inches="tight")
plt.close(fig)
print("Figure_2.png written")

# ============================================================== Figure 3
# Rev 3: drawn on the START-of-quarter exposure (adjudication A10.7). The EOQ
# denominator nets out a quarter's own failures and inflated the 2021Q4 point by ~70%
# (17.9 vs 10.6 per 100 supplier-months).
cq = pd.read_csv(PROC / "census_quarterly.csv")
cq["quarter"] = pd.PeriodIndex(cq["quarter"], freq="Q")
cq = cq[(cq["quarter"] >= "2016Q1") & (cq["quarter"] <= "2025Q4")].copy()
d = cq.dropna(subset=["active_suppliers_soq", "gas_gbp_mwh"]).copy()
d["log_active"] = np.log(d["active_suppliers_soq"])
d["squeeze_500"] = (-d["cap_squeeze_gbp"].fillna(0)) / 500.0
d["cap_in_force"] = d["cap_in_force"].fillna(False).astype(int)
d["hazard_100sm"] = d["failures_domestic"] / (d["active_suppliers_soq"] * 3) * 100

cap_era = d[d["cap_in_force"] == 1].copy()

m2a = smf.glm("failures_domestic ~ squeeze_500 + cap_in_force", data=d,
              family=sm.families.Poisson(), offset=d["log_active"]).fit(cov_type="HC0")
grid = np.linspace(cap_era["cap_squeeze_gbp"].min() - 100, cap_era["cap_squeeze_gbp"].max() + 100, 200)
gd = pd.DataFrame({"squeeze_500": -grid / 500.0, "cap_in_force": 1})
pred = m2a.get_prediction(gd, offset=np.zeros(len(gd)))  # per-supplier-quarter hazard
mean_h = pred.predicted_mean / 3 * 100                    # per 100 supplier-months
ci = pred.conf_int() / 3 * 100

fig, ax = plt.subplots(figsize=(5.6, 4.0))
ax.axvline(0, color="0.4", lw=0.7, ls=":")
ax.fill_between(grid, ci[:, 0], ci[:, 1], color=PURP, alpha=0.2, lw=0)
ax.plot(grid, mean_h, color=PURP, lw=1.8, label="Poisson fit, M2a (95% CI)")
ax.scatter(cap_era["cap_squeeze_gbp"], cap_era["hazard_100sm"], s=24, color=BAR, zorder=3,
           label="quarter (2019 Q1 to 2025 Q4)")
# label the four quarters that carry the argument, incl. the equal-squeeze counterexamples
LAB = {"2021Q3": (5, 4), "2021Q4": (6, 2), "2022Q1": (7, -2), "2022Q3": (7, -3)}
for _, r in cap_era.iterrows():
    key = str(r["quarter"])
    if key in LAB:
        ax.annotate(key, (r["cap_squeeze_gbp"], r["hazard_100sm"]),
                    textcoords="offset points", xytext=LAB[key], fontsize=7, color="0.25")
ax.annotate("same squeeze depth,\n14 vs 2 vs 1 failures:\nsomething other than\nthe margin differs",
            xy=(-950, 1.9), xytext=(-420, 3.6), fontsize=6.8, color="0.25",
            ha="left", arrowprops=dict(arrowstyle="-", lw=0.5, color="0.45"))
ax.set_xlabel("cap wholesale allowance − market wholesale cost (£/year, typical customer)")
ax.set_ylabel("failures per 100 supplier-months (start-of-quarter exposure)")
ax.set_title("Cap-squeeze margin vs realised failure hazard, price-cap era")
ax.legend(frameon=False, fontsize=7.5)
ax.text(0.01, 0.02, "shortfall ←   → surplus", transform=ax.transAxes,
        fontsize=7, color="0.35")
fig.savefig(FIG / "Figure_3.png", bbox_inches="tight")
plt.close(fig)
print("Figure_3.png written")
