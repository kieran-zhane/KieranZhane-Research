"""Generate UK-M3 temporal-arm figures from results/xai_temporal_gse.json.

Aggregate visualisations only (no raw GSE rows). Colour-blind-safe (blue/orange),
minimal chartjunk, ~300 dpi PNG. British spelling in captions handled in manuscript.

Figure 2: recourse robustness across the real GFC regime retrain vs the within-pre-GFC
          bootstrap-retrain baseline, by model (the wedge).
Figure 3: per-instance top-3 adverse-action reason overlap, regime retrain vs bootstrap
          baseline, by model and attribution method.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RESULTS = ROOT / "results" / "xai_temporal_gse.json"
FIGDIR = ROOT / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

BOOT = "#4c72b0"    # blue  — within-pre-GFC bootstrap baseline (estimation variance)
REGIME = "#dd8452"  # orange — real pre-GFC -> GFC regime retrain
plt.rcParams.update({"font.size": 11})

with open(RESULTS) as fh:
    R = json.load(fh)

MODELS = ["scorecard", "gbm", "mlp"]
LABELS = {"scorecard": "scorecard\n(logistic)", "gbm": "gbm\n(xgboost)", "mlp": "mlp\n(32,16)"}


def fig_recourse():
    boot = [R["models"][m]["recourse_robustness"]["robustness_bootstrap"] for m in MODELS]
    boot_sd = [R["models"][m]["recourse_robustness"]["robustness_bootstrap_std"] for m in MODELS]
    regime = [R["models"][m]["recourse_robustness"]["robustness_regime_pre_to_gfc"] for m in MODELS]

    x = np.arange(len(MODELS))
    w = 0.38
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    ax.bar(x - w / 2, boot, w, yerr=boot_sd, capsize=4, color=BOOT,
           label="within-pre-GFC bootstrap retrain (estimation variance, B=8)")
    ax.bar(x + w / 2, regime, w, color=REGIME,
           label="real pre-GFC → GFC regime retrain")
    for xi, (b, sd, r) in enumerate(zip(boot, boot_sd, regime)):
        ax.text(xi - w / 2, b + sd + 0.02, f"{b:.2f}", ha="center", va="bottom", fontsize=9)
        ax.text(xi + w / 2, r + 0.02, f"{r:.2f}", ha="center", va="bottom", fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels([LABELS[m] for m in MODELS])
    ax.set_ylabel("fraction of valid recourses still approved after retrain")
    ax.set_ylim(0, 1.02)
    ax.axhline(1.0, ls=":", c="grey", lw=0.8)
    ax.set_title("Recourse robustness: an out-of-time crisis-block retrain breaks\n"
                 "recourse that estimation noise preserves", fontsize=11)
    ax.legend(fontsize=8.5, loc="lower right", framealpha=0.9)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    out = FIGDIR / "Figure_1_recourse_robustness_regime.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("wrote", out)


def fig_overlap():
    methods = ["shap", "gradient", "occlusion"]
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 4.3), sharey=True)
    x = np.arange(len(methods))
    w = 0.38
    for ax, m in zip(axes, MODELS):
        k3 = R["models"][m]["explanation_stability"]["k3"]
        boot = [k3["bootstrap_baseline"][meth]["rank_overlap@k"] for meth in methods]
        boot_sd = [k3["bootstrap_baseline"][meth]["rank_overlap@k_std"] for meth in methods]
        regime = [k3["regime_pre_to_gfc"][meth]["rank_overlap@k"] for meth in methods]
        ax.bar(x - w / 2, boot, w, yerr=boot_sd, capsize=3, color=BOOT,
               label="bootstrap baseline")
        ax.bar(x + w / 2, regime, w, color=REGIME, label="regime retrain")
        ax.set_xticks(x)
        ax.set_xticklabels(methods, fontsize=9.5)
        ax.set_title(LABELS[m].replace("\n", " "), fontsize=10.5)
        ax.set_ylim(0, 1.0)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("top-3 adverse-action reason overlap")
    axes[-1].legend(fontsize=8.5, loc="lower right", framealpha=0.9)
    fig.suptitle("Explanation stability: the real regime retrain destabilises top-3 reasons "
                 "beyond bootstrap noise\n(clearest for the linear scorecard; gbm/mlp "
                 "per-instance reasons already noisy under a mere refit)", fontsize=10.5)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    out = FIGDIR / "Figure_2_explanation_overlap_regime.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("wrote", out)


if __name__ == "__main__":
    fig_recourse()
    fig_overlap()
