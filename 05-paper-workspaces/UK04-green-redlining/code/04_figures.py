#!/usr/bin/env python3
"""
UK-4 -- Stage 4: figures (300 dpi, colour-blind-safe).

Figure_1  EPC band composition of lodged certificates by LA IMD
          decile (England, 2025Q4 cumulative).  Ordinal bands -> viridis
          (perceptually uniform, CVD-safe).
Figure_2  MEES event-study coefficients (top-quartile F/G LAs vs rest):
          (a) log transactions, (b) log mortgage stock.  Okabe-Ito colours.
Figure_3  21 Jan 2026 announcement event study, monthly: log transactions
          and log median price; provisional months shaded.

Reads coefficient CSVs written by 03_analysis.py; all numbers computed.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

# Okabe-Ito (colour-blind-safe)
OI_BLUE, OI_VERM, OI_GREEN, OI_GREY = "#0072B2", "#D55E00", "#009E73", "#666666"
plt.rcParams.update({
    "figure.dpi": 300, "savefig.dpi": 300, "font.size": 9,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.5,
})
BANDS = ["A", "B", "C", "D", "E", "F", "G"]


# ---------------------------------------------------------------- Figure 1
def figure_1():
    shares = pd.read_csv(PROC / "fig1_epc_by_imd_decile.csv", index_col=0)
    shares = shares[BANDS] * 100
    cmap = plt.cm.viridis
    colors = [cmap(i / 6) for i in range(7)]
    fig, ax = plt.subplots(figsize=(7, 4.2))
    bottom = np.zeros(len(shares))
    x = shares.index.astype(int)
    for i, b in enumerate(BANDS):
        ax.bar(x, shares[b], bottom=bottom, width=0.82, label=f"Band {b}",
               color=colors[i], edgecolor="white", linewidth=0.8)
        bottom += shares[b].values
    for d in x:  # direct label: share D or below
        db = shares.loc[d, ["D", "E", "F", "G"]].sum()
        ax.text(d, 101.5, f"{db:.0f}%", ha="center", va="bottom",
                fontsize=7.5, color="#333333")
    ax.text(0.14, 113, "% of certificates rated D or below:", fontsize=7.5,
            color="#333333")
    ax.set_xticks(list(x))
    ax.set_xlabel("IMD decile of local authority (1 = least deprived, "
                  "10 = most deprived)")
    ax.set_ylabel("Share of lodged EPC certificates (%)")
    ax.set_ylim(0, 118)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.legend(ncol=7, loc="lower center", bbox_to_anchor=(0.5, -0.32),
              frameon=False, fontsize=7.5, handlelength=1.2)
    ax.set_title("EPC band composition of lodged domestic certificates, "
                 "by local-authority deprivation decile\n(England, cumulative "
                 "lodgements 2008Q4–2025Q4; revised D1 vintage of 19 May 2026)",
                 fontsize=9.5)
    fig.tight_layout()
    fig.savefig(FIG / "Figure_1_epc_composition_by_imd_decile.png",
                bbox_inches="tight")
    plt.close(fig)
    print("Figure_1 written")


# ---------------------------------------------------------------- Figure 2
def _es_panel(ax, cf, xcol, event_idx_label, color, title, covid_from=None):
    xs = np.arange(len(cf))
    ax.axhline(0, color="#999999", linewidth=0.8)
    ax.errorbar(xs, cf["beta"], yerr=1.96 * cf["se"], fmt="o", ms=3.5,
                color=color, ecolor=color, elinewidth=1, capsize=2)
    labels = cf[xcol].tolist()
    ev = labels.index(event_idx_label)
    ax.axvline(ev - 0.5, color=OI_GREY, linestyle="--", linewidth=1)
    if covid_from is not None and covid_from in labels:
        c0 = labels.index(covid_from)
        ax.axvspan(c0 - 0.5, len(labels) - 0.5, color="#bbbbbb", alpha=0.25,
                   linewidth=0)
    step = max(1, len(labels) // 12)
    ax.set_xticks(xs[::step])
    ax.set_xticklabels(labels[::step], rotation=45, ha="right", fontsize=7)
    ax.set_title(title, fontsize=9)


def figure_2():
    cf = pd.read_csv(PROC / "es_mees_coefs.csv")
    lend = pd.read_csv(PROC / "es_mees_lending_ext.csv")
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
    tr = cf[cf.outcome == "log_trans"].sort_values("quarter")
    _es_panel(axes[0], tr, "quarter", "2018Q2", OI_BLUE,
              "(a) log residential transactions, 2016Q1–2019Q4")
    axes[0].set_ylabel("Coefficient: top-quartile F/G share × quarter\n"
                       "(rel. to 2018Q1, 95% CI)")
    lend = lend.sort_values("quarter")
    _es_panel(axes[1], lend, "quarter", "2018Q2", OI_VERM,
              "(b) log outstanding mortgage lending, 2016Q1–2021Q4",
              covid_from="2020Q2")
    axes[1].text(0.98, 0.04, "shaded: COVID-19 period", transform=axes[1].transAxes,
                 ha="right", fontsize=7, color="#555555")
    fig.suptitle("MEES event studies: high-F/G-share local authorities vs rest "
                 "(dashed line = 1 April 2018 E-floor, new tenancies)",
                 fontsize=10, y=1.02)
    fig.tight_layout()
    fig.savefig(FIG / "Figure_2_mees_event_study.png", bbox_inches="tight")
    plt.close(fig)
    print("Figure_2 written")


# ---------------------------------------------------------------- Figure 3
def figure_3():
    cf = pd.read_csv(PROC / "es_2026_coefs.csv")
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
    for ax, dv, color, ttl in [
            (axes[0], "log_trans", OI_BLUE, "(a) log transactions"),
            (axes[1], "log_price", OI_GREEN, "(b) log median price")]:
        d = cf[cf.outcome == dv].sort_values("month")
        xs = np.arange(len(d))
        labels = d["month"].tolist()
        ax.axhline(0, color="#999999", linewidth=0.8)
        ax.errorbar(xs, d["beta"], yerr=1.96 * d["se"], fmt="o", ms=3.5,
                    color=color, ecolor=color, elinewidth=1, capsize=2)
        ev = labels.index("2026-01")
        ax.axvline(ev - 0.5, color=OI_GREY, linestyle="--", linewidth=1)
        prov = labels.index("2026-04") if "2026-04" in labels else None
        if prov is not None:
            ax.axvspan(prov - 0.5, len(labels) - 0.5, color="#bbbbbb",
                       alpha=0.25, linewidth=0)
        ax.set_xticks(xs[::2])
        ax.set_xticklabels(labels[::2], rotation=45, ha="right", fontsize=7)
        ax.set_title(ttl + " — coeff. on z(share D-or-below) × month",
                     fontsize=9)
    axes[0].set_ylabel("Coefficient (rel. to 2025-12, 95% CI)")
    axes[1].text(0.98, 0.04, "shaded: provisional (registration lag)",
                 transform=axes[1].transAxes, ha="right", fontsize=7,
                 color="#555555")
    fig.suptitle("Event study around the 21 January 2026 Warm Homes Plan "
                 "announcement (EPC C by 2030 for the PRS) — SHORT "
                 "POST-WINDOW: 4 months of provisional PPD data",
                 fontsize=10, y=1.02)
    fig.tight_layout()
    fig.savefig(FIG / "Figure_3_2026_announcement_event_study.png",
                bbox_inches="tight")
    plt.close(fig)
    print("Figure_3 written")


if __name__ == "__main__":
    figure_1()
    figure_2()
    figure_3()
    print("DONE")
