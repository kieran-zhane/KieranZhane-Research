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
        # NB: empty `partial_year` cells read back from CSV as NaN, so an `== ""`
        # test matches nothing and every marker renders open, contradicting the
        # caption's convention. Test for missing-or-empty instead.
        is_part = d["partial_year"].notna() & (d["partial_year"] != "")
        full = d[~is_part]
        part = d[is_part]
        # Rev 3 (R3 m3): the solar fleet is <30 GWh/yr before 2025 (five AR1 units),
        # which the text calls noise; draw those years dashed and dimmed so they do
        # not read with the same visual weight as the informative observations.
        if tech == "Solar PV":
            early = d[d["year"] <= 2025]
            late = d[d["year"] >= 2025]
            ax.plot(early["year"], early["capture_ratio"], color=TECH_COLOR[tech], lw=1.3,
                    ls=(0, (4, 2)), alpha=0.5, zorder=3)
            ax.plot(late["year"], late["capture_ratio"], color=TECH_COLOR[tech], lw=2, zorder=3)
            small = full[full["year"] < 2025]
            big = full[full["year"] >= 2025]
            ax.plot(small["year"], small["capture_ratio"], "o", color=TECH_COLOR[tech],
                    ms=4, alpha=0.5, zorder=4)
            ax.plot(big["year"], big["capture_ratio"], "o", color=TECH_COLOR[tech], ms=5, zorder=4)
            ax.annotate("solar fleet <30 GWh/yr (dashed): small-fleet noise",
                        xy=(2017.0, 0.828), color=MUTED, fontsize=6.8)
        else:
            ax.plot(d["year"], d["capture_ratio"], color=TECH_COLOR[tech], lw=2, zorder=3)
            ax.plot(full["year"], full["capture_ratio"], "o", color=TECH_COLOR[tech], ms=5, zorder=4)
        ax.plot(part["year"], part["capture_ratio"], "o", mfc="white",
                mec=TECH_COLOR[tech], ms=5, mew=1.4, zorder=4)
        last = d.iloc[-1]
        ax.annotate(tech, xy=(last["year"] + 0.12, last["capture_ratio"]),
                    color=TECH_COLOR[tech], fontsize=8.5, va="center", fontweight="bold")
    # Rev 3 (R3 m3): 2022 is a gas-crisis volatility artefact, excluded from every
    # trend statement in the text; mark it so the figure cannot be misread.
    ax.annotate("2022: gas-crisis\nvolatility artefact", xy=(2022, 0.858), xytext=(2020.4, 0.872),
                color=MUTED, fontsize=6.8, ha="center",
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
    ax.set_xlim(2016.7, 2027.6)
    ax.set_xticks(range(2017, 2027))
    ax.set_xlabel("Year")
    ax.set_ylabel("Capture ratio")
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
    # Rev 3 (R2 minor 2): MID counts are half-hour derived; label to 1 dp so the
    # figure cannot disagree with the table through round-half-to-even.
    for bars, fmt in ((b1, "{:.0f}"), (b2, "{:.1f}")):
        for r in bars:
            if r.get_height() > 0:
                ax.annotate(fmt.format(r.get_height()), xy=(r.get_x() + r.get_width() / 2,
                            r.get_height()), xytext=(0, 2), textcoords="offset points",
                            ha="center", fontsize=7, color=INK)
    ax.set_xticks(range(2017, 2027))
    ax.set_xticklabels([str(y) if y != 2026 else "2026*" for y in range(2017, 2027)])
    ax.set_xlabel("Year (* partial, to mid-Jul 2026)")
    ax.set_ylabel("Negative-price hours (h)")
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
    ar3 = pd.read_csv(A / "ar3_premium_by_plant.csv")
    order = ["Investment Contract", "Allocation Round 1", "Allocation Round 2",
             "Allocation Round 4", "Allocation Round 5", "Allocation Round 6"]
    short = {"Investment Contract": "Investment Contract (FIDeR)", "Allocation Round 1": "AR1",
             "Allocation Round 2": "AR2", "Allocation Round 4": "AR4",
             "Allocation Round 5": "AR5", "Allocation Round 6": "AR6"}
    fig, ax = plt.subplots(figsize=(7, 4.6))
    nb = neg[neg["year"] >= 2017]
    ax.plot(nb["year"], nb["mean_IMRP"], color=INK, lw=1.6, ls="--", zorder=2)
    ax.annotate("day-ahead price\n(annual mean)", xy=(2022.15, 208), color=INK, fontsize=7.5)
    # Rev 3 (R3 m5): AR3 is absent from settlement because no contract activated.
    # An absence is not a figure, so draw the band the AR3 indexed strike would have
    # occupied. Endpoints are the per-plant window-average indexed nominal strikes
    # computed in ar3_premium_by_plant.csv (Dogger Bank A 56.89 ... Dogger Bank B 61.35).
    lo = float(ar3["gw_strike_nominal_GBP_MWh"].min())
    hi = float(ar3["gw_strike_nominal_GBP_MWh"].max())
    ax.add_patch(plt.Rectangle((2023.0, lo), 3.5, hi - lo, facecolor=MUTED, alpha=0.18,
                               edgecolor="none", zorder=1))
    ax.annotate(f"AR3: awarded 2019, not activated by Jul 2026\n(indexed strike £{lo:.0f}-{hi:.0f}/MWh)",
                xy=(2023.4, (lo + hi) / 2), xytext=(2017.1, 71), color=MUTED, fontsize=7,
                fontweight="bold", zorder=5,
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=0.8,
                                connectionstyle="arc3,rad=-0.12"))
    for i, rd in enumerate(order):
        d = real[(real["Allocation_round"] == rd) & (real["year"] >= 2017)].sort_values("year")
        if d.empty:
            continue
        ax.plot(d["year"], d["gw_strike_nominal"], color=SLOTS[i], lw=2, zorder=3)
        # R2 minor 8: mark partial years with open markers, as Figure 1 does.
        dfull = d[d["partial_year"].isna() | (d["partial_year"] == "")]
        dpart = d[d["partial_year"].notna() & (d["partial_year"] != "")]
        ax.plot(dfull["year"], dfull["gw_strike_nominal"], "o", color=SLOTS[i], ms=3.6, zorder=4)
        ax.plot(dpart["year"], dpart["gw_strike_nominal"], "o", mfc="white", mec=SLOTS[i],
                ms=3.8, mew=1.2, zorder=4)
        last = d.iloc[-1]
        offs = {"Allocation Round 4": -5, "Allocation Round 5": 1, "Allocation Round 6": 1}
        ax.annotate(short[rd], xy=(last["year"] + 0.12, last["gw_strike_nominal"] + offs.get(rd, 0)),
                    color=SLOTS[i], fontsize=8, va="center", fontweight="bold")
    ax.set_xlim(2016.7, 2028.3)
    ax.set_xticks(range(2017, 2027))
    ax.set_xlabel("Year")
    ax.set_ylabel("Price (GBP/MWh, nominal)")
    fig.text(0.01, 0.01, "Strikes: generation-weighted, CPI-indexed nominal, intermittent "
             "technologies only. 2026 partial (to mid-Jul).\nSource: LCCC Actual CfD Generation "
             "dataset; LCCC IMRP actuals.", color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "Figure_4_strike_vs_reference.png")
    plt.close(fig)


def fig5_six_hour_episodes() -> None:
    """Rev 3 (R1 M2): the AR2/AR3 carve-out regime vs the AR4+ any-hour regime."""
    s = pd.read_csv(A / "six_hour_episodes.csv")
    s = s[s["year"] >= 2017]
    fig, ax = plt.subplots(figsize=(7, 4.3))
    x = s["year"]
    ax.bar(x, s["all_negative_hours"], color="#c9d7ea", label="All negative hours (AR4+ regime)",
           zorder=2, width=0.72)
    ax.bar(x, s["hours_in_ge6h_episodes"], color=SLOTS[0],
           label=u"Hours in ≥6 h consecutive episodes (AR2/AR3 regime)", zorder=3, width=0.72)
    for _, r in s.iterrows():
        if r["all_negative_hours"] > 0:
            ax.annotate(f"{int(r['all_negative_hours'])}", xy=(r["year"], r["all_negative_hours"]),
                        xytext=(0, 3), textcoords="offset points", ha="center",
                        fontsize=7, color=MUTED)
        if r["hours_in_ge6h_episodes"] > 0:
            ax.annotate(f"{int(r['hours_in_ge6h_episodes'])}\n({int(r['episodes_ge6h'])} ep.)",
                        xy=(r["year"], r["hours_in_ge6h_episodes"] / 2), ha="center",
                        va="center", fontsize=6.5, color="white", fontweight="bold")
    ax.set_xticks(range(2017, 2027))
    ax.set_xticklabels([str(y) if y != 2026 else "2026*" for y in range(2017, 2027)])
    ax.set_xlabel("Year (* partial, to mid-Jul 2026)")
    ax.set_ylabel("Negative-price hours (h)")
    ax.legend(loc="upper left")
    ax.grid(axis="x", visible=False)
    fig.text(0.01, 0.01, u"AR2/AR3 lose difference payments only when the reference price is "
             u"negative for ≥6 consecutive hours; AR4+ lose them in any negative hour.\nNo "
             u"qualifying episode occurred on the contractual day-ahead series in 2017-2019, "
             u"when the AR2/AR3 deals were financed. Source: LCCC IMRP actuals (hourly).",
             color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.045, 1, 1))
    fig.savefig(FIG / "Figure_5_six_hour_episodes.png")
    plt.close(fig)


def fig6_ar3_premium() -> None:
    """Rev 3 (R3 #2 / A3): realized AR3 deferral premium from metered output."""
    p = pd.read_csv(A / "ar3_premium_by_plant_year.csv")
    p = p[p["premium_GBPm"].abs() > 0.001]
    plants = ["Dogger Bank A", "Seagreen", "Dogger Bank B"]
    colors = {p_: SLOTS[i] for i, p_ in enumerate(plants)}
    years = sorted(p["year"].unique())
    fig, ax = plt.subplots(figsize=(7, 4.3))
    bottom = {y: 0.0 for y in years}
    for plant in plants:
        d = p[p["plant"] == plant]
        vals, bots = [], []
        for y in years:
            v = float(d.loc[d["year"] == y, "premium_GBPm"].sum())
            vals.append(v)
            bots.append(bottom[y])
            bottom[y] += v
        ax.bar(years, vals, bottom=bots, color=colors[plant], label=plant, width=0.6, zorder=3)
    for y in years:
        ax.annotate(f"£{bottom[y]:.1f}m", xy=(y, bottom[y]), xytext=(0, 3),
                    textcoords="offset points", ha="center", fontsize=7.5, color=INK)
    ax.set_xticks(years)
    ax.set_xticklabels([str(int(y)) if y != 2026 else "2026*" for y in years])
    ax.set_xlabel("Year (* partial, to 9 Jul 2026)")
    ax.set_ylabel("Realized deferral premium (£ million, nominal)")
    ax.legend(loc="upper left")
    ax.grid(axis="x", visible=False)
    fig.text(0.01, 0.01, "Metered output (Elexon B1610) x (day-ahead price - CPI-indexed nominal "
             "AR3 strike), from each contract's scheduled delivery year.\nSeagreen pro-rated "
             "454/1,075 MW. Sofia and Dogger Bank C contribute nothing: neither has generated. "
             "Sources: Elexon B1610; LCCC.", color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.045, 1, 1))
    fig.savefig(FIG / "Figure_6_ar3_premium.png")
    plt.close(fig)


def fig7_decomposition() -> None:
    """Rev 3 (R1 M4): does the mechanical channel explain the level or the trend?"""
    m = pd.read_csv(A / "mechanical_decomposition.csv")
    m = m[(m["year"] >= 2019) & (m["Technology"] != "Solar PV")]
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.9), sharey=True)
    for ax, tech in zip(axes, ["Offshore Wind", "Onshore Wind"]):
        d = m[m["Technology"] == tech].sort_values("year")
        ax.axhline(0, color=BASE, lw=0.9)
        ax.plot(d["year"], d["capture_ratio"] - 1, color=INK, lw=2, marker="o", ms=4,
                label="Capture ratio - 1", zorder=4)
        ax.plot(d["year"], d["price_term_mean_r"] - 1, color=SLOTS[2], lw=2, marker="s", ms=4,
                label="Price term (mean relative day price - 1)", zorder=3)
        ax.plot(d["year"], d["concentration_term"], color=SLOTS[0], lw=2, marker="^", ms=4,
                label="Concentration term (output-price covariance)", zorder=3)
        ax.set_title(tech, fontsize=9.5)
        ax.set_xticks(range(2019, 2027, 2))
        ax.set_xlabel("Year")
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("Contribution to capture ratio")
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=3, fontsize=7.2, bbox_to_anchor=(0.5, 0.10))
    # The 98%/81% trend shares were withdrawn at the v2 adjudication (A6): the
    # share is a ratio of two fitted trends with a small denominator and is not
    # stable across admissible estimation choices. The figure now states the
    # qualitative decomposition only.
    fig.text(0.01, 0.01, "Exact identity: capture ratio = mean(relative day price) + "
             "N x cov(generation weight, relative price). The price term is flat at about "
             "0.985;\nthe concentration term does the moving over 2019-2025 (2022 excluded "
             "as a gas-crisis outlier). Source: LCCC settlement record.",
             color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.145, 1, 1))
    fig.savefig(FIG / "Figure_7_decomposition.png")
    plt.close(fig)


def fig8_price_base() -> None:
    """Rev 3 (R1 M1 / R2 #1): awarded strikes on the award base vs a common 2012 base."""
    aw = pd.read_csv(A / "auction_strikes_by_round.csv")
    techs = {"Offshore Wind": SLOTS[0], "Onshore Wind (> 5MW)": SLOTS[1],
             "Solar PV (> 5MW)": SLOTS[2], "Floating Offshore Wind": SLOTS[4]}
    alias = {"Onshore Wind (> 5MW)": ["Onshore Wind (> 5MW)"],
             "Solar PV (> 5MW)": ["Solar PV (> 5MW)", "Solar Photo-Voltaic (>5MW)"],
             "Offshore Wind": ["Offshore Wind"], "Floating Offshore Wind": ["Floating Offshore Wind"]}
    order = ["AR1", "AR2", "AR3", "AR4", "AR5", "AR6", "AR7"]
    xi = {a: i for i, a in enumerate(order)}
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 4.0), sharey=True)
    for ax, (col, lab) in zip(
        axes, [("cw_strike_award_base", "As published (mixed bases)"),
               ("cw_strike_2012_common", "On a common 2012 base")]
    ):
        for tech, color in techs.items():
            d = aw[aw["Technology_Type"].isin(alias[tech])].copy()
            d["x"] = d["Auction"].map(xi)
            d = d.dropna(subset=["x"]).sort_values("x")
            if d.empty:
                continue
            ax.plot(d["x"], d[col], color=color, lw=2, marker="o", ms=4.5, zorder=3)
            last = d.iloc[-1]
            ax.annotate(tech.replace(" (> 5MW)", "").replace(" (>5MW)", ""),
                        xy=(last["x"] + 0.1, last[col]), color=color, fontsize=7.5,
                        va="center", fontweight="bold")
        ax.set_xticks(range(len(order)))
        ax.set_xticklabels(order)
        ax.set_xlim(-0.3, 7.4)
        ax.set_title(lab, fontsize=9.5)
        ax.set_xlabel("Allocation round")
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("Capacity-weighted awarded strike (£/MWh)")
    fig.text(0.01, 0.01, "AR7 is published in DESNZ's 2024 base, AR1-AR6 in the 2012 base. "
             "Deflating AR7 by the DESNZ dual-basis factor (0.7177) leaves onshore flat\n"
             "(£51.8 vs AR5 £52.29), puts solar BELOW AR6 (£46.8 vs £50.07) and cuts floating's "
             "rise to +11%. Only offshore re-rates. Source: LCCC auction register.",
             color=MUTED, fontsize=7)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(FIG / "Figure_8_price_base.png")
    plt.close(fig)


def main() -> None:
    fig1_capture_ratio()
    fig2_negative_hours()
    fig3_payment_flows()
    fig4_strike_vs_reference()
    fig5_six_hour_episodes()
    fig6_ar3_premium()
    fig7_decomposition()
    fig8_price_base()
    for p in sorted(FIG.glob("Figure_*.png")):
        print(p.name)


if __name__ == "__main__":
    main()
