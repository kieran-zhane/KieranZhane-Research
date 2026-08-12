#!/usr/bin/env python3
"""
9f_hero_figure.py - UK35 main-text figure (Figure 1). REBUILT 2026-08-12.

The earlier version of this script drew the transition matrix on the
lodgement-ordered headline panel and, in panel B, the register-reweighted
mandate flip shares against an all-disagreement backdrop taken from a
least-favourable cut. Both of those objects rest on claims the protocol-v2 run
overturned (K4 and K5), so neither is drawn any more. This version draws only
the two certified objects, K7 and K6, and reads every number from the v2
results JSONs.

Panel A: the England and Wales 7x7 band-transition matrix on the 106,718 pairs
  with a strictly positive inspection-date gap, under the certificate-hash
  ordering that A7 requires (results/v2/a07_asymmetry.json, "real"). Rows are
  the first certificate band, columns the second, A most efficient to G least.
  Cells are shaded by the row-conditional share and annotated with it. The C to
  D line is marked on both axes and the D to C against C to D counts are
  annotated.

Panel B: the flip share at each of the six adjacent-band boundaries on the
  207,217 base-cell pairs, unweighted, with Wilson 95 per cent intervals
  (results/v2/a06_bandc.json, "real_unweighted"). The C to D bar is emphasised
  because it is the boundary at which the proposed private-rented band C
  standard would sit, and the excess exposure over the mean of the other five
  is annotated.

No number is hard-coded here except the band letters and the boundary labels.
SEED=0, no network, no sampling, byte-identical on re-run. Writes
figures/Figure_1_transition.png at 300 dpi.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
RESV2 = WS / "results" / "v2"
FIG = WS / "figures"
FIG.mkdir(exist_ok=True)
LETTERS = list("ABCDEFG")
K = 7

plt.rcParams.update({
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "svg.hashsalt": "uk35",
    "axes.linewidth": 0.8,
})

INK, MID, ACC = "#111111", "#6b6b6b", "#8c1d1d"


def main() -> None:
    a07 = json.loads((RESV2 / "a07_asymmetry.json").read_text())["real"]
    a06 = json.loads((RESV2 / "a06_bandc.json").read_text())

    M = np.array(a07["matrix"], dtype=float)
    n_pairs = int(a07["n"])
    one_band = float(a07["one_band_share_of_disagreements"])
    d2c = int(a07["count_D_to_C"])
    c2d = int(a07["count_C_to_D"])
    rows = M.sum(axis=1, keepdims=True)
    share = np.divide(M, rows, out=np.zeros_like(M), where=rows > 0) * 100.0

    cuts = a06["real_unweighted"]["cuts"]
    order = list(cuts.keys())
    vals = np.array([cuts[c]["flip_share"] for c in order]) * 100.0
    lo = np.array([cuts[c]["wilson95_lo"] for c in order]) * 100.0
    hi = np.array([cuts[c]["wilson95_hi"] for c in order]) * 100.0
    largest = a06["real_unweighted"]["largest"]
    excess = float(a06["real_unweighted"]["excess_exposure_E"])
    idx = np.argsort(-vals)
    order = [order[i] for i in idx]
    vals, lo, hi = vals[idx], lo[idx], hi[idx]

    fig, (axA, axB) = plt.subplots(
        1, 2, figsize=(9.6, 4.3), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # ---------------------------------------------------------------- panel A
    im = axA.imshow(share, cmap="viridis", vmin=0, vmax=100, aspect="equal")
    for i in range(K):
        for j in range(K):
            v = share[i, j]
            if v < 0.05:
                continue
            axA.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=6.4,
                     color="white" if v < 55 else "black")
    axA.set_xticks(range(K), LETTERS)
    axA.set_yticks(range(K), LETTERS)
    axA.set_xlabel("second certificate band")
    axA.set_ylabel("first certificate band")
    # the C to D line sits between index 2 (C) and 3 (D) on both axes
    for pos in (2.5,):
        axA.axvline(pos, color=ACC, lw=1.1, ls="--")
        axA.axhline(pos, color=ACC, lw=1.1, ls="--")
    axA.set_title(
        f"A. Band transitions, {n_pairs:,} pairs\n"
        f"{one_band*100:.2f} per cent of disagreements one band deep;\n"
        f"D to C {d2c:,} against C to D {c2d:,}",
        fontsize=8.4, loc="left")
    cb = fig.colorbar(im, ax=axA, fraction=0.046, pad=0.03)
    cb.set_label("per cent of the first-certificate-band row", fontsize=7.5)
    cb.ax.tick_params(labelsize=7)

    # ---------------------------------------------------------------- panel B
    y = np.arange(len(order))[::-1]
    colours = [ACC if c == largest else MID for c in order]
    axB.barh(y, vals, color=colours, height=0.62)
    axB.errorbar(vals, y, xerr=[vals - lo, hi - vals], fmt="none",
                 ecolor=INK, elinewidth=0.9, capsize=2.5)
    for yi, v, c in zip(y, vals, order):
        axB.text(v + 0.55, yi, f"{v:.2f}", va="center", fontsize=7.6,
                 color=ACC if c == largest else INK)
    axB.set_yticks(y, [c.replace("|", " to ") for c in order])
    axB.set_xlabel("per cent of pairs whose two certificates straddle the boundary")
    axB.set_xlim(0, max(hi) * 1.22)
    axB.spines[["top", "right"]].set_visible(False)
    axB.set_title(
        f"B. Adjacent-band exposure, {cuts[largest]['n']:,} base-cell pairs\n"
        f"{largest.replace('|', ' to ')} largest of six;\n"
        f"excess exposure over the mean of the other five {excess:.4f}",
        fontsize=8.4, loc="left")
    axB.text(vals[0] * 0.30, y[-1] + 0.55,
             "the C to D line is where the proposed\nprivate-rented band C standard would sit",
             fontsize=7.2, color=ACC, va="bottom")

    fig.tight_layout()
    out = FIG / "Figure_1_transition.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print("wrote", out)


if __name__ == "__main__":
    main()
