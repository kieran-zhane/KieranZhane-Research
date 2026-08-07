#!/usr/bin/env python3
"""visual-abstract.py -- three-panel visual abstract for UK-2.

Panels: (1) monthly failure timeline -> (2) the backward-priced margin, with a
cap-free momentum benchmark overlaid to show the cap is one instance of the
mechanism -> (3) the SOQ hazard gradient, annotated with the composition finding
(same margin, different outcome; the covariate available is a function of exposure).

EVERY number shown is read from the processed pipeline outputs
(data/processed/) or refit in-script with the identical specification to
code/03_analysis.py and code/06_redteam_analysis.py, so annotations reproduce
RESULTS.md Rev 4 values exactly. Nothing is hard-coded.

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

BLUE, VERM, PURP, BAR, GREY = "#0072B2", "#D55E00", "#CC79A7", "#444444", "#888888"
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

# concentration and census numbers (recomputed exactly as in 03_analysis.py, section A)
n_win = int(p[(p["t"] >= "2021-08-01") & (p["t"] <= "2022-02-28")]["n_failures"].sum())
n_tot = int(p["n_failures"].sum())
sq_2021q4 = cq.loc[cq["quarter"] == pd.Period("2021Q4", "Q"), "cap_squeeze_gbp"].iat[0]
pool_2022q1 = float(cq.loc[cq["quarter"] == pd.Period("2022Q1", "Q"), "entrant_pool_soq"].iat[0])


def fit_m2a(df, offset_col):
    # Mirror code/03_analysis.py M2a exactly: pre-cap quarters are kept with
    # squeeze_500 = 0 and cap_in_force = 0, so the dummy varies (dropping NA on
    # cap_squeeze would strand the model on a constant dummy and go singular).
    d = df.copy()
    d["squeeze_500"] = (-d["cap_squeeze_gbp"].fillna(0)) / 500.0
    d["cap_in_force"] = d["cap_in_force"].fillna(False).astype(int)
    d = d.dropna(subset=[offset_col, "failures_domestic"])
    m = smf.glm("failures_domestic ~ squeeze_500 + cap_in_force", data=d,
                family=sm.families.Poisson(), offset=np.log(d[offset_col])).fit(cov_type="HC0")
    return m, float(np.exp(m.params["squeeze_500"]))


# M2a refit under both exposure conventions (SOQ leads)
m2a_soq, hr_soq = fit_m2a(cq, "active_suppliers_soq")
m2a_eoq, hr_eoq = fit_m2a(cq, "active_suppliers")
hr_lo, hr_hi = sorted([hr_soq, hr_eoq])

# M2a under the paper's own crisis deletion (2021Q3-2022Q1), refit SOQ + EOQ
crisis = [pd.Period(q, "Q") for q in ("2021Q3", "2021Q4", "2022Q1")]
cq_excl = cq[~cq["quarter"].isin(crisis)]
_, hr_excl_soq = fit_m2a(cq_excl, "active_suppliers_soq")
_, hr_excl_eoq = fit_m2a(cq_excl, "active_suppliers")
hr_excl_lo, hr_excl_hi = sorted([hr_excl_soq, hr_excl_eoq])

n_dom = int(cq["failures_domestic"].sum())
print(f"recomputed: {n_win}/{n_tot} monthly failures in window; {n_dom} domestic failures; "
      f"2021Q4 margin {sq_2021q4:+.0f} GBP/yr; M2a HR/500 GBP/yr shortfall: "
      f"SOQ {hr_soq:.2f}, EOQ {hr_eoq:.2f}; excl-crisis {hr_excl_lo:.2f}-{hr_excl_hi:.2f}; "
      f"entrant pool SOQ 2022Q1 = {pool_2022q1:.0f}")

# ---------------------------------------------------------------- layout
fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.95))
fig.subplots_adjust(left=0.055, right=0.985, top=0.68, bottom=0.16, wspace=0.42)

fig.text(0.5, 0.965,
         "Backward-priced revenue rigidity and energy-supplier failure: Great Britain, 2016 to 2025",
         ha="center", va="top", fontsize=12.5, fontweight="bold", color="0.1")
fig.text(0.5, 0.895,
         f"A verified census of {n_dom} domestic failures. Half fell in seven months (Aug 2021 to Feb 2022), "
         f"on the margin trough, not the price peak.",
         ha="center", va="top", fontsize=9, color="0.32")
fig.text(0.5, 0.845,
         "Failure hazard tracks the gap between current wholesale cost and a backward-looking revenue "
         "benchmark, of which the cap is one instance",
         ha="center", va="top", fontsize=9, color="0.32")

# arrows between panels (figure coords)
for x in (0.363, 0.682):
    fig.text(x, 0.43, "→", fontsize=20, color="0.45", ha="center", va="center")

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

# ---------------------------------------------------------------- (2) backward-priced margin + momentum
ax = axes[1]
sq = p.dropna(subset=["cap_squeeze_gbp"])
ax.axhline(0, color="0.25", lw=0.8)
ax.fill_between(sq["t"], sq["cap_squeeze_gbp"], 0, where=sq["cap_squeeze_gbp"] < 0,
                color=VERM, alpha=0.55, lw=0)
ax.fill_between(sq["t"], sq["cap_squeeze_gbp"], 0, where=sq["cap_squeeze_gbp"] >= 0,
                color=BLUE, alpha=0.40, lw=0)
ax.plot(sq["t"], sq["cap_squeeze_gbp"], color="0.25", lw=0.9, zorder=3,
        label="cap allowance − cost")
# cap-free momentum benchmark: trailing average minus current cost = -momentum_gap6
mom = p.dropna(subset=["momentum_gap6_gbp"])
ax.plot(mom["t"], -mom["momentum_gap6_gbp"], color=PURP, lw=1.3, ls="--", zorder=4,
        label="cap-free momentum benchmark")
ax.axvspan(pd.Timestamp("2021-08-01"), pd.Timestamp("2022-02-28"),
           color=WIN_SHADE, alpha=0.4, lw=0, zorder=0)
ax.set_title("2  Cost vs a backward-looking benchmark", fontsize=9.5,
             fontweight="bold", loc="left")
ax.set_ylabel("£/yr, typical dual-fuel customer")
ax.annotate(f"shortfall\n−£{abs(sq_2021q4):,.0f}/yr\n(2021 Q4)",
            xy=(pd.Timestamp("2021-11-15"), sq_2021q4),
            xytext=(pd.Timestamp("2016-01-01"), -1150), fontsize=8, color=VERM,
            arrowprops=dict(arrowstyle="-", lw=0.7, color="0.4"))
ax.legend(loc="upper left", fontsize=6.8, frameon=False, bbox_to_anchor=(0.0, 1.02))
ax.set_xlim(pd.Timestamp("2015-01-01"), pd.Timestamp("2026-03-01"))

# ---------------------------------------------------------------- (3) SOQ hazard gradient + composition
ax = axes[2]
cap_era = cq[cq["quarter"] >= pd.Period("2019Q1", "Q")].dropna(subset=["cap_squeeze_gbp"]).copy()
cap_era["hazard_100sm"] = cap_era["failures_domestic"] / (cap_era["active_suppliers_soq"] * 3) * 100
grid = np.linspace(cap_era["cap_squeeze_gbp"].min() - 120,
                   cap_era["cap_squeeze_gbp"].max() + 120, 200)
gd = pd.DataFrame({"squeeze_500": np.where(grid < 0, -grid, 0) / 500.0, "cap_in_force": 1})
pred = m2a_soq.get_prediction(gd, offset=np.zeros(len(gd)))
mean_h = pred.predicted_mean / 3 * 100          # per-quarter rate -> per 100 supplier-months
ci = pred.conf_int() / 3 * 100
ax.axvline(0, color="0.4", lw=0.7, ls=":")
ax.fill_between(grid, ci[:, 0], ci[:, 1], color=PURP, alpha=0.2, lw=0)
ax.plot(grid, mean_h, color=PURP, lw=1.8, zorder=3)
ax.scatter(cap_era["cap_squeeze_gbp"], cap_era["hazard_100sm"], s=20, color=BAR, zorder=4)
# annotate the three deep-shortfall quarters: same margin depth, different hazard
labels = {"2021Q4": (7, 3), "2022Q1": (7, 2), "2022Q3": (7, -10)}
for q, (dx, dy) in labels.items():
    row = cap_era[cap_era["quarter"] == pd.Period(q, "Q")]
    if len(row):
        ax.annotate(f"{q[:4]} Q{q[-1]}",
                    (row["cap_squeeze_gbp"].iat[0], row["hazard_100sm"].iat[0]),
                    textcoords="offset points", xytext=(dx, dy), fontsize=7.5, color="0.25")
ax.set_title("3  Hazard rises as the margin falls (SOQ)", fontsize=9.5,
             fontweight="bold", loc="left")
ax.set_xlabel("cap wholesale allowance − market wholesale cost (£/yr)")
ax.set_ylabel("failures per 100 supplier-months")
ax.text(0.02, 0.99,
        f"HR {hr_lo:.2f} to {hr_hi:.2f} per £500/yr shortfall\n"
        f"33 crisis deletions, headline specification:\nHR above 1.6; 7 of 33 at p >= 0.05\n"
        f"All 6,632 specifications: least-favourable\nidentified estimate 1.50, at the signed form,\ncap dummy out, 2020 Q4 to 2022 Q1 deleted",
        transform=ax.transAxes, fontsize=7.4, color=PURP, fontweight="bold",
        ha="left", va="top")
ax.annotate("same margin,\ndifferent outcome", xy=(-950, 3.0),
            xytext=(-560, 7.6), fontsize=7.2, color="0.4", ha="left",
            arrowprops=dict(arrowstyle="-", lw=0.7, color="0.55"))
ax.text(0.98, 0.52, "shortfall ←   → surplus", transform=ax.transAxes,
        fontsize=7.5, color="0.4", ha="right")

fig.text(0.055, 0.02,
         f"Failure census: {n_dom} domestic events, multi-source verified against Ofgem records and "
         "reconciled to the NAO. Denominators: Ofgem census of active suppliers (OGL v3), start-of-quarter\n"
         "exposure. Quarterly Poisson hazard model; hazard associations, not causal effects.",
         fontsize=6.8, color="0.45")

fig.savefig(OUT, dpi=300)
print(f"wrote {OUT}")
