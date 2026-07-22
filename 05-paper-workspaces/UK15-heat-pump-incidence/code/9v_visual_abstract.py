"""UK-15 visual abstract: the corrected position after adversarial verification.

Four panels, each one verified fact read from the paper's own JSONs
(results/headline.json, results/attack.json, results/redteam_fixes.json):

  A  the well-powered null       C_IMD = +0.0173, its 95% interval and its MDE
  B  the null is cancellation    components of +/- 0.12 to 0.18 that sum to zero
  C  the value index is the gas  +0.1596 collapses under indirect standardisation
  D  the corrected ECO benchmark the withdrawn "order of magnitude" against the truth

Every panel shows the position AFTER the red-team fix pass, not before it. Where a
headline was weakened (panel D, and the quoted value interval in panel C) the naive
and the corrected value are both drawn, so that the correction is the visual point.
Withdrawn claims are the only thing drawn in the accent colour.

Deterministic; reads JSON only and computes nothing beyond a household total.
"""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

head = json.loads((RES / "headline.json").read_text())
atk = json.loads((RES / "attack.json").read_text())
rtf = json.loads((RES / "redteam_fixes.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9,
        "axes.edgecolor": INK,
        "axes.labelcolor": INK,
        "text.color": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "axes.titlesize": 10.5,
    }
)

CAP = dict(fontsize=8.1, color=MID, va="top", ha="left")


def caption(a, text, y=-0.235):
    a.text(0.0, y, text, transform=a.transAxes, **CAP)


def interval_row(a, y, ci, lo, hi, colour=INK, ms=5.5, lw=2.0, cap=0.10):
    """One point estimate with its 95 per cent bootstrap interval."""
    a.plot([lo, hi], [y, y], color=colour, lw=lw, solid_capstyle="butt", zorder=3)
    a.plot([lo, lo], [y - cap, y + cap], color=colour, lw=lw, zorder=3)
    a.plot([hi, hi], [y - cap, y + cap], color=colour, lw=lw, zorder=3)
    a.plot([ci], [y], "o", color=colour, ms=ms, zorder=4)


def despine(a, sides=("top", "right")):
    for s in sides:
        a.spines[s].set_visible(False)


fig, ax = plt.subplots(2, 2, figsize=(13.0, 8.6))
fig.subplots_adjust(
    left=0.150, right=0.985, top=0.905, bottom=0.200, wspace=0.46, hspace=0.62
)
fig.suptitle(
    "Who receives heat-pump subsidy in England? A well-powered null, and why an adoption "
    "concentration index does not identify incidence",
    fontsize=12.5,
    y=0.972,
)

# ---- A: the well-powered null ----------------------------------------------
a = ax[0, 0]
h = head["headline_C_IMD"]
ci, lo, hi, mde = h["ci"], h["lo95"], h["hi95"], h["mde_80pct"]
households = sum(r["households"] for r in head["decile_table_imd"])

a.axvspan(-mde, mde, color=LITE, alpha=0.55, lw=0, zorder=0)
a.vlines(0, -0.55, 0.80, color=INK, ls="--", lw=1.0, zorder=1)
interval_row(a, 0.0, ci, lo, hi, INK, ms=7, lw=2.6, cap=0.09)

a.text(ci, 0.30, f"C = {ci:+.4f}", ha="center", va="bottom", fontsize=11.5, color=INK)
a.text(lo, -0.16, f"{lo:+.4f}", ha="center", va="top", fontsize=8.2, color=MID)
a.text(hi, -0.16, f"{hi:+.4f}", ha="center", va="top", fontsize=8.2, color=MID)
a.annotate(
    "",
    xy=(-mde, -0.62),
    xytext=(mde, -0.62),
    arrowprops=dict(arrowstyle="<->", color=MID, lw=1.0),
)
a.text(
    0,
    -0.74,
    f"minimum detectable effect, |C| = {mde:.4f}",
    ha="center",
    va="top",
    fontsize=8.4,
    color=MID,
)
a.set_xlim(-0.054, 0.064)
a.set_ylim(-1.05, 0.80)
a.set_yticks([])
a.set_xlabel("concentration index across deprivation")
a.set_title("A. The deprivation index is a null with a stated resolution", loc="left")
caption(
    a,
    f"{h['n_events']:,} adoptions, {h['n_areas']:,} LSOAs, {round(households):,} households; bootstrap standard\n"
    f"error {h['se']:.4f} over 1,000 resamples at SEED = 0. A true gradient of |C| = {mde:.4f}\n"
    "or larger is excluded at 80 per cent power; a smaller one is not.",
)
despine(a, ("top", "right", "left"))

# ---- B: the null is cancellation, not flatness ------------------------------
b = ax[0, 1]
ten = atk["attack_A_observability"]["numerator_by_tenure"]
ru = {s["group"]: s for s in atk["attack_B_gas_rurality"]["imd_by_rural_urban"]["strata"]}
between = atk["attack_B_gas_rurality"]["imd_by_rural_urban"]["between_residual"]
rows_b = [
    ("aggregate, all detected", h, True),
    ("owner-occupied", ten["owner_occupied"]["C_IMD"], False),
    ("social rented", ten["social_rented"]["C_IMD"], False),
    ("within rural England", ru["rural"], False),
    ("within urban England", ru["urban"], False),
]
LABX = 0.205
for i, (lab, d, is_agg) in enumerate(rows_b):
    y = len(rows_b) - 1 - i
    cval = d.get("ci", d.get("C"))
    col = INK if is_agg else MID
    interval_row(b, y, cval, d["lo95"], d["hi95"], col)
    b.text(LABX, y, f"{cval:+.4f}", ha="left", va="center", fontsize=8.6, color=col)
b.axvline(0, color=INK, ls="--", lw=1.0)
b.set_yticks(range(len(rows_b)))
b.set_yticklabels([lab for lab, _, _ in rows_b][::-1], fontsize=8.8)
b.set_xlim(-0.235, 0.305)
b.set_ylim(-0.55, len(rows_b) - 0.45)
b.set_xticks([-0.2, -0.1, 0.0, 0.1])
b.set_xlabel("concentration index across deprivation")
b.set_title("B. The null is cancellation, not flatness", loc="left")
caption(
    b,
    "The aggregate zero is the sum of components of opposite sign. Within both\n"
    f"rural and urban England adoption is pro-deprived; the entire positive\n"
    f"aggregate is the between rural-urban term, {between:+.4f}.",
)
despine(b)

# ---- C: the value index is the gas grid ------------------------------------
c = ax[1, 0]
std = atk["attack_B_gas_rurality"]["indirect_standardisation"]
raw_v = atk["baseline"]["C_value"]
rows_c = [
    ("none (raw index)\nk = 0", raw_v),
    ("gas share, rural share\nk = 2", std["value_gas_rural"]["C_standardised"]),
    ("gas flag share, rural share\nk = 2", std["value_gasflag_rural"]["C_standardised"]),
    (
        "gas, gas squared, rural,\nflat share, floor area\nk = 5",
        std["value_gas_rural_stock"]["C_standardised"],
    ),
]
for i, (lab, d) in enumerate(rows_c):
    y = len(rows_c) - 1 - i
    col = INK if i == 0 else MID
    interval_row(c, y, d["ci"], d["lo95"], d["hi95"], col)
    c.text(
        d["hi95"] + 0.007,
        y,
        f"{d['ci']:+.4f}",
        ha="left",
        va="center",
        fontsize=8.6,
        color=col,
    )

# the superseded narrower lower limit, quoted in the old abstract and withdrawn
sup_lo = rtf["R2_value_interval_forensics"]["reported_headline_interval"][0]
c.plot([sup_lo], [3 - 0.24], "^", color=ACC, ms=5.5, zorder=5)
c.text(
    sup_lo - 0.006,
    3 - 0.30,
    f"superseded lower limit {sup_lo:+.4f}, withdrawn",
    ha="right",
    va="top",
    fontsize=7.8,
    color=ACC,
)
c.axvline(0, color=INK, ls="--", lw=1.0)
c.set_yticks(range(len(rows_c)))
c.set_yticklabels([lab for lab, _ in rows_c][::-1], fontsize=8.2)
c.set_xlim(-0.075, 0.225)
c.set_ylim(-0.55, len(rows_c) - 0.45)
c.set_xlabel("concentration index across LSOA median property value")
c.set_title("C. The property-value gradient is the gas grid, not wealth", loc="left")
caption(
    c,
    "Standardising on covariates for the physical suitability of the dwelling stock\n"
    "removes 80 to 93 per cent of the gradient. Two of them explain\n"
    f"{std['value_gas_rural']['deviance_explained'] * 100:.1f} per cent of the Poisson deviance in adoption counts.",
    y=-0.26,
)
despine(c)

# ---- D: the corrected ECO benchmark ----------------------------------------
d = ax[1, 1]
r1 = rtf["R1_order_of_magnitude"]
order = [
    ("within rural", "rural_within_hp_C_IMD"),
    ("new dwellings", "bus_window_new_dwelling_hp"),
    ("social rented", "social_rented_hp_C_IMD"),
    ("owner-occupied", "owner_occupied_hp_C_IMD"),
    ("pre-RHI retrofit", "pre_rhi_retrofit_hp"),
    ("RHI-era retrofit", "rhi_era_retrofit_hp"),
    ("no prior certificate", "no_prior_certificate_only_hp_C_IMD"),
    ("aggregate, BUS window", "bus_window_retrofit_hp_aggregate"),
]
labs = [f"{lab} ({r1['comparator_indices'][k]:+.4f})" for lab, k in order]
vals = [r1["ratio_eco_over_comparator"][k] for _, k in order]
ys = np.arange(len(labs))[::-1]
cols = [LITE if k == "bus_window_retrofit_hp_aggregate" else MID for _, k in order]
d.barh(ys, vals, color=cols, height=0.60, zorder=2)
for y, v in zip(ys, vals):
    d.text(v + 0.30, y, f"{v:.2f}x", va="center", ha="left", fontsize=8.6, color=INK)
d.vlines(10, -0.55, len(labs) + 0.70, color=ACC, ls="--", lw=1.4, zorder=4)
d.text(
    9.6,
    len(labs) + 0.52,
    'the withdrawn claim:\n"an order of magnitude larger"',
    ha="right",
    va="top",
    fontsize=8.2,
    color=ACC,
)
d.text(
    0.2,
    -0.62,
    "The one bar that clears the line does so only against a near-zero aggregate,\n"
    "so that ratio carries no information about magnitude.",
    ha="left",
    va="top",
    fontsize=7.9,
    color=MID,
)
d.set_yticks(ys)
d.set_yticklabels(labs, fontsize=8.4)
d.set_xlim(0, 17.6)
d.set_ylim(-1.95, len(labs) + 0.70)
d.set_xlabel("ratio of |C| for ECO assessments to |C| for each heat-pump population")
d.set_title("D. The benchmark, corrected: 1.4x to 2.3x, not tenfold", loc="left")
caption(
    d,
    f"ECO assessments reach C = {r1['C_eco_assessments']:+.4f} on the identical frame, with the identical\n"
    "estimator and bootstrap. Corrected statement: 1.4 to 2.3 times the largest\n"
    "heat-pump gradients measured here, and 14.4 times its own aggregate.",
    y=-0.26,
)
despine(d)

fig.text(
    0.5,
    0.042,
    "England and Wales domestic EPC register (23,568,263 certificates), DESNZ Boiler Upgrade Scheme statistics, "
    "IMD 2019, ONSPD and Land Registry Price Paid.",
    ha="center",
    fontsize=7.8,
    color=MID,
)
fig.text(
    0.5,
    0.019,
    "Position shown is after adversarial verification of 92 claims and the fix pass in "
    "code/9x_redteam_fixes.py; six claims withdrawn. SEED = 0 throughout.",
    ha="center",
    fontsize=7.8,
    color=MID,
)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
