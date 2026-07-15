"""UK-7: Figures 1-4 (300 dpi PNG, colour-blind-safe, SI units).

Run:  .venv/bin/python code/04_figures.py
Reads data/processed/analysis/*.csv produced by 03_analysis.py.

Palette: pre-validated reference categorical palette (fixed slot order,
worst adjacent CVD deltaE 24.2, target >=12): blue #2a78d6, aqua #1baf7a,
yellow #eda100, green #008300, violet #4a3aa7, red #e34948.
Low-contrast slots (aqua, yellow) are relieved with direct labels.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "data" / "processed" / "analysis"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

SLOTS = ["#2a78d6", "#1baf7a", "#eda100", "#008300", "#4a3aa7", "#e34948"]
INK = "#0b0b0b"
MUTED = "#898781"
GRID = "#e1e0d9"
BASE = "#c3c2b7"

plt.rcParams.update(
    {
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "font.family": "sans-serif",
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.labelsize": 9,
        "axes.edgecolor": BASE,
        "axes.labelcolor": INK,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.6,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelcolor": INK,
        "ytick.labelcolor": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    }
)

TECH_COLOR = {"Offshore Wind": SLOTS[0], "Onshore Wind": SLOTS[1], "Solar PV": SLOTS[2]}


def fig1_capture_ratio() -> None:
    cap = pd.read_csv(A / "capture_ratios.csv")
    cap = cap[cap["year"] >= 2017]
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.axhline(1.0, color=MUTED, lw=0.9, ls="--", zorder=1)
    ax.annotate("capture = market average", xy=(2017.0, 1.004), color=MUTED, fontsize=7.5)
    for tech, d in cap.groupby("Technology"):
        d = d.sort_values("year")
        full = d[d["partial_year"] == ""]
        ax.plot(d["year"], d["capture_ratio"], color=TECH_COLOR[tech], lw=2, zorder=3)
        ax.plot(full["year"], full["capture_ratio"], "o", color=TECH_COLOR[tech], ms=5, zorder=4)
        part = d[d["partial_year"] != ""]
        ax.plot(part["year"], part["capture_ratio"], "o", mfc="white",
                mec=TECH_COLOR[tech], ms=5, mew=1.4, zorder=4)
        last = d.iloc[-1]
        ax.annotate(tech, xy=(last["year"] + 0.12, last["capture_ratio"]),
                    color=TECH_COLOR[tech], fontsize=8.5, va="center", fontweight="bold")
    ax.set_xlim(2016.7, 2027.6)
    ax.set_xticks(range(2017, 2027))
    ax.set_xlabel("Year")
    ax.set_ylabel("Capture ratio")
    ax.set_title("Figure 1 - Cannibalisation: CfD fleet capture ratios by technology, GB 2017-2026")
    fig.text(0.01, 0.01, "Capture ratio = generation-weighted capture price / time-averaged hourly "
             "day-ahead price. Open markers: partial year (2026 to mid-Jul).\nSolar PV fleet is "
             "small (<30 GWh/yr) before 2025. Source: LCCC Actual CfD Generation; LCCC IMRP actuals.",
             color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "Figure_1_capture_ratio.png")
    plt.close(fig)


def fig2_negative_hours() -> None:
    neg = pd.read_csv(A / "negative_hours.csv")
    neg = neg[neg["year"] >= 2017]
    fig, ax = plt.subplots(figsize=(7, 4.2))
    w = 0.4
    x = neg["year"]
    b1 = ax.bar(x - w / 2, neg["neg_hours_IMRP"], width=w, color=SLOTS[0],
                label="Day-ahead hourly (LCCC IMRP)", zorder=3)
    b2 = ax.bar(x + w / 2, neg["neg_hours_MID"], width=w, color=SLOTS[1],
                label="Intraday market index (Elexon MID)", zorder=3)
    for bars in (b1, b2):
        for r in bars:
            if r.get_height() > 0:
                ax.annotate(f"{r.get_height():.0f}", xy=(r.get_x() + r.get_width() / 2,
                            r.get_height()), xytext=(0, 2), textcoords="offset points",
                            ha="center", fontsize=7, color=INK)
    ax.set_xticks(range(2017, 2027))
    ax.set_xticklabels([str(y) if y != 2026 else "2026*" for y in range(2017, 2027)])
    ax.set_xlabel("Year (* partial, to mid-Jul 2026)")
    ax.set_ylabel("Negative-price hours (h)")
    ax.set_title("Figure 2 - Negative-price hours per year in the GB power market")
    ax.legend(loc="upper left")
    ax.grid(axis="x", visible=False)
    fig.text(0.01, 0.01, "Sources: LCCC IMRP actuals (hourly day-ahead reference price); "
             "Elexon Insights MID (half-hourly, volume-weighted across providers).",
             color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "Figure_2_negative_hours.png")
    plt.close(fig)


def fig3_payment_flows() -> None:
    pay = pd.read_csv(A / "payment_flows.csv")
    t = pay.groupby("year", as_index=False)[["market_rev_GBPm", "topup_GBPm"]].sum()
    t = t[t["year"] >= 2017]
    fig, ax = plt.subplots(figsize=(7, 4.4))
    x = t["year"]
    ax.bar(x, t["market_rev_GBPm"], color=SLOTS[0], label="Market revenue at reference price",
           zorder=3, width=0.72)
    up = t["topup_GBPm"].clip(lower=0)
    dn = t["topup_GBPm"].clip(upper=0)
    ax.bar(x, up, bottom=t["market_rev_GBPm"], color=SLOTS[1], label="CfD top-up (support)",
           zorder=3, width=0.72)
    ax.bar(x, dn, color=SLOTS[5], label="CfD payback (reference > strike)", zorder=3, width=0.72)
    ax.axhline(0, color=BASE, lw=1)
    for _, r in t.iterrows():
        tot = r["market_rev_GBPm"] + max(r["topup_GBPm"], 0)
        ax.annotate(f"{r['market_rev_GBPm'] + r['topup_GBPm']:,.0f}",
                    xy=(r["year"], tot), xytext=(0, 3), textcoords="offset points",
                    ha="center", fontsize=7, color=INK)
        if r["topup_GBPm"] < 0:
            ax.annotate(f"{r['topup_GBPm']:,.0f}", xy=(r["year"], r["topup_GBPm"]),
                        xytext=(0, -9), textcoords="offset points", ha="center",
                        fontsize=7, color=SLOTS[5])
    ax.set_xticks(range(2017, 2027))
    ax.set_xticklabels([str(y) if y != 2026 else "2026*" for y in range(2017, 2027)])
    ax.set_xlabel("Year (* partial, to mid-Jul 2026)")
    ax.set_ylabel("CfD portfolio revenue (GBP million, nominal)")
    ax.set_title("Figure 3 - CfD portfolio revenue split: market revenue vs CfD top-up, GB")
    ax.legend(loc="upper left")
    ax.grid(axis="x", visible=False)
    fig.text(0.01, 0.01, "Bar labels: net total. Market revenue = generation x reference price. "
             "Source: LCCC Actual CfD Generation dataset.", color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "Figure_3_payment_flows.png")
    plt.close(fig)


def fig4_strike_vs_reference() -> None:
    real = pd.read_csv(A / "realized_strike_vs_reference.csv")
    neg = pd.read_csv(A / "negative_hours.csv")[["year", "mean_IMRP"]]
    order = ["Investment Contract", "Allocation Round 1", "Allocation Round 2",
             "Allocation Round 4", "Allocation Round 5", "Allocation Round 6"]
    short = {"Investment Contract": "Investment Contract (FIDeR)", "Allocation Round 1": "AR1",
             "Allocation Round 2": "AR2", "Allocation Round 4": "AR4",
             "Allocation Round 5": "AR5", "Allocation Round 6": "AR6"}
    fig, ax = plt.subplots(figsize=(7, 4.6))
    nb = neg[neg["year"] >= 2017]
    ax.plot(nb["year"], nb["mean_IMRP"], color=INK, lw=1.6, ls="--", zorder=2)
    ax.annotate("day-ahead price\n(annual mean)", xy=(2022.15, 208), color=INK, fontsize=7.5)
    for i, rd in enumerate(order):
        d = real[(real["Allocation_round"] == rd) & (real["year"] >= 2017)].sort_values("year")
        if d.empty:
            continue
        ax.plot(d["year"], d["gw_strike_nominal"], color=SLOTS[i], lw=2, zorder=3)
        ax.plot(d["year"], d["gw_strike_nominal"], "o", color=SLOTS[i], ms=3.6, zorder=4)
        last = d.iloc[-1]
        offs = {"Allocation Round 4": -5, "Allocation Round 5": 1, "Allocation Round 6": 1}
        ax.annotate(short[rd], xy=(last["year"] + 0.12, last["gw_strike_nominal"] + offs.get(rd, 0)),
                    color=SLOTS[i], fontsize=8, va="center", fontweight="bold")
    ax.set_xlim(2016.7, 2028.3)
    ax.set_xticks(range(2017, 2027))
    ax.set_xlabel("Year")
    ax.set_ylabel("Price (GBP/MWh, nominal)")
    ax.set_title("Figure 4 - Indexed CfD strike prices by allocation round vs realized market price")
    fig.text(0.01, 0.01, "Strikes: generation-weighted, CPI-indexed nominal, intermittent "
             "technologies only. 2026 partial (to mid-Jul).\nSource: LCCC Actual CfD Generation "
             "dataset; LCCC IMRP actuals.", color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "Figure_4_strike_vs_reference.png")
    plt.close(fig)


def main() -> None:
    fig1_capture_ratio()
    fig2_negative_hours()
    fig3_payment_flows()
    fig4_strike_vs_reference()
    for p in sorted(FIG.glob("Figure_*.png")):
        print(p.name)


if __name__ == "__main__":
    main()
