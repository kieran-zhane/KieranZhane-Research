#!/usr/bin/env python3
"""UK-35 visual abstract. REBUILT 2026-08-12 against the certified claim set.

The earlier version of this script drew the attack walk-down to a
least-favourable cut, a renovation-proof floor split into an assumption-free and
a symmetric-noise half, and a kappa panel used as a reliability verdict. The
protocol-v2 run overturned the claims all three rested on (K4, K5, and the
symmetric-noise floor was dropped before testing), so none of them is drawn any
more.

The four panels now carry the four things the paper actually establishes:

  A  the rate is not a number       the disagreement rate over every cell of the
                                    specification space derived from the code,
                                    against the one-at-a-time star and the base
                                    cell (code/v2/_envelope.json)
  B  the rate is dated              the standardised England and Wales monthly
                                    series and its fitted slope, against the
                                    French null (results/v2/a03_trend.json)
  C  the shape is stable            flip share at all six adjacent-band
                                    boundaries (results/v2/a06_bandc.json)
  D  one window is not enough       between-month over within-month variation
                                    across the filter grid, minimum marked
                                    (results/v2/a11_between_month.json)

Every number is read from the results files. Deterministic, SEED=0, no network:
byte-identical on re-run. Writes figures/visual_abstract.png.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parent.parent
RESV2 = ROOT / "results" / "v2"
ENV = ROOT / "code" / "v2" / "_envelope.json"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "axes.titlesize": 9.5,
    "text.color": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "axes.linewidth": 0.8,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "svg.hashsalt": "uk35",
})

env = json.loads(ENV.read_text())
a03 = json.loads((RESV2 / "a03_trend.json").read_text())["real"]
a06 = json.loads((RESV2 / "a06_bandc.json").read_text())["real_unweighted"]
a11 = json.loads((RESV2 / "a11_between_month.json").read_text())["real"]

fig, axes = plt.subplots(2, 2, figsize=(11.0, 7.4))
axA, axB, axC, axD = axes.ravel()

# ---------------------------------------------------------------- A: envelope
rows = [("England and Wales", env["S1_england_wales"]),
        ("France", env["S2_france"])]
for i, (name, s) in enumerate(rows):
    y = 1 - i
    lo, hi = s["min"]["value"] * 100, s["max"]["value"] * 100
    sc = s["star_comparison"]
    slo, shi = sc["star_min"] * 100, sc["star_max"] * 100
    base = s["base_cell_value"] * 100
    axA.hlines(y, lo, hi, color=LITE, lw=13, zorder=1)
    axA.hlines(y, slo, shi, color=MID, lw=13, zorder=2)
    axA.plot([base], [y], "o", color=ACC, ms=7, zorder=3)
    axA.text(lo - 1.2, y, f"{lo:.4f}", ha="right", va="center", fontsize=7.6,
             color=ACC)
    axA.text(hi + 1.2, y, f"{hi:.4f}", ha="left", va="center", fontsize=7.6,
             color=ACC)
    axA.text(base, y + 0.24, f"base cell {base:.2f}", ha="center", fontsize=7.4,
             color=ACC)
    axA.text(2, y - 0.30, f"{name}, {s['n_cells_evaluated']} cells; the star "
                          f"reaches {sc['n_star_cells_evaluated']}",
             fontsize=7.6, color=INK)
axA.set_ylim(-0.65, 1.65)
axA.set_yticks([])
axA.set_xlim(0, 72)
axA.set_xlabel("band-disagreement rate, per cent")
axA.spines[["top", "right", "left"]].set_visible(False)
axA.set_title("A. The rate is not a number: every cell of the derived\n"
              "specification space (pale) against the one-at-a-time star (dark)",
              loc="left")

# ------------------------------------------------------------------ B: dated
ew = a03["england_wales"]
fr = a03["france"]
kept = [m for m in ew["monthly"] if m["covered_mass"] >= 0.80]
# x is the CALENDAR month index, not the position, so the months the coverage
# floor drops leave a real gap on the axis, which is what the fit sees
mi = np.array([(int(m["month"][:4]) * 12 + int(m["month"][5:7])) for m in kept],
              dtype=float)
mi = mi - mi.min()
ys = np.array([m["std_rate_pp"] for m in kept])
axB.plot(mi, ys, "o", ms=3.4, color=MID)
sl = ew["slope_standardised"]
line_x = np.array([mi.min(), mi.max()])
axB.plot(line_x, sl["intercept"] + sl["slope"] * line_x, "-", color=ACC, lw=1.6)
ticks = [0, 12, 24, 36, 48, 60, 72, 84, 96, 108, 120]
axB.set_xticks([t for t in ticks if t <= mi.max()],
               [f"{2014 + (8 - 1 + t) // 12}-{(8 - 1 + t) % 12 + 1:02d}"
                for t in ticks if t <= mi.max()],
               rotation=45, ha="right", fontsize=7)
axB.set_xlabel("calendar month index; gaps are months the coverage floor drops")
axB.set_ylabel("standardised disagreement rate, per cent")
axB.spines[["top", "right"]].set_visible(False)
axB.set_title(
    f"B. The rate is dated: England and Wales rises "
    f"{sl['slope']:.4f} points a month\n"
    f"(HAC {sl['lo']:.4f} to {sl['hi']:.4f}, {sl['n_months']} of "
    f"{ew['months_all']} months clear the coverage floor); France "
    f"{fr['slope_standardised']['slope']:.4f}, "
    f"{fr['slope_standardised']['lo']:.4f} to "
    f"{fr['slope_standardised']['hi']:.4f}, a null",
    loc="left", fontsize=8.6)

# ---------------------------------------------------------------- C: boundary
cuts = a06["cuts"]
names = sorted(cuts, key=lambda c: -cuts[c]["flip_share"])
vals = np.array([cuts[c]["flip_share"] for c in names]) * 100
lo = np.array([cuts[c]["wilson95_lo"] for c in names]) * 100
hi = np.array([cuts[c]["wilson95_hi"] for c in names]) * 100
y = np.arange(len(names))[::-1]
axC.barh(y, vals, color=[ACC if c == a06["largest"] else MID for c in names],
         height=0.6)
axC.errorbar(vals, y, xerr=[vals - lo, hi - vals], fmt="none", ecolor=INK,
             elinewidth=0.9, capsize=2.2)
for yi, v in zip(y, vals):
    axC.text(v + 0.4, yi, f"{v:.2f}", va="center", fontsize=7.4)
axC.set_yticks(y, [c.replace("|", " to ") for c in names])
axC.set_xlim(0, hi.max() * 1.2)
axC.set_xlabel("per cent of base-cell pairs straddling the boundary")
axC.spines[["top", "right"]].set_visible(False)
axC.set_title(
    f"C. The shape is stable: {a06['largest'].replace('|', ' to ')} is the most "
    f"exposed of six,\nexcess exposure {a06['excess_exposure_E']:.4f} over the "
    f"mean of the other five", loc="left")

# ------------------------------------------------------------------ D: window
grid = a11["grid"]
keys = list(grid)
ratios = [grid[k]["ratio"] for k in keys]
argmin = a11["argmin_cell"]
x = np.arange(len(keys))
axD.bar(x, ratios, color=[ACC if k == argmin else MID for k in keys], width=0.62)
axD.axhline(a11["minimum_ratio"], color=ACC, ls="--", lw=1.0)
axD.text(len(keys) - 0.4, max(ratios) * 0.94,
         f"minimum over the grid {a11['minimum_ratio']:.4f}", ha="right",
         fontsize=7.6, color=ACC)
axD.set_xticks(x, [k.replace("min_n_", "n>=").replace("|", "\n") for k in keys],
               fontsize=6.6)
axD.set_ylabel("between-month sd over mean within-month sd")
axD.spines[["top", "right"]].set_visible(False)
axD.set_title("D. One window is not enough: month-to-month variation against\n"
              "the binomial variation a single window's interval carries",
              loc="left")

fig.suptitle("The England and Wales and French energy-label disagreement rate: "
             "specification, date, basis, and the one thing that holds",
             fontsize=11, y=0.995)
fig.tight_layout(rect=(0, 0, 1, 0.975))
out = FIG / "visual_abstract.png"
fig.savefig(out, bbox_inches="tight")
plt.close(fig)
print("wrote", out)
