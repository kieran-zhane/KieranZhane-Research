#!/usr/bin/env python3
"""
UK-12 04_figures.py — paper figures (300 dpi, colour-blind-safe, SI units).

Palette: validated slots (blue #2a78d6, aqua #1baf7a, yellow #eda100), fixed
order; adjacent-pair CVD deltaE >= 47 (computed in-session, Viénot simulation);
aqua/yellow marks carry dark edges + dark-ink labels (contrast relief rule).

Run:  .venv/bin/python code/04_figures.py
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

BLUE, AQUA, YELLOW = "#2a78d6", "#1baf7a", "#eda100"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#d9d8d4"

plt.rcParams.update({
    "figure.dpi": 300, "savefig.dpi": 300, "font.size": 9,
    "axes.edgecolor": MUTED, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
    "font.family": "sans-serif",
})

la = pd.read_csv(PROC / "la_panel.csv")
lsoa = pd.read_parquet(PROC / "lsoa_panel.parquet")


# ---------------------------------------------------------------- Figure 1
def figure_1():
    d = la[(la.Year == 2024) & la.gap_ratio.notna()].copy()
    fig, ax = plt.subplots(figsize=(6.5, 5.2))
    lim = (0, 1000 * np.ceil(max(d.epc_modelled_kwh_per_dwelling_recent.max(),
                                 d.metered_kwh_per_hh.max()) / 1000))
    ax.plot(lim, lim, color=MUTED, lw=1, ls="--", zorder=1)
    ax.annotate("45° line: metered = modelled", xy=(lim[1] * 0.72, lim[1] * 0.735),
                rotation=38, color=MUTED, fontsize=8, ha="center")
    ax.scatter(d.epc_modelled_kwh_per_dwelling_recent, d.metered_kwh_per_hh,
               s=np.sqrt(d.elec_meters) / 6, color=BLUE, alpha=0.55,
               edgecolors="white", linewidths=0.4, zorder=2)
    for nm in ["Isles of Scilly", "Brent"]:
        r = d[d.la_nm == nm]
        if len(r):
            ax.annotate(nm, (r.epc_modelled_kwh_per_dwelling_recent.iloc[0],
                             r.metered_kwh_per_hh.iloc[0]),
                        textcoords="offset points", xytext=(6, -4),
                        fontsize=8, color=INK)
    ax.set_xlim(lim)
    ax.set_ylim(lim)
    ax.set_xlabel("EPC-modelled energy use, certificates lodged 2020Q1–2024Q4\n"
                  "(mean kWh · m$^{-2}$ · yr$^{-1}$ × mean floor area, kWh per dwelling per year)")
    ax.set_ylabel("Metered domestic gas + electricity, 2024\n(kWh per household per year)")
    ax.set_title("Every local authority sits below the 45° line:\n"
                  "metered consumption vs EPC-modelled consumption, England & Wales",
                  fontsize=10, loc="left")
    med = d.gap_ratio.median()
    ax.text(0.03, 0.94, f"n = {len(d)} local authorities\nmedian metered/modelled = {med:.2f}",
            transform=ax.transAxes, fontsize=8.5, va="top", color=INK)
    fig.tight_layout()
    fig.savefig(FIG / "Figure_1.png")
    plt.close(fig)
    print("Figure_1.png:", len(d), "LAs, median ratio", round(med, 3))


# ---------------------------------------------------------------- Figure 2
def figure_2():
    lam = la[la.Year == 2024].set_index("la_cd")["epc_modelled_kwh_per_dwelling_recent"]
    res = {}
    for yr in [2019, 2024]:
        e = lsoa[(lsoa.Year == yr) & lsoa.imd_decile.notna()].copy()
        e["modelled"] = e.la_cd.map(lam)
        e = e[e.modelled.notna() & e.metered_kwh_per_hh.notna()]
        e["gap"] = e.metered_kwh_per_hh / e.modelled
        res[yr] = (e.groupby("imd_decile")
                   .apply(lambda d: np.average(d.gap, weights=d.elec_meters),
                          include_groups=False))
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    x = np.arange(1, 11)
    ax.axhline(1.0, color=MUTED, lw=1, ls="--")
    ax.text(10.05, 1.0, "label = meter", color=MUTED, fontsize=8, va="center")
    ax.plot(x, [res[2019][i] for i in x], "-", color=AQUA, lw=2, zorder=2)
    ax.scatter(x, [res[2019][i] for i in x], s=42, color=AQUA,
               edgecolors=INK, linewidths=0.7, zorder=3)
    ax.plot(x, [res[2024][i] for i in x], "-", color=BLUE, lw=2, zorder=2)
    ax.scatter(x, [res[2024][i] for i in x], s=42, color=BLUE,
               edgecolors=INK, linewidths=0.7, zorder=3)
    ax.annotate("2019 (pre-crisis)", (x[7], res[2019][8]), xytext=(0, 9),
                textcoords="offset points", color=INK, fontsize=9, ha="center")
    ax.annotate("2024", (x[7], res[2024][8]), xytext=(0, -14),
                textcoords="offset points", color=INK, fontsize=9, ha="center")
    ax.set_xticks(x)
    ax.set_xticklabels(["1\nmost\ndeprived"] + [str(i) for i in range(2, 10)] + ["10\nleast\ndeprived"])
    ax.set_xlabel("IMD 2019 decile of LSOA (England)")
    ax.set_ylabel("Metered ÷ EPC-modelled consumption\n(household-weighted mean ratio)")
    ax.set_ylim(0.5, 1.05)
    ax.set_title("The performance gap is socially patterned: deprived areas use far less\n"
                  "energy than their EPC labels imply", fontsize=10, loc="left")
    fig.tight_layout()
    fig.savefig(FIG / "Figure_2.png")
    plt.close(fig)
    print("Figure_2.png decile means:",
          {yr: [round(v, 3) for v in res[yr].values] for yr in res})


# ---------------------------------------------------------------- Figure 3
def figure_3():
    co = pd.read_csv(PROC / "fig3_coefficients.csv")
    outcomes = ["fuel poverty rate 2024 (%)", "landlord claims 2025 /1000hh",
                "mortgage claims 2025 /1000hh", "repossessions 2025 /1000hh"]
    panels = ["Fuel poverty rate 2024\n(LILEE, %)", "Landlord possession claims\n2025, per 1,000 hh",
              "Mortgage possession claims\n2025, per 1,000 hh", "Repossessions 2025\nper 1,000 hh"]
    rows = [("EPC label, alone", "label only", "z_label", BLUE),
            ("EPC label, with metered", "both", "z_label", BLUE),
            ("Metered use, alone", "metered only", "z_met", YELLOW),
            ("Metered use, with label", "both", "z_met", YELLOW)]
    fig, axes = plt.subplots(1, 4, figsize=(9.5, 3.4), sharey=True)
    y = np.arange(len(rows))[::-1]
    for ax, out, ttl in zip(axes, outcomes, panels):
        ax.axvline(0, color=MUTED, lw=1)
        for yi, (lab, spec, var, col) in zip(y, rows):
            r = co[(co.outcome == out) & (co.spec == spec) & (co["var"] == var)]
            if not len(r):
                continue
            b, se = r.beta.iloc[0], r.se.iloc[0]
            ax.errorbar(b, yi, xerr=1.96 * se, fmt="o", color=col, ecolor=col,
                        elinewidth=1.6, capsize=3, markersize=6.5,
                        markeredgecolor=INK, markeredgewidth=0.7)
        ax.set_title(ttl, fontsize=8.5)
        ax.tick_params(axis="x", labelsize=8)
        ax.grid(axis="x")
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels([r[0] for r in rows], fontsize=8.5)
    fig.suptitle("Distress gradients: standardised association per 1 s.d. of the energy measure\n"
                 "(income deprivation controlled; 95% CI, HC1; households-weighted WLS; England LAs)",
                 fontsize=9.5, x=0.02, ha="left")
    fig.supxlabel("Coefficient on z-scored energy measure (outcome units)", fontsize=9)
    fig.tight_layout(rect=[0, 0.02, 1, 0.90])
    fig.savefig(FIG / "Figure_3.png")
    plt.close(fig)
    print("Figure_3.png written")


if __name__ == "__main__":
    figure_1()
    figure_2()
    figure_3()
    print("figures ->", FIG)
