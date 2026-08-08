#!/usr/bin/env python3
"""05_visual_abstract.py -- regenerate figures/visual_abstract.png from the
results JSON.

Added at the v2 repair: the previous visual abstract had no generator script
in the repository and carried withdrawn wording baked into its pixels
("collapses across every regime, for every model"; "four crisis boundaries";
the universal monitor claim). This script rebuilds the same two-panel layout
from results/creditshift_gse.json with the repaired language: universality is
stated over out-of-time cells, not attributed to boundaries (attacks/V2-RUN.md
A1), and the monitor claim carries its one-cell exception (A4).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
WS = HERE.parent
R = json.loads((WS / "results" / "creditshift_gse.json").read_text())
FIGDIR = WS / "figures"

plt.rcParams.update({"font.size": 11, "savefig.dpi": 300})

REGIMES = ["pre_gfc_control", "gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"]
XLAB = ["Pre-GFC\ncontrol", "GFC", "Post-GFC\ncalm", "COVID\nforbearance", "Rate\nshock"]
MODELS = ["logistic", "gbm", "mlp", "xgboost", "lightgbm"]

defc = np.array([[R["suite"][m][r]["by_alpha"]["0.1"]["cov_default"] for r in REGIMES]
                 for m in MODELS])
marg = np.array([[R["suite"][m][r]["by_alpha"]["0.1"]["cc_marginal"] for r in REGIMES]
                 for m in MODELS])

fig, (ax, axr) = plt.subplots(1, 2, figsize=(20, 8), width_ratios=[1.05, 1.0])
fig.subplots_adjust(top=0.74, bottom=0.14, left=0.05, right=0.985, wspace=0.22)

x = np.arange(len(REGIMES))
ax.axhline(0.9, ls="--", c="0.4", lw=1.2)
ax.text(4.42, 0.878, "nominal 0.90", ha="right", va="top",
        color="0.35", fontsize=10)
ax.axvspan(-0.45, 0.45, color="0.92", zorder=0)
ax.text(0, 0.02, "trained /\ncalibrated\nhere", ha="center", va="bottom",
        color="0.4", fontsize=9, transform=ax.get_xaxis_transform())
for row in defc:
    ax.plot(x, row, c="#d55e00", alpha=0.25, lw=1.0)
ax.fill_between(x, defc.min(0), defc.max(0), color="#d55e00", alpha=0.12)
dm = defc.mean(0)
mm = marg.mean(0)
ax.plot(x, dm, "-o", c="#d55e00", lw=3, ms=7, label="default-class (mean of 5 models)")
ax.plot(x, mm, "-s", c="#0072b2", lw=3, ms=7, label="marginal of the same sets (mean)")
for xi, v in zip(x, dm):
    ax.annotate(f"{v:.2f}", (xi, v), textcoords="offset points", xytext=(0, -16),
                ha="center", color="#d55e00", fontsize=10, fontweight="bold")
for xi, v in zip(x, mm):
    ax.annotate(f"{v:.2f}", (xi, v), textcoords="offset points", xytext=(0, 9),
                ha="center", color="#0072b2", fontsize=10, fontweight="bold")
ax.set_axisbelow(True)
ax.text(2.6, 0.62, "Default-class coverage  (decays)", color="#d55e00",
        fontsize=13, fontweight="bold", ha="center")
ax.text(2.35, 0.905, "Marginal coverage  (rises: sets go uninformative)",
        color="#0072b2", fontsize=12, fontweight="bold", ha="center", va="bottom")
ax.set_xticks(x, XLAB)
ax.set_ylim(0, 1.06)
ax.set_ylabel("Conformal coverage  (alpha = 0.1)")
ax.legend(frameon=False, loc="lower right", fontsize=10)
ax.set_title("Default-class coverage decays in every out-of-time regime, for every\n"
             "model, while the marginal coverage of the same sets rises",
             loc="left", fontsize=14)

A = R["adaptation_gfc"]
strat = [("no_adaptation", "no adaptation", "#555555", "o"),
         ("platt_recal", "Platt recal (stale threshold)", "#e69f00", "^"),
         ("isotonic_recal", "isotonic recal (stale threshold)", "#e69f00", "s"),
         ("conformal_wrapper", "conformal wrapper only", "#0072b2", "D"),
         ("isotonic_plus_conformal", "isotonic + conformal", "#009e73", "*")]
axr.axhspan(0.85, 0.95, color="#009e73", alpha=0.10)
axr.text(0.0305, 0.945, "coverage nominal band", color="#00795a", fontsize=11,
         ha="right", fontweight="bold")
axr.axhline(0.90, ls="-.", c="0.5", lw=1)
for key, lab, col, mk in strat:
    e, c = A[key]["ece"], A[key]["cov_default"]
    axr.scatter(e, min(c, 1.0), c=col, marker=mk, s=260 if mk == "*" else 140,
                zorder=3, edgecolor="white")
axr.annotate("Platt recal: default-only sets,\nmarginal cov 0.03",
             (A["platt_recal"]["ece"], 1.0), xytext=(0.004, 1.0),
             color="#9a6a00", fontsize=10, va="center",
             arrowprops=dict(arrowstyle="-", color="#9a6a00"))
axr.annotate("isotonic recal: over-covers,\nnon-default cov 0.43",
             (A["isotonic_recal"]["ece"], A["isotonic_recal"]["cov_default"]),
             xytext=(0.004, 0.965), color="#9a6a00", fontsize=10, va="center",
             arrowprops=dict(arrowstyle="-", color="#9a6a00"))
axr.annotate("isotonic + conformal\ncov 0.91, ECE 0.002\n= repairs BOTH",
             (A["isotonic_plus_conformal"]["ece"],
              A["isotonic_plus_conformal"]["cov_default"]),
             xytext=(0.0045, 0.895), color="#00795a", fontsize=11,
             fontweight="bold", va="top")
axr.annotate("conformal only\ncov 0.89, ECE 0.028",
             (A["conformal_wrapper"]["ece"], A["conformal_wrapper"]["cov_default"]),
             xytext=(0.0235, 0.905), color="#0072b2", fontsize=10)
axr.annotate("no adaptation\ncov 0.75, ECE 0.028",
             (A["no_adaptation"]["ece"], A["no_adaptation"]["cov_default"]),
             xytext=(0.0225, 0.762), color="0.35", fontsize=10)
axr.text(0.0015, 0.712, "calibration\nrepaired", color="#0072b2", fontsize=11,
         fontweight="bold", ha="center")
axr.axvspan(-0.0005, 0.006, color="#0072b2", alpha=0.08)
axr.set_xlim(-0.001, 0.0325)
axr.set_ylim(0.70, 1.02)
axr.set_xlabel("Expected calibration error (ECE)   <- better")
axr.set_ylabel("Default-class coverage")
axr.set_title("Calibration decay and coverage decay are distinct failures\n"
              "needing distinct repairs  (GFC boundary, gbm)", loc="left",
              fontsize=14)

fig.suptitle("CreditShift (UK-M2): a released multi-crisis GSE default benchmark",
             x=0.05, y=0.975, ha="left", fontsize=19, fontweight="bold")
fig.text(0.05, 0.905,
         "One benchmark, five models, four out-of-time regimes. Default-class coverage "
         "decays in every computed cell (a within-calm placebo shows ordinary out-of-time\n"
         "displacement, not the boundary itself, accounts for the smallest loss); marginal "
         "coverage or AUC would reassure a monitor in all but one of the eighty computed "
         "cells.",
         fontsize=12, color="0.3", va="top")
fig.text(0.05, 0.02,
         "Real Freddie Mac SFLLD; train on the pre-GFC calm block (1999-2004), evaluate "
         "out-of-time; per-class LAC conformal, alpha = 0.1; SEED = 0.  "
         "All values: results/creditshift_gse.json.",
         fontsize=10, color="0.4")

out = FIGDIR / "visual_abstract.png"
fig.savefig(out, bbox_inches="tight")
print(f"wrote {out}")
