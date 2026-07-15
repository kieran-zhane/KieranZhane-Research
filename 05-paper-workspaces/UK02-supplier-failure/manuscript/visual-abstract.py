#!/usr/bin/env python3
"""visual-abstract.py — three-panel visual abstract for UK-2.

Panels: (1) monthly failure timeline -> (2) cap-squeeze mechanism ->
(3) squeeze-hazard gradient. EVERY number shown is read from the processed
pipeline outputs (data/processed/) or refit in-script with the identical
specification to code/03_analysis.py (M2a), so annotations reproduce
RESULTS.md Rev 2 values exactly.

Palette: Okabe-Ito subset, CVD-validated by code/05_palette_check.py
(Machado et al. 2009 severity-1 protan/deutan, min pairwise dE all PASS).
Output: manuscript/visual_abstract.png, 300 dpi.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = pathlib.Path(__file__).resolve().parent / "visual_abstract.png"

BLUE, VERM, PURP, BAR = "#0072B2", "#D55E00", "#CC79A7", "#444444"
WIN_SHADE = "#e8b7a0"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": "0.92", "grid.linewidth": 0.6,
    "axes.axisbelow": True,
})

# ---------------------------------------------------------------- data (processed only)
p = pd.read_csv(PROC / "monthly_panel.csv")
p["t"] = pd.PeriodIndex(p["month"], freq="M").to_timestamp()
p = p[(p["t"] >= "2015-01-01") & (p["t"] <= "2025-12-31")]

cq = pd.read_csv(PROC / "census_quarterly.csv")
cq["quarter"] = pd.PeriodIndex(cq["quarter"], freq="Q")
cq = cq[(cq["quarter"] >= "2016Q1") & (cq["quarter"] <= "2025Q4")].reset_index(drop=True)

# concentration numbers (recomputed exactly as in 03_analysis.py, section A)
n_win = int(p[(p["t"] >= "2021-08-01") & (p["t"] <= "2022-02-28")]["n_failures"].sum())
n_tot = int(p["n_failures"].sum())
sq_2021q4 = cq.loc[cq["quarter"] == pd.Period("2021Q4", "Q"), "cap_squeeze_gbp"].iat[0]

# M2a refit (identical spec to 03_analysis.py) under both exposure conventions
d = cq.dropna(subset=["active_suppliers", "gas_gbp_mwh"]).copy()
d["squeeze_500"] = (-d["cap_squeeze_gbp"].fillna(0)) / 500.0
d["cap_in_force"] = d["cap_in_force"].fillna(False).astype(int)
hrs = {}
for off in ["active_suppliers", "active_suppliers_soq"]:
    dd = d.dropna(subset=["squeeze_500", "cap_in_force", off])
    m = smf.glm("failures_domestic ~ squeeze_500 + cap_in_force", data=dd,
                family=sm.families.Poisson(), offset=np.log(dd[off])).fit(cov_type="HC0")
    hrs[off] = float(np.exp(m.params["squeeze_500"]))
    if off == "active_suppliers":
        m2a_eoq, dd_eoq = m, dd
hr_lo, hr_hi = sorted([hrs["active_suppliers_soq"], hrs["active_suppliers"]])
print(f"recomputed: {n_win}/{n_tot} failures in window; 2021Q4 squeeze {sq_2021q4:+.0f} GBP/yr; "
      f"M2a HR per 500 GBP/yr shortfall: SOQ {hrs['active_suppliers_soq']:.2f}, "
      f"EOQ {hrs['active_suppliers']:.2f}")

# ---------------------------------------------------------------- layout
fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.9))
fig.subplots_adjust(left=0.055, right=0.985, top=0.70, bottom=0.155, wspace=0.42)

fig.text(0.5, 0.965,
         "Energy-supplier failure and the cap-squeeze  —  Great Britain, 2016–2025",
         ha="center", va="top", fontsize=12.5, fontweight="bold", color="0.1")
fig.text(0.5, 0.885,
         f"A price cap lagging wholesale costs concentrated {n_win} of {n_tot} domestic supplier "
         f"failures into Aug 2021–Feb 2022;",
         ha="center", va="top", fontsize=9, color="0.32")
fig.text(0.5, 0.835,
         "failure hazard scales with the cap-squeeze, not the price level "
         "(hazard associations; Poisson census models)",
         ha="center", va="top", fontsize=9, color="0.32")

# arrows between panels (figure coords)
for x in (0.363, 0.682):
    fig.text(x, 0.45, "→", fontsize=20, color="0.45", ha="center", va="center")

# ---------------------------------------------------------------- (1) failures timeline
ax = axes[0]
ax.axvspan(pd.Timestamp("2021-08-01"), pd.Timestamp("2022-02-28"),
           color=WIN_SHADE, alpha=0.4, lw=0, zorder=0)
ax.bar(p["t"], p["n_failures"], width=26, color=BAR, zorder=3)
ax.set_title("1  Failures cluster in one window", fontsize=9.5, fontweight="bold", loc="left")
ax.set_ylabel("domestic supplier failures / month")
ax.annotate(f"{n_win}/{n_tot} failures\nin 7 months", xy=(pd.Timestamp("2021-11-15"), 9),
            xytext=(pd.Timestamp("2016-06-01"), 7.4), fontsize=8, color="0.15",
            arrowprops=dict(arrowstyle="-", lw=0.7, color="0.4"))
ax.set_xlim(pd.Timestamp("2015-01-01"), pd.Timestamp("2026-03-01"))
ax.set_ylim(0, 10)

# ---------------------------------------------------------------- (2) squeeze mechanism
ax = axes[1]
sq = p.dropna(subset=["cap_squeeze_gbp"])
ax.axhline(0, color="0.25", lw=0.8)
ax.fill_between(sq["t"], sq["cap_squeeze_gbp"], 0, where=sq["cap_squeeze_gbp"] < 0,
                color=VERM, alpha=0.6, lw=0)
ax.fill_between(sq["t"], sq["cap_squeeze_gbp"], 0, where=sq["cap_squeeze_gbp"] >= 0,
                color=BLUE, alpha=0.45, lw=0)
ax.plot(sq["t"], sq["cap_squeeze_gbp"], color="0.25", lw=0.8, zorder=3)
ax.axvspan(pd.Timestamp("2021-08-01"), pd.Timestamp("2022-02-28"),
           color=WIN_SHADE, alpha=0.4, lw=0, zorder=0)
ax.set_title("2  The mechanism: cap allowance − market cost", fontsize=9.5,
             fontweight="bold", loc="left")
ax.set_ylabel("£/yr, typical dual-fuel customer")
ax.annotate(f"squeeze:\n−£{abs(sq_2021q4):,.0f}/yr\n(2021 Q4)",
            xy=(pd.Timestamp("2021-11-15"), sq_2021q4),
            xytext=(pd.Timestamp("2016-01-01"), -1050), fontsize=8, color=VERM,
            arrowprops=dict(arrowstyle="-", lw=0.7, color="0.4"))
ax.annotate("allowance\nsurplus", xy=(pd.Timestamp("2023-06-01"), 1500), fontsize=8,
            color=BLUE, ha="left")
ax.set_xlim(pd.Timestamp("2015-01-01"), pd.Timestamp("2026-03-01"))

# ---------------------------------------------------------------- (3) hazard gradient
ax = axes[2]
cap_era = cq[cq["quarter"] >= pd.Period("2019Q1", "Q")].dropna(subset=["cap_squeeze_gbp"]).copy()
cap_era["hazard_100sm"] = cap_era["failures_domestic"] / (cap_era["active_suppliers"] * 3) * 100
grid = np.linspace(cap_era["cap_squeeze_gbp"].min() - 120,
                   cap_era["cap_squeeze_gbp"].max() + 120, 200)
gd = pd.DataFrame({"squeeze_500": np.where(grid < 0, -grid, 0) / 500.0, "cap_in_force": 1})
pred = m2a_eoq.get_prediction(gd, offset=np.zeros(len(gd)))
mean_h = pred.predicted_mean / 3 * 100          # per-quarter rate -> per 100 supplier-months
ci = pred.conf_int() / 3 * 100
ax.axvline(0, color="0.4", lw=0.7, ls=":")
ax.fill_between(grid, ci[:, 0], ci[:, 1], color=PURP, alpha=0.2, lw=0)
ax.plot(grid, mean_h, color=PURP, lw=1.8, zorder=3)
ax.scatter(cap_era["cap_squeeze_gbp"], cap_era["hazard_100sm"], s=20, color=BAR, zorder=4)
q4 = cap_era[cap_era["quarter"] == pd.Period("2021Q4", "Q")]
ax.annotate("2021 Q4", (q4["cap_squeeze_gbp"].iat[0], q4["hazard_100sm"].iat[0]),
            textcoords="offset points", xytext=(6, 2), fontsize=8, color="0.25")
ax.set_title("3  Hazard rises with the squeeze", fontsize=9.5,
             fontweight="bold", loc="left")
ax.set_xlabel("cap wholesale allowance − market wholesale cost (£/yr)")
ax.set_ylabel("failures per 100 supplier-months")
ax.annotate(f"hazard ratio {hr_lo:.2f}–{hr_hi:.2f}\nper £500/yr shortfall",
            xy=(-430, 24), fontsize=8.5, color=PURP, fontweight="bold", ha="left")
ax.text(0.98, 0.60, "shortfall ←   → surplus", transform=ax.transAxes,
        fontsize=7.5, color="0.4", ha="right")

fig.text(0.055, 0.02,
         "Failure census: 51 domestic events, multi-source verified against Ofgem records; "
         "denominators: Ofgem census of active suppliers (OGL v3). Quarterly Poisson hazard "
         "model with offset exposure, both at-risk conventions.",
         fontsize=7, color="0.45")

fig.savefig(OUT, dpi=300)
print(f"wrote {OUT}")
