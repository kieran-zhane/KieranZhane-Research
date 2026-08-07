"""Rebuild figures/visual_abstract.png for the reframed UK-M1.

The previous raster carried the withdrawn range and the regime-boundary framing
in pixels (gate blind spot: text baked into a PNG), so it is regenerated here
from the results JSONs with the reframed wording. Aggregate visualisation only;
no loan-level rows. Okabe-Ito palette, ~300 dpi.

Sources: results/multiregime_coverage.json (36m regime cells, alpha 0.1),
results/referee_response.json (GFC default-class repair),
results/placebo_within_regime.json (within-regime placebo, 36m arm).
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

BLUE = "#0072B2"
VERM = "#D55E00"
GREEN = "#009E73"
GREY = "#666666"

plt.rcParams.update({"font.family": "serif", "font.size": 12,
                     "axes.spines.top": False, "axes.spines.right": False})


def load(name):
    with open(os.path.join(RES, name)) as f:
        return json.load(f)


def main():
    mr = load("multiregime_coverage.json")
    rr = load("referee_response.json")
    pl = load("placebo_within_regime.json")

    order = ["pre_gfc_control", "gfc", "post_gfc_calm", "covid_forbearance",
             "rate_shock"]
    labels = ["In-regime\n(pre-GFC calm)", "GFC\ncrisis", "Post-GFC\ncalm",
              "COVID\n(forbearance)", "Rate\nshock"]
    by = mr["by_horizon"]["36"]["by_alpha"]["0.1"]

    def cell(reg):
        c = by[reg]
        return float(c["marginal"]), float(c["cov_default"])

    marginal, default = [], []
    for reg in order:
        m, d = cell(reg)
        marginal.append(m)
        default.append(d)

    w = rr["mechanism_weighted_vs_split"]["0.1"]
    weighted, inregime = w["weighted_defcov"], w["inregime_defcov"]

    p36 = pl["arms"]["36"]
    t_pl = p36["T"]["0.1"]["T_placebo_pp"]
    auc_c = p36["cells"]["pre_control"]["auc"]
    auc_p = p36["cells"]["placebo_vintage_oot"]["auc"]

    fig, ax = plt.subplots(figsize=(12.0, 6.6))
    x = range(len(order))
    ax.axhline(0.90, color=GREY, ls="--", lw=1.2)
    ax.text(0.62, 0.868, "nominal 90% coverage", color=GREY, fontsize=10,
            ha="left")
    ax.plot(x, marginal, "-o", color=BLUE, lw=2.2, ms=8,
            label="Marginal coverage (all loans)")
    ax.plot(x, default, "-s", color=VERM, lw=2.2, ms=8,
            label="Default-class coverage (label-conditional)")
    ax.plot([1.12], [weighted], "D", color=GREEN, ms=9)
    ax.plot([1.12], [inregime], "^", color=GREEN, ms=9)
    ax.annotate("reweight defaulters {:.2f}\nin-regime recalibrate {:.2f}"
                .format(weighted, inregime), (1.16, weighted),
                textcoords="offset points", xytext=(8, 2), color=GREEN,
                fontsize=10.5)
    for i, (xi, yi) in enumerate(zip(x, marginal)):
        dy = -18 if i == 0 else 9
        ax.annotate(f"{yi:.2f}", (xi, yi), textcoords="offset points",
                    xytext=(0, dy), ha="center", color=BLUE, fontsize=10.5)
    for i, (xi, yi) in enumerate(zip(x, default)):
        dy = 10 if i == 0 else -16
        ax.annotate(f"{yi:.2f}", (xi, yi), textcoords="offset points",
                    xytext=(0, dy), ha="center", color=VERM, fontsize=10.5)
    ax.text(2.55, 1.005,
            "Marginal coverage holds, even over-covers:\n"
            "carried by the easy non-default majority",
            color=BLUE, fontsize=10.5, va="top")
    ax.text(0.06, 0.545,
            "Default-class coverage falls below nominal in every\n"
            "out-of-time cell of the derived specification space;\n"
            "a within-regime placebo (2-3 vintage-years, no\n"
            "boundary) already falls {:.1f} pp with AUC flat\n"
            "({:.2f} vs {:.2f}): displacement drives the decay,\n"
            "regime shifts deepen it".format(t_pl, auc_c, auc_p),
            color=VERM, fontsize=10.5, va="top")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylim(0.30, 1.04)
    ax.set_ylabel("Conformal coverage  (P[true label in prediction set])")
    ax.set_xlabel("Test cohort  (out-of-time; calibrated once on pre-GFC calm "
                  "vintages)")
    ax.set_title("Marginal coverage stays high while default-class coverage "
                 "collapses out of time", fontsize=15, fontweight="bold",
                 loc="left", pad=14)
    ax.legend(frameon=False, loc="lower right")
    fig.text(0.01, 0.01,
             "Source: results/multiregime_coverage.json (36m, alpha=0.1), "
             "results/referee_response.json (GFC repair), "
             "results/placebo_within_regime.json (placebo). SEED=0. "
             "Nominal coverage 90%.", fontsize=9, color=GREY)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    out = os.path.join(FIG, "visual_abstract.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("wrote", out)


if __name__ == "__main__":
    main()
