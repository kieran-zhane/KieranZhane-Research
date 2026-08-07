"""UK-17 visual abstract: the corrected position, after adversarial verification.

Four panels, each carrying one verified fact taken directly from the project JSONs.
Nothing here is the pre-red-team position; where a headline was weakened both the
naive and the corrected value are drawn so that the correction is the visual point,
and no withdrawn claim is illustrated as a quantity.

  A  the specification space   the withdrawn one-at-a-time envelope against the full
                               derived product space (6,516 cells, no unconditional
                               bound) and the long-window linear family floor
                               (results/envelope/product_space.json)
  B  the sign diagnostic       its screening statistic tracks the estimate it screens
                               at Spearman 0.983, so it deletes only low estimates
                               (results/redteam_fixes.json, m2_admissibility)
  C  the placebo distribution  three of six placebo reforms exclude zero at a nominal
                               5 per cent (results/attack.json, attack1.placebo)
  D  the honest null           the published insolvency total did not detectably move,
                               shown with its interval and its minimum detectable
                               effect (results/redteam_fixes.json, results/headline.json)

Deterministic. SEED = 0. Agg backend, serif type, house grey/black palette with a
single accent reserved for what failed or was superseded.
"""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# notes sit over the zero rule in several panels; a flat white plate keeps them legible
PLATE = dict(facecolor="white", edgecolor="none", pad=1.6)

SEED = 0
np.random.seed(SEED)

BASE = Path(__file__).resolve().parent.parent
RES = BASE / "results"
FIG = BASE / "figures"
FIG.mkdir(exist_ok=True)

rt = json.loads((RES / "redteam_fixes.json").read_text())
at = json.loads((RES / "attack.json").read_text())
hl = json.loads((RES / "headline.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "axes.titlesize": 10,
    "text.color": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, ax = plt.subplots(2, 2, figsize=(12.0, 7.8))
fig.suptitle("Abolishing a GBP90 debt relief order fee: the position after adversarial verification",
             fontsize=13, y=0.985)

# --------------------------------------------------------------------------- A
a = ax[0, 0]
ps = json.loads((RES / "envelope" / "product_space.json").read_text())
pc = ps["published_comparison"]
cuts = {c["cut"]: c for c in ps["subspace_cuts_labelled"]}
fam = cuts["long windows AND linear"]
med = pc["quantiles"]["0.5"]
wide = rt["minor_wider_envelope"]

XLO, XHI = -8600, 23800
rows = [
    ("primary\nspecification", "interval", wide["excess_point"],
     wide["wider_envelope_excess"][0], wide["wider_envelope_excess"][1], INK),
    ("one-at-a-time sweep,\nwithdrawn as an envelope", "bar", None,
     pc["published"]["min"], pc["published"]["max"], ACC),
    ("long-window linear family,\n1,920 cells, all positive", "bar", None,
     fam["min"], fam["max"], MID),
    ("full derived space,\n6,516 cells", "offscale", None,
     pc["true_min"], pc["true_max"], ACC),
]
ys = [3, 2, 1, 0]
for y, (lab, kind, pt, lo, hi, col) in zip(ys, rows):
    if kind == "interval":
        a.plot([lo, hi], [y, y], color=col, lw=1.4, solid_capstyle="butt")
        for e in (lo, hi):
            a.plot([e, e], [y - 0.11, y + 0.11], color=col, lw=1.4)
        a.plot([pt], [y], marker="o", ms=5.5, color=col, zorder=5)
    elif kind == "bar":
        a.plot([lo, hi], [y, y], color=col, lw=7.5, solid_capstyle="butt", alpha=0.92)
        for e in (lo, hi):
            a.text(e, y - 0.32, f"{e:,.0f}", ha="center", va="top",
                   fontsize=7.5, color=col, bbox=PLATE, zorder=6)
    else:
        a.plot([XLO, XHI], [y, y], color=col, lw=7.5, solid_capstyle="butt", alpha=0.45)
        a.plot([XLO + 380], [y], marker="<", ms=7, color=col, zorder=6)
        a.plot([XHI - 380], [y], marker=">", ms=7, color=col, zorder=6)
        a.text(XLO + 900, y - 0.34, f"min {lo:,.0f}, off scale", ha="left",
               va="top", fontsize=7.5, color=col, bbox=PLATE, zorder=6)
        a.text(XHI - 900, y - 0.34, f"max {hi:+,.0f}, off scale", ha="right",
               va="top", fontsize=7.5, color=col, bbox=PLATE, zorder=6)
        a.plot([med, med], [y - 0.20, y + 0.20], color=INK, lw=1.6, zorder=7)
        a.text(med, y + 0.28, f"median {med:,.0f}", ha="center", va="bottom",
               fontsize=7.5, color=INK, bbox=PLATE, zorder=7)

a.axvline(0, color=INK, lw=0.9)
a.set_yticks(ys)
a.set_yticklabels([r[0] for r in rows], fontsize=8)
a.set_ylim(-1.05, 4.25)
a.set_xlim(XLO, XHI)
a.set_xlabel("excess debt relief orders, 12 months from April 2024", fontsize=8.5)
a.set_title("A. No unconditional envelope: the derived space runs off both ends", loc="left")
a.text(XHI - 100, 4.18,
       "bars: point-estimate range across specification cells\n"
       "derived space: 1,414 of 6,516 cells non-positive",
       ha="right", va="top", fontsize=7, color=MID)
a.text(pc["published"]["max"] + 400, 2, "withdrawn", ha="left", va="center",
       fontsize=7.5, color=ACC)

# --------------------------------------------------------------------------- B
b = ax[0, 1]
m2 = rt["m2_admissibility"]
sweep = m2["linear_sweep_with_screening_statistic"]
keys = sorted(sweep)
xs = np.array([sweep[k]["excess_12m"] for k in keys])
gs = np.array([sweep[k]["implied_late_effect"] for k in keys])
ok = np.array([sweep[k]["admissible"] for k in keys])

b.axhline(0, color=INK, lw=0.9)
b.scatter(xs[ok], gs[ok], s=34, color=MID, zorder=4, label="retained by the diagnostic")
b.scatter(xs[~ok], gs[~ok], s=44, color=ACC, marker="s", zorder=5,
          label="flagged by the diagnostic")
fit = np.polyfit(xs, gs, 1)
xg = np.linspace(xs.min() - 800, xs.max() + 800, 50)
b.plot(xg, np.polyval(fit, xg), color=LITE, lw=1.2, zorder=1)
for k, x, g in zip(keys, xs, gs):
    if k in ("2022-07", "2023-01", "2022-01"):
        b.annotate(k, (x, g), textcoords="offset points", xytext=(0, -13),
                   ha="center", fontsize=7, color=ACC if k != "2022-01" else MID)
b.set_xlabel("twelve-month excess orders (the estimate)", fontsize=8.5)
b.set_ylabel("screening statistic\n(realised minus projected)", fontsize=8.5)
b.set_title("B. The defending rule tracks what it defends", loc="left")
b.legend(frameon=False, fontsize=7.5, loc="upper left")
b.text(0.98, 0.05,
       "Spearman 0.983, Pearson 0.996\npost hoc: in no design document\nit can only ever delete low estimates",
       transform=b.transAxes, ha="right", va="bottom", fontsize=7.5, color=INK)

# --------------------------------------------------------------------------- C
c = ax[1, 0]
plac = at["attack1"]["placebo"]
pk = sorted(plac)
pv = [plac[k] for k in pk]
yp = np.arange(len(pk))[::-1]
for y, k, v in zip(yp, pk, pv):
    lo, hi = v["pct_excess_lo95"], v["pct_excess_hi95"]
    sig = (lo > 0) or (hi < 0)
    col = ACC if sig else MID
    c.plot([lo, hi], [y, y], color=col, lw=1.5)
    for e in (lo, hi):
        c.plot([e, e], [y - 0.13, y + 0.13], color=col, lw=1.5)
    c.plot([v["pct_excess_point"]], [y], marker="o", ms=5, color=col, zorder=5)

c.axvline(0, color=INK, lw=0.9)
true_pct = at["attack1"]["fit_window_sweep"]["2015-01"]["pct_excess_point"] \
    if "fit_window_sweep" in at["attack1"] and "2015-01" in at["attack1"]["fit_window_sweep"] \
    else rt["m3_two_dimensional_sweep"]["primary_window_by_trend_order"]["linear"]["pct"]
c.axvline(true_pct, color=INK, lw=1.1, ls="--")
c.text(true_pct + 1.0, len(pk) - 0.45, f"true reform\n+{true_pct:.1f} per cent",
       ha="left", va="top", fontsize=7.5, color=INK)
c.set_yticks(yp)
c.set_yticklabels(pk, fontsize=8)
c.set_ylim(-2.0, len(pk) - 0.25)
c.set_xlim(-17, 39)
c.set_xlabel("placebo excess, per cent above counterfactual", fontsize=8.5)
c.set_title("C. Three of six placebo reforms exclude zero", loc="left")
c.text(-16.2, -1.15,
       "accent marks an interval excluding zero: a realised false-positive rate of\n"
       "3 in 6 at a nominal 5 per cent, so every nominal interval here understates;\n"
       "the six dates are hand-chosen Aprils out of 38 admissible fake-reform months",
       ha="left", va="center", fontsize=7.5, color=INK, bbox=PLATE, zorder=6)

# --------------------------------------------------------------------------- D
d = ax[1, 1]
m1 = rt["m1_measurement_validity"]
tot = m1["published_total_series"]
dbt = m1["debtor_initiated_total"]
mde_tot = hl["series"]["all_individual_insolvency"]["mde_95"]
mde_dbt = hl["series"]["debtor_initiated_total"]["mde_95"]

drows = [
    ("published individual\ninsolvency total", tot, mde_tot, 1),
    ("debtor-initiated total\n(DRO, bankruptcy, IVA)", dbt, mde_dbt, 0),
]
for lab, r, mde, y in drows:
    d.plot([-mde, mde], [y - 0.26, y - 0.26], color=LITE, lw=5.5,
           solid_capstyle="butt", zorder=1)
    d.text(mde + 900, y - 0.26, f"MDE {mde:,.0f}", va="center", fontsize=7, color=MID)
    lo, hi = r["excess_ci95"]
    d.plot([lo, hi], [y, y], color=INK, lw=1.5, zorder=4)
    for e in (lo, hi):
        d.plot([e, e], [y - 0.11, y + 0.11], color=INK, lw=1.5, zorder=4)
    d.plot([r["excess"]], [y], marker="o", ms=5.5, color=INK, zorder=5)
    d.text(r["excess"], y + 0.17, f"{r['excess']:,.0f}", ha="center", va="bottom",
           fontsize=7.5, color=INK)

d.axvline(0, color=INK, lw=0.9)
d.set_yticks([1, 0])
d.set_yticklabels([r[0] for r in drows], fontsize=8)
d.set_ylim(-1.35, 2.05)
d.set_xlim(-14500, 18500)
d.set_xlabel("excess against counterfactual, 12 months from April 2024", fontsize=8.5)
d.set_title("D. The published insolvency total: an honest null", loc="left")
d.text(-14200, 1.95,
       "the claim that the fee distorts the official series is withdrawn:\n"
       "the overstatement factor is 1.13 [0.68, 2.98], which spans one",
       ha="left", va="top", fontsize=7.5, color=ACC, bbox=PLATE, zorder=6)
d.text(-14200, -1.05,
       "composition moved sharply (DRO +9,091, own-petition bankruptcy -1,343,\n"
       "IVA -6,264); neither total moves by more than its own detection limit",
       ha="left", va="center", fontsize=7.5, color=INK, bbox=PLATE, zorder=6)

fig.tight_layout(rect=[0, 0.03, 1, 0.945], h_pad=2.4, w_pad=2.6)
fig.text(0.5, 0.004,
         "Insolvency Service and MHCLG open data, 2015-01 to 2026-06. Quasi-Poisson "
         "interrupted time series, HAC(6), seeded bootstrap, SEED = 0.\n"
         "Round 1 withdrew six claims; round 2 replaced the envelope with the "
         "derived space and withdrew the decisive-control claim.",
         ha="center", va="bottom", fontsize=7.5, color=MID)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
print("panel A space:", pc["true_min"], "to", pc["true_max"], "median", med,
      "family", fam["min"], "to", fam["max"])
print("panel B spearman:", m2["spearman_excess_vs_screening"])
print("panel C significant placebos:", rt["minor_placebo_false_positives"]["which"])
print("panel D total excess:", tot["excess"], tot["excess_ci95"], "MDE", mde_tot)
