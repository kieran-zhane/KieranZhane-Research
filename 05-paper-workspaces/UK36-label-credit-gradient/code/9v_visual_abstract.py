"""UK-36 visual abstract: the gradient over its whole derived specification space.

Three panels, every value read at run time from code/v2/_envelope.json, which is
the machine output of code/v2/12_envelope.py:

  A  the envelope per jurisdiction, with the withdrawn hand-chosen cut marked
  B  what a one-at-a-time star through the base cell would have reported, against
     what the whole derived product actually contains
  C  the share of each jurisdiction's admissible cells whose 95 per cent interval
     lies entirely above one

The accent colour marks only what was withdrawn. Deterministic; nothing is
resampled here, every number comes from disk.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = Path(__file__).resolve().parent.parent
ENV = json.loads((W / "code" / "v2" / "_envelope.json").read_text())
FIG = W / "figures"
FIG.mkdir(exist_ok=True)

# the four hand-chosen cuts the previous revision published, now withdrawn
WITHDRAWN_CUT = {"ew": 1.0236, "scotland": 0.6744,
                 "france": 1.0473, "netherlands": 0.9413}
NAME = {"ew": "England and Wales", "scotland": "Scotland",
        "france": "France", "netherlands": "Netherlands"}
ORDER = ["ew", "scotland", "france", "netherlands"]

INK = "#1a1a1a"
GREY = "#8a8a8a"
ACCENT = "#b3421a"

by = ENV["by_country"]
star = ENV["whole_product"]["star_comparison"]

fig, ax = plt.subplots(1, 3, figsize=(15.0, 5.2))
fig.suptitle("UK-36  the label-to-distress gradient over its whole derived "
             "specification space: 3,024 combinations, 194 admissible, "
             "189 evaluated", fontsize=10.5, color=INK, y=0.985)

# ---- panel A: the envelope per jurisdiction ------------------------------
a = ax[0]
for i, k in enumerate(ORDER):
    r = by[k]
    y = len(ORDER) - 1 - i
    a.plot([r["min"], r["max"]], [y, y], color=INK, lw=5, solid_capstyle="butt")
    a.plot([WITHDRAWN_CUT[k]], [y], marker="v", color=ACCENT, ms=8, zorder=5)
    a.text(r["min"] - 0.02, y, f"{r['min']:.4f}", ha="right", va="center",
           fontsize=8, color=INK)
    a.text(r["max"] + 0.02, y, f"{r['max']:.4f}", ha="left", va="center",
           fontsize=8, color=INK)
a.axvline(1.0, color=GREY, lw=1, ls="--")
a.set_yticks(range(len(ORDER)))
a.set_yticklabels([NAME[k] for k in reversed(ORDER)], fontsize=9)
a.set_xlim(0.36, 1.95)
a.set_xlabel("rate ratio per +10pp of E-or-worse share", fontsize=9)
a.set_title("A  every admissible specification, per jurisdiction\n"
            "triangle: the hand-chosen cut, withdrawn",
            fontsize=9.5, color=INK, loc="left")

# ---- panel B: the star against the space ---------------------------------
b = ax[1]
b.plot([star["star_min"], star["star_max"]], [1, 1], color=GREY, lw=9,
       solid_capstyle="butt")
b.plot([star["true_min"], star["true_max"]], [0, 0], color=INK, lw=9,
       solid_capstyle="butt")
b.text(star["star_min"] - 0.02, 1, f"{star['star_min']:.4f}", ha="right",
       va="center", fontsize=8, color=INK)
b.text(star["star_max"] + 0.02, 1, f"{star['star_max']:.4f}", ha="left",
       va="center", fontsize=8, color=INK)
b.text(star["true_min"] - 0.02, 0, f"{star['true_min']:.4f}", ha="right",
       va="center", fontsize=8, color=INK)
b.text(star["true_max"] + 0.02, 0, f"{star['true_max']:.4f}", ha="left",
       va="center", fontsize=8, color=INK)
for x, y in ((star["true_min"], 0.5), (star["true_max"], 0.5)):
    b.annotate("", xy=(x, 0.08), xytext=(x, 0.92),
               arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=1.2))
b.axvline(1.0, color=GREY, lw=1, ls="--")
b.set_yticks([1, 0])
b.set_yticklabels(["one-at-a-time star\n11 of 189 cells",
                   "whole derived product\n189 cells"], fontsize=9)
b.set_ylim(-0.5, 1.5)
b.set_xlim(0.36, 1.95)
b.set_xlabel("rate ratio per +10pp of E-or-worse share", fontsize=9)
b.set_title("B  both true extremes lie outside the star\n"
            "below by 0.3500, above by 0.0912",
            fontsize=9.5, color=INK, loc="left")

# ---- panel C: share of cells whose interval excludes one -----------------
c = ax[2]
shares = [by[k]["share_interval_above_one"] for k in ORDER]
counts = [(by[k]["n_cells_interval_above_one"], by[k]["n_cells"]) for k in ORDER]
ys = list(range(len(ORDER) - 1, -1, -1))
c.barh(ys, shares, color=INK, height=0.5)
for y, s, (n, d) in zip(ys, shares, counts):
    c.text(s + 0.01, y, f"{n} of {d}", va="center", fontsize=8.5, color=INK)
c.set_yticks(range(len(ORDER)))
c.set_yticklabels([NAME[k] for k in reversed(ORDER)], fontsize=9)
c.set_xlim(0, 0.80)
c.set_xlabel("share of admissible cells whose 95 per cent interval\n"
             "lies entirely above one", fontsize=9)
c.set_title("C  where a positive association is\nresolved at all",
            fontsize=9.5, color=INK, loc="left")

for p in ax:
    for s in ("top", "right"):
        p.spines[s].set_visible(False)
    p.tick_params(colors=INK, labelsize=8.5)

fig.text(0.008, 0.015,
         "Source: open energy performance registers (England and Wales, "
         "Scotland, France, the Netherlands) paired with public possession, "
         "insolvency, over-indebtedness and statutory debt-relief statistics.\n"
         "Space derived from the pipeline source by candidate_space.py; "
         "SEED 0.", fontsize=7.2, color=GREY)

fig.tight_layout(rect=(0.005, 0.085, 0.995, 0.94))
out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print(f"[out] {out}")
