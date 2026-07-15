"""Visual abstract for UK-8: predicted vs realised sector ranking slopegraph.

Reads ONLY the processed pipeline outputs:
  data/processed/cbes_chart44_sectoral.csv   (authors' digitisation of BoE CBES Chart 4.4)
  data/processed/excess_by_cbes_sector.csv   (realised excess insolvencies, official definition)

Output: manuscript/visual_abstract.png (300 dpi).

Run:  .venv/bin/python manuscript/visual-abstract.py   (from the workspace root)
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
OUT = ROOT / "manuscript" / "visual_abstract.png"

# ---------------------------------------------------------------- data
cbes = pd.read_csv(PROCESSED / "cbes_chart44_sectoral.csv")
excess = pd.read_csv(PROCESSED / "excess_by_cbes_sector.csv")
excess = excess[excess["cbes_sector"] != "Rest of economy"]

df = cbes.merge(excess[["cbes_sector", "pct_excess"]], on="cbes_sector", how="inner")
assert len(df) == 7, f"expected 7 CBES sectors, got {len(df)}"

# rank 1 = most stressed (predicted) / largest realised excess
df["rank_pred"] = df["late_action_pp"].rank(ascending=False).astype(int)
df["rank_real"] = df["pct_excess"].rank(ascending=False).astype(int)

rho, p = spearmanr(df["late_action_pp"], df["pct_excess"])

DISPLAY = {
    "Petrol and gas extraction, mining and quarrying": "Oil & gas extraction, mining",
    "Manufacturing (other)": "Manufacturing (other)",
    "Manufacturing (coke and petrol)": "Manufacturing (coke & petrol)",
    "Gas, steam, electricity and AC supply": "Gas, steam & electricity supply",
    "Manufacturing (food)": "Manufacturing (food)",
    "Crop and animal production": "Crop & animal production",
    "Forestry and fishing": "Forestry & fishing",
}

# Okabe-Ito accents on the four sectors that carry the story; grey otherwise.
ACCENT = {
    "Manufacturing (food)": "#D55E00",
    "Crop and animal production": "#E69F00",
    "Petrol and gas extraction, mining and quarrying": "#0072B2",
    "Manufacturing (other)": "#009E73",
}
GREY = "#999999"
INK = "#1a1a1a"
MUTED = "#555555"

# ---------------------------------------------------------------- figure
fig, ax = plt.subplots(figsize=(10.0, 6.2))

for _, r in df.iterrows():
    sector = r["cbes_sector"]
    color = ACCENT.get(sector, GREY)
    emphasised = sector in ACCENT
    lw = 2.6 if emphasised else 1.8
    ax.plot(
        [0, 1],
        [r["rank_pred"], r["rank_real"]],
        color=color,
        lw=lw,
        zorder=3 if emphasised else 2,
        solid_capstyle="round",
    )
    ax.plot(
        [0, 1],
        [r["rank_pred"], r["rank_real"]],
        "o",
        color=color,
        ms=9,
        markeredgecolor="white",
        markeredgewidth=2,
        zorder=4,
    )
    weight = "bold" if emphasised else "normal"
    label_color = INK if emphasised else MUTED
    ax.text(
        -0.04,
        r["rank_pred"],
        f"{DISPLAY[sector]}  ·  {r['late_action_pp']:.1f} pp",
        ha="right",
        va="center",
        fontsize=10.5,
        color=label_color,
        fontweight=weight,
    )
    ax.text(
        1.04,
        r["rank_real"],
        f"{r['pct_excess']:+.0f}%  ·  {DISPLAY[sector]}",
        ha="left",
        va="center",
        fontsize=10.5,
        color=label_color,
        fontweight=weight,
    )

# column headers — anchored over the label columns to avoid collision at the centre
ax.text(
    -0.04, -0.05, "Predicted stress rank",
    ha="right", va="bottom", fontsize=12, fontweight="bold", color=INK,
)
ax.text(
    -0.04, 0.62, "CBES Late Action: change in cumulative\n30-year bank impairment rate",
    ha="right", va="bottom", fontsize=9, color=MUTED,
)
ax.text(
    1.04, -0.05, "Realised stress rank",
    ha="left", va="bottom", fontsize=12, fontweight="bold", color=INK,
)
ax.text(
    1.04, 0.62, "Excess company insolvencies, E&W,\n2021Q3–2024Q4 vs 2019 baseline",
    ha="left", va="bottom", fontsize=9, color=MUTED,
)

ax.set_xlim(-0.85, 1.85)
ax.set_ylim(7.6, -0.9)  # rank 1 at top
ax.axis("off")

fig.suptitle(
    "The first backtest: the climate stress-test sector ranking inverted",
    x=0.5, y=0.98, fontsize=15, fontweight="bold", color=INK,
)
ax.set_title(
    f"Spearman ρ = {rho:.2f} (n = 7, p = {p:.2f}) — negative in every computed variant, never significant",
    fontsize=11, color=MUTED, pad=26,
)

fig.text(
    0.5,
    0.015,
    "Predicted: authors' digitisation of Chart 4.4, Bank of England, Results of the 2021 Climate Biennial Exploratory Scenario "
    "(May 2022), © Bank of England (values re-plotted, ±0.5 pp).\n"
    "Realised: Insolvency Service record-level company insolvencies (official count definition), Open Government Licence v3. "
    "Rank 1 = most stressed.",
    ha="center",
    va="bottom",
    fontsize=8,
    color=MUTED,
)

fig.subplots_adjust(left=0.24, right=0.76, top=0.86, bottom=0.12)
fig.savefig(OUT, dpi=300, facecolor="white")
print(f"wrote {OUT}")
print(f"Spearman rho = {rho:.3f}, p = {p:.4f}")
print(df[["cbes_sector", "late_action_pp", "rank_pred", "pct_excess", "rank_real"]].to_string(index=False))
