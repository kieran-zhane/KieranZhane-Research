"""Visual abstract for UK-8: predicted vs realised sector ranking slopegraph.

Reads ONLY the processed pipeline outputs (no hard-coded statistics):
  data/processed/cbes_chart44_sectoral.csv     (authors' digitisation of BoE CBES Chart 4.4)
  data/processed/excess_by_cbes_sector.csv      (realised excess insolvencies, official definition)
  data/processed/redteam_baseline_family_rho.csv (baseline-family bound; the pre-trend flip)
  data/processed/redteam_rates_cbes.csv          (insolvency rates per active company)

The headline correlation, the sector-pre-trend flip and the rate-based correlation are all
computed/loaded from the processed outputs at run time, so the figure cannot drift from the
pipeline. The Rev 4 framing is the honest negative result (no positive information; sign not
robust), not the withdrawn "inversion" claim.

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

# The bound on the sign, read from the pipeline (never hard-coded).
family = pd.read_csv(PROCESSED / "redteam_baseline_family_rho.csv")
flip_rho = float(
    family.loc[family["baseline"].str.contains("Poisson", case=False), "spearman_rho"].iloc[0]
)

# Rate-based correlation, computed from the processed rate table.
rates = pd.read_csv(PROCESSED / "redteam_rates_cbes.csv")
rates = rates[rates["cbes_sector"] != "Rest of economy"]
rate_df = cbes.merge(rates[["cbes_sector", "pct_excess_rate"]], on="cbes_sector", how="inner")
assert len(rate_df) == 7, f"expected 7 CBES sectors for rates, got {len(rate_df)}"
rate_rho, _ = spearmanr(rate_df["late_action_pp"], rate_df["pct_excess_rate"])

DISPLAY = {
    "Petrol and gas extraction, mining and quarrying": "Oil & gas extraction, mining",
    "Manufacturing (other)": "Manufacturing (other)",
    "Manufacturing (coke and petrol)": "Manufacturing (coke & petrol)",
    "Gas, steam, electricity and AC supply": "Gas, steam & electricity supply",
    "Manufacturing (food)": "Manufacturing (food)",
    "Crop and animal production": "Crop & animal production",
    "Forestry and fishing": "Forestry & fishing",
}

# Okabe-Ito accents on the four sectors that carry the anatomy; grey otherwise.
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
fig, ax = plt.subplots(figsize=(10.0, 6.4))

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

# column headers, anchored over the label columns to avoid collision at the centre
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
    "Backtesting a supervisory climate stress test: the sector ranking\ncarried no positive information about the energy crisis",
    x=0.5, y=0.985, fontsize=14.5, fontweight="bold", color=INK,
)
ax.set_title(
    f"Spearman ρ = {rho:.2f} (n = 7, p = {p:.2f}), not significant. The negative sign is not robust: "
    f"it reverses to\n{flip_rho:+.2f} under sector-specific pre-trend counterfactuals and to "
    f"{rate_rho:+.2f} on insolvency rates per active company.",
    fontsize=10.5, color=MUTED, pad=24,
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

fig.subplots_adjust(left=0.24, right=0.76, top=0.82, bottom=0.12)
fig.savefig(OUT, dpi=300, facecolor="white")
print(f"wrote {OUT}")
print(f"headline Spearman rho = {rho:.3f}, p = {p:.4f}")
print(f"sector pre-trend (Poisson) rho = {flip_rho:+.3f}")
print(f"rate-based rho = {rate_rho:+.3f}")
print(df[["cbes_sector", "late_action_pp", "rank_pred", "pct_excess", "rank_real"]].to_string(index=False))
