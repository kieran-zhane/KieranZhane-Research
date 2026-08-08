"""UK-M4 visual abstract: the four constraints and the one positive result.

Four panels, each a single verified fact from results/reframe_tables.json and
results/calibration_by_regime.json:
  A  field availability      the assistance trigger is absent before 2014
  B  degenerate support      calm/GFC forbearance spells in the panel are all exactly 1 month
  C  estimator dependence    on the credit-event transition the three families
                             span chance to useful AUC on identical rows (the
                             earlier "no ranking power" reading is withdrawn)
  D  the positive result     current->early-delinquency is stable across regimes
Deterministic; no styling beyond matplotlib defaults plus a house grey/black palette.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

RES = Path(__file__).resolve().parent.parent / "results"
FIG = Path(__file__).resolve().parent.parent / "figures"
FIG.mkdir(exist_ok=True)
rf = json.loads((RES / "reframe_tables.json").read_text())
cal = json.loads((RES / "calibration_by_regime.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK})
fig, ax = plt.subplots(2, 2, figsize=(11, 7.2))
fig.suptitle("What the public mortgage panel can and cannot support",
             fontsize=13, y=0.985)

# ---- A: field availability --------------------------------------------------
a = ax[0, 0]
t1 = rf["t1_trigger_by_year"]
yrs = sorted(int(y) for y in t1)
mod = [t1[str(y)]["modification"] for y in yrs]
ast = [t1[str(y)]["assistance"] for y in yrs]
dfr = [t1[str(y)]["deferral"] for y in yrs]
a.bar(yrs, mod, color=MID, label="modification flag")
a.bar(yrs, ast, bottom=mod, color=ACC, label="borrower assistance")
a.bar(yrs, dfr, bottom=np.array(mod) + np.array(ast), color=LITE, label="payment deferral")
a.axvline(2013.5, color=INK, ls="--", lw=1)
a.text(2013.0, a.get_ylim()[1] * 0.55, "no assistance or deferral\nfield before 2014",
       ha="right", va="center", fontsize=8, color=ACC)
a.set_title("A. The defining fields do not exist for most of the window", fontsize=10, loc="left")
a.set_ylabel("forbearance loan-months")
a.legend(frameon=False, fontsize=7.5, loc="upper left")

# ---- B: degenerate support --------------------------------------------------
b = ax[0, 1]
labs, share1, mx = [], [], []
for rg, lab in (("calm_control", "calm"), ("gfc", "crisis"), ("post_gfc", "post-crisis"),
                ("covid", "pandemic"), ("rate_shock", "rate shock")):
    k = f"3|{rg}"
    if k in rf["t2_sojourn"]:
        labs.append(lab)
        share1.append(rf["t2_sojourn"][k]["share_dur_1"])
        mx.append(rf["t2_sojourn"][k]["max"])
xs = np.arange(len(labs))
bars = b.bar(xs, share1, color=[ACC if s == 1.0 else MID for s in share1])
for x, s, m in zip(xs, share1, mx):
    b.text(x, s + 0.02, f"max {m}mo", ha="center", fontsize=7.5)
b.set_xticks(xs); b.set_xticklabels(labs)
b.set_ylim(0, 1.18)
b.set_ylabel("share of spells lasting exactly 1 month")
b.set_title("B. The calibration era has no duration variation", fontsize=10, loc="left")

# ---- C: estimator-dependent discrimination ---------------------------------
# The earlier panel showed the boosted family alone under the title "no ranking
# power", the generalisation the paper has withdrawn; the corrected panel shows
# all three families on the same rows of the serious-to-credit-event transition.
c = ax[1, 0]
g = cal["models"]["gbm"]
oos = ("gfc", "post_gfc", "covid", "rate_shock", "post")
fams = (("gbm", "boosted", ACC), ("mnl_hazard", "multinomial", MID),
        ("mlp_hazard", "neural", INK))
vals = []
for fk, _, _ in fams:
    fm = cal["models"][fk]
    aucs = [fm[r]["2->5"]["auc"] for r in oos
            if "2->5" in fm.get(r, {}) and fm[r]["2->5"].get("auc") is not None]
    vals.append(np.mean(aucs))
xs = np.arange(len(fams))
c.bar(xs, vals, color=[col for _, _, col in fams])
for x, v in zip(xs, vals):
    c.text(x, v + 0.01, f"{v:.2f}", ha="center", fontsize=7.5)
c.axhline(0.5, color=INK, ls="--", lw=1)
c.text(0.99, 0.225, "chance", transform=c.transAxes, ha="right", fontsize=7.5)
c.set_xticks(xs); c.set_xticklabels([nm for _, nm, _ in fams], fontsize=8)
c.set_ylim(0.4, 0.9)
c.set_ylabel("serious-to-credit-event AUC\n(mean over out-of-regime windows)")
c.set_title("C. Rare-transition discrimination depends on the estimator",
            fontsize=10, loc="left")

# ---- D: the positive result -------------------------------------------------
d = ax[1, 1]
regs = ["gfc", "post_gfc", "covid", "rate_shock"]
lab = ["crisis", "post-crisis", "pandemic", "rate shock"]
for key, col, nm in (("0->1", INK, "current to early delinquency"),
                     ("2->0", MID, "serious to cure"),
                     ("2->5", ACC, "serious to credit event")):
    base = g["calm_control"].get(key, {}).get("ici")
    if base is None:
        continue
    ys = [g[r][key]["ici"] - base for r in regs]
    d.plot(range(len(regs)), ys, marker="o", color=col, lw=1.6, ms=4, label=nm)
d.axhline(0, color=INK, lw=1)
d.set_xticks(range(len(regs))); d.set_xticklabels(lab, fontsize=8)
d.set_ylabel("change in calibration index\nvs in-distribution control")
d.set_title("D. What is stable, and what was already broken", fontsize=10, loc="left")
d.legend(frameon=False, fontsize=7.5, loc="lower left")

fig.tight_layout(rect=[0, 0.02, 1, 0.965])
fig.text(0.5, 0.005,
         "Freddie Mac Single-Family Loan-Level Dataset 1999-2025, 45.6M monthly "
         "transitions, seeded and fully reproducible.",
         ha="center", fontsize=7.5, color=MID)
out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
