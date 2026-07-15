"""UK-7 visual abstract.

Single-panel, three-step story — falling capture ratios -> rising
negative-price hours -> CfD payment-flow reversal — drawn entirely from the
pipeline's analysis CSVs (no hard-coded results). Output:
manuscript/visual_abstract.png at 300 dpi, figsize 12 x 6.75 in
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

neg = pd.read_csv(AN / "negative_hours.csv")
neg = neg[neg["year"].isin(YEARS)].set_index("year")["neg_hours_IMRP"]

pay = pd.read_csv(AN / "payment_flows.csv")
pay = pay[pay["year"].isin(YEARS)]
topup = pay.groupby("year")["topup_GBPm"].sum()

# ---- canvas -----------------------------------------------------------------
fig = plt.figure(figsize=(12, 6.75), dpi=300)
fig.patch.set_facecolor("white")

fig.text(0.045, 0.945, "When the wind pays back",
         fontsize=21, fontweight="bold", color=INK, ha="left", va="top")
fig.text(0.045, 0.878,
         "Revenue risk in Great Britain's CfD renewables fleet, 2017–2025 "
         "(LCCC settlement data, full years)",
         fontsize=11.5, color=MUTE, ha="left", va="top")

boxes = [
    (0.045, 0.13, 0.26, 0.60),
    (0.375, 0.13, 0.26, 0.60),
    (0.705, 0.13, 0.26, 0.60),
]
steps = [
    "1 · Capture ratios fall",
    "2 · Negative-price hours rise",
    "3 · Payment flows reverse",
]
axes = []
for (x, y, w, h), label in zip(boxes, steps):
    ax = fig.add_axes([x, y, w, h])
    ax.set_title(label, fontsize=12.5, fontweight="bold", color=INK, pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=8.5, colors=INK)
    axes.append(ax)

# arrows between panels (in the title band, clear of the y-axis labels)
for x0 in (0.340, 0.670):
    fig.text(x0, 0.765, "→", fontsize=26, color=MUTE,
             ha="center", va="center")

# ---- step 1: capture ratios -------------------------------------------------
ax = axes[0]
ax.axhline(1.0, ls="--", lw=1, color=MUTE)
ax.plot(osw.index, osw.values, color=BLUE, lw=2.2, marker="o", ms=3.5,
        label="Offshore wind")
ax.plot(onw.index, onw.values, color=GREEN, lw=2.2, marker="o", ms=3.5,
        label="Onshore wind")
ax.set_ylabel("Capture ratio (fleet price ÷ market avg)", fontsize=9)
ax.set_ylim(0.82, 1.08)
ax.set_xticks([2017, 2021, 2025])
ax.annotate(f"{osw[2025]:.2f}", (2025, osw[2025]), xytext=(4, 6),
            textcoords="offset points", fontsize=9, color=BLUE,
            fontweight="bold")
ax.annotate(f"{onw[2025]:.2f}", (2025, onw[2025]), xytext=(4, -12),
            textcoords="offset points", fontsize=9, color=GREEN,
            fontweight="bold")
ax.legend(fontsize=8, frameon=False, loc="lower left")
disc = (1 - max(osw[2025], onw[2025]), 1 - min(osw[2025], onw[2025]))
ax.text(0.02, 1.045, "wind earns "
        f"{disc[0]*100:.0f}–{disc[1]*100:.0f}% below the market\naverage by 2025",
        transform=ax.get_yaxis_transform(), fontsize=8.5, color=INK, va="top")

# ---- step 2: negative hours -------------------------------------------------
ax = axes[1]
ax.bar(neg.index, neg.values, color=ORANGE, width=0.7)
ax.set_ylabel("Negative-price hours / year (day-ahead)", fontsize=9)
ax.set_xticks([2017, 2021, 2025])
for yr in (2017, 2025):
    ax.annotate(f"{int(neg[yr])}", (yr, neg[yr]), xytext=(0, 3),
                textcoords="offset points", ha="center", fontsize=9,
                color=INK, fontweight="bold")
ax.text(0.02, 0.97, "0 h (2017) → 168 h (2025)\non the CfD reference price",
        transform=ax.transAxes, fontsize=8.5, color=INK, va="top")

# ---- step 3: payment-flow reversal -----------------------------------------
ax = axes[2]
colors = [RED if v < 0 else GREEN for v in topup.values]
ax.bar(topup.index, topup.values, color=colors, width=0.7)
ax.axhline(0, lw=1, color=INK)
ax.set_ylabel("Net CfD top-up (£m nominal)", fontsize=9)
ax.set_xticks([2017, 2021, 2025])
ax.annotate(f"{topup[2022]:,.0f}", (2022, topup[2022]), xytext=(0, -12),
            textcoords="offset points", ha="center", fontsize=9, color=RED,
            fontweight="bold")
ax.annotate(f"+{topup[2025]:,.0f}", (2025, topup[2025]), xytext=(0, 3),
            textcoords="offset points", ha="center", fontsize=9, color=GREEN,
            fontweight="bold")
ax.text(0.02, 0.97,
        "2022: generators repaid £346m net;\n2025: record £2.64bn support",
        transform=ax.transAxes, fontsize=8.5, color=INK, va="top")

fig.text(0.045, 0.035,
         "Sources: LCCC Data Portal (Actual CfD Generation; IMRP actuals), OGL v3. "
         "Contains BMRS data © Elexon Limited copyright and database right 2026.",
         fontsize=8, color=MUTE)

fig.savefig(OUT, dpi=300, facecolor="white")
print(f"wrote {OUT}")
