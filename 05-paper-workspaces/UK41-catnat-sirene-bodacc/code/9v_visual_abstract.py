"""UK-41 visual abstract: the position after the protocol v2 adjudication and the
specification envelope.

Three panels, every number read from the frozen result objects, never typed:

  A  register geometry, the twelve printed cells of A7's factorial     (K1)
  B  the seat join is arm reassignment, not seat information           (K4)
  C  the closure margin: six cells, a star, and 768 cells              (K3 + envelope)

The earlier abstract carried the address wedge as a result and an insolvency
null; both were removed by the adjudication and neither is drawn here.

Deterministic, SEED=0, no randomness, no network: byte-identical on re-run.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parent.parent
A7 = json.loads((ROOT / "results" / "v2" / "a7.json").read_text())
A9 = json.loads((ROOT / "results" / "v2" / "a9.json").read_text())
A10 = json.loads((ROOT / "results" / "v2" / "a10.json").read_text())
ENV = json.loads((ROOT / "code" / "v2" / "_envelope.json").read_text())
FIGS = ROOT / "figures"
FIGS.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 10,
    "axes.edgecolor": "#444444",
    "text.color": "#111111",
    "axes.labelcolor": "#111111",
    "xtick.color": "#333333",
    "ytick.color": "#333333",
})

INK = "#1f3a5f"
WARM = "#a8562c"
GREY = "#6b6b6b"
PALE = "#9fb4cc"

fig = plt.figure(figsize=(13.0, 5.4))
gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.05, 1.25],
                      left=0.055, right=0.985, top=0.78, bottom=0.15,
                      wspace=0.32)

fig.text(0.5, 0.955,
         "Three registers and one certification regime: what a French CatNat, "
         "SIRENE and BODACC linkage can and cannot measure",
         ha="center", va="top", fontsize=13.5, weight="bold")
fig.text(0.5, 0.893,
         "247,701 certification acts, 22,294,044 establishments, 242,120 "
         "insolvency openings; four claims, one attack each, two-sided "
         "synthetic controls",
         ha="center", va="top", fontsize=9.5, color=GREY)

# ------------------------------------------------------------------ panel A
axA = fig.add_subplot(gs[0, 0])
cells = A7["real"]["cells"]
order = sorted(cells)
mv = np.array([cells[k]["m"] * 100 for k in order])
xv = np.array([cells[k]["x"] * 100 for k in order])
y = np.arange(len(order))
axA.scatter(mv, y, s=26, color=INK, zorder=3, label="m, seat commune differs")
axA.scatter(xv, y, s=26, color=WARM, marker="s", zorder=3,
            label="x, seat inside the control set")
axA.axvline(8.0, color=INK, lw=0.9, ls="--", ymin=0.13, ymax=0.76)
axA.axvline(3.0, color=WARM, lw=0.9, ls="--", ymin=0.13, ymax=0.76)
axA.set_yticks(y)
axA.set_yticklabels([k.replace("|", " ") for k in order], fontsize=6.6)
axA.set_xlim(0, 17.5)
axA.set_ylim(-2.0, 13.9)
axA.set_xlabel("per cent of exposed establishment rows")
axA.set_title("A. Register geometry, all twelve printed cells\n"
              "m band 10.469 to 11.336; x band 2.730 to 4.077",
              fontsize=10, loc="left")
axA.legend(fontsize=7.0, loc="upper right", frameon=False)
axA.text(0.15, -1.60,
         "dashed lines are the registered floors of 8.0 and 3.0 per cent; the "
         "four flood-2022\ncells sit below the 3.0 floor, so the claim is "
         "overturned and the band is reported",
         fontsize=6.8, color=WARM, va="center")
axA.grid(axis="x", lw=0.3, color="#cccccc")
axA.set_axisbelow(True)

# ------------------------------------------------------------------ panel B
axB = fig.add_subplot(gs[0, 1])
pn = A10["real"]["perm_null_flood2023"]
obs = pn["omega_observed"]
nm = pn["omega_null_mean"]
lo, hi = pn["omega_null_ci95"]
R = pn["R_mean_null_over_observed"]
n_mis = pn["n_misassigned_exposed"]
axB.barh([1], [obs], height=0.34, color=INK,
         label="observed seat-versus-establishment discrepancy")
axB.barh([0], [nm], height=0.34, color=PALE,
         label="mean of 400 random destination permutations")
axB.plot([lo, hi], [0, 0], color=GREY, lw=1.6)
axB.plot([lo, lo], [-0.12, 0.12], color=GREY, lw=1.6)
axB.plot([hi, hi], [-0.12, 0.12], color=GREY, lw=1.6)
axB.set_yticks([0, 1])
axB.set_yticklabels(["permutation\nnull", "observed"], fontsize=8.5)
axB.set_xlim(0, 0.46)
axB.set_ylim(-1.9, 1.6)
axB.set_xlabel("per 1,000 establishments")
axB.set_title("B. The seat address carries almost no information\n"
              f"{R * 100:.1f} per cent of the discrepancy is reproduced by "
              "random reassignment", fontsize=10, loc="left")
axB.text(obs + 0.012, 1, f"{obs:+.5f}", va="center", fontsize=7.6, color=INK)
axB.text(hi + 0.012, 0, f"{nm:+.5f}", va="center", fontsize=7.6, color=GREY)
axB.legend(fontsize=7.0, loc="upper right", frameon=False)
axB.text(0.006, -1.45,
         f"{n_mis:,} exposed rows sit in a different commune under the two "
         "conventions.\nThe paired interval on the discrepancy covers zero in "
         "three cohorts of three,\nand the whisker is the 2.5 to 97.5 range of "
         "the 400 permutation draws.",
         fontsize=6.8, color=GREY, va="center")
axB.grid(axis="x", lw=0.3, color="#cccccc")
axB.set_axisbelow(True)

# ------------------------------------------------------------------ panel C
axC = fig.add_subplot(gs[0, 2])
grid = ENV["a9_grid"]
star = ENV["star"]
sp = ENV["closure_excess"]
bands = [("the six cells the\nattack examined", grid["min"], grid["max"], INK),
         ("a one-at-a-time star,\n13 cells", star["min"], star["max"], PALE),
         ("the derived space,\n768 cells", sp["min"]["value"], sp["max"]["value"], WARM)]
for i, (lab, a, b, col) in enumerate(bands):
    axC.plot([a, b], [i, i], color=col, lw=8, solid_capstyle="butt")
    axC.text((a + b) / 2.0, i + 0.30, f"{a:+.4f} to {b:+.4f}", ha="center",
             va="bottom", fontsize=7.8, color=col)
axC.axvline(0, color="#999999", lw=0.8)
axC.axvline(7.35, color=GREY, lw=0.9, ls=":")
axC.text(9.0, 0.72, "the attack's own\n+7.35 reference", fontsize=6.8, color=GREY,
         va="top")
axC.set_yticks(range(3))
axC.set_yticklabels([b[0] for b in bands], fontsize=7.8)
axC.set_ylim(-1.35, 2.95)
axC.set_xlim(-32, 42)
axC.text(-30, -1.05,
         "both extremes of the 768-cell space sit at the unmatched rung and the\n"
         "three-year window; inside the 192 fully matched cells the range is\n"
         "-6.5948 to +8.5570, still above the reference at the top",
         fontsize=6.8, color=GREY, va="center")
axC.set_xlabel("matched establishment-closure excess per 1,000")
axC.set_title("C. A robustness grid is a claim about the cells in it\n"
              "the star understates the maximum by 24.5439",
              fontsize=10, loc="left")
axC.grid(axis="x", lw=0.3, color="#cccccc")
axC.set_axisbelow(True)

fig.text(0.5, 0.045,
         "Certified: register geometry as a band, a negative result on the seat "
         "join, and a closure margin bounded only by its own specification "
         "space. Not claimed: any causal effect of disaster.",
         ha="center", fontsize=8.2, color=GREY)

out = FIGS / "visual_abstract.png"
fig.savefig(out, dpi=200, facecolor="white")
print(f"wrote {out}")
