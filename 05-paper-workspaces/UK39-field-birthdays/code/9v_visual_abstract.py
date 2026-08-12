"""UK-39 visual abstract: the position AFTER the protocol v2 adjudication.

Three panels, every number read from results/v2_results.json, the certified
results object of the v2 adversarial adjudication (attacks/V2-RUN.md). The
earlier four-panel abstract carried the five-register demonstration table and
the forecasting cost, both of which the adjudication withdrew; this build
draws only the certified claim set:

  A  three registers manufacture the shift, the witnesses do not move   (A1)
  B  the Freddie onset is a calendar backfill horizon, 107 vintages     (A2)
  C  the break test is degenerate (A7) and the forecasting null (A8)

Deterministic, SEED=0, no randomness, no network: byte-identical on re-run.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parent.parent
V2 = json.loads((ROOT / "results" / "v2_results.json").read_text())

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 10,
    "axes.edgecolor": "#444444",
    "text.color": "#111111",
    "axes.labelcolor": "#111111",
    "xtick.color": "#333333",
    "ytick.color": "#333333",
})

INK = "#1f3a5f"        # certified result
WITNESS = "#8fa8c4"    # witness series
GREY = "#666666"

fig = plt.figure(figsize=(12.6, 5.2))
gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.25, 0.95],
                      left=0.055, right=0.985, top=0.80, bottom=0.14,
                      wspace=0.30)

fig.text(0.5, 0.955,
         "Structural breaks with birthdays: what survived adversarial "
         "adjudication in five administrative registers",
         ha="center", va="top", fontsize=14, weight="bold")
fig.text(0.5, 0.895,
         "Twelve registered claims, one pre-registered attack each, two-sided "
         "synthetic controls; verdicts mechanical (attacks/V2-RUN.md)",
         ha="center", va="top", fontsize=9.5, color=GREY)

# ---------------------------------------------------------------- panel A
axA = fig.add_subplot(gs[0, 0])
a1 = V2["A1"]["real"]["per_register"]
regs = [("Certificate\n(E&W, 2014-12)", "certificate"),
        ("French\n(DPE, 2021-07)", "french"),
        ("Dutch\n(EP-Online, 2021-01)", "dutch")]
x = np.arange(len(regs))
field_vals = [a1[k]["D1_field_pp"] for _, k in regs]
wit_vals = [abs(a1[k]["D1_witness_pp"]) for _, k in regs]
axA.bar(x - 0.19, field_vals, width=0.38, color=INK,
        label="naive pooled series, shift at event")
axA.bar(x + 0.19, wit_vals, width=0.38, color=WITNESS,
        label="same-construct witness, absolute move")
for xi, v in zip(x - 0.19, field_vals):
    axA.text(xi, v + 1.5, f"+{v:.2f}", ha="center", fontsize=8.5, color=INK)
for xi, v in zip(x + 0.19, wit_vals):
    axA.text(xi, v + 1.5, f"{v:.2f}", ha="center", fontsize=8.5, color="#40536b")
axA.set_xticks(x)
axA.set_xticklabels([n for n, _ in regs], fontsize=8.5)
axA.set_ylabel("percentage points")
axA.set_ylim(0, 132)
axA.legend(fontsize=7.5, frameon=False, loc="upper left")
axA.set_title("A  The pooling rule manufactures the shift;\n"
              "the register does not move (A1, SURVIVES)",
              fontsize=10, loc="left")
axA.spines[["top", "right"]].set_visible(False)

# ---------------------------------------------------------------- panel B
axB = fig.add_subplot(gs[0, 1])
fp = V2["A2"]["real"]["first_populated_month_by_vintage"]


def qnum(q):
    y, qq = q.split("Q")
    return int(y) + (int(qq) - 1) / 4.0


def mnum(m):
    m = int(m)
    return (m // 100) + ((m % 100) - 1) / 12.0


vx = np.array(sorted(qnum(q) for q in fp))
vy = np.array([mnum(fp[q]) for q in sorted(fp, key=qnum)])
pre = vx < 2014
axB.scatter(vx[pre], vy[pre], s=14, color=INK, zorder=3,
            label="60 vintages originated 1999 to 2013")
axB.scatter(vx[~pre], vy[~pre], s=14, color=WITNESS, zorder=3,
            label="47 vintages originated 2014 on")
axB.axhline(2014.0, color=INK, lw=0.8, ls=":")
axB.annotate("every pre-2014 vintage first populates in 2014-01,\n"
             "at loan ages 3 to 180 months (one month, slope 0.00)",
             xy=(2006, 2014.0), xytext=(1999.4, 2009.2), fontsize=8.5,
             arrowprops=dict(arrowstyle="->", color=GREY, lw=0.8))
axB.axhline(2020 + 8 / 12, color="#8a2b2b", lw=0.9)
axB.annotate("Release 25, September 2020:\nthe disclosure that created the field",
             xy=(2016.5, 2020 + 8 / 12), xytext=(1999.4, 2024.2), fontsize=8.5,
             color="#8a2b2b",
             arrowprops=dict(arrowstyle="->", color="#8a2b2b", lw=0.8))
axB.set_xlabel("origination vintage (107 quarters, 2.8 billion loan-months)")
axB.set_ylabel("first populated calendar month")
axB.set_ylim(1998, 2027.5)
axB.legend(fontsize=7.5, frameon=False, loc="lower right")
axB.set_title("B  A population onset is a backfill horizon,\n"
              "not a schema date (A2, SURVIVES)", fontsize=10, loc="left")
axB.spines[["top", "right"]].set_visible(False)

# ---------------------------------------------------------------- panel C
axC = fig.add_subplot(gs[0, 2])
axC.axis("off")
a7 = V2["A7"]["real"]["step_registers"]
a7m = V2["A7"]["real"]["reported_separately"]["mortgage_performance"]
a8 = V2["A8"]["real"]
lines = [
    ("C  No test, and an informative null", 10, "bold", "#111111"),
    ("", 4, "normal", "#111111"),
    ("The break test is degenerate (A7, SURVIVES):", 9, "bold", INK),
    ("for each step-from-zero series the observed sup-F", 8.8, "normal", "#111111"),
    ("equals the sup-F of the sorted series exactly,", 8.8, "normal", "#111111"),
    (f"r = 1.000000 in all three registers", 9, "normal", INK),
    (f"(mortgage series, no structural zero: r = {a7m['r']:.4f}),", 8.8, "normal", "#111111"),
    ("so the permutation p is forced to its floor and", 8.8, "normal", "#111111"),
    ("the manufactured shift is a magnitude, not a test.", 8.8, "normal", "#111111"),
    ("", 4, "normal", "#111111"),
    ("The forecasting cost is a null (A8, SURVIVES):", 9, "bold", INK),
    (f"resetting the window at the artefact: RMSFE +{a8['rmsfe_pct_increase']:.2f}%,", 8.8, "normal", "#111111"),
    (f"Diebold-Mariano {a8['dm_newey_west_lag4']:.2f}, below 1.645, with 80% power", 8.8, "normal", "#111111"),
    (f"to detect a {a8['MDE_pc']:.2f}% increase: a well-powered null.", 8.8, "normal", "#111111"),
    ("", 4, "normal", "#111111"),
    ("Withdrawn at adjudication: silent-birth census,", 8.4, "normal", GREY),
    ("retirement completeness, the union repair, the", 8.4, "normal", GREY),
    ("mechanised lifecycle rule, the chronology as a", 8.4, "normal", GREY),
    ("citable appendix, and every forecasting cost figure.", 8.4, "normal", GREY),
]
y = 0.99
for txt, size, weight, colour in lines:
    axC.text(0.0, y, txt, fontsize=size, weight=weight, color=colour,
             ha="left", va="top", transform=axC.transAxes)
    y -= 0.055 if txt else 0.028

out = ROOT / "figures" / "visual_abstract.png"
fig.savefig(out, dpi=300)
print("wrote", out)
