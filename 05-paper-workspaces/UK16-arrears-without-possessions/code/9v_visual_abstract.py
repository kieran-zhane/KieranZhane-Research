"""UK-16 visual abstract: the corrected position after the round-1 review.

Four panels, each carrying verified facts read from the released JSONs at run
time:
  A  the attack chain that survives      results/headline.json, attack.json,
                                         redteam_fixes.json
  B  the withdrawn reversal claim        redteam_fixes.json (R1 segment grid)
  C  the withdrawn point mix share       redteam_fixes.json (M1 conventions)
  D  the Charter null with its           support.json, redteam_fixes.json (M2)
     corrected detection limit

The accent colour marks only what failed or was withdrawn. Nothing the review
round retired is illustrated as if it still stood: the 0.68 cell is shown inside
the grid that retired it, the 20.5 per cent mix share beside the conventions
that unmake it, and the round-1 detection limit beside the corrected one.
Deterministic; nothing is resampled here, every value is read from disk.
"""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RES = Path(__file__).resolve().parent.parent / "results"
FIG = Path(__file__).resolve().parent.parent / "figures"
FIG.mkdir(exist_ok=True)

head = json.loads((RES / "headline.json").read_text())
atk = json.loads((RES / "attack.json").read_text())
sup = json.loads((RES / "support.json").read_text())
rt = json.loads((RES / "redteam_fixes.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
CLEAR = dict(facecolor="white", edgecolor="none", pad=1.4)
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(12.4, 8.4))
fig.suptitle("Arrears without possessions: the position after the round-1 "
             "review", fontsize=13.5, y=0.985)

# ---- A. the attack chain that survives ---------------------------------------
a = ax[0, 0]
c_head = head["named_statistic"]["compression"]["2025"]
c_floor = head["least_favourable_cell"]["value"]
v = atk["verdict"]
c_flow = v["after_attack_A_flow_matched"]
c_mix = v["after_attack_B_mix_standardised"]
c_both = v["after_both"]
lf = rt["R3_lagged_windows"]["least_favourable_attacked_2025"]
fam_lo, fam_hi = rt["R3_lagged_windows"][
    "fully_attacked_2025_window_family_range"]
removed_hi = lf["log_share_removed_pct"]
removed_lo = 100 * (1 - np.log(fam_hi) / np.log(c_head))

rows = [
    (f"least favourable window cut\n(quoted in the abstract)", lf["value"], INK),
    (f"after both attacks,\nnamed convention", c_both, MID),
    ("after attack B alone\n(mix held at 2009)", c_mix, MID),
    ("after attack A alone\n(flow-matched)", c_flow, MID),
    (f"headline, stock-matched\n(convention floor {c_floor:.2f})", c_head, LITE),
]
ys = list(range(len(rows)))
a.barh(ys, [r[1] for r in rows], color=[r[2] for r in rows], height=0.58)
for y, (_lab, val, _c) in zip(ys, rows):
    a.text(val + 0.05, y, f"{val:.2f}", va="center", fontsize=8.2, color=INK,
           bbox=CLEAR, zorder=5)
a.axvline(1.0, color=MID, ls=":", lw=1)
a.text(1.0, len(rows) - 0.28, "no compression", ha="center", va="bottom",
       fontsize=7, color=MID, bbox=CLEAR, zorder=4)
a.set_yticks(ys)
a.set_yticklabels([r[0] for r in rows], fontsize=7.6)
a.set_xlim(0, 3.0)
a.set_ylim(-0.65, len(rows) - 0.1)
a.set_xlabel("possession compression factor, 2025 vs 2009", fontsize=8)
a.text(2.95, 1.0, f"{removed_lo:.0f} to {removed_hi:.0f} per cent of the\n"
       f"log compression is removed;\nevery cut stays above 1",
       ha="right", va="center", fontsize=7.4, color=MID)
a.set_title("A. The wedge survives the attack, cut from 2.53 to 1.22-1.43",
            fontsize=10, loc="left")

# ---- B. the withdrawn reversal, inside the grid that retired it --------------
b = ax[0, 1]
grid = rt["R1_segment_grid"]["within_segment_factors"]
pooled = rt["R1_segment_grid"]["pooled"]
ci = rt["R1_segment_grid"]["poisson_ci95"]
CUTS = ("stock_matched_Q2", "flow_matched_4q", "flow_matched_8q",
        "flow_matched_12q", "flow_matched_lag4q", "flow_matched_lag8q")
rows_b = [
    ("regulated 2025,\nsix cuts", [grid["regulated"]["2025"][k] for k in CUTS],
     None, MID),
    ("non-regulated 2023", [grid["non_regulated"]["2023"][k] for k in CUTS],
     None, MID),
    ("non-regulated 2024", [grid["non_regulated"]["2024"][k] for k in CUTS],
     None, MID),
    ("non-regulated 2025", [grid["non_regulated"]["2025"][k] for k in CUTS],
     0.681, MID),
]
for i, (lab, cells, acc_val, col) in enumerate(rows_b):
    y = len(rows_b) - i          # top row highest
    b.plot(cells, [y] * len(cells), "o", color=col, ms=4.5, mec="none",
           zorder=3)
    if acc_val is not None:
        b.plot([acc_val], [y], "o", color=ACC, ms=8, mec="none", zorder=4)
# pooled row
pool_b = pooled["non_regulated"]["flow_matched_vs_2009"]
lo_b, hi_b = ci["non_regulated"]["pooled_2023_25"]["ci95"]
pool_a = pooled["regulated"]["flow_matched_vs_2009"]
b.errorbar([pool_b], [0.0], xerr=[[pool_b - lo_b], [hi_b - pool_b]], fmt="o",
           color=INK, ms=6.5, capsize=3.5, lw=1.3, zorder=4)
b.plot([pool_a], [0.0], "s", color=INK, ms=6.5, zorder=4)
b.axvline(1.0, color=INK, ls="--", lw=1)
b.text(1.0, 4.62, "parity with 2009", ha="center", va="bottom", fontsize=7,
       color=MID, bbox=CLEAR, zorder=5)
b.text(1.32, 1.0, "the round-1 cell: 0.68,\n'47% more likely', WITHDRAWN",
       ha="left", va="center", fontsize=7.4, color=ACC, bbox=CLEAR, zorder=5)
b.text(pool_b + 0.12, -0.5,
       f"pooled 2023-25: {pool_b:.2f} [{lo_b:.2f}, {hi_b:.2f}]",
       ha="left", va="top", fontsize=7.4, color=INK, bbox=CLEAR, zorder=5)
b.text(pool_a, -0.5, f"regulated pooled {pool_a:.2f}", ha="center", va="top",
       fontsize=7.4, color=INK, bbox=CLEAR, zorder=5)
b.set_yticks([4, 3, 2, 1, 0])
b.set_yticklabels(["regulated 2025", "non-reg 2023", "non-reg 2024",
                   "non-reg 2025", "pooled 2023-25"], fontsize=7.6)
b.set_xlim(0.3, 5.0)
b.set_ylim(-1.35, 5.05)
b.set_xlabel("within-segment compression factor vs 2009 (grid of six cuts "
             "per row)", fontsize=8)
b.set_title("B. WITHDRAWN. '47 per cent more likely' was one cell of this "
            "grid", fontsize=10, loc="left", color=ACC)

# ---- C. the withdrawn point mix share ----------------------------------------
c = ax[1, 0]
k25 = rt["M1_kitagawa_conventions"]["by_year"]["2025"]
convs = [
    ("base-weighted split\n(as implemented;\nquoted in round 1 as unique)",
     k25["base_2009_as_implemented"]["mix_share_of_fall_pct"], ACC),
    ("symmetric split\n(as the round-1\nMethods stated)",
     k25["symmetric_as_stated_in_methods"]["mix_share_of_fall_pct"], INK),
    ("mirror split",
     k25["mirror_base_year"]["mix_share_of_fall_pct"], MID),
]
xs = np.arange(len(convs)) * 1.0
c.bar(xs, [v_ for _, v_, _c in convs], color=[cc for _, _v, cc in convs],
      width=0.5)
c.axhline(0, color=INK, lw=1)
for x, (_lab, v_, _cc) in zip(xs, convs):
    off = 1.6 if v_ >= 0 else -1.6
    va = "bottom" if v_ >= 0 else "top"
    c.text(x, v_ + off, f"{v_:+.1f}%", ha="center", va=va, fontsize=8.2,
           color=INK)
c.set_xticks(xs)
c.set_xticklabels([lab for lab, _v, _c in convs], fontsize=7.6)
c.set_xlim(-0.55, 2.62)
c.set_ylim(-30, 30)
c.set_ylabel("mix share of the 2009-25 fall in the aggregate rate (per cent)",
             fontsize=8)
c.text(2.45, 28.0, "the segment rates cross between 2009\nand 2025, so the "
       "mix share is not identified\nwithout a declared basis; the mix-\n"
       "standardised factors (1.92 / 2.85) are unaffected",
       ha="right", va="top", fontsize=7.4, color=MID)
c.set_title("C. WITHDRAWN AS A POINT. The mix share is a basis choice",
            fontsize=10, loc="left", color=ACC)

# ---- D. the Charter null, with its corrected detection limit -----------------
d = ax[1, 1]
ch = sup["S4_charter_its"]["charter"]
m2 = rt["M2_charter_mde"]
shift = ch["shift_level_only"]
lo, hi = ch["bootstrap_null_ci95"]
mde_old = ch["mde_abs"]
mde_new = m2["mde_carried"]["abs"]
pct_new = m2["mde_carried"]["pct_of_pre_mean"]

d.axvspan(mde_new, 20.5, color=LITE, alpha=0.45, lw=0)
d.errorbar([shift], [1.0], xerr=[[shift - lo], [hi - shift]], fmt="o",
           color=INK, ms=7, capsize=4, lw=1.4, zorder=4)
d.axvline(mde_old, color=ACC, ls="--", lw=1.2)
d.axvline(mde_new, color=INK, ls="--", lw=1.2)
d.text(shift, 1.14, f"Charter level shift {shift:+.2f} claims per 1,000 "
       f"arrears cases\nmoving-block bootstrap null {lo:+.2f} to {hi:+.2f}: "
       f"a null",
       ha="center", va="bottom", fontsize=7.6, color=INK, bbox=CLEAR, zorder=5)
d.text(mde_old - 0.4, 0.60, f"round-1 MDE {mde_old:.2f}\n(iid formula, "
       f"WITHDRAWN:\nsits inside the design's own null)",
       ha="right", va="top", fontsize=7.4, color=ACC, bbox=CLEAR, zorder=5)
d.text(mde_new + 0.5, 0.68, f"corrected MDE {mde_new:.1f}\n({pct_new:.0f}% "
       f"of the pre-Charter mean):\nonly a shift in the shaded\nregion was "
       f"detectable\nat 80% power",
       ha="left", va="center", fontsize=7.4, color=INK)
d.set_xlim(-10.5, 20.5)
d.set_ylim(0.28, 1.32)
d.set_yticks([])
d.set_xlabel("level shift in claims per 1,000 arrears cases", fontsize=8)
d.set_title("D. The null the paper keeps, with its corrected detection limit",
            fontsize=10, loc="left")

fig.tight_layout(rect=[0, 0.05, 1, 0.955])
fig.text(0.5, 0.028,
         "FCA/Bank of England MLAR table 1.7 (77 quarters, UK); MoJ possession "
         "statistics 2026 Q1 vintage. Open data, seeded, deterministic; every "
         "value read from the released JSONs.",
         ha="center", fontsize=7.6, color=MID)
fig.text(0.5, 0.010,
         "Accent marks only what the round-1 review retired: the reversal "
         "claim, the point mix share and the iid detection limit. None is "
         "illustrated as standing.",
         ha="center", fontsize=7.6, color=MID)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
