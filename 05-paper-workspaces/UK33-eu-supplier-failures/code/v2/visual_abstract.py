"""UK-33 visual abstract. Deterministic; reads only frozen project artefacts.

Three panels: the registry with its measured recall; the denominator against
the exposure as an ordering force; the distribution of the association across
all 368 admissible harmonised specifications against the exact-inference
threshold. Output: figures/visual_abstract.png.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "figures" / "visual_abstract.png"
OUT.parent.mkdir(exist_ok=True)

res = json.loads((ROOT / "results" / "v2_results.json").read_text())
cells = res["attacks"]["A3"]["result"]["cells"]
taus = [c["tau"] for c in cells if c.get("tau") is not None]

INK = "#1a1a1a"
GREY = "#9a9a9a"
ACC = "#2f5d8a"
RED = "#a03830"

fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.4))
fig.subplots_adjust(left=0.06, right=0.985, top=0.80, bottom=0.14, wspace=0.30)
fig.suptitle("Europe's 2021-22 retail supplier failures: a harmonised registry "
             "with measured recall, and what six regimes cannot certify",
             fontsize=12.5, y=0.965, color=INK)

# --- panel A: the registry and its recall -----------------------------------
ax = axes[0]
jur = ["ES", "GB", "NL", "CZ", "DE", "BE-VL", "FR"]
n = [69, 56, 28, 21, 13, 3, 1]
bars = ax.barh(range(len(jur)), n, color=[GREY if j != "DE" else "#c4c4c4"
                                          for j in jur], edgecolor=INK,
               linewidth=0.6, height=0.62)
ax.set_yticks(range(len(jur)), jur, fontsize=9)
ax.invert_yaxis()
for i, v in enumerate(n):
    ax.text(v + 1.2, i, str(v), va="center", fontsize=8.5, color=INK)
ax.set_xlim(0, 84)
ax.set_xlabel("registry events (191 total, 178 dated)", fontsize=9)
ax.set_title("The artefact: 191 events, 7 jurisdictions,\n"
             "10 date-semantics conventions, graded provenance", fontsize=10,
             color=INK)
ax.text(0.98, 0.04,
        "name-level recall vs the EC tally:\n9 of 15 = 0.60 pooled\n"
        "(missing suppliers named in the paper)",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=8.5,
        color=RED,
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=RED, lw=0.8))
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# --- panel B: what orders per-supplier incidence ----------------------------
ax = axes[1]
labels = ["supplier-population\ndenominator", "rigidity\nexposure"]
vals = [0.6000, 0.0667]
ax.bar([0, 1], vals, color=[ACC, GREY], width=0.55, edgecolor=INK,
       linewidth=0.6)
ax.set_xticks([0, 1], labels, fontsize=9)
for i, v in enumerate(vals):
    ax.text(i, v + 0.015, f"|tau-b| = {v:.2f}", ha="center", fontsize=9,
            color=INK)
ax.set_ylim(0, 0.80)
ax.set_ylabel("|Kendall tau-b| against log incidence", fontsize=9)
ax.set_title("The denominator orders the six regimes;\n"
             "the exposure barely does (variance share 0.68 vs 0.32)",
             fontsize=10, color=INK)
ax.text(0.5, 0.62, "supplier populations span 19 to 1,411:\n"
                   "an object of registry law, not market risk",
        transform=ax.transAxes, ha="center", fontsize=8.5, color=INK)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# --- panel C: the detectability bound ---------------------------------------
ax = axes[2]
ax.hist(taus, bins=24, color=GREY, edgecolor=INK, linewidth=0.5)
ax.set_xlim(-0.55, 0.88)
ax.axvline(0.600, color=RED, lw=1.6)
ax.text(0.615, ax.get_ylim()[1] * 0.97,
        "tau = 0.600 needed\nfor exact p <= 0.05\nat six labels", fontsize=8.5,
        color=RED, va="top", ha="left")
ax.axvline(0.5774, color=ACC, lw=1.2, ls="--")
ax.text(0.555, ax.get_ylim()[1] * 0.58, "max 0.5774\n(five regimes at zero)",
        fontsize=8, color=ACC, ha="right")
ax.axvline(0.4667, color=INK, lw=1.0, ls=":")
ax.text(0.45, ax.get_ylim()[1] * 0.33, "max 0.4667 on the 8\nnon-degenerate cells",
        fontsize=8, color=INK, ha="right")
ax.set_xlabel("Kendall tau-b, all 368 admissible specifications", fontsize=9)
ax.set_ylabel("cells", fontsize=9)
ax.set_title("No admissible specification reaches the\nthreshold; "
             "the sign splits 50.5 vs 49.5 per cent", fontsize=10, color=INK)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

fig.savefig(OUT, dpi=200)
print("written:", OUT)
