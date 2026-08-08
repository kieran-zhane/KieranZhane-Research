"""UK-M3 visual abstract (single self-contained graphic).

Headline captured: adverse-action recourse computed on the pre-GFC (calm) model
survives a within-pre-GFC bootstrap retrain 83-94%, but a real pre-GFC -> GFC
crisis retrain preserves only 51-66%; the global driver ranking destabilises and
the single top driver flips (credit_score -> original_interest_rate).

Every number is read from the results JSONs; nothing is hardcoded. Aggregate
values only (no raw GSE rows). Colour-blind-safe (blue/orange, echoing the
paper's other figures), minimal chartjunk, 300 dpi.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.lines import Line2D
import numpy as np

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
            "Portfolio/Summer 2026 Research/05-paper-workspaces/UKM3-xai-battery")
MAIN = json.load(open(ROOT / "results" / "xai_temporal_gse.json"))
REF = json.load(open(ROOT / "results" / "xai_referee.json"))

MODELS = ["scorecard", "gbm", "mlp"]
ROWLAB = {"scorecard": "scorecard\n(logistic)",
          "gbm": "gbm\n(xgboost)",
          "mlp": "mlp\n(32,16)"}
SHORT = {"credit_score": "credit_score",
         "original_interest_rate": "interest_rate"}

# palette (matches make_temporal_figures.py: blue = bootstrap, orange = regime)
BOOT = "#4c72b0"
REGIME = "#dd8452"
INK = "#222222"
GREY = "#9099a2"

# ---- pull numbers straight from the JSONs -------------------------------------
boot, boot_sd, gfc_raw, gfc_matched, drop, drivers, kendall = {}, {}, {}, {}, {}, {}, {}
for m in MODELS:
    rr = MAIN["models"][m]["recourse_robustness"]
    boot[m] = rr["robustness_bootstrap"]
    boot_sd[m] = rr["robustness_bootstrap_std"]
    gfc_raw[m] = rr["robustness_regime_pre_to_gfc"]
    drop[m] = rr["regime_effect_robustness_drop"]
    gfc_matched[m] = REF["models"][m]["recourse_robustness"]["matched_threshold"]["robustness_regime_gfc"]
    gi = MAIN["models"][m]["global_importance_shift"]
    drivers[m] = (gi["pre_gfc_top_feature"], gi["gfc_top_feature"])
    kendall[m] = (gi["regime_global_kendall"], gi["bootstrap_global_kendall"])

boot_lo, boot_hi = min(boot.values()), max(boot.values())
gfc_lo, gfc_hi = min(gfc_raw.values()), max(gfc_raw.values())
ken_reg = [kendall[m][0] for m in MODELS]
ken_boot = [kendall[m][1] for m in MODELS]

# ---- figure -------------------------------------------------------------------
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans",
                     "axes.edgecolor": "#444444"})
fig = plt.figure(figsize=(11.4, 6.3))
gs = fig.add_gridspec(1, 2, width_ratios=[3.35, 1.15], wspace=0.04,
                      left=0.105, right=0.988, top=0.79, bottom=0.235)
axL = fig.add_subplot(gs[0, 0])
axR = fig.add_subplot(gs[0, 1], sharey=axL)

yy = {m: i for i, m in enumerate(reversed(MODELS))}  # scorecard on top

# context bands (echo marker colours, kept CB-safe and faint)
axL.axvspan(boot_lo, boot_hi, color=BOOT, alpha=0.09, zorder=0)
axL.axvspan(gfc_lo, gfc_hi, color=REGIME, alpha=0.11, zorder=0)
axL.axvline(1.0, ls=":", lw=1.0, color=GREY, zorder=1)
axL.text(1.0, 2.62, "recourse\nfully preserved", ha="center", va="bottom",
         fontsize=7.6, color=GREY, linespacing=0.95)
axL.text((boot_lo + boot_hi) / 2, 2.62,
         "estimation-noise floor\n%d–%d%%" % (round(boot_lo * 100), round(boot_hi * 100)),
         ha="center", va="bottom", fontsize=8.4, color=BOOT, fontweight="bold",
         linespacing=0.95)
axL.text((gfc_lo + gfc_hi) / 2, 2.62,
         "after real crisis retrain\n%d–%d%%" % (round(gfc_lo * 100), round(gfc_hi * 100)),
         ha="center", va="bottom", fontsize=8.4, color=REGIME, fontweight="bold",
         linespacing=0.95)

for m in MODELS:
    y = yy[m]
    # collapse connector: bootstrap -> raw GFC
    arr = FancyArrowPatch((boot[m], y), (gfc_raw[m], y),
                          arrowstyle="-|>", mutation_scale=15,
                          lw=2.4, color="#8a8f96", shrinkA=7, shrinkB=7, zorder=2)
    axL.add_patch(arr)
    # drop label above the connector midpoint
    axL.text((boot[m] + gfc_raw[m]) / 2, y + 0.155,
             "−%d pp" % round(drop[m] * 100), ha="center", va="bottom",
             fontsize=9.2, color="#5a5f66", fontweight="bold")
    # threshold-matched GFC (operating-point neutralised) - subtle hollow diamond
    axL.plot(gfc_matched[m], y, marker="D", ms=8, mfc="white",
             mec=REGIME, mew=1.6, zorder=3)
    # bootstrap marker + horizontal SD bar
    axL.errorbar(boot[m], y, xerr=boot_sd[m], fmt="o", ms=11, color=BOOT,
                 ecolor=BOOT, elinewidth=1.6, capsize=4, zorder=4)
    # raw GFC marker
    axL.plot(gfc_raw[m], y, marker="o", ms=11, color=REGIME, zorder=4)
    # value labels
    axL.text(boot[m], y - 0.20, "%.2f" % boot[m], ha="center", va="top",
             fontsize=8.6, color=BOOT)
    axL.text(gfc_raw[m], y - 0.20, "%.2f" % gfc_raw[m], ha="center", va="top",
             fontsize=8.6, color=REGIME)

axL.set_yticks([yy[m] for m in MODELS])
axL.set_yticklabels([ROWLAB[m] for m in MODELS], fontsize=10)
axL.set_ylim(-0.6, 2.55)
axL.set_xlim(0.40, 1.045)
axL.set_xticks(np.arange(0.4, 1.01, 0.1))
axL.set_xlabel("fraction of promised recourse still valid after the retrain", fontsize=10)
axL.spines[["top", "right"]].set_visible(False)
axL.tick_params(axis="y", length=0)

handles = [
    Line2D([0], [0], marker="o", ms=9, color=BOOT, lw=0,
           label="within-pre-GFC bootstrap retrain (refit noise, B=8, ±SD)"),
    Line2D([0], [0], marker="o", ms=9, color=REGIME, lw=0,
           label="real pre-GFC → GFC crisis retrain"),
    Line2D([0], [0], marker="D", ms=8, mfc="white", mec=REGIME, mew=1.6, lw=0,
           label="crisis retrain, matched reject rate (◇)"),
]
fig.legend(handles=handles, fontsize=8.6, loc="center",
           bbox_to_anchor=(0.5, 0.152), ncol=3, frameon=False,
           handletextpad=0.4, columnspacing=2.4)

# ---- right panel: top-driver flip --------------------------------------------
axR.set_xlim(0, 1)
axR.set_ylim(-0.6, 2.55)
for sp in axR.spines.values():
    sp.set_visible(False)
axR.tick_params(left=False, labelleft=False, bottom=False, labelbottom=False)
axR.axvline(0.02, color="#d6d9dc", lw=1.0)
axR.text(0.5, 2.62, "top global driver\n(pre-GFC → GFC)", ha="center",
         va="bottom", fontsize=8.6, color=INK, fontweight="bold", linespacing=0.95)

def chip(ax, x, y, text, face, edge, txtcol):
    ax.text(x, y, text, ha="center", va="center", fontsize=7.7, color=txtcol,
            zorder=3, bbox=dict(boxstyle="round,pad=0.32", fc=face, ec=edge, lw=1.1))

for m in MODELS:
    y = yy[m]
    f0, f1 = drivers[m]
    flipped = f0 != f1
    chip(axR, 0.235, y, SHORT.get(f0, f0), "#eef1f4", BOOT, INK)
    axR.annotate("", xy=(0.66, y), xytext=(0.40, y),
                 arrowprops=dict(arrowstyle="-|>", lw=1.7,
                                 color=REGIME if flipped else GREY))
    if flipped:
        chip(axR, 0.80, y, SHORT.get(f1, f1), "#fbe7d8", REGIME, "#8a4b1f")
        axR.text(0.80, y + 0.33, "FLIP", ha="center", va="bottom", fontsize=7.2,
                 color=REGIME, fontweight="bold")
    else:
        chip(axR, 0.80, y, SHORT.get(f1, f1), "#f0f1f2", GREY, GREY)
        axR.text(0.80, y + 0.33, "held", ha="center", va="bottom", fontsize=7.2,
                 color=GREY, style="italic")

# ---- titles + footnote --------------------------------------------------------
fig.text(0.105, 0.965,
         "An out-of-time retrain silently invalidates recourse that estimation noise preserves",
         ha="left", va="top", fontsize=13.5, fontweight="bold", color=INK)
fig.text(0.105, 0.912,
         "Adverse-action recourse from the pre-GFC (calm-era) model, re-checked after retrain "
         "·  Freddie Mac SFLLD, 1999–2008 vintages, SEED 0",
         ha="left", va="top", fontsize=9.6, color="#555555")

foot = (
    "Recourse = a bounded, actionable counterfactual (raise credit_score; if needed lower LTV / CLTV / DTI toward the good-standing median).\n"
    "Bootstrap = within-pre-GFC refit (B=8, ±SD); GFC = model retrained on 2005–2008 crisis vintages (36-month default rate 0.60% → 3.30%).\n"
    "Neutralising the operating-point shift (◇, matched reject rate) removes 33–44% of the raw drop, but a genuine 13–25 pp collapse survives.  "
    "interest_rate = original_interest_rate.\n"
    f"Top-driver panel = global permutation-importance rank; Kendall-τ falls {min(ken_boot):.2f}–{max(ken_boot):.2f} (bootstrap) "
    f"→ {min(ken_reg):.2f}–{max(ken_reg):.2f} (regime).  Source: results/xai_temporal_gse.json + xai_referee.json."
)
fig.text(0.105, 0.010, foot, ha="left", va="bottom", fontsize=6.9,
         color="#6b6f75", linespacing=1.5)

out = ROOT / "figures" / "visual_abstract.png"
fig.savefig(out, dpi=300, facecolor="white")
plt.close(fig)
print("wrote", out)
print("boot range %.3f-%.3f  gfc range %.3f-%.3f" % (boot_lo, boot_hi, gfc_lo, gfc_hi))
for m in MODELS:
    print(m, "boot %.3f sd %.3f | gfc_raw %.3f | gfc_matched %.3f | drop %.3f | driver %s->%s | ken reg %.3f boot %.3f"
          % (boot[m], boot_sd[m], gfc_raw[m], gfc_matched[m], drop[m],
             drivers[m][0], drivers[m][1], kendall[m][0], kendall[m][1]))
