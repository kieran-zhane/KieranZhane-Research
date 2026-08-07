"""
UK-11 visual abstract (Rev 5): targeting is real -> the estimate depends on the
specification chosen -> the specification family OVERLAPS the reclassification
band, so these statistics can neither exclude nor confirm pure definitional
reclassification.

REV 5 WITHDRAWAL. The Rev 4 visual abstract asserted that the clean-controls
interval lay BELOW the reclassification floor. WITHDRAWN, in these words: the
published local rate registers less than the minimum mechanical
reclassification local delivery would produce. WITHDRAWN because it was a
claim about a family of specifications made from ONE
cell of it. Deriving the family from code/v2/a2_interval.py by AST inspection
gives 252 admissible cells; over the 72 that satisfy the paper's own definition
of clean controls the coefficient runs -1.3814 (se 0.4658, p 0.0033) to +1.0807
and the deepest admissible lower limit is -2.2944, so the family CONTAINS the
0.87 to 3.88 pp band. The exclusion is withdrawn and panel 3 is rebuilt. Do not
restore it. See attacks/ENVELOPE-CHECK.md and the Rev 5 box in RESULTS.md.

Retained from Rev 4: the headline cell rests on CLEAN, pre-determined controls
(region x year FE + IMD x year), not on the full battery, because baseline fuel
poverty x year is treatment-exposed (55.3% of stock predates the 2019
"baseline"); the "+0.585 = convergence signature" reading stays withdrawn; the
band's floor rests on a pre-treatment fuel-poverty share published at no
geography.

Three panels. Panels 1 and 2 read every number at runtime from the processed
pipeline outputs (analysis_summary.json, redteam_summary.json,
round2_summary.json); panel 3 additionally reads the derived family from
attacks/envelope_check.json, so it cannot drift from the envelope check.
Nothing is hard-coded or simulated.

  Panel 1  ECO delivery intensity by IMD 2019 quintile (targeting; Section 6.1).
  Panel 2  The battery at one cell: the conventional -1.76 pp estimate halves
           under region x year FE and is +0.08 (p = 0.69) on clean controls;
           the full battery agrees (Section 6.2).
  Panel 3  That cell against its own specification family, and the family
           against the pure-reclassification band: they overlap, so neither
           exclusion nor containment is available (Sections 6.2 and 6.4).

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
with open(os.path.join(PROC, "round2_summary.json")) as f:
    r2 = json.load(f)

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

# ---- Panel 2 data: the battery, ending on the clean-controls headline ------
# Four specifications, mirroring manuscript Figure 5. The clean-controls row is
# read from round2 O_clean_controls_headline; the others from redteam H.
clean = r2["O_clean_controls_headline"]
SPECS = [
    ("LA + year FE\n(conventional)", rt["H1_twfe_baseline"], False),
    ("+ region\nx year FE",          rt["H2_twfe_region_x_year"], False),
    ("Clean controls\n(region x year\n+ IMD x year)", clean, True),   # headline
    ("Full\nbattery", rt["H5_twfe_full"], False),
]
labels = [s[0] for s in SPECS]
coefs = np.array([s[1]["coef"] for s in SPECS])
ses = np.array([s[1]["se"] for s in SPECS])
ps = np.array([s[1]["p"] for s in SPECS])
is_headline = np.array([s[2] for s in SPECS])

# ---- Panel 3 data: reclassification band, headline cell, and the family ----
band_lo = rt["J_band_summary"]["min_pp"]
band_hi = rt["J_band_summary"]["max_pp"]
conventional = rt["J_band_summary"]["headline_twfe_pp"]        # -1.7587 (pp)
clean_coef = clean["coef"]
clean_ci = clean["ci95"]                                        # [-0.300, +0.451]

# The derived specification family (Rev 5). Read from the envelope-check
# artefact so this figure cannot state a range the check does not support.
ENV = os.path.join(HERE, "..", "attacks", "envelope_check.json")
if not os.path.exists(ENV):
    raise SystemExit(
        "attacks/envelope_check.json is missing. Panel 3 reports the derived "
        "specification family and must not be drawn without it: the Rev 4 "
        "single-cell exclusion reading it replaced is withdrawn.")
_cells = json.load(open(ENV))["all_cells"]
_narrow = [c for c in _cells
           if "region" in c["D_controls"] and "imd_avg_score" in c["D_controls"]]
fam_n = len(_narrow)
fam_b_lo = min(c["coef"] for c in _narrow)
fam_b_hi = max(c["coef"] for c in _narrow)
fam_L_lo = min(c["L"] for c in _narrow)
fam_U_hi = max(c["U"] for c in _narrow)
fam_deep = min(_narrow, key=lambda c: c["coef"])
fam_sig_neg = sum(1 for c in _narrow if c["coef"] < 0 and c["p"] < 0.05)

# Rev 5 guards, replacing the withdrawn exclusion assertions. These fail loudly
# if a future run ever makes the exclusion look available again.
assert fam_n == 72, f"clean-controls family is {fam_n} cells, expected 72"
assert fam_L_lo < -band_lo, (
    "the family's deepest lower limit no longer reaches the band floor; the "
    "Rev 5 overlap reading would need rechecking before this figure is used")

# ---- Style ----------------------------------------------------------------
BLUES = ["#c6dbef", "#9ecae1", "#6baed6", "#3182bd", "#08519c"]
BLUE = "#1965b0"
GREEN = "#1b7837"
GREY = "#9a9a9a"
BAND = "#a6dba0"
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

# ---- Panel 2: the estimate is a null on clean controls ---------------------
ax = axes[1]
xs = np.arange(len(SPECS))
ax.axhline(0, color="#999999", lw=0.9)
sig = ps < 0.05
for xi, c, s, p, hl in zip(xs, coefs, ses, ps, is_headline):
    col = GREEN if hl else (BLUE if p < 0.05 else GREY)
    mfc = col if (p < 0.05 or hl) else "white"
    ax.errorbar(xi, c, yerr=1.96 * s, fmt="o", color=col, ecolor=col,
                mfc=mfc, mec=col, elinewidth=1.6, capsize=3,
                ms=8.0 if hl else 6.5, zorder=4 if hl else 3)
    lab = f"{c:+.2f}\n" + ("p < 0.05" if p < 0.05 else f"p = {p:.2f}")
    if c < 0:
        ax.text(xi + 0.17, c, lab, ha="left", va="center", fontsize=8.2, color=INK)
    else:
        ax.text(xi, c + 1.96 * s + 0.12, lab, ha="center", va="bottom",
                fontsize=8.2, color=(GREEN if hl else INK),
                fontweight="bold" if hl else "normal")
ax.set_xticks(xs)
ax.set_xticklabels(labels, fontsize=7.4)
ax.set_ylabel("Effect on official (LILEE) fuel-poverty rate\n"
              "(pp per +100 ECO measures/1,000 hh)", fontsize=8.5)
ax.set_title("2 | One cell of the specification family", loc="left", pad=8)
ax.set_ylim(-2.95, 1.75)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", lw=0.7)
ax.set_axisbelow(True)
ax.text(2, -2.75, "controls fixed\nbefore delivery", ha="center", va="bottom",
        fontsize=7.8, color=GREEN)

# ---- Panel 3: the family overlaps the reclassification band ----------------
# Coefficient scale (negative = reduction). Band sign-flipped to [-hi, -lo].
ax = axes[2]
ax.axhspan(-band_hi, -band_lo, color=BAND, alpha=0.45, zorder=1)
ax.text(0.52, -band_hi + 0.16,
        f"pure reclassification would produce\n{band_lo:.2f} to {band_hi:.2f} pp (as a reduction)",
        ha="center", va="bottom", fontsize=8.2, color="#254a1f", zorder=4)
ax.axhline(0, color="#999999", lw=0.9)
# conventional estimate, inside the band
ax.plot(0.22, conventional, "o", color=BLUE, ms=8, zorder=5)
ax.text(0.22, conventional - 0.28,
        f"conventional\n{conventional:+.2f}", ha="center", va="top",
        fontsize=8.2, color=BLUE, zorder=5)
# the headline CELL, with its CI
ax.errorbar(0.55, clean_coef,
            yerr=[[clean_coef - clean_ci[0]], [clean_ci[1] - clean_coef]],
            fmt="o", color=GREEN, ecolor=GREEN, mfc="white", mec=GREEN,
            elinewidth=1.8, capsize=4, ms=8.5, zorder=5)
ax.text(0.55, clean_ci[1] + 0.12,
        f"headline cell\n{clean_coef:+.2f} (p = {clean['p']:.2f})",
        ha="center", va="bottom", fontsize=8.2, color=GREEN,
        fontweight="bold", zorder=5)
# the FAMILY: a coefficient-range box inside an interval-limit whisker
ax.vlines(0.82, fam_L_lo, fam_U_hi, color=INK, lw=1.1, zorder=5)
ax.add_patch(plt.Rectangle((0.82 - 0.055, fam_b_lo), 0.11,
                           fam_b_hi - fam_b_lo, facecolor="none",
                           edgecolor=INK, lw=1.8, zorder=6))
ax.text(0.82, fam_U_hi + 0.14,
        f"{fam_n} cells: {fam_b_lo:+.2f} to {fam_b_hi:+.2f}",
        ha="center", va="bottom", fontsize=8.2, color=INK,
        fontweight="bold", zorder=6)
ax.set_xlim(0, 1.05)
ax.set_ylim(-6.3, 2.7)
ax.set_xticks([])
ax.set_ylabel("Effect on official fuel-poverty rate\n"
              "(pp per +100 ECO measures/1,000 hh)", fontsize=8.5)
ax.set_title("3 | The family overlaps the band", loc="left", pad=8)
ax.text(0.5, 0.215,
        f"One cell says {clean_coef:+.2f}. Its family reaches "
        f"{fam_b_lo:+.2f} (p = {fam_deep['p']:.3f}),\nwith interval limits to "
        f"{fam_L_lo:+.2f}, so it overlaps the band. These\nstatistics can "
        "neither exclude nor confirm reclassification.",
        transform=ax.transAxes, ha="center", va="top", fontsize=8.1,
        color=INK)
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
         "by code/03_analysis.py, 05_redteam.py and 06_round2.py.",
         fontsize=7.5, color=MUT)

out = os.path.join(HERE, "visual_abstract.png")
fig.savefig(out, dpi=300)
print(f"saved {out}")
print(f"  panel 1: quintiles {qmeans.round(1).tolist()}, ratio {ratio:.2f}")
print(f"  panel 2: {[round(c,3) for c in coefs]} (clean-controls headline = {clean_coef:+.4f}, p={clean['p']:.3f})")
print(f"  panel 3: band {band_lo:.3f}-{band_hi:.3f}, conventional {conventional:+.3f}, "
      f"headline cell {clean_coef:+.4f} CI [{clean_ci[0]:.3f},{clean_ci[1]:.3f}]; "
      f"family over {fam_n} admissible cells {fam_b_lo:+.4f} to {fam_b_hi:+.4f}, "
      f"limits [{fam_L_lo:+.4f},{fam_U_hi:+.4f}], {fam_sig_neg} significantly "
      f"negative -> the family OVERLAPS the band (Rev 4 exclusion withdrawn)")
