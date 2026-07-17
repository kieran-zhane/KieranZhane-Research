#!/usr/bin/env python3
"""
04_figures.py — the single Stage 0 documentation figure for UK-5.

The paper terminated at Stage 0 (identification not achievable from public
data; see BLOCKERS.md). The one figure documents WHY, from computed data only:

  Panel A: the build-period resolution actually present in the EPC register
           around the Flood Re cutoff. 1 Jan 2009 falls strictly inside band
           'England and Wales: 2007-2011' (and inside the earlier-vintage
           'England and Wales: 2007 onwards'); the nearest band edges are
           2007 and 2012.
  Panel B: distinct UPRNs carrying an EXACT build year, 2003-2015. The series
           collapses left of 2012 because >95% of exact years come from
           new-dwelling certificates lodged at completion, and the published
           register contains lodgements from 2012 onwards only. The apparent
           'density' around the 2009 cutoff is a publication-window artefact,
           not a build-cohort density.

Inputs (produced by code/00_stage0_age_bands.py):
  data/processed/stage0_age_band_value_counts.csv
  data/processed/stage0_uprn_dedup_counts.csv
Output:
  figures/Figure_1_stage0_identification.png   (300 dpi)

Usage:
    python3 code/04_figures.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parent.parent
PROC = ROOT / "data" / "processed"
FIG = ROOT / "figures"

# Colour-blind-safe palette (dataviz reference instance, validated set;
# identity is never colour-alone: every mark is text-labelled).
BLUE = "#2a78d6"    # band entirely eligible (built < 1 Jan 2009)
YELLOW = "#eda100"  # band CONTAINS the cutoff: eligibility unresolved
GREY = "#9a9891"    # band entirely ineligible
RED = "#e34948"     # the 1 Jan 2009 cutoff
INK = "#0b0b0b"
INK2 = "#52514e"

CUTOFF = 2009.0
AXIS_END = 2027.0  # open-ended bands drawn to here

# (band value core, interval start, interval end-exclusive)
BANDS = [
    ("1991-1995", 1991, 1996),
    ("1996-2002", 1996, 2003),
    ("2003-2006", 2003, 2007),
    ("2007-2011", 2007, 2012),
    ("2007 onwards", 2007, AXIS_END),
    ("2012-2021", 2012, 2022),
    ("2012 onwards", 2012, AXIS_END),
    ("2022 onwards", 2022, AXIS_END),
]


def band_colour(lo: float, hi: float) -> str:
    if hi <= CUTOFF:
        return BLUE
    if lo >= CUTOFF:
        return GREY
    return YELLOW


def main() -> None:
    counts = pd.read_csv(PROC / "stage0_age_band_value_counts.csv")
    counts["core"] = counts["construction_age_band"].astype(str).str.replace(
        "England and Wales: ", "", regex=False
    )
    cert_by_core = counts.groupby("core")["certificates"].sum()

    uprn = pd.read_csv(PROC / "stage0_uprn_dedup_counts.csv", dtype={"tracked_value": str})
    uprn = uprn.set_index("tracked_value")["distinct_uprns"]
    years = [str(y) for y in range(2003, 2016)]
    yvals = [int(uprn[y]) for y in years]

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(7.2, 7.0), dpi=300, height_ratios=[1.05, 1.0]
    )
    fig.subplots_adjust(left=0.09, right=0.97, top=0.935, bottom=0.075, hspace=0.52)

    # ---- Panel A: band intervals around the cutoff -------------------------
    rows = list(reversed(BANDS))
    for i, (core, lo, hi) in enumerate(rows):
        c = band_colour(lo, hi)
        open_ended = hi == AXIS_END
        ax1.barh(
            i, hi - lo, left=lo, height=0.62, color=c, edgecolor="white",
            linewidth=0.8, zorder=3,
        )
        n = int(cert_by_core.get(core, 0))
        label = f"{core}   ({n:,} certificates)"
        ax1.text(
            1990.6, i, label, va="center", ha="right", fontsize=7.2, color=INK,
        )
        if open_ended:
            ax1.annotate(
                "", xy=(AXIS_END + 0.6, i), xytext=(AXIS_END - 0.3, i),
                arrowprops=dict(arrowstyle="-|>", color=c, lw=1.4),
            )
    ax1.axvline(CUTOFF, color=RED, lw=1.4, ls=(0, (4, 2)), zorder=4)
    ax1.text(
        CUTOFF + 0.25, len(rows) - 0.28,
        "Flood Re cutoff\nbuilt before 1 Jan 2009",
        fontsize=7.4, color=RED, va="top", ha="left",
    )
    ax1.set_xlim(1978, AXIS_END + 1.2)
    ax1.set_ylim(-0.6, len(rows) - 0.4)
    ax1.set_yticks([])
    ax1.set_xlabel("recorded build period (calendar year)", fontsize=8, color=INK2)
    ax1.set_title(
        "A   EPC construction_age_band values spanning the cutoff\n"
        "     1 Jan 2009 is interior to '2007-2011' and '2007 onwards'; "
        "nearest band edges are 2007 and 2012",
        fontsize=8.6, loc="left", color=INK,
    )
    fig.legend(
        handles=[
            Patch(fc=BLUE, label="band entirely eligible"),
            Patch(fc=YELLOW, label="band contains cutoff (eligibility unresolved)"),
            Patch(fc=GREY, label="band entirely ineligible"),
        ],
        loc="center", bbox_to_anchor=(0.53, 0.492), ncol=3, fontsize=6.8,
        frameon=False, columnspacing=1.2, handlelength=1.4,
    )
    for s in ("top", "right", "left"):
        ax1.spines[s].set_visible(False)
    ax1.tick_params(axis="x", labelsize=7.5, colors=INK2)

    # ---- Panel B: exact-year distinct UPRNs, log scale ---------------------
    xs = [int(y) for y in years]
    ax2.bar(xs, yvals, width=0.72, color=BLUE, edgecolor="white", linewidth=0.6, zorder=3)
    ax2.set_yscale("log")
    ax2.axvline(2008.5, color=RED, lw=1.4, ls=(0, (4, 2)), zorder=4)
    ax2.text(2008.62, 250, "cutoff\n1 Jan 2009", fontsize=7.2, color=RED, ha="left")
    # publication-floor shading: build cohorts whose construction-time EPC
    # predates the register's first published lodgement year (2012)
    ax2.axvspan(2002.4, 2011.5, color=GREY, alpha=0.14, zorder=1, hatch="//", lw=0)
    ax2.text(
        2002.7, 1.6e5,
        "construction-time lodgements predate the\nregister's 2012 publication floor",
        fontsize=7.0, color=INK2, va="top",
    )
    for x, v in zip(xs, yvals):
        if x in (2008, 2009, 2011, 2013):
            ax2.text(x, v * 1.22, f"{v:,}", ha="center", fontsize=6.6, color=INK)
    ax2.set_xticks(xs)
    ax2.set_xticklabels([str(x) for x in xs], fontsize=7.2)
    ax2.set_xlabel("exact build year recorded in construction_age_band", fontsize=8, color=INK2)
    ax2.set_ylabel("distinct UPRNs (log scale)", fontsize=8, color=INK2)
    ax2.set_ylim(80, 6e5)
    ax2.set_title(
        "B   Exact build years are a lodgement-window artefact, not a cohort density:\n"
        "     >95% are new-dwelling certificates lodged at completion, and the\n"
        "     register publishes 2012+ lodgements only",
        fontsize=8.4, loc="left", color=INK,
    )
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    ax2.tick_params(labelsize=7.2, colors=INK2)
    ax2.grid(axis="y", which="major", color=GREY, alpha=0.25, lw=0.5, zorder=0)

    FIG.mkdir(exist_ok=True)
    out = FIG / "Figure_1_stage0_identification.png"
    fig.savefig(out, dpi=300)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
