"""UK-37 visual abstract: the position AFTER adversarial verification.

Four panels, each number read from this project's own results/*.json:
  A  the headline gap SURVIVES   E&W/Ireland dispossession intensity ratio, 2024
                                 point 13.4x and 2025 least-favourable floor 11.6x
  B  reservoir vs queue funnel   per 1,000 deep-arrears cases, IE saturated /
                                 non-converting vs E&W converting pipeline
  C  the US delay CORRECTED       completer-only 1.91x (accent, censoring-inflated,
                                 withdrawn as headline) vs the censoring-robust
                                 completion-hazard / KM-median / RMST magnitudes
  D  Attack 1 REFRAMED            matched-severity cells shown as UPPER BOUNDS; the
                                 survival rests on the convention floor, not the
                                 matched widening (accent caption).

This paper SURVIVED its attacks. The red team corrected the US delay magnitude by
replacing the completer-conditional median with a censoring-aware Kaplan-Meier
statistic; the accent colour marks ONLY what was corrected/withdrawn (the US
completer-only ratio, and the reliance on the Attack-1 matched widening), and each
is shown MARKED rather than silently dropped.

Deterministic, SEED=0, no randomness: every number is read from results/*.json.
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
RES = ROOT / "results"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

hl = json.loads((RES / "headline.json").read_text())
atk = json.loads((RES / "attack.json").read_text())
km = json.loads((RES / "us_km.json").read_text())
leg = json.loads((RES / "us_leg.json").read_text())
sup = json.loads((RES / "support.json").read_text())
cw = json.loads((RES / "crosswalk.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9,
        "axes.edgecolor": INK,
        "axes.labelcolor": INK,
        "axes.titlesize": 9.5,
        "text.color": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "axes.linewidth": 0.8,
    }
)

# ------------------------------------------------------------- verified inputs
# Panel A: the surviving gap (headline.json + attack.json)
G24 = hl["named_gap_ew_over_ie"]["2024"]["ew_over_ie_ratio"]         # 13.41
G24_CI = hl["named_gap_ew_over_ie"]["2024"]["ci95"]                  # [11.1, 16.19]
G25 = hl["named_gap_ew_over_ie"]["2025"]["ew_over_ie_ratio"]        # 11.58
G25_CI = hl["named_gap_ew_over_ie"]["2025"]["ci95"]                 # [9.72, 13.79]
IE24 = hl["ireland"]["2024"]["per_1000_gt90"]                       # 3.33
EW24 = hl["england_wales"]["2024"]["per_1000_arrears"]             # 44.70
VERDICT = atk["abstract_number"]["verdict"]                        # SURVIVES
LFC = atk["abstract_number"]["least_favourable_cut"]              # convention|Q4|incl_in_possession

# Panel B: the funnel per 1,000 deep-arrears cases (support.json, 2024)
IEF = sup["s1_funnel_stage_matrix"]["2024"]["ireland"]["per_1000_gt90"]
EWF = sup["s1_funnel_stage_matrix"]["2024"]["england_wales"]["per_1000_arrears"]
IE_LEGAL = IEF["in_legal_proceedings"]   # 141.2
IE_ORD = IEF["orders_granted"]           # 4.3
IE_DIS = IEF["dispossessions"]           # 3.3
EW_CLAIM = EWF["claims"]                 # 126.0
EW_ORD = EWF["orders"]                   # 79.5
EW_DIS = EWF["dispossessions"]           # 44.7

# Panel C: the US delay, corrected by censoring
S0 = km["schemes"]["S0_baseline"]
COMPLETER = leg["schemes"]["S0_baseline"]["delay_ratio_median_months"]   # 1.91 (withdrawn as headline)
MED_J = leg["schemes"]["S0_baseline"]["judicial"]["median_months_d180_to_completion"]      # 21
MED_N = leg["schemes"]["S0_baseline"]["non_judicial"]["median_months_d180_to_completion"]  # 11
KM_MED = S0["delay_ratio_km"]                    # 1.2255
KM_MED_CI = S0["delay_ratio_km_boot95"]          # [1.125, 1.3163]
RMST = S0["rmst_ratio"]                           # 1.0652
RMST_CI = S0["rmst_ratio_boot95"]                 # [1.0434, 1.0904]
HR = S0["hazard_ratio_jud_over_nonjud"]           # 0.6896
HAZ_FAST = 1.0 / HR                                # 1.450 -> non-judicial completes 1.45x faster
KM_MED_RANGE = km["summary_across_classifications"]["km_median_ratio_range"]  # [1.0684, 1.3529]

# Panel D: Attack 1 reframed to upper bounds (attack.json + headline.json)
C_LOOSE = atk["attack1_severity_matching"]["cells"]["2024"]["gt90|loose_ge1.5"]["ew_over_ie"]     # 13.95
C_LOOSE_CI = atk["attack1_severity_matching"]["cells"]["2024"]["gt90|loose_ge1.5"]["ci95"]
C_MAX = atk["attack1_severity_matching"]["cells"]["2024"]["gt180|gridmax_ge7.5"]["ew_over_ie"]    # 28.73
C_MAX_CI = atk["attack1_severity_matching"]["cells"]["2024"]["gt180|gridmax_ge7.5"]["ci95"]
RANGE24 = atk["attack1_severity_matching"]["range_2024"]                                          # min/max
SHARE720 = hl["ireland"]["2024"]["share_gt720_of_gt90"]                                           # 0.579

fig, ax = plt.subplots(2, 2, figsize=(12.4, 8.0))
fig.suptitle(
    "Do enforcement systems dispossess at the same rate? The position after adversarial verification",
    fontsize=13, y=0.978,
)

# ---- A: the surviving headline gap ------------------------------------------
a = ax[0, 0]
rows = [(1, "2024 named point", G24, G24_CI, INK),
        (0, "2025 least-favourable cut", G25, G25_CI, ACC)]
for y, lab, pt, ci, col in rows:
    a.errorbar(pt, y, xerr=[[pt - ci[0]], [ci[1] - pt]], fmt="o",
               color=INK, ecolor=MID, elinewidth=1.5, capsize=4, ms=6)
    a.text(pt, y + 0.20, f"{pt:.1f}x", ha="center", fontsize=10, color=col)
    a.text(ci[0] - 0.15, y, f"{ci[0]:.1f}", ha="right", va="center", fontsize=7.5, color=MID)
    a.text(ci[1] + 0.15, y, f"{ci[1]:.1f}", ha="left", va="center", fontsize=7.5, color=MID)
a.axvline(1.0, color=MID, lw=0.8, ls=":")
a.text(1.0, 1.62, "parity", ha="center", fontsize=7, color=MID)
a.set_yticks([0, 1])
a.set_yticklabels(["2025 floor\n(Q4 convention)", "2024 point"])
a.get_yticklabels()[0].set_color(ACC)
a.set_ylim(-1.35, 1.85)
a.set_xlim(0, 18)
a.set_xlabel("England & Wales / Ireland dispossession intensity, per 1,000 deep-arrears cases")
a.text(0.02, 0.30,
       f"Underlying 2024 rates: Ireland {IE24:.2f}, England & Wales {EW24:.1f}\n"
       f"per 1,000 (>90dpd stock). Survival floor is the 2025 year cut at\n"
       f"the least-favourable convention ({LFC.split('|',1)[1].replace('|',', ')}):\n"
       f"the gap is AT LEAST {G25:.1f}x.",
       transform=a.transAxes, fontsize=7.2, va="top", color=INK)
a.text(0.98, 0.055, f"Attack outcome: {VERDICT}", transform=a.transAxes,
       ha="right", va="center", fontsize=9, color=INK,
       bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=INK, lw=0.9))
a.set_title("A. The headline gap survives both attacks", loc="left")

# ---- B: reservoir vs queue funnel -------------------------------------------
b = ax[0, 1]
stages = ["in pipeline\n(IE proceedings /\nE&W claims)", "orders\ngranted", "dispossessions"]
xs = np.arange(3)
ie_vals = [IE_LEGAL, IE_ORD, IE_DIS]
ew_vals = [EW_CLAIM, EW_ORD, EW_DIS]
w = 0.36
b.bar(xs - w / 2, ie_vals, width=w, color=ACC, label="Ireland")
b.bar(xs + w / 2, ew_vals, width=w, color=INK, label="England & Wales")
b.set_yscale("log")
b.set_ylim(1, 3000)
# stagger the tall (entry) group so the two labels do not collide
b.text(xs[0] - w / 2, IE_LEGAL * 1.55, f"{IE_LEGAL:.1f}", ha="center", fontsize=7.4, color=ACC)
b.text(xs[0] + w / 2, EW_CLAIM * 1.12, f"{EW_CLAIM:.1f}", ha="center", fontsize=7.4, color=INK)
for x, v in zip(xs[1:] - w / 2, ie_vals[1:]):
    b.text(x, v * 1.16, f"{v:.1f}", ha="center", fontsize=7.4, color=ACC)
for x, v in zip(xs[1:] + w / 2, ew_vals[1:]):
    b.text(x, v * 1.16, f"{v:.1f}", ha="center", fontsize=7.4, color=INK)
b.set_xticks(xs)
b.set_xticklabels(stages, fontsize=7.4)
b.set_ylabel("per 1,000 deep-arrears cases (log)")
b.legend(loc="upper left", bbox_to_anchor=(0.005, 0.995), fontsize=7.0, frameon=False)
b.text(0.98, 0.985,
       f"Ireland is saturated but non-converting:\n"
       f"{IE_LEGAL:.0f} in proceedings, yet only {IE_ORD:.1f} orders and\n"
       f"{IE_DIS:.1f} dispossessions. E&W converts {EW_CLAIM:.0f} claims\n"
       f"to {EW_DIS:.0f} dispossessions.",
       transform=b.transAxes, fontsize=7.0, va="top", ha="right", color=MID)
b.set_title("B. Reservoir vs converting queue, 2024", loc="left")

# ---- C: the US delay, corrected by censoring --------------------------------
c = ax[1, 0]
crows = [
    (3, "completer-only median (21 vs 11 mo)", COMPLETER, None, ACC,
     "completer-only, censoring-inflated"),
    (2, "completion hazard (non-jud completes faster)", HAZ_FAST, None, INK,
     "censoring-robust"),
    (1, "KM median time-to-completion", KM_MED, KM_MED_CI, MID,
     "tail-fragile"),
    (0, "RMST (time-in-default) ratio", RMST, RMST_CI, MID,
     "censoring-robust"),
]
for y, lab, v, ci, col, tag in crows:
    hatch = "////" if col == ACC else None
    fc = "white" if col == ACC else col
    ec = ACC if col == ACC else col
    c.barh(y, v, height=0.55, color=fc, edgecolor=ec, linewidth=1.3, hatch=hatch)
    if ci is not None:
        c.errorbar(v, y, xerr=[[v - ci[0]], [ci[1] - v]], fmt="none",
                   ecolor=INK, elinewidth=1.1, capsize=3)
    c.text(v + 0.03, y, f"{v:.2f}x", va="center", fontsize=8.5,
           color=ACC if col == ACC else INK)
    c.text(0.03, y - 0.30, tag, va="center", fontsize=6.6,
           color=ACC if col == ACC else MID, style="italic")
c.axvline(1.0, color=INK, lw=0.9)
c.text(1.0, 3.62, "no delay", ha="center", fontsize=7, color=INK)
c.set_yticks([r[0] for r in crows])
c.set_yticklabels([r[1] for r in crows], fontsize=7.2)
c.get_yticklabels()[0].set_color(ACC)
c.set_ylim(-0.75, 3.9)
c.set_xlim(0, 2.7)
c.set_xlabel("judicial / non-judicial delay ratio at matched D180 (S0 baseline)")
c.text(0.985, 0.34,
       f"CORRECTED: {COMPLETER:.2f}x is the completer-only\n"
       f"ratio and is WITHDRAWN as the headline\n"
       f"(under half of D180 loans ever complete).\n"
       f"Censoring-aware KM median {KM_MED:.2f}x ({KM_MED_CI[0]:.2f}-{KM_MED_CI[1]:.2f})\n"
       f"is tail-fragile, {KM_MED_RANGE[0]:.2f}-{KM_MED_RANGE[1]:.2f} across cuts; the\n"
       f"judicial-slower sign rests on the hazard\n"
       f"and RMST magnitudes.",
       transform=c.transAxes, fontsize=6.7, va="center", ha="right", color=ACC)
c.set_title("C. The US delay, corrected by censoring", loc="left")

# ---- D: Attack 1 reframed to upper bounds -----------------------------------
d = ax[1, 1]
drows = [
    (3, "matched >180dpd, grid-max (upper bound)", C_MAX, C_MAX_CI, MID, True),
    (2, "matched >90dpd, loose (upper bound)", C_LOOSE, C_LOOSE_CI, MID, True),
    (1, "2024 named, unmatched", G24, G24_CI, INK, False),
    (0, "2025 convention floor (relied on)", G25, G25_CI, INK, False),
]
for y, lab, v, ci, col, ub in drows:
    hatch = "\\\\\\\\" if ub else None
    fc = "white" if ub else col
    d.barh(y, v, height=0.55, color=fc, edgecolor=col, linewidth=1.2, hatch=hatch)
    d.errorbar(v, y, xerr=[[v - ci[0]], [ci[1] - v]], fmt="none",
               ecolor=MID, elinewidth=1.0, capsize=3)
    d.text(v + 0.35, y, f"{v:.1f}x", va="center", fontsize=8.5, color=INK)
d.axvline(G25, color=INK, lw=0.8, ls=":")
d.set_yticks([r[0] for r in drows])
d.set_yticklabels([r[1] for r in drows], fontsize=7.2)
d.set_ylim(-0.75, 3.9)
d.set_xlim(0, 37)
d.set_xlabel("E&W / Ireland ratio at matched arrears depth (2024)")
d.text(0.975, 0.30,
       f"REFRAMED: {SHARE720*100:.0f}% of Ireland's >90dpd\n"
       f"stock is >720dpd, so matching depth\n"
       f"WIDENS the gap ({RANGE24['min']:.1f}x-{RANGE24['max']:.1f}x). But the\n"
       f"numerator is not depth-split, so these\n"
       f"are UPPER BOUNDS. Survival rests on\n"
       f"the floor {G25:.1f}x, not the widening.",
       transform=d.transAxes, fontsize=6.7, va="center", ha="right", color=ACC)
d.set_title("D. Attack 1 reframed: cells are upper bounds", loc="left")

fig.tight_layout(rect=[0, 0.052, 1, 0.945])
fig.text(
    0.5, 0.038,
    "Ireland CBI arrears/repossessions and Courts Service (2017-2024); England & Wales MLAR + MoJ; "
    "United States Freddie SFLLD loan-level panel with Ghent-Kudlyak (2011) judicial classification.",
    ha="center", fontsize=7.2, color=MID,
)
fig.text(
    0.5, 0.014,
    "All values recomputed at seed 0. The gap SURVIVED both pre-specified attacks; the US delay magnitude "
    "was corrected from the completer-only 1.91x to a censoring-aware statistic.",
    ha="center", fontsize=7.2, color=MID,
)
out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=300, metadata={"Software": "UK37 9v_visual_abstract"})
print("wrote", out)
print(f"A: 2024 {G24:.2f}x [{G24_CI[0]}-{G24_CI[1]}] | 2025 floor {G25:.2f}x [{G25_CI[0]}-{G25_CI[1]}] | {VERDICT}")
print(f"B: IE {IE_LEGAL}/{IE_ORD}/{IE_DIS}  EW {EW_CLAIM}/{EW_ORD}/{EW_DIS} per 1,000")
print(f"C: completer-only {COMPLETER}x (withdrawn) | hazard {HAZ_FAST:.3f}x | KM med {KM_MED:.3f} "
      f"[{KM_MED_CI[0]}-{KM_MED_CI[1]}] | RMST {RMST:.3f}")
print(f"D: loose {C_LOOSE}x upper-bound | gridmax {C_MAX}x upper-bound | floor {G25:.2f}x | share720 {SHARE720}")
