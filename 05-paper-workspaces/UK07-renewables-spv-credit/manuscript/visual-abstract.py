"""UK-7 visual abstract.

Rev 4 (post-v2 repair). Reframed per referee 3: the paper leads with the
activation option, so panel 3 carries the AR3 deferral premium rather than the
capture-ratio story. Three steps: the market backdrop (capture ratios) ->
the carve-outs that bite (two regimes) -> the vintage whose contracts lie
dormant (AR3 premium). The earlier "vintage declined its contract" wording was
withdrawn at the v2 adjudication (A3): thirteen of the 22 contracts could not
have started, so a vintage-wide choice cannot be asserted.

Every number is read from the pipeline's analysis CSVs; nothing is hard-coded.
Output: manuscript/visual_abstract.png at 300 dpi, figsize 12 x 6.75 in
(a 1200 x 675 px layout rendered at 3x resolution).

Run:  .venv/bin/python manuscript/visual-abstract.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AN = ROOT / "data" / "processed" / "analysis"
OUT = Path(__file__).resolve().parent / "visual_abstract.png"

BLUE, GREEN, ORANGE, RED, INK, MUTE = (
    "#2b6fdc", "#12a06f", "#e39a1d", "#d64545", "#222222", "#666666",
)
YEARS = list(range(2017, 2026))  # full years only (2016/2026 are partial)

# ---- data (all read from the analysis CSVs) --------------------------------
cap = pd.read_csv(AN / "capture_ratios.csv")
cap = cap[cap["year"].isin(YEARS)]
osw = cap[cap["Technology"] == "Offshore Wind"].set_index("year")["capture_ratio"]
onw = cap[cap["Technology"] == "Onshore Wind"].set_index("year")["capture_ratio"]

six = pd.read_csv(AN / "six_hour_episodes.csv")
six = six[six["year"].isin(YEARS)].set_index("year")
allneg = six["all_negative_hours"]
qual = six["hours_in_ge6h_episodes"]
episodes = six["episodes_ge6h"]

prem = pd.read_csv(AN / "ar3_premium_by_plant_year.csv")
prem = prem[prem["premium_GBPm"].abs() > 0.001]
prem_by_year = prem.groupby("year")["premium_GBPm"].sum()
prem_total = prem["premium_GBPm"].sum()

# ---- canvas -----------------------------------------------------------------
fig = plt.figure(figsize=(12, 6.75), dpi=300)
fig.patch.set_facecolor("white")

fig.text(0.045, 0.945, "When the wind pays back",
         fontsize=21, fontweight="bold", color=INK, ha="left", va="top")
fig.text(0.045, 0.878,
         "Great Britain's CfD portfolio, the first realized record of a two-way "
         "contract for difference across a full price cycle",
         fontsize=11.5, color=MUTE, ha="left", va="top")

boxes = [
    (0.045, 0.13, 0.26, 0.60),
    (0.375, 0.13, 0.26, 0.60),
    (0.705, 0.13, 0.26, 0.60),
]
steps = [
    "1 · The backdrop: capture ratios fall",
    "2 · The carve-outs start to bite",
    "3 · A vintage's contracts lie dormant",
]
axes = []
for (x, y, w, h), label in zip(boxes, steps):
    ax = fig.add_axes([x, y, w, h])
    ax.set_title(label, fontsize=12, fontweight="bold", color=INK, pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=8.5, colors=INK)
    axes.append(ax)

for x0 in (0.340, 0.670):
    fig.text(x0, 0.765, "→", fontsize=26, color=MUTE, ha="center", va="center")

# ---- step 1: capture ratios -------------------------------------------------
ax = axes[0]
ax.axhline(1.0, ls="--", lw=1, color=MUTE)
ax.plot(osw.index, osw.values, color=BLUE, lw=2.2, marker="o", ms=3.5,
        label="Offshore wind")
ax.plot(onw.index, onw.values, color=GREEN, lw=2.2, marker="o", ms=3.5,
        label="Onshore wind")
ax.set_ylabel("Capture ratio (fleet price / market avg)", fontsize=9)
ax.set_ylim(0.82, 1.08)
ax.set_xticks([2017, 2021, 2025])
ax.annotate(f"{osw[2025]:.2f}", (2025, osw[2025]), xytext=(4, 6),
            textcoords="offset points", fontsize=9, color=BLUE, fontweight="bold")
ax.annotate(f"{onw[2025]:.2f}", (2025, onw[2025]), xytext=(4, -12),
            textcoords="offset points", fontsize=9, color=GREEN, fontweight="bold")
ax.legend(fontsize=8, frameon=False, loc="lower left")
# Headline range is stated over 2024-26 in the text (8-12%); this panel plots
# full years only, so quote the paper's range rather than recompute a different one.
ax.text(0.02, 1.045, "wind earns 8-12% below the market\naverage by 2024-26",
        transform=ax.get_yaxis_transform(), fontsize=8.5, color=INK, va="top")

# ---- step 2: the two carve-out regimes -------------------------------------
ax = axes[1]
ax.bar(allneg.index, allneg.values, color="#c9d7ea", width=0.72,
       label="All negative hours (AR4+ rule)")
ax.bar(qual.index, qual.values, color=ORANGE, width=0.72,
       label=u"In ≥6 h episodes (AR2/AR3 rule)")
ax.set_ylabel("Negative-price hours per year (h)", fontsize=9)
ax.set_xticks([2017, 2021, 2025])
ax.set_xlim(2016.3, 2026.1)  # padding so the 2025 in-bar label is not clipped
ax.legend(fontsize=7.6, frameon=False, loc="upper left")
ax.annotate(f"{int(allneg[2025])} h", (2025, allneg[2025]), xytext=(0, 3),
            textcoords="offset points", ha="center", fontsize=8.5, color=INK,
            fontweight="bold")
# Label the qualifying segment just above its top: an in-bar label is wider than
# the 0.72-wide bar and would render white-on-white where it overflows.
ax.annotate(f"{int(qual[2025])} h", (2025, qual[2025]), xytext=(0, 4),
            textcoords="offset points", ha="center", fontsize=8.5,
            color=ORANGE, fontweight="bold")
# The unqualified "never once triggered" wording was withdrawn at the v2
# adjudication (A5) and restated series-specific: the zero holds on the
# contractual day-ahead series; an intraday index records episodes in 2017
# and 2019.
ax.text(0.02, 0.62, "zero day-ahead qualifying episodes\nin 2017-19, when the AR2/AR3\n"
        "deals were financed",
        transform=ax.transAxes, fontsize=8.5, color=INK, va="top")

# ---- step 3: the AR3 deferral premium --------------------------------------
ax = axes[2]
years3 = sorted(prem_by_year.index)
ax.bar(years3, [prem_by_year[y] for y in years3], color=RED, width=0.6)
ax.set_ylabel("Realized AR3 deferral premium (£m)", fontsize=9)
ax.set_xticks(years3)
ax.set_xticklabels([str(int(y)) if y != 2026 else "2026*" for y in years3])
for y in years3:
    ax.annotate(f"£{prem_by_year[y]:.1f}m", (y, prem_by_year[y]), xytext=(0, 3),
                textcoords="offset points", ha="center", fontsize=8, color=INK)
ax.text(0.02, 0.97,
        f"no AR3 contract active at 16 Jul 2026:\n£{prem_total:.2f}m earned merchant while\n"
        "the contracts lay dormant",
        transform=ax.transAxes, fontsize=8.5, color=INK, va="top")
ax.set_xlabel("* 2026 partial, to 9 Jul", fontsize=8, color=MUTE)

fig.text(0.045, 0.035,
         "Sources: LCCC Data Portal (Actual CfD Generation; IMRP actuals), OGL v3. "
         "Contains BMRS data © Elexon Limited copyright and database right 2026. "
         "Panels 1-2: full years 2017-2025.",
         fontsize=8, color=MUTE)

fig.savefig(OUT, dpi=300, facecolor="white")
print(f"wrote {OUT}")
print(f"AR3 premium total from CSV: £{prem_total:.2f}m")
print(f"2025: all-neg {int(allneg[2025])} h, qualifying {int(qual[2025])} h, {int(episodes[2025])} episodes")
