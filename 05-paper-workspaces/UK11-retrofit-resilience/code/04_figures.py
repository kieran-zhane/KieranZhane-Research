"""
UK-11 — step 4: figures (300 dpi PNG, colour-blind-safe reference palette).

Figure_1: ranked distribution of cumulative ECO delivery intensity across
          England local authorities, coloured by IMD 2019 quintile.
Figure_2: binned scatter — ECO4-era delivery intensity vs change in fuel
          poverty rate 2021->2024; raw and residualised on baseline controls.
Figure_3: event-style plot — fuel poverty rate relative to 2021 for top vs
          bottom quartile of ECO4-era delivery intensity.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.join(HERE, "..", "data", "processed")
FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)

# reference palette (light mode) — pre-validated set, see dataviz skill
SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK2 = "#52514e"
MUTED = "#898781"
GRID = "#e1e0d9"
AXIS = "#c3c2b7"
SERIES1 = "#2a78d6"   # blue
SERIES2 = "#1baf7a"   # aqua (sub-3:1 on light -> direct labels used)
ORDINAL5 = ["#86b6ef", "#5598e7", "#2a78d6", "#1c5cab", "#0d366b"]

plt.rcParams.update({
    "figure.dpi": 300, "savefig.dpi": 300,
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 9,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "axes.edgecolor": AXIS, "axes.linewidth": 0.8,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.labelcolor": INK2, "text.color": INK,
    "axes.facecolor": SURFACE, "figure.facecolor": SURFACE,
})

panel = pd.read_csv(os.path.join(PROC, "analysis_panel.csv"))


def style_ax(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


# ==========================================================================
# Figure 1 — ranked distribution of cumulative ECO intensity, Dec 2025
# ==========================================================================
cs = panel[panel.year == 2025][
    ["la_code", "la_name", "cum_eco_per1000", "imd_avg_score"]].dropna().copy()
cs["imd_q"] = pd.qcut(cs.imd_avg_score, 5, labels=False)
cs = cs.sort_values("cum_eco_per1000").reset_index(drop=True)

fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.bar(cs.index, cs.cum_eco_per1000, width=1.0,
       color=[ORDINAL5[q] for q in cs.imd_q], linewidth=0)
style_ax(ax)
ax.set_xlim(-2, len(cs) + 1)
ax.set_xlabel("England local authorities (n = 296), ranked by ECO delivery intensity")
ax.set_ylabel("Cumulative ECO measures per 1,000 households\n(Jan 2013 – Dec 2025)")
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in ORDINAL5]
ax.legend(handles, ["Q1 (least deprived)", "Q2", "Q3", "Q4", "Q5 (most deprived)"],
          title="IMD 2019 quintile", frameon=False, fontsize=7,
          title_fontsize=7.5, loc="upper left")
# selective direct labels: median and maximum LA
med_i = len(cs) // 2
max_i = len(cs) - 1
ax.annotate(f"median {cs.cum_eco_per1000[med_i]:.0f}",
            (med_i, cs.cum_eco_per1000[med_i]), xytext=(0, 14),
            textcoords="offset points", ha="center", fontsize=7, color=INK2,
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.6))
ax.annotate(f"{cs.la_name.iloc[max_i]} {cs.cum_eco_per1000.iloc[max_i]:.0f}",
            (max_i, cs.cum_eco_per1000.iloc[max_i]), xytext=(-8, 2),
            textcoords="offset points", ha="right", fontsize=7, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "Figure_1.png"))
plt.close(fig)
print("Figure_1.png written")

# ==========================================================================
# Figure 2 — binned scatter: ECO4-era intensity vs change in fuel poverty
# ==========================================================================
w = panel.pivot_table(index="la_code", columns="year",
                      values=["fp_rate", "eco_flow_per1000"])
ld = pd.DataFrame({
    "d_fp": w[("fp_rate", 2024)] - w[("fp_rate", 2021)],
    "eco4": (w[("eco_flow_per1000", 2022)] + w[("eco_flow_per1000", 2023)]
             + w[("eco_flow_per1000", 2024)]),
    "fp21": w[("fp_rate", 2021)],
}).dropna()
imd = panel[panel.year == 2021].set_index("la_code")["imd_avg_score"]
ld["imd"] = imd.reindex(ld.index)
ld = ld.dropna()


def binscatter(ax, x, y, slope_label):
    d = pd.DataFrame({"x": x, "y": y}).sort_values("x").reset_index(drop=True)
    d["bin"] = pd.qcut(d.x, 20, labels=False, duplicates="drop")
    b = d.groupby("bin")[["x", "y"]].mean()
    X = sm.add_constant(d.x)
    m = sm.OLS(d.y, X).fit(cov_type="HC1")
    ax.scatter(b.x, b.y, s=22, color=SERIES1, zorder=3,
               edgecolor=SURFACE, linewidth=0.8)
    xs = np.linspace(d.x.min(), d.x.max(), 50)
    ax.plot(xs, m.params.iloc[0] + m.params.iloc[1] * xs, color=INK2,
            linewidth=1.4)
    ax.annotate(f"slope = {m.params.iloc[1]:+.3f} pp per measure/1,000 hh\n"
                f"(robust se {m.bse.iloc[1]:.3f})",
                xy=(0.97, 0.95), xycoords="axes fraction", ha="right",
                va="top", fontsize=7, color=INK2)
    style_ax(ax)
    return m


fig, axes = plt.subplots(1, 2, figsize=(6.5, 2.9), sharey=False)
m_raw = binscatter(axes[0], ld.eco4, ld.d_fp, "raw")
axes[0].set_title("(a) Raw", loc="left", color=INK)
axes[0].set_xlabel("ECO measures per 1,000 households, 2022–2024")
axes[0].set_ylabel("Δ fuel poverty rate 2021 to 2024\n(percentage points, LILEE)")

ctrl = sm.add_constant(ld[["fp21", "imd"]])
rx = sm.OLS(ld.eco4, ctrl).fit().resid
ry = sm.OLS(ld.d_fp, ctrl).fit().resid
m_res = binscatter(axes[1], rx, ry, "residualised")
axes[1].set_title("(b) Residualised on baseline controls",
                  loc="left", color=INK)
axes[1].set_xlabel("ECO intensity 2022–2024 (residual)")
axes[1].set_ylabel("Δ fuel poverty rate (residual, pp)")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "Figure_2.png"))
plt.close(fig)
print(f"Figure_2.png written (raw slope {m_raw.params.iloc[1]:+.4f}, "
      f"residualised slope {m_res.params.iloc[1]:+.4f})")

# ==========================================================================
# Figure 3 — event-style: fuel poverty around the ECO4 rollout, by delivery
# ==========================================================================
q_hi = ld.eco4.quantile(0.75)
q_lo = ld.eco4.quantile(0.25)
hi_las = ld[ld.eco4 >= q_hi].index
lo_las = ld[ld.eco4 <= q_lo].index

lil = panel[(panel.year >= 2019) & (panel.year <= 2024)]
paths = {}
for name, las in [("Top quartile", hi_las), ("Bottom quartile", lo_las)]:
    sub = lil[lil.la_code.isin(las)]
    m = sub.groupby("year")["fp_rate"].mean()
    paths[name] = m - m[2021]  # normalise to 2021 (last pre-ECO4 year)

fig, ax = plt.subplots(figsize=(4.8, 3.1))
years = sorted(paths["Top quartile"].index)
ax.axvline(2021.5, color=MUTED, linewidth=0.9, linestyle=(0, (4, 3)))
ax.annotate("ECO4 starts\n(Apr 2022)", xy=(2021.55, 0.32), fontsize=7,
            color=MUTED, ha="left")
ax.axhline(0, color=AXIS, linewidth=0.8)
for (name, series), col in [(("Top quartile", paths["Top quartile"]), SERIES1),
                            (("Bottom quartile", paths["Bottom quartile"]),
                             SERIES2)]:
    ax.plot(series.index, series.values, color=col, linewidth=2,
            marker="o", markersize=4.5, markeredgecolor=SURFACE,
            markeredgewidth=0.8, label=f"{name} of ECO4-era delivery")
    ax.annotate(name, (series.index[-1], series.values[-1]),
                xytext=(6, 0), textcoords="offset points", fontsize=7.5,
                color=col, va="center", fontweight="bold")
style_ax(ax)
ax.set_xlim(2018.8, 2025.6)
ax.set_xlabel("Fuel poverty data year")
ax.set_ylabel("Fuel poverty rate relative to 2021\n(percentage points, LILEE)")
ax.legend(frameon=False, fontsize=7, loc="lower left")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "Figure_3.png"))
plt.close(fig)
print("Figure_3.png written")
print({k: {int(y): round(float(v), 3) for y, v in s.items()}
       for k, s in paths.items()})

# ==========================================================================
# Figure 4 — post-red-team: the control-battery collapse (Rev 3)
# Reads redteam_summary.json (produced by 05_redteam.py).
# ==========================================================================
import json  # noqa: E402

rt_path = os.path.join(PROC, "redteam_summary.json")
if os.path.exists(rt_path):
    rt = json.load(open(rt_path))
    specs = [
        # NB: this label must read "conventional estimate". The Rev 3 label
        # "(published headline)" was withdrawn (round-2 R2 Minor 3, R3):
        # nothing has been published and the label read as a prior-publication
        # claim. Do not reinstate it.
        ("LA + year FE\n(conventional estimate)", "H1_twfe_baseline"),
        ("+ region x year FE", "H2_twfe_region_x_year"),
        ("+ IMD x year", "H3_twfe_imd_x_year"),
        ("+ baseline FP x year", "H4_twfe_basefp_x_year"),
        ("Full battery\n(all of the above)", "H5_twfe_full"),
    ]
    labs = [s[0] for s in specs]
    co = [rt[s[1]]["coef"] for s in specs]
    se = [rt[s[1]]["se"] for s in specs]
    pv = [rt[s[1]]["p"] for s in specs]

    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    xs = np.arange(len(specs))
    # significant = filled blue; not significant = hollow
    for i, (c, s, p) in enumerate(zip(co, se, pv)):
        sig = p < 0.05
        ax.errorbar(i, c, yerr=1.96 * s, fmt="o", markersize=8,
                    color=SERIES1 if sig else MUTED,
                    markerfacecolor=SERIES1 if sig else SURFACE,
                    markeredgecolor=SERIES1 if sig else MUTED,
                    markeredgewidth=1.6, capsize=4, elinewidth=1.4,
                    zorder=3)
        # place the label beyond the far end of the CI whisker
        top = c + 1.96 * s
        bot = c - 1.96 * s
        if c < 0:
            ypos, off, va = bot, -6, "top"
        else:
            ypos, off, va = top, 6, "bottom"
        ax.annotate(f"{c:+.2f}\n{'p<0.05' if sig else f'p={p:.2f}'}",
                    (i, ypos), xytext=(0, off), textcoords="offset points",
                    ha="center", va=va, fontsize=7, color=INK2)
    ax.axhline(0, color=AXIS, linewidth=1.0)
    style_ax(ax)
    ax.set_xticks(xs)
    ax.set_xticklabels(labs, fontsize=7)
    ax.set_ylabel("Effect on official (LILEE) fuel-poverty rate\n"
                  "(pp per +100 ECO measures per 1,000 households)")
    ax.set_xlim(-0.6, len(specs) - 0.4)
    ax.margins(y=0.22)
    handles = [
        plt.Line2D([], [], marker="o", linestyle="", color=SERIES1,
                   markersize=8, label="significant at 5%"),
        plt.Line2D([], [], marker="o", linestyle="", color=MUTED,
                   markerfacecolor=SURFACE, markeredgecolor=MUTED,
                   markersize=8, label="not significant"),
    ]
    ax.legend(handles=handles, frameon=False, fontsize=7, loc="upper left")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "Figure_4.png"))
    plt.close(fig)
    print("Figure_4.png written (control-battery collapse: "
          f"{co[0]:+.2f} -> {co[-1]:+.2f})")

# ==========================================================================
# Figure 5 — Rev 5: the clean-controls cell AND its specification family,
# against the reclassification band. Reads round2_summary.json (produced by
# 06_round2.py) and attacks/envelope_check.json (produced by
# attacks/envelope_check.py via _shared-tools/candidate_space.py).
#
# WITHDRAWN IN REV 5. The Rev 4 version of this figure asserted a
# band-EXCLUSION result: that the clean-controls CI lay entirely above the
# reclassification band, so the published local rate registered LESS than
# the minimum mechanical reclassification. That was a family-wide claim made
# from ONE cell of a 252-cell space. Over the 72 admissible clean-controls
# cells the coefficient runs -1.3814 to +1.0807 and the deepest admissible
# lower limit is -2.2944, so the family OVERLAPS the band. The fifth column
# below is that family. Do not restore the exclusion reading.
# ==========================================================================
r2_path = os.path.join(PROC, "round2_summary.json")
env_path = os.path.join(HERE, "..", "attacks", "envelope_check.json")
if os.path.exists(r2_path) and os.path.exists(rt_path):
    r2s = json.load(open(r2_path))
    rt = json.load(open(rt_path))
    band_lo = rt["J_band_summary"]["min_pp"]
    band_hi = rt["J_band_summary"]["max_pp"]

    # the derived specification family, read off the envelope-check artefact
    fam = None
    if os.path.exists(env_path):
        ev = json.load(open(env_path))
        narrow = [c for c in ev["all_cells"]
                  if "region" in c["D_controls"]
                  and "imd_avg_score" in c["D_controls"]]
        fam = {
            "n": len(narrow),
            "b_lo": min(c["coef"] for c in narrow),
            "b_hi": max(c["coef"] for c in narrow),
            "L_lo": min(c["L"] for c in narrow),
            "U_hi": max(c["U"] for c in narrow),
        }

    specs5 = [
        ("LA + year FE\n(conventional estimate)",
         rt["H1_twfe_baseline"]["coef"], rt["H1_twfe_baseline"]["se"],
         rt["H1_twfe_baseline"]["p"], False),
        ("+ region x year FE",
         rt["H2_twfe_region_x_year"]["coef"], rt["H2_twfe_region_x_year"]["se"],
         rt["H2_twfe_region_x_year"]["p"], False),
        ("Clean controls\n(region x year + IMD x year)",
         r2s["O_clean_controls_headline"]["coef"],
         r2s["O_clean_controls_headline"]["se"],
         r2s["O_clean_controls_headline"]["p"], True),
        ("Full battery\n(adds baseline FP x year)",
         rt["H5_twfe_full"]["coef"], rt["H5_twfe_full"]["se"],
         rt["H5_twfe_full"]["p"], False),
    ]

    n_cols = len(specs5) + (1 if fam else 0)
    fig, ax = plt.subplots(figsize=(7.4 if fam else 6.5, 3.8))
    # the reclassification band, drawn as a negative-signed region
    ax.axhspan(-band_hi, -band_lo, color=SERIES2, alpha=0.13, zorder=0)
    # place the band label along the band's empty FLOOR: the right-hand side
    # now carries the specification-family column and the left the
    # conventional estimate's error bar.
    ax.annotate(f"pure-reclassification band\n({band_lo:.2f} to {band_hi:.2f} pp"
                f", sign-flipped)",
                xy=(0.30, -band_hi), xytext=(0, 6),
                xycoords=("axes fraction", "data"),
                textcoords="offset points", fontsize=6.8, color=INK2,
                va="bottom", ha="left")
    ax.axhline(0, color=AXIS, linewidth=1.0)

    for i, (lab, c, s, p, is_head) in enumerate(specs5):
        sig = p < 0.05
        col = SERIES1 if sig else MUTED
        ax.errorbar(i, c, yerr=1.96 * s, fmt="o",
                    markersize=10 if is_head else 8,
                    color=col, markerfacecolor=col if sig else SURFACE,
                    markeredgecolor=col,
                    markeredgewidth=2.2 if is_head else 1.6,
                    capsize=4, elinewidth=1.4, zorder=3)
        top, bot = c + 1.96 * s, c - 1.96 * s
        ypos, off, va = (bot, -6, "top") if c < 0 else (top, 6, "bottom")
        ax.annotate(f"{c:+.2f}\n{'p<0.05' if sig else f'p={p:.2f}'}",
                    (i, ypos), xytext=(0, off), textcoords="offset points",
                    ha="center", va=va, fontsize=7, color=INK2)

    labels = [s[0] for s in specs5]
    if fam:
        # the family is a RANGE over cells, not an estimate with a CI, so it
        # is drawn as a bar (coefficient range) inside a whisker (the deepest
        # and shallowest interval limits any admissible cell reaches).
        x = len(specs5)
        ax.vlines(x, fam["L_lo"], fam["U_hi"], color=INK2, linewidth=1.0,
                  zorder=3)
        ax.add_patch(plt.Rectangle((x - 0.16, fam["b_lo"]), 0.32,
                                   fam["b_hi"] - fam["b_lo"],
                                   facecolor="none", edgecolor=INK2,
                                   linewidth=1.6, zorder=4))
        ax.annotate(f"{fam['b_lo']:+.2f} to {fam['b_hi']:+.2f}\n"
                    f"({fam['n']} cells)",
                    (x, fam["U_hi"]), xytext=(0, 6),
                    textcoords="offset points", ha="center", va="bottom",
                    fontsize=7, color=INK2)
        ax.annotate(f"interval limits reach {fam['L_lo']:+.2f}",
                    (x, fam["L_lo"]), xytext=(0, -6),
                    textcoords="offset points", ha="center", va="top",
                    fontsize=6.8, color=INK2)
        labels.append("Clean-controls family\n(all admissible cells)")

    ax.set_xticks(np.arange(n_cols))
    ax.set_xticklabels(labels, fontsize=7)
    # mark the headline cell and the family
    ax.get_xticklabels()[2].set_color(SERIES1)
    ax.get_xticklabels()[2].set_fontweight("bold")
    if fam:
        ax.get_xticklabels()[-1].set_color(INK)
        ax.get_xticklabels()[-1].set_fontweight("bold")
    style_ax(ax)
    ax.set_ylabel("Effect on official (LILEE) fuel-poverty rate\n"
                  "(pp per +100 ECO measures per 1,000 households)")
    ax.set_xlim(-0.6, n_cols - 0.4)
    ax.margins(y=0.20)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "Figure_5.png"))
    plt.close(fig)
    msg = (f"Figure_5.png written (clean-controls headline cell "
           f"{r2s['O_clean_controls_headline']['coef']:+.3f}")
    if fam:
        msg += (f"; family over {fam['n']} admissible cells "
                f"{fam['b_lo']:+.4f} to {fam['b_hi']:+.4f}, deepest lower "
                f"limit {fam['L_lo']:+.4f}, against a band floor of "
                f"{band_lo:.2f} pp: the family OVERLAPS the band, the "
                f"Rev 4 exclusion is withdrawn")
    else:
        msg += "; envelope_check.json absent, family column omitted"
    print(msg + ")")
