#!/usr/bin/env python3
"""
9f_hero_figure.py - UK35 hero figure (Figure 1).

Two-panel main-text figure, generated ENTIRELY from the paper's own results
JSONs (results/reliability.json, results/attack.json). No network, no
sampling, SEED=0, byte-identical on re-run.

Panel A: England & Wales 7x7 band-transition heatmap on the headline
  characteristics-identical within-method pair population (n = 207,217).
  Rows = first certificate band, columns = second certificate band
  (band0 -> band1, A most efficient .. G least; confirmed from
  06_reliability.py and 02_ew_build.py's BAND = {c:i for enumerate("ABCDEFG")}).
  Cells shaded by the row-conditional share P(second band | first band) on a
  perceptually-uniform, colour-blind-safe sequential colormap (viridis); cell
  text is the same row share as a percentage. The proposed EPC C mandate line
  is drawn between C and D on both axes, and the directional asymmetry across
  it is annotated as raw counts: D->C (improve into compliance) = 21,971 vs
  C->D (drop out of compliance) = 2,281.

Panel B: statutory-threshold exposure. For each mandate boundary, the
  register-reweighted least-favourable flip share (share of pairs whose two
  certificates land on opposite sides of the boundary) is drawn as a bar with
  its Wilson 95% interval, against the faint backdrop of that jurisdiction's
  total register-reweighted disagreement rate ("adjacent band line"), so the
  reader sees what fraction of the label noise actually lands on a mandate
  boundary. Boundaries: E&W proposed PRS EPC C (2030) and MEES E; France
  G (2025), F (2028), E (2034) rental bans.

Every number is read from the JSON files; none is hard-coded here except the
band letters and the boundary labels. Outputs figures/Figure_1_transition.png
at 300 dpi.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
RES = WS / "results"
FIG = WS / "figures"
FIG.mkdir(exist_ok=True)
LETTERS = list("ABCDEFG")
K = 7

# Deterministic, reproducible rendering.
plt.rcParams.update({
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "svg.hashsalt": "uk35",
    "axes.linewidth": 0.8,
})


def load_json(name: str) -> dict:
    return json.loads((RES / name).read_text())


def main() -> None:
    rel = load_json("reliability.json")
    att = load_json("attack.json")

    # ---- Panel A source: E&W headline transition matrix -------------------
    ew_head = rel["england_wales"]["headline_char_identical_within_method"]
    tr = ew_head["transition"]
    mc = tr["matrix_counts"]
    n_pairs = tr["n"]
    counts = np.array([[mc[LETTERS[i]][LETTERS[j]] for j in range(K)]
                       for i in range(K)], dtype=np.int64)
    row_tot = counts.sum(axis=1, keepdims=True)
    row_share = counts / row_tot  # P(second | first), each row sums to 1

    diag_share = tr["diagonal_share"]                       # 0.6853
    one_band = sum(int(counts[i, j]) for i in range(K) for j in range(K)
                   if abs(i - j) == 1) / n_pairs            # ~0.2792
    ge2_band = 1.0 - diag_share - one_band                  # ~0.0355
    dc = int(mc["D"]["C"])                                  # 21,971 improve
    cd = int(mc["C"]["D"])                                  # 2,281 worsen

    # ---- Panel B source: boundary flip shares + Wilson intervals ----------
    ew_lf = att["attack2_england_wales"][
        "least_favourable_combined_reweighted_excl_retrofit"]
    ew_disagree = ew_lf["disagree"]["reweighted_rate"]      # 0.24819 backdrop
    fr_lf = att["attack2_france"]["least_favourable_reweighted"]
    fr_disagree = fr_lf["disagree"]["reweighted_rate"]      # 0.17809 backdrop

    # (label, rate, wilson_lo, wilson_hi, jurisdiction)
    def entry(block: dict, key: str) -> tuple[float, float, float]:
        b = block[key]
        lo, hi = b["wilson95_at_neff"]
        return b["reweighted_rate"], lo, hi

    bars = []
    r, lo, hi = entry(ew_lf, "flip_PRS_C_2030")
    bars.append(("E&W\nPRS EPC C\n(2030)", r, lo, hi, "ew"))
    r, lo, hi = entry(ew_lf, "flip_MEES_E")
    bars.append(("E&W\nMEES E\n(let)", r, lo, hi, "ew"))
    r, lo, hi = entry(fr_lf, "flip_G_ban_2025")
    bars.append(("FR\nG ban\n(2025)", r, lo, hi, "fr"))
    r, lo, hi = entry(fr_lf, "flip_F_ban_2028")
    bars.append(("FR\nF ban\n(2028)", r, lo, hi, "fr"))
    r, lo, hi = entry(fr_lf, "flip_E_ban_2034")
    bars.append(("FR\nE ban\n(2034)", r, lo, hi, "fr"))

    # ---- Figure layout (portrait, single-column-legible) ------------------
    fig = plt.figure(figsize=(6.8, 9.2))
    gs = fig.add_gridspec(
        2, 1, height_ratios=[1.32, 1.0], hspace=0.46,
        left=0.135, right=0.89, top=0.85, bottom=0.07)

    # ============================ Panel A ==================================
    axA = fig.add_subplot(gs[0, 0])
    cmap = plt.get_cmap("viridis")
    im = axA.imshow(row_share, cmap=cmap, vmin=0.0, vmax=1.0,
                    aspect="equal")

    axA.set_xticks(range(K))
    axA.set_yticks(range(K))
    axA.set_xticklabels(LETTERS)
    axA.set_yticklabels(LETTERS)
    axA.set_xlabel("Second certificate band", fontsize=9)
    axA.set_ylabel("First certificate band", fontsize=9)
    axA.tick_params(length=0)
    axA.set_xticks(np.arange(-0.5, K, 1), minor=True)
    axA.set_yticks(np.arange(-0.5, K, 1), minor=True)
    axA.grid(which="minor", color="white", linewidth=0.6)

    # cell labels: row-conditional share as a percentage
    for i in range(K):
        for j in range(K):
            v = row_share[i, j]
            if v < 0.005:
                txt = ""
            elif v >= 0.10:
                txt = f"{v*100:.0f}"
            else:
                txt = f"{v*100:.0f}"
            if txt:
                axA.text(j, i, txt, ha="center", va="center", fontsize=7,
                         color="white" if v < 0.55 else "black")

    # Proposed EPC C mandate line: compliant {A,B,C} | non-compliant {D..G}
    # boundary sits between index 2 (C) and 3 (D) on both axes.
    b = 2.5
    lp = dict(color="#d62728", linewidth=2.0, linestyle=(0, (4, 2)))
    axA.plot([b, b], [-0.5, K - 0.5], **lp)
    axA.plot([-0.5, K - 0.5], [b, b], **lp)
    axA.text(b, -0.72, "EPC C mandate", color="#d62728", fontsize=7.5,
             ha="center", va="bottom", fontweight="bold")

    # Directional asymmetry across the mandate line: D->C vs C->D (raw counts)
    # D->C cell is (row 3, col 2); C->D cell is (row 2, col 3).
    arr_dc = FancyArrowPatch((3.0, 3.0), (2.0, 3.0),
                             arrowstyle="-|>", mutation_scale=11,
                             color="#111111", linewidth=1.4,
                             shrinkA=0, shrinkB=0)
    axA.add_patch(arr_dc)
    axA.annotate(
        f"D→C improve\ninto compliance\n{dc:,}",
        xy=(2.5, 3.0), xytext=(5.05, 1.85), fontsize=7.2, ha="center",
        va="center", color="#111111",
        arrowprops=dict(arrowstyle="-|>", color="#111111", linewidth=0.7,
                        shrinkA=2, shrinkB=2))
    axA.annotate(
        f"C→D drop out\nof compliance\n{cd:,}",
        xy=(3.0, 2.0), xytext=(5.05, 0.35), fontsize=7.2, ha="center",
        va="center", color="#111111",
        arrowprops=dict(arrowstyle="-|>", color="#111111", linewidth=0.7,
                        shrinkA=2, shrinkB=2))

    cbar = fig.colorbar(im, ax=axA, fraction=0.046, pad=0.03)
    cbar.set_label("Row share  P(second band | first band)", fontsize=8)
    cbar.ax.tick_params(labelsize=7)

    axA.set_title(
        "A   England & Wales band retest  (n = {:,} matched pairs)\n"
        "diagonal {:.1%} · one band off {:.1%} · ≥2 bands {:.1%} · "
        "D→C:C→D ≈ {:.1f}:1"
        .format(n_pairs, diag_share, one_band, ge2_band, dc / cd),
        fontsize=8.5, loc="left", pad=16)

    # ============================ Panel B ==================================
    axB = fig.add_subplot(gs[1, 0])
    x = np.arange(len(bars))
    rates = np.array([r for _, r, _, _, _ in bars])
    los = np.array([lo for _, _, lo, _, _ in bars])
    his = np.array([hi for _, _, _, hi, _ in bars])
    juris = [j for *_, j in bars]
    # colour-blind-safe two-tone (Okabe-Ito blue / orange)
    palette = {"ew": "#0072B2", "fr": "#E69F00"}
    colors = [palette[j] for j in juris]

    yerr = np.vstack([rates - los, his - rates])
    axB.bar(x, rates, width=0.62, color=colors, edgecolor="black",
            linewidth=0.6, zorder=3)
    axB.errorbar(x, rates, yerr=yerr, fmt="none", ecolor="black",
                 elinewidth=1.0, capsize=3.5, zorder=4)

    # backdrop "adjacent band line": total register-reweighted disagreement
    axB.hlines(ew_disagree, -0.5, 1.5, color=palette["ew"], linewidth=1.2,
               linestyle=(0, (3, 2)), zorder=2)
    axB.text(1.52, ew_disagree, f"E&W all\ndisagree {ew_disagree:.1%}",
             fontsize=6.6, color=palette["ew"], va="center", ha="left")
    axB.hlines(fr_disagree, 1.5, 4.5, color=palette["fr"], linewidth=1.2,
               linestyle=(0, (3, 2)), zorder=2)
    axB.text(4.52, fr_disagree, f"FR all\ndisagree {fr_disagree:.1%}",
             fontsize=6.6, color=palette["fr"], va="center", ha="left")

    for xi, r in zip(x, rates):
        axB.text(xi, r + 0.006, f"{r:.1%}", ha="center", va="bottom",
                 fontsize=7.6, fontweight="bold")

    axB.set_xticks(x)
    axB.set_xticklabels([lbl for lbl, *_ in bars], fontsize=7.4)
    axB.set_ylabel("Flip share across the mandate boundary\n"
                   "(register-reweighted, least-favourable)", fontsize=8)
    axB.set_ylim(0, max(his.max(), ew_disagree) * 1.28)
    axB.set_xlim(-0.6, 5.05)
    axB.yaxis.set_major_formatter(
        matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.0%}"))
    axB.tick_params(labelsize=7.5, length=3)
    for s in ("top", "right"):
        axB.spines[s].set_visible(False)
    axB.axvline(1.5, color="0.6", linewidth=0.7, linestyle=":", zorder=1)
    axB.set_title(
        "B   Where the noise lands: share of pairs flipping across a "
        "statutory mandate boundary\n(bars = flip share, whiskers = "
        "Wilson 95%; dashed line = all-disagreement backdrop)",
        fontsize=9, loc="left", pad=8)

    fig.suptitle(
        "EPC band test–retest error concentrates on the near diagonal,\n"
        "but the residual noise lands squarely on statutory mandate boundaries",
        fontsize=10.5, fontweight="bold", y=0.975)

    out = FIG / "Figure_1_transition.png"
    fig.savefig(out, dpi=300, format="png", metadata={"Software": None})
    plt.close(fig)
    print("wrote", out)
    print(f"  Panel A: n={n_pairs:,}  diag={diag_share:.4f}  "
          f"oneband={one_band:.4f}  D->C={dc}  C->D={cd}")
    print(f"  Panel B: {[(lbl.replace(chr(10),' '), round(r,5)) for lbl, r, *_ in bars]}")


if __name__ == "__main__":
    main()
