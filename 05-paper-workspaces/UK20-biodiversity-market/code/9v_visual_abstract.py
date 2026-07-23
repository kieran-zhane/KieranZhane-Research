"""UK-20 visual abstract: the position after adversarial verification.

Four panels, every value read from the paper's own JSONs at run time:
  A  the measurement that survives   results/ladder.json, results/ladder_attack.json
  B  the realised bite of the ladder results/ladder.json, results/redteam_fixes.json
  C  WITHDRAWN, the "at least 14.2 per cent" hard floor  results/redteam_fixes.json
  D  RETIRED, the abandoned deprivation design with its MDE  results/attack.json

The accent colour marks only what was withdrawn or retired. Panels A and B carry the
surviving measurement (the multiplier is below one on every cut, and the incidence of the
discount); panels C and D carry what the review pass removed, shown as removed and never as
if it still stood. Deterministic; nothing is resampled here, every number comes from disk.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RES = Path(__file__).resolve().parent.parent / "results"
FIG = Path(__file__).resolve().parent.parent / "figures"
FIG.mkdir(exist_ok=True)

lad = json.loads((RES / "ladder.json").read_text())
atk = json.loads((RES / "ladder_attack.json").read_text())
rt = json.loads((RES / "redteam_fixes.json").read_text())
dep_head = json.loads((RES / "headline.json").read_text())     # retired deprivation design
dep = json.loads((RES / "attack.json").read_text())            # its own attack

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
CLEAR = dict(facecolor="white", edgecolor="none", pad=1.4)
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(12.6, 8.8))
fig.suptitle("How hard the statutory spatial-risk ladder bites: the position after "
             "adversarial verification", fontsize=13.5, y=0.984)

# ---- A. the multiplier survives, below one on every cut ---------------------
a = ax[0, 0]
cuts = atk["cuts"]
b_lo, b_hi = atk["a2d_bound_lo"], atk["a2d_bound_hi"]
H_head = lad["headline_H"]
ci_lo, ci_hi = lad["headline_ci95"]
rows = [
    ("within-parcel identified\n(strictest, premium 1.28)", cuts["within-parcel identified only"]["H"]),
    ("directly recovered\n(headline, premium 1.19)", cuts["headline, directly recovered"]["H"]),
    ("geography-imputed\n(least favourable cut, premium 1.14)", cuts["geography-imputed, whole register"]["H"]),
]
ys = [2.0, 1.0, 0.0]
a.axvspan(b_lo, b_hi, color=LITE, alpha=0.55, lw=0, zorder=0)
a.text((b_lo + b_hi) / 2, 2.62, f"assumption-free bounds {b_lo:.3f} to {b_hi:.3f}",
       ha="center", va="bottom", fontsize=7.4, color=MID)
for y, (lab, h) in zip(ys, rows):
    a.plot([h], [y], "o", color=INK, ms=8, zorder=4)
    a.annotate("", xy=(h, y), xytext=(1.0, y),
               arrowprops=dict(arrowstyle="-", color=MID, lw=0.8))
    a.text(h - 0.006, y + 0.20, f"{h:.3f}", ha="right", va="bottom", fontsize=9,
           color=INK, bbox=CLEAR, zorder=5)
    a.text(1.005, y, lab, ha="left", va="center", fontsize=7.4, color=MID)
# headline CI on the middle marker
a.plot([ci_lo, ci_hi], [1.0, 1.0], "-", color=INK, lw=1.3, zorder=3)
a.plot([ci_lo, ci_hi], [1.0, 1.0], "|", color=INK, ms=7, zorder=3)
a.text(ci_lo - 0.006, 1.0, f"95% {ci_lo:.3f}", ha="right", va="center", fontsize=7,
       color=MID)
a.axvline(1.0, color=INK, ls="--", lw=1.2, zorder=2)
a.text(1.0, 2.92, "no spatial discount (H = 1)", ha="center", va="bottom",
       fontsize=7.6, color=INK)
a.set_xlim(0.62, 1.30)
a.set_ylim(-0.55, 3.05)
a.set_yticks([])
a.set_xlabel("credited-unit-weighted mean spatial risk multiplier H", fontsize=8)
a.set_title("A. The multiplier sits below one on every cut and both bounds",
            fontsize=10, loc="left")

# ---- B. the realised bite: how often each rung binds ------------------------
b = ax[0, 1]
su = lad["tier_share_units"]
sa = lad["tier_share_allocations"]
bottom_alloc = rt["f2_bottom_rung_share_alloc_1dp_pct"]      # corrected 15.6
rungs = [
    ("top rung 1.00\ncompensation in or next to the loss area", su["1.0"] * 100, sa["1.0"] * 100),
    ("middle rung 0.75\none step out", su["0.75"] * 100, sa["0.75"] * 100),
    ("bottom rung 0.50\nneither in nor next to the loss area", su["0.5"] * 100, bottom_alloc),
]
yy = [2.0, 1.0, 0.0]
hbar = 0.30
for y, (lab, u, al) in zip(yy, rungs):
    b.barh(y + hbar / 2, u, color=INK, height=hbar, zorder=3)
    b.barh(y - hbar / 2, al, color=MID, height=hbar, zorder=3)
    b.text(u + 1.0, y + hbar / 2, f"{u:.1f}% of units", va="center", fontsize=7.4, color=INK)
    b.text(al + 1.0, y - hbar / 2, f"{al:.1f}% of allocations", va="center", fontsize=7.4, color=MID)
    b.text(-1.0, y, lab, ha="right", va="center", fontsize=7.4, color=INK)
disc_u = 100 * (1 - su["1.0"])
disc_a = 100 * (1 - sa["1.0"])
b.text(23, -0.85,
       f"the discount binds on {disc_a:.1f}% of allocations and {disc_u:.1f}% of credited units",
       ha="center", va="center", fontsize=8, color=INK)
b.set_xlim(-48, 94)
b.set_ylim(-1.1, 2.7)
b.set_yticks([])
b.set_xticks([0, 20, 40, 60])
b.set_xlabel("share on each rung (per cent)", fontsize=8)
b.set_title("B. The realised bite: which rung the market lands on", fontsize=10, loc="left")

# ---- C. WITHDRAWN: the "at least 14.2 per cent" hard floor -------------------
c = ax[1, 0]
floor_af = rt["f4_overdelivery_floor_assumption_free_pct"]      # 9.3
ceil_af = rt["f4_overdelivery_ceiling_assumption_free_pct"]     # 60.7
cc = rt["f4_coverage_cut_overdelivery_pct"]
od_imp = cc["geography-imputed, whole register"]               # 14.2 (least favourable cut)
od_head = cc["headline, directly recovered"]                   # 19.2
od_within = cc["within-parcel identified only"]                # 28.4

c.axvspan(floor_af, ceil_af, color=LITE, alpha=0.55, lw=0, zorder=0)
c.text((floor_af + ceil_af) / 2, 2.78,
       f"assumption-free premium range {floor_af:.1f}% to {ceil_af:.1f}%",
       ha="center", va="bottom", fontsize=7.4, color=MID)
# the three coverage cuts, staggered in height so labels never collide
for od, lab, yy2 in ((od_imp, "least favourable coverage cut", 2.35),
                     (od_head, "directly recovered", 1.95),
                     (od_within, "within-parcel identified", 1.55)):
    c.plot([od], [yy2], "o", color=INK, ms=7, zorder=4)
    c.text(od + 1.1, yy2, f"{od:.1f}%  {lab}", ha="left", va="center",
           fontsize=7.6, color=INK)
# the withdrawn hard floor (coincides with the least favourable cut at 14.2)
c.axvline(od_imp, color=ACC, ls="--", lw=1.4, ymin=0.10, ymax=0.80, zorder=2)
c.text(od_imp, 0.62,
       "the abstract's old \"at least 14.2%\" floor,\nWITHDRAWN as a floor",
       ha="center", va="top", fontsize=7.6, color=ACC, bbox=CLEAR, zorder=5)
# the true assumption-free floor
c.axvline(floor_af, color=INK, ls=":", lw=1.3, ymin=0.10, ymax=0.92, zorder=2)
c.text(floor_af, 0.30,
       f"true assumption-free floor {floor_af:.1f}%\n(the premium exceeds one at every bound)",
       ha="center", va="top", fontsize=7.6, color=INK, bbox=CLEAR, zorder=5)
c.set_xlim(0, 66)
c.set_ylim(0.0, 3.0)
c.set_yticks([])
c.set_xlabel("over-delivery = premium minus one (per cent more value conveyed than credited)",
             fontsize=8)
c.set_title("C. WITHDRAWN. \"At least 14.2 per cent\" is a cut, not a floor",
            fontsize=10, loc="left", color=ACC)

# ---- D. RETIRED: the abandoned deprivation design, with its MDE --------------
d = ax[1, 1]
hp = dep_head["H_primary"]
btw = dep["attack1_rural_urban"]["RUC21 8-class"]["between"]
wth = dep["attack1_rural_urban"]["RUC21 8-class"]["within"]
btw_share = 100 * dep["attack1_rural_urban"]["RUC21 8-class"]["between_share_of_H"]
mde = wth["mde_80pct_power"]

rows_d = [
    (2.0, hp["estimate"], hp["ci_lo"], hp["ci_hi"], ACC,
     f"raw shift +{hp['estimate']:.2f}\n(p = {hp['boot_p_two_sided']:.3f})"),
    (1.0, btw["estimate"], btw["ci_lo"], btw["ci_hi"], MID,
     f"rural-urban confound +{btw['estimate']:.2f}\n({btw_share:.1f}% of the raw shift)"),
    (0.0, wth["estimate"], wth["ci_lo"], wth["ci_hi"], ACC,
     f"within-class residual {wth['estimate']:.2f}\n(p = {wth['boot_p_two_sided']:.2f}, MDE {mde:.2f})"),
]
for y, est, lo, hi, col, lab in rows_d:
    d.errorbar([est], [y], xerr=[[est - lo], [hi - est]], fmt="o", color=col,
               ms=7, capsize=4, lw=1.4, zorder=4)
    d.text(est, y + 0.20, lab, ha="center", va="bottom", fontsize=7.2, color=col,
           bbox=CLEAR, zorder=5)
# MDE band around the within-class residual
d.axvspan(-mde, mde, ymin=0.02, ymax=0.24, color=ACC, alpha=0.10, lw=0)
d.axvline(0.0, color=INK, ls="--", lw=1.1, zorder=2)
d.text(0.0, 2.78, "no shift (0)", ha="center", va="bottom", fontsize=7.6, color=INK)
d.set_xlim(-6.0, 7.2)
d.set_ylim(-0.55, 3.0)
d.set_yticks([])
d.set_xlabel("unit-weighted shift in destination deprivation percentile", fontsize=8)
d.set_title("D. RETIRED. The deprivation shift was a rural-urban composition effect",
            fontsize=10, loc="left", color=ACC)

fig.tight_layout(rect=[0, 0.055, 1, 0.95])
fig.text(0.5, 0.032,
         "Biodiversity Gain Sites Register (Natural England, extract 2026-07-17); Statutory "
         "Biodiversity Metric 1.0.4; ONS boundaries and rural-urban classification; "
         "National Character Areas. Open data, seed 0, reproducible.",
         ha="center", fontsize=7.4, color=MID)
fig.text(0.5, 0.012,
         "Attack tests were fixed before the attacked values were computed. The hard-floor "
         "framing and the deprivation design were withdrawn at verification; neither is shown "
         "as standing.",
         ha="center", fontsize=7.4, color=MID)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
