#!/usr/bin/env python
"""UK-M2 CreditShift — publication figures from results/creditshift_gse.json.

Reproduces:
  Figure 1: default-class conformal coverage by model x regime (alpha=0.1)
  Figure 2: adaptation comparison at the GFC boundary (no-adapt / recal / conformal / both)
  Figure 3: the leaderboard (discrimination vs robustness plane)

Run: _shared-credit-data/.venv/bin/python code/04_figures.py
Aggregate visualisations only; no raw GSE rows are read or written.
"""
import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
PAPER = HERE.parent
RESULTS = PAPER / "results" / "creditshift_gse.json"
FIGDIR = PAPER / "figures"
FIGDIR.mkdir(exist_ok=True)

with open(RESULTS) as fh:
    R = json.load(fh)

# Colour-blind-safe (Okabe-Ito subset)
CB = {
    "logistic": "#0072B2",
    "gbm": "#009E73",
    "mlp": "#CC79A7",
    "xgboost": "#D55E00",
    "lightgbm": "#E69F00",
}
REGIMES = ["pre_gfc_control", "gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"]
REGIME_LAB = ["pre-GFC\ncontrol", "GFC", "post-GFC\ncalm", "COVID\n(forbearance)", "rate\nshock"]
MODEL_LAB = {"logistic": "logistic", "gbm": "gbm", "mlp": "mlp",
             "xgboost": "xgboost", "lightgbm": "lightgbm"}
plt.rcParams.update({"font.size": 11, "axes.titlesize": 12, "savefig.dpi": 300})

# ---------------------------------------------------------------- Figure 1
fig, ax = plt.subplots(figsize=(8.2, 4.6))
x = range(len(REGIMES))
for m in R["zoo"]:
    ys = [R["suite"][m][rg]["by_alpha"]["0.1"]["cov_default"] for rg in REGIMES]
    ax.plot(x, ys, marker="o", color=CB[m], label=MODEL_LAB[m], linewidth=1.8, markersize=6)
ax.axhline(0.90, ls="--", color="0.35", lw=1.2)
ax.text(len(REGIMES) - 1.02, 0.905, "nominal 0.90", ha="right", va="bottom", color="0.35", fontsize=9)
ax.axvspan(-0.35, 0.35, color="#009E73", alpha=0.08)
ax.text(0, 0.02, "source /\ncalib era", ha="center", va="bottom", color="#00795a", fontsize=8, transform=ax.get_xaxis_transform())
ax.set_xticks(list(x))
ax.set_xticklabels(REGIME_LAB)
ax.set_ylabel("default-class conformal coverage")
ax.set_ylim(0.0, 1.0)
ax.set_title("Default-class coverage decays in every out-of-time regime")
ax.legend(title="model", frameon=False, ncol=1, loc="center left", bbox_to_anchor=(1.01, 0.5))
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIGDIR / "Figure_1_default_coverage_decay.png", bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Figure 2
A = R["adaptation_gfc"]
strategies = [
    ("no_adaptation", "no adaptation\n(calm calib)"),
    ("platt_recal", "Platt recal\n(stale thr.)"),
    ("isotonic_recal", "isotonic recal\n(stale thr.)"),
    ("conformal_wrapper", "conformal\nwrapper"),
    ("isotonic_plus_conformal", "isotonic +\nconformal"),
]
fig, (axc, axe) = plt.subplots(1, 2, figsize=(11.0, 4.6), gridspec_kw={"width_ratios": [3, 1.4]})
xs = range(len(strategies))
w = 0.27
cov_d = [A[k]["cov_default"] for k, _ in strategies]
cov_n = [A[k]["cov_nondefault"] for k, _ in strategies]
cov_m = [A[k]["cc_marginal"] for k, _ in strategies]
axc.bar([i - w for i in xs], cov_d, w, label="default-class cov", color="#D55E00")
axc.bar(list(xs), cov_n, w, label="non-default cov", color="#0072B2")
axc.bar([i + w for i in xs], cov_m, w, label="marginal cov", color="#999999")
axc.axhline(0.90, ls="--", color="0.35", lw=1.2)
axc.text(len(strategies) - 0.55, 0.905, "nominal 0.90", ha="right", va="bottom", color="0.35", fontsize=9)
axc.set_xticks(list(xs))
axc.set_xticklabels([lab for _, lab in strategies], fontsize=9)
axc.set_ylabel("coverage")
axc.set_ylim(0, 1.05)
axc.set_title("Coverage at the GFC boundary (gbm)")
axc.legend(frameon=False, fontsize=9, loc="lower center")
axc.spines[["top", "right"]].set_visible(False)

ece = [A[k]["ece"] for k, _ in strategies]
axe.bar(list(xs), ece, 0.6, color="#009E73")
axe.set_xticks(list(xs))
axe.set_xticklabels(["no\nadapt", "Platt", "isotonic", "conformal", "iso+\nconf"], fontsize=8, rotation=0)
axe.set_ylabel("expected calibration error")
axe.set_title("Calibration (ECE)")
axe.spines[["top", "right"]].set_visible(False)
fig.suptitle("Calibration decay and coverage decay are distinct failures needing distinct repairs", y=1.02, fontsize=12)
fig.tight_layout()
fig.savefig(FIGDIR / "Figure_2_adaptation_gfc.png", bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Figure 3
fig, ax = plt.subplots(figsize=(7.6, 5.0))
for row in R["leaderboard"]:
    m = row["model"]
    x0 = row["mean_oot_auc"]
    y0 = row["mean_cov_default_decay"]
    ax.scatter(x0, y0, s=140, color=CB[m], edgecolor="white", linewidth=1.2, zorder=3)
    ax.annotate(m, (x0, y0), textcoords="offset points", xytext=(8, 6), fontsize=10, color=CB[m])
ax.set_xlabel("mean out-of-time AUC  (discrimination, higher better)")
ax.set_ylabel("mean default-class coverage decay\n(robustness, lower better)")
ax.invert_yaxis()
ax.set_title("CreditShift reference ranking: the discrimination-robustness plane")
ax.grid(True, ls=":", color="0.85", zorder=0)
ax.spines[["top", "right"]].set_visible(False)
ax.text(0.02, 0.98, "top-right corner = best\n(high discrimination, low decay)",
        transform=ax.transAxes, fontsize=8, color="0.4", va="top")
fig.tight_layout()
fig.savefig(FIGDIR / "Figure_3_leaderboard.png", bbox_inches="tight")
plt.close(fig)

print("wrote:")
for p in sorted(FIGDIR.glob("Figure_*_*.png")):
    print(" ", p.name)
