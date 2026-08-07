"""Visual abstract for UK-8: predicted vs realised sector ranking slopegraph,
coloured by the chart's three PRINTED risk-channel classes.

Reads ONLY processed pipeline outputs and the verified v2 results object
(no hard-coded statistics):
  data/processed/cbes_chart44_sectoral.csv     (authors' digitisation of BoE CBES Chart 4.4)
  data/processed/excess_by_cbes_sector.csv      (realised excess insolvencies, official definition)
  data/processed/v2_chart44_classes.json        (printed classes, recovered from the raster)
  results/v2_results.json                       (pre-shock placebo median, A4)

The pooled correlation, its exact permutation p, the within-class correlations
and the placebo median are all computed/loaded at run time, so the figure
cannot drift from the pipeline. The Rev 5 framing is the adjudicated one: the
pooled negative is an artefact of crossing the three printed classes, within
which the projected ordering is exactly right at this specification, and the
same pooled negative appears in pre-shock windows (attacks/V2-ADJUDICATION.md).

Output: manuscript/visual_abstract.png (300 dpi).

Run:  .venv/bin/python manuscript/visual-abstract.py   (from the workspace root)
"""

import json
from itertools import permutations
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

rho, _asym_p = spearmanr(df["late_action_pp"], df["pct_excess"])

# exact two-sided permutation p (full enumeration, boundary in the tail)
_y = df["pct_excess"].to_numpy()
_x = df["late_action_pp"].to_numpy()
_cnt = _tot = 0
for _perm in permutations(range(7)):
    _r = spearmanr(_x, _y[list(_perm)]).statistic
    _tot += 1
    if abs(_r) >= abs(rho) - 1e-9:
        _cnt += 1
p_exact = _cnt / _tot

# the printed classes, recovered from the raster (never a hand list)
classes = json.loads((PROCESSED / "v2_chart44_classes.json").read_text())
CLASS_IDX = dict(zip(classes["sector_order"], classes["class_index_by_bar"]))
CLASS_NAME = {0: "Transition-vulnerable", 1: "Transition & physical",
              2: "Physical-vulnerable"}
df["cls"] = df["cbes_sector"].map(CLASS_IDX)
within = {}
for c, g in df.groupby("cls"):
    within[c] = spearmanr(g["late_action_pp"], g["pct_excess"]).statistic

# pre-shock placebo median (A4), from the verified v2 results object
v2 = json.loads((ROOT / "results" / "v2_results.json").read_text())
assert v2["paper"].startswith("UK-8"), "results object belongs to another paper"
placebo_median = float(v2["attacks"]["A4"]["median_rho_all_late_action_values"])

DISPLAY = {
    "Petrol and gas extraction, mining and quarrying": "Oil & gas extraction, mining",
    "Manufacturing (other)": "Manufacturing (other)",
    "Manufacturing (coke and petrol)": "Manufacturing (coke & petrol)",
    "Gas, steam, electricity and AC supply": "Gas, steam & electricity supply",
    "Manufacturing (food)": "Manufacturing (food)",
    "Crop and animal production": "Crop & animal production",
    "Forestry and fishing": "Forestry & fishing",
}

# Okabe-Ito, one colour per PRINTED class.
CLASS_COLOUR = {0: "#0072B2", 1: "#009E73", 2: "#D55E00"}
GREY = "#999999"
INK = "#1a1a1a"
MUTED = "#555555"

# ---------------------------------------------------------------- figure
fig, ax = plt.subplots(figsize=(10.0, 6.4))

for _, r in df.iterrows():
    sector = r["cbes_sector"]
    color = CLASS_COLOUR[r["cls"]]
    ax.plot(
        [0, 1],
        [r["rank_pred"], r["rank_real"]],
        color=color,
        lw=2.2,
        zorder=3,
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
    ax.text(
        -0.04,
        r["rank_pred"],
        f"{DISPLAY[sector]}  ·  {r['late_action_pp']:.1f} pp",
        ha="right",
        va="center",
        fontsize=10.5,
        color=INK,
    )
    ax.text(
        1.04,
        r["rank_real"],
        f"{r['pct_excess']:+.0f}%  ·  {DISPLAY[sector]}",
        ha="left",
        va="center",
        fontsize=10.5,
        color=INK,
    )

# class legend, in the printed order
handles = [plt.Line2D([0], [0], color=CLASS_COLOUR[c], lw=2.2, marker="o",
                      ms=7, markeredgecolor="white", markeredgewidth=1.5,
                      label=f"{CLASS_NAME[c]}  (within-class ρ = {within[c]:+.2f})")
           for c in (0, 1, 2)]
ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.16),
          frameon=False, fontsize=8.5, ncol=3, columnspacing=1.2,
          handletextpad=0.5,
          title="risk-channel classes as printed on Chart 4.4",
          title_fontsize=8.5)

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
    "Backtesting a supervisory climate stress test: pooling across the chart's\nprinted risk-channel classes manufactures the negative verdict",
    x=0.5, y=0.985, fontsize=14.5, fontweight="bold", color=INK,
)
ax.set_title(
    f"Pooled Spearman ρ = {rho:.2f} (n = 7, exact p = {p_exact:.2f}), but within every printed class the projected ordering\n"
    f"matches the realised ordering exactly (ρ = {min(within.values()):+.2f}), and the same pooled negative appears in\n"
    f"pre-shock placebo windows with no energy shock (median {placebo_median:+.2f}): the pooled sign is unidentified.",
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

fig.subplots_adjust(left=0.24, right=0.76, top=0.72, bottom=0.15)
fig.savefig(OUT, dpi=300, facecolor="white")
print(f"wrote {OUT}")
print(f"pooled Spearman rho = {rho:.3f}, exact permutation p = {p_exact:.4f}")
print("within-class rho:", {CLASS_NAME[c]: round(v, 3) for c, v in within.items()})
print(f"pre-shock placebo median (A4) = {placebo_median:+.3f}")
print(df[["cbes_sector", "cls", "late_action_pp", "rank_pred", "pct_excess", "rank_real"]].to_string(index=False))
