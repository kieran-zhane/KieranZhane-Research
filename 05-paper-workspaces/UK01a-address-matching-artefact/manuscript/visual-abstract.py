#!/usr/bin/env python3
"""UK-1a visual abstract: the M1-vs-M4 inversion.

Two panels, identical model, identical log-odds scale. Left: the naive address
join (M4) with its inverted efficiency-insolvency gradient. Right: the same
specification after the registered-office concentration filter (M1), running the
expected way from band A to band F at the endpoints. Every plotted value is read
from data/processed/03_analysis_stats.json; nothing is hard-coded.

Run:  .venv/bin/python manuscript/visual-abstract.py
Writes: manuscript/visual_abstract.png (300 dpi)
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FixedLocator, NullFormatter, ScalarFormatter  # noqa: E402

HERE = Path(__file__).resolve().parent
WS = HERE.parent
STATS = WS / "data" / "processed" / "03_analysis_stats.json"
OUT = HERE / "visual_abstract.png"

# Okabe-Ito (colour-blind safe); the two most separated hues carry the two models.
COL_NAIVE = "#D55E00"     # vermillion: the naive join, M4
COL_FILTER = "#0072B2"    # blue: the filtered model, M1
INK = "#1a1a1a"
MUTED = "#666666"
GRID = "#d9d9d9"

BANDS = ["A", "B", "C", "D", "E", "F", "G"]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "text.color": INK,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
})


def load_model(models: list[dict], prefix: str) -> dict:
    hits = [m for m in models if m["model"].startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit(f"expected exactly one model starting {prefix!r}, found {len(hits)}")
    m = hits[0]
    if m.get("status") != "converged":
        raise SystemExit(f"{m['model']}: not converged; refusing to plot")
    return m


def clustered_terms(model: dict) -> dict:
    """Premises-clustered term block; the correct inference for a premises-level
    regressor. Refuse to plot if it is absent, so the figure can never silently
    fall back to the iid intervals the paper retracts."""
    cl = model.get("clustered", {}).get("premises_key")
    if not cl or cl.get("status") != "ok":
        raise SystemExit(f"{model['model']}: premises-clustered terms unavailable; refusing to plot")
    return cl["terms"]


def band_series(model: dict):
    """Point odds ratios with PREMISES-CLUSTERED CI bounds per band; band C is
    the reference (OR = 1). The point estimate is identical under iid and
    clustering; only the interval changes, which is the figure's whole message."""
    ct = clustered_terms(model)
    ors, lo, hi = [], [], []
    for b in BANDS:
        if b == "C":
            ors.append(1.0)
            lo.append(1.0)
            hi.append(1.0)
        else:
            ors.append(model["terms"][f"band_{b}"]["odds_ratio"])
            cb = ct[f"band_{b}"]
            lo.append(cb["or_ci_low"])
            hi.append(cb["or_ci_high"])
    return ors, lo, hi


def clustered_p(model: dict, band: str) -> float:
    """Premises-clustered p-value for a band term."""
    return clustered_terms(model)[f"band_{band}"]["p"]


def panel(ax, model: dict, colour: str, title: str, subtitle: str) -> None:
    ors, lo, hi = band_series(model)
    x = range(len(BANDS))
    ax.axhline(1.0, color=MUTED, lw=0.8, ls=(0, (4, 3)), zorder=1)
    ax.errorbar(
        x, ors,
        yerr=[[o - l for o, l in zip(ors, lo)], [h - o for h, o in zip(hi, ors)]],
        fmt="o", color=colour, ecolor=colour, elinewidth=1.2, capsize=2.5,
        markersize=6, markeredgecolor="white", markeredgewidth=0.8, zorder=3,
    )
    ax.plot(x, ors, color=colour, lw=1.4, alpha=0.55, zorder=2)

    # Reference-band marker: open circle at C.
    ci = BANDS.index("C")
    ax.plot(ci, 1.0, "o", markersize=6, markerfacecolor="white",
            markeredgecolor=colour, markeredgewidth=1.2, zorder=4)

    # Direct labels on the two headline bands, offset horizontally so they
    # never collide with the interval whiskers or the axis frame.
    for b in ("A", "F"):
        i = BANDS.index(b)
        dx = 0.28 if i < len(BANDS) - 1 else -0.28
        ha = "left" if dx > 0 else "right"
        ax.annotate(f"{ors[i]:.2f}", (i + dx, ors[i]),
                    ha=ha, va="center", fontsize=9.5, fontweight="bold", color=INK)

    ax.set_yscale("log")
    ax.set_xticks(list(x))
    ax.set_xticklabels(BANDS)
    ax.set_xlim(-0.6, len(BANDS) - 0.4)
    ax.set_xlabel("EPC asset-rating band (A best, G worst)")
    ax.set_title(title, color=INK, pad=22)
    ax.text(0.5, 1.03, subtitle, transform=ax.transAxes,
            ha="center", va="bottom", fontsize=7.6, color=MUTED)
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)


def main() -> None:
    stats = json.loads(STATS.read_text())
    m4 = load_model(stats["models"], "M4 open insolvency, ALL T1")
    m1 = load_model(stats["models"], "M1 open insolvency")

    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.6), sharey=True)

    panel(
        axes[0], m4, COL_NAIVE,
        "Naive address join",
        f"all exact matches  |  n = {m4['n']:,}",
    )
    panel(
        axes[1], m1, COL_FILTER,
        "Identical model + concentration filter",
        f"address hosts ≤ 5 companies  |  n = {m1['n']:,}",
    )

    # Common y-limits with headroom for the widest interval on either side.
    all_lo = min(min(band_series(m)[1]) for m in (m4, m1))
    all_hi = max(max(band_series(m)[2]) for m in (m4, m1))
    for ax in axes:
        ax.set_ylim(all_lo * 0.85, all_hi * 1.15)

    a4 = m4["terms"]["band_A"]["odds_ratio"]
    f4 = m4["terms"]["band_F"]["odds_ratio"]
    a1 = m1["terms"]["band_A"]["odds_ratio"]
    f1 = m1["terms"]["band_F"]["odds_ratio"]
    pA4 = clustered_p(m4, "A")   # naive band A, premises-clustered: not significant
    pF1 = clustered_p(m1, "F")   # filtered band F, premises-clustered: survives
    axes[0].text(0.03, 0.05,
                 f"point estimate inverts\nnot significant once\nclustered (p = {pA4:.2f})",
                 transform=axes[0].transAxes, fontsize=8.0, color=COL_NAIVE,
                 ha="left", va="bottom")
    axes[1].text(0.03, 0.93,
                 "A to F endpoints\nsurvive clustering",
                 transform=axes[1].transAxes, fontsize=8.0, color=COL_FILTER,
                 ha="left", va="top")

    axes[0].set_ylabel("Odds ratio, open insolvency (vs band C, log scale)")
    for ax in axes:
        ax.yaxis.set_major_locator(FixedLocator([0.3, 0.5, 1.0, 2.0, 3.0, 5.0]))
        ax.yaxis.set_major_formatter(ScalarFormatter())
        ax.yaxis.set_minor_formatter(NullFormatter())

    fig.suptitle(
        "Joining a firm register to premises data on address: the efficiency-insolvency "
        "gradient inverts in point estimate, but not once inference clusters by address",
        fontsize=10.0, y=1.07, color=INK,
    )
    fig.text(
        0.5, -0.08,
        "Logit odds ratios with premises-clustered 95% CIs; controls: SIC section, log floor area, firm age, postcode area. "
        f"Naive band A {a4:.2f} (clustered p = {pA4:.2f}), band F {f4:.2f};  filtered band A {a1:.2f}, band F {f1:.2f} (clustered p = {pF1:.1g}). "
        "The naive inversion is not distinguishable from noise once within-address clustering is respected; the filtered gradient survives. "
        "EPC and Companies House, England & Wales, register snapshot 2026-07-01.",
        ha="center", va="top", fontsize=7.4, color=MUTED,
    )

    fig.savefig(OUT)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
