#!/usr/bin/env python3
"""
UK-4 — Stage 4 figures, Rev 3 (post-red-team rebuild). 300 dpi, CVD-safe.

Figure_1  Incidence: D-or-below share of the certified stock by tenure
          (owner / private-rented / social), from the 23.5M-certificate
          property register. Shows the mandate (PRS-only) binds the
          BETTER-rated part of the low-efficiency stock.
Figure_2  Triple-difference event study on log transactions: the monthly
          zD x zPRS interaction, base 2026-01 (announcement month), 95% CI.
          The pre-announcement path is NOT flat (joint pre-trend F=7.62,
          p<1e-19) and the post response loads on the two provisional
          registration-lag months -> the design does not identify.

All numbers computed by code/03_analysis.py; figures read its CSVs.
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


# ---------------------------------------------------------------- Figure 1
def figure_1():
    inc = pd.read_csv(PROC / "incidence_by_tenure.csv")
    order = ["owner", "private_rented", "social_rented"]
    labels = {"owner": "Owner-occupied", "private_rented": "Private rented",
              "social_rented": "Social rented"}
    inc = inc.set_index("tenure").loc[order]
    colors = [OI_VERM, OI_BLUE, OI_GREEN]
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    x = np.arange(len(order))
    vals = inc["share_dbelow"].values * 100
    ax.bar(x, vals, width=0.62, color=colors, edgecolor="white", linewidth=1)
    for xi, v, n in zip(x, vals, inc["n"].values):
        ax.text(xi, v + 1.0, f"{v:.1f}%", ha="center", va="bottom",
                fontsize=11, fontweight="bold")
        ax.text(xi, 3, f"n = {n/1e6:.1f}M\ncertificates", ha="center",
                va="bottom", fontsize=7.5, color="white")
    ax.axhline(53.2, color=OI_GREY, linestyle="--", linewidth=1)
    ax.text(2.42, 54.3, "all tenures 53.2%", ha="right", fontsize=7.5,
            color=OI_GREY)
    ax.set_xticks(x)
    ax.set_xticklabels([labels[o] for o in order])
    ax.set_ylabel("Share of certified stock rated D or below (%)")
    ax.set_ylim(0, 75)
    ax.set_title("The 2030 EPC-C mandate binds private-rented stock — which is "
                 "BETTER-rated\nthan the owner-occupied stock it leaves "
                 "untouched\n(England & Wales domestic EPC register, "
                 "23.6M certificates, 2012–2026)", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(FIG / "Figure_1_incidence_by_tenure.png", bbox_inches="tight")
    plt.close(fig)
    print("Figure_1 written")


# ---------------------------------------------------------------- Figure 2
def figure_2():
    cf = pd.read_csv(PROC / "es_triple_log_trans.csv").sort_values("month")
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    xs = np.arange(len(cf))
    labels = cf["month"].tolist()
    ax.axhline(0, color="#999999", linewidth=0.8)
    # colour post-announcement points, and flag the two provisional months
    prov = {"2026-04", "2026-05"}
    post_start = "2026-02"
    for i, (m, b, se) in enumerate(zip(labels, cf["beta"], cf["se"])):
        is_post = m >= post_start
        c = OI_VERM if m in prov else (OI_BLUE if is_post else OI_GREY)
        ax.errorbar(i, b, yerr=1.96*se, fmt="o", ms=4, color=c, ecolor=c,
                    elinewidth=1, capsize=2)
    ev = labels.index("2026-02") if "2026-02" in labels else len(labels)
    ax.axvline(ev - 0.5, color="#333333", linestyle="--", linewidth=1.1)
    ax.text(ev - 0.4, ax.get_ylim()[1]*0.9, "21 Jan 2026\nannouncement",
            fontsize=7.5, color="#333333")
    # shade provisional months
    if "2026-04" in labels:
        p0 = labels.index("2026-04")
        ax.axvspan(p0 - 0.5, len(labels) - 0.5, color="#bbbbbb", alpha=0.25,
                   linewidth=0)
    ax.set_xticks(xs[::2])
    ax.set_xticklabels(labels[::2], rotation=45, ha="right", fontsize=7)
    ax.set_ylabel("Triple-difference coefficient\nz(D-below) × z(PRS share) "
                  "× month  (95% CI)")
    ax.set_title("Triple-difference event study (log transactions): the "
                 "identifying interaction does NOT satisfy pre-trends\n"
                 "Pre-announcement path is not flat — joint Wald F(24)=7.62, "
                 "p<1e-19; the post response (blue) loads on the two "
                 "provisional\nregistration-lag months (orange, shaded). "
                 "The design does not identify the announcement effect.",
                 fontsize=9)
    # legend
    from matplotlib.lines import Line2D
    leg = [Line2D([0], [0], marker="o", color="w", markerfacecolor=OI_GREY,
                  label="pre-announcement", markersize=7),
           Line2D([0], [0], marker="o", color="w", markerfacecolor=OI_BLUE,
                  label="post (complete data)", markersize=7),
           Line2D([0], [0], marker="o", color="w", markerfacecolor=OI_VERM,
                  label="post (provisional / lagged)", markersize=7)]
    ax.legend(handles=leg, loc="lower left", frameon=False, fontsize=7.5)
    fig.tight_layout()
    fig.savefig(FIG / "Figure_2_triple_diff_event_study.png",
                bbox_inches="tight")
    plt.close(fig)
    print("Figure_2 written")


if __name__ == "__main__":
    figure_1()
    figure_2()
    # remove stale Rev-2 figures so figures/ reflects the Rev-3 paper
    for stale in ["Figure_1_epc_composition_by_imd_decile.png",
                  "Figure_2_mees_event_study.png",
                  "Figure_3_2026_announcement_event_study.png"]:
        p = FIG / stale
        if p.exists():
            p.unlink()
            print(f"removed stale {stale}")
    print("DONE")
