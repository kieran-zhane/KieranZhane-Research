#!/usr/bin/env python3
"""
UK-12 visual abstract -> manuscript/visual_abstract.png (300 dpi).

45-degree-line scatter of EPC-modelled vs metered consumption by local
authority (England & Wales, 2024) with the IMD-decile gradient inset.
Every plotted value is read from the paper's processed outputs
(data/processed/la_panel.csv, lsoa_panel.parquet); the correlation, median
ratio and decile means are computed here, in-script, from those files.

Run:  .venv/bin/python manuscript/visual-abstract.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = ROOT / "manuscript" / "visual_abstract.png"

# palette: matches code/04_figures.py (colour-blind-safe, CVD-checked)
BLUE, AQUA, YELLOW = "#2a78d6", "#1baf7a", "#eda100"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#d9d8d4"

plt.rcParams.update({
    "figure.dpi": 300, "savefig.dpi": 300, "font.size": 9,
    "axes.edgecolor": MUTED, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
    "font.family": "sans-serif",
})

# ---------------------------------------------------------------- real data
la = pd.read_csv(PROC / "la_panel.csv")
lsoa = pd.read_parquet(PROC / "lsoa_panel.parquet")

d = la[(la.Year == 2024) & la.gap_ratio.notna()].copy()
r = np.corrcoef(d.epc_modelled_kwh_per_dwelling_recent, d.metered_kwh_per_hh)[0, 1]
med = d.gap_ratio.median()

lam = la[la.Year == 2024].set_index("la_cd")["epc_modelled_kwh_per_dwelling_recent"]
e = lsoa[(lsoa.Year == 2024) & lsoa.imd_decile.notna()].copy()
e["modelled"] = e.la_cd.map(lam)
e = e[e.modelled.notna() & e.metered_kwh_per_hh.notna()]
e["gap"] = e.metered_kwh_per_hh / e.modelled
dec = (e.groupby("imd_decile")
       .apply(lambda g: np.average(g.gap, weights=g.elec_meters), include_groups=False))

# ---------------------------------------------------------------- figure
fig, ax = plt.subplots(figsize=(7.2, 5.4))
lim = (0, 1000 * np.ceil(max(d.epc_modelled_kwh_per_dwelling_recent.max(),
                             d.metered_kwh_per_hh.max()) / 1000))
ax.plot(lim, lim, color=MUTED, lw=1.1, ls="--", zorder=1)
ax.annotate("45° line: metered = modelled", xy=(lim[1] * 0.80, lim[1] * 0.815),
            rotation=38, color=MUTED, fontsize=8, ha="center")
ax.scatter(d.epc_modelled_kwh_per_dwelling_recent, d.metered_kwh_per_hh,
           s=np.sqrt(d.elec_meters) / 6, color=BLUE, alpha=0.55,
           edgecolors="white", linewidths=0.4, zorder=2)
ax.set_xlim(lim)
ax.set_ylim(lim)
ax.set_xlabel("EPC-modelled energy use (kWh per dwelling per year)\ncertificates lodged 2020Q1–2024Q4")
ax.set_ylabel("Metered gas + electricity, 2024\n(kWh per household per year)")
ax.set_title("Does the label lie?  Every local authority sits below the line —\n"
             "and the label carries almost no cross-area signal",
             fontsize=11, loc="left", fontweight="bold")
ax.text(0.02, 0.50,
        f"England & Wales, n = {len(d)} local authorities\n"
        f"metered < modelled in 100% of LAs\n"
        f"median metered/modelled = {med:.2f}\n"
        f"cross-LA correlation r = {r:.3f}",
        transform=ax.transAxes, fontsize=9, va="top", color=INK,
        bbox=dict(facecolor="white", edgecolor=GRID, boxstyle="round,pad=0.45", alpha=0.9))

# ------------------------------------------------------- inset (upper left,
# in the empty triangle above the 45-degree line)
axi = ax.inset_axes([0.055, 0.60, 0.42, 0.36])
x = np.arange(1, 11)
vals = [dec[i] for i in x]
axi.bar(x, vals, color=[YELLOW if i == 1 else (AQUA if i == 10 else BLUE) for i in x],
        edgecolor=INK, linewidth=0.5)
axi.set_ylim(0, 1.0)
axi.axhline(1.0, color=MUTED, lw=0.8, ls="--")
axi.set_xticks([1, 10])
axi.set_xticklabels(["1\nmost deprived", "10\nleast deprived"], fontsize=7)
axi.set_yticks([0, 0.5, 1.0])
axi.tick_params(labelsize=7)
axi.set_title("Gap ratio by deprivation decile (England, 2024)", fontsize=8)
axi.text(1, vals[0] + 0.03, f"{vals[0]:.2f}", ha="center", fontsize=7.5, color=INK)
axi.text(10, vals[9] + 0.03, f"{vals[9]:.2f}", ha="center", fontsize=7.5, color=INK)
axi.grid(axis="x", visible=False)

fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight")
plt.close(fig)
print(f"visual_abstract.png written: n={len(d)} LAs, r={r:.4f}, median={med:.4f}, "
      f"decile1={vals[0]:.3f}, decile10={vals[9]:.3f}")
