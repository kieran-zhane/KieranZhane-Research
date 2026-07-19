"""Generate UK-M1 publication figures from the results JSON.

Aggregate visualisations only (no loan-level rows). Colour-blind-safe
(Okabe-Ito). ~300 dpi PNG into ../figures/.

Figures:
  1 coverage_by_regime.png   default-class vs marginal coverage by regime
  2 repair_curve.png         default-class coverage vs number of in-regime labels
  3 fairness_spread.png      per-credit-score-band coverage, pooled vs Mondrian
"""
import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
RES = os.path.join(PAPER, "results")
FIG = os.path.join(PAPER, "figures")
os.makedirs(FIG, exist_ok=True)

# Okabe-Ito colour-blind-safe palette
BLUE = "#0072B2"
ORANGE = "#E69F00"
VERM = "#D55E00"
GREEN = "#009E73"
GREY = "#999999"

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def load(name):
    with open(os.path.join(RES, name)) as f:
        return json.load(f)


# ------------------------------------------------------------------ Figure 1
def fig_coverage_by_regime():
    mr = load("multiregime_coverage.json")
    a = mr["by_horizon"]["36"]["by_alpha"]["0.1"]
    order = ["pre_gfc_control", "gfc", "post_gfc_calm",
             "covid_forbearance", "rate_shock"]
    labels = ["pre-GFC\n(control)", "GFC", "post-GFC\ncalm",
              "COVID\nforbearance", "rate\nshock"]
    default_cov = [a[r]["cov_default"] for r in order]
    marginal = [a[r]["marginal"] for r in order]

    x = range(len(order))
    w = 0.38
    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    b1 = ax.bar([i - w / 2 for i in x], marginal, w,
                label="marginal coverage", color=BLUE)
    b2 = ax.bar([i + w / 2 for i in x], default_cov, w,
                label="default-class coverage", color=VERM)
    ax.axhline(0.90, color=GREY, ls="--", lw=1.2, zorder=0)
    ax.text(len(order) - 0.5, 0.905, "nominal 0.90", color=GREY,
            ha="right", va="bottom", fontsize=9)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylabel("coverage")
    ax.set_ylim(0, 1.05)
    ax.set_title("Marginal coverage holds; default-class coverage collapses",
                 fontsize=11.5)
    for bars in (b1, b2):
        for bar in bars:
            ax.annotate(f"{bar.get_height():.2f}",
                        (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                        ha="center", va="bottom", fontsize=7.5)
    ax.legend(frameon=False, loc="lower left", ncol=2)
    fig.tight_layout()
    out = os.path.join(FIG, "coverage_by_regime.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


# ------------------------------------------------------------------ Figure 2
def fig_repair_curve():
    rf = load("repair_fairness.json")["repair"]
    n = [0, 2000, 10000, 40000]
    y1 = [rf["0.1"]["baseline_calm_calib"], rf["0.1"]["in_regime_2000"],
          rf["0.1"]["in_regime_10000"], rf["0.1"]["in_regime_40000"]]
    y2 = [rf["0.2"]["baseline_calm_calib"], rf["0.2"]["in_regime_2000"],
          rf["0.2"]["in_regime_10000"], rf["0.2"]["in_regime_40000"]]

    fig, ax = plt.subplots(figsize=(7.0, 4.3))
    ax.plot(n, y1, "-o", color=BLUE, label="alpha = 0.1 (nominal 0.90)")
    ax.plot(n, y2, "-s", color=ORANGE, label="alpha = 0.2 (nominal 0.80)")
    ax.axhline(0.90, color=BLUE, ls=":", lw=1.0, alpha=0.6)
    ax.axhline(0.80, color=ORANGE, ls=":", lw=1.0, alpha=0.6)
    ax.set_xlabel("number of in-regime (GFC-era) calibration labels")
    ax.set_ylabel("default-class coverage")
    ax.set_ylim(0.5, 0.98)
    ax.set_title("A few thousand in-regime labels restore default-class coverage",
                 fontsize=10.5)
    for xi, yi in zip(n, y1):
        ax.annotate(f"{yi:.2f}", (xi, yi), textcoords="offset points",
                    xytext=(0, 7), ha="center", fontsize=8, color=BLUE)
    for xi, yi in zip(n, y2):
        ax.annotate(f"{yi:.2f}", (xi, yi), textcoords="offset points",
                    xytext=(0, -13), ha="center", fontsize=8, color=ORANGE)
    ax.legend(frameon=False, loc="center right")
    fig.tight_layout()
    out = os.path.join(FIG, "repair_curve.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


# ------------------------------------------------------------------ Figure 3
def fig_fairness_spread():
    fr = load("repair_fairness.json")["fairness"]["0.1"]
    bands = ["0-660", "660-720", "720-760", "760-851"]
    pooled = [fr["pooled"][b] for b in bands]
    mondrian = [fr["mondrian"][b] for b in bands]

    x = range(len(bands))
    w = 0.38
    fig, ax = plt.subplots(figsize=(7.0, 4.3))
    b1 = ax.bar([i - w / 2 for i in x], pooled, w,
                label="pooled (single threshold)", color=GREY)
    b2 = ax.bar([i + w / 2 for i in x], mondrian, w,
                label="group-conditional (Mondrian)", color=GREEN)
    ax.axhline(0.90, color="#444444", ls="--", lw=1.2, zorder=0)
    ax.text(len(bands) - 0.5, 0.905, "nominal 0.90", color="#444444",
            ha="right", va="bottom", fontsize=9)
    ax.set_xticks(list(x))
    ax.set_xticklabels(bands)
    ax.set_xlabel("credit-score band")
    ax.set_ylabel("default-class coverage")
    ax.set_ylim(0, 1.08)
    ax.set_title("Group-conditional calibration equalises default-class coverage",
                 fontsize=11.5)
    for bars in (b1, b2):
        for bar in bars:
            ax.annotate(f"{bar.get_height():.2f}",
                        (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                        ha="center", va="bottom", fontsize=7.5)
    ax.text(0.02, 0.02,
            f"spread: pooled {fr['spread_pooled']:.2f}  →  "
            f"Mondrian {fr['spread_mondrian']:.2f}",
            transform=ax.transAxes, fontsize=9, color="#333333")
    ax.legend(frameon=False, loc="lower left", bbox_to_anchor=(0.0, 0.10))
    fig.tight_layout()
    out = os.path.join(FIG, "fairness_spread.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


if __name__ == "__main__":
    for f in (fig_coverage_by_regime, fig_repair_curve, fig_fairness_spread):
        print("wrote", f())
