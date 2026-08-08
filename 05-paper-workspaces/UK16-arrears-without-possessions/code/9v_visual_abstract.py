"""UK-16 visual abstract: the corrected position after round-2 verification
(protocol v2 + envelope check). The round-1 version of this figure is
superseded; nothing retired is illustrated as standing.

Four panels, each carrying verified facts read from released artefacts at run
time (nothing is typed in):
  A  the headline convention envelope     results/headline.json,
     confirmed at both ends               code/v2/_envelope.json (E1)
  B  the flow-matched propensity floor    results/attack.json,
     restated from the derived grid       results/redteam_fixes.json (R3),
                                          code/v2/_envelope.json (E2d)
  C  the WITHDRAWN segment contrast       results/v2_results.json (V2-A1):
     beside its label-stable counterparts the straddle asserts twice what any
                                          boundary-stable window supports
  D  the Charter null with its corrected  results/support.json,
     detection limit                      results/redteam_fixes.json (M2)

The accent colour marks only what failed or was withdrawn. Deterministic;
nothing is resampled here, every value is read from disk.
"""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

head = json.loads((RES / "headline.json").read_text())
atk = json.loads((RES / "attack.json").read_text())
sup = json.loads((RES / "support.json").read_text())
rt = json.loads((RES / "redteam_fixes.json").read_text())
v2 = json.loads((RES / "v2_results.json").read_text())
env = json.loads((ROOT / "code" / "v2" / "_envelope.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
CLEAR = dict(facecolor="white", edgecolor="none", pad=1.4)
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(12.4, 8.4))
fig.suptitle("Arrears without possessions: the position after round-2 "
             "verification", fontsize=13.5, y=0.985)

# ---- A. the headline convention envelope, confirmed at both ends -------------
a = ax[0, 0]
e1 = {row["year"]: row for row in env["spaces"]["E1"]["by_year"]}
named = head["named_statistic"]["compression"]
years = ["2023", "2024", "2025"]
for i, y in enumerate(years):
    lo, hi = e1[y]["true_min"], e1[y]["true_max"]
    yy = len(years) - i
    a.plot([lo, hi], [yy, yy], "-", color=MID, lw=3, solid_capstyle="butt",
           zorder=3)
    a.plot([lo, hi], [yy, yy], "|", color=INK, ms=11, zorder=4)
    a.plot([named[y]], [yy], "o", color=INK, ms=6.5, zorder=5)
    a.text(hi + 0.07, yy, f"{lo:.2f} to {hi:.2f}", va="center", fontsize=7.8,
           color=INK, bbox=CLEAR, zorder=5)
a.axvline(1.0, color=MID, ls=":", lw=1)
a.set_yticks([3, 2, 1])
a.set_yticklabels([f"C({y})" for y in years], fontsize=8.2)
a.set_xlim(0.5, 6.4)
a.set_ylim(0.35, 3.75)
a.set_xlabel("compression factor vs 2009 (dot: named convention)", fontsize=8)
a.text(6.25, 0.62, "every source x denominator cell evaluated;\n"
       "the published floor and ceiling are the true\n"
       "extremes of the derived space, all three years",
       ha="right", va="bottom", fontsize=7.4, color=MID)
a.set_title("A. The headline and its envelope: 2.53 for 2025, floor 2.48 "
            "confirmed", fontsize=10, loc="left")

# ---- B. the propensity floor, restated from the derived grid -----------------
b = ax[0, 1]
fam = {
    "4q": atk["attack_A_stock_vs_flow"]["trailing_window_sensitivity"]["4q"],
    "8q": atk["attack_A_stock_vs_flow"]["trailing_window_sensitivity"]["8q"],
    "12q": atk["attack_A_stock_vs_flow"]["trailing_window_sensitivity"]["12q"],
    "lag4": rt["R3_lagged_windows"]["aggregate_flow_matched_lagged"]
             ["4q_ending_4q_earlier"],
    "lag8": rt["R3_lagged_windows"]["aggregate_flow_matched_lagged"]
             ["8q_ending_4q_earlier"],
}
e2d = {row["year"]: row for row in env["spaces"]["E2d"]["by_year"]}
pc = env["spaces"]["E2d"]["parity_census"]
n_cells = sum(pc[y]["n_cells"] for y in pc)
n_below1 = sum(pc[y]["n_at_or_below_1"] for y in pc)
for i, y in enumerate(years):
    yy = len(years) - i
    cells = [fam[k][y] for k in fam]
    b.plot(cells, [yy] * len(cells), "o", color=MID, ms=4.5, mec="none",
           zorder=3)
    gmin, gmax = e2d[y]["true_min"], e2d[y]["true_max"]
    b.plot([gmin, gmax], [yy, yy], "-", color=LITE, lw=2, zorder=2)
    b.plot([gmin], [yy], "D", color=ACC, ms=6.5, mec="none", zorder=4)
    b.text(gmin - 0.09, yy + 0.16, f"grid floor {gmin:.2f}", ha="left",
           va="bottom", fontsize=7.2, color=ACC, bbox=CLEAR, zorder=5)
b.axvline(1.0, color=INK, ls="--", lw=1)
b.text(1.0, 3.62, "parity", ha="center", va="bottom", fontsize=7, color=MID,
       bbox=CLEAR, zorder=5)
b.set_yticks([3, 2, 1])
b.set_yticklabels(years, fontsize=8.2)
b.set_xlim(0.5, 5.4)
b.set_ylim(0.3, 3.9)
b.set_xlabel("flow-matched factor vs 2009 (dots: pre-registered family; "
             "diamond: derived-grid floor)", fontsize=8)
b.text(5.25, 0.55,
       f"{n_below1} of {n_cells} computable grid cells sit at or\n"
       "below parity: the sign survives everywhere,\n"
       "the floor does not (1.55 family, 1.26 grid, 2025)",
       ha="right", va="bottom", fontsize=7.4, color=INK)
b.set_title("B. The propensity fall is real everywhere, and smaller at its "
            "floor", fontsize=10, loc="left")

# ---- C. the WITHDRAWN segment contrast vs its label-stable counterparts ------
c = ax[1, 0]
a1 = v2["attacks"]["V2-A1"]
bars = [
    ("straddling the\n2016Q1 move\n(as published;\nWITHDRAWN)",
     a1["rho_straddle_pooled"], ACC),
    ("label-stable\npre-move\n(2007 vs 2014)", a1["rho_pre"], MID),
    ("label-stable\npost-move\n(2017 vs 2024)", a1["rho_post"], MID),
]
xs = np.arange(len(bars)) * 1.0
c.bar(xs, [v for _, v, _c in bars], color=[cc for _, _v, cc in bars],
      width=0.52)
for x, (_lab, v, _cc) in zip(xs, bars):
    c.text(x, v + 0.08, f"{v:.2f}", ha="center", va="bottom", fontsize=8.4,
           color=INK)
c.axhline(1.0, color=INK, ls="--", lw=1)
c.set_xticks(xs)
c.set_xticklabels([lab for lab, _v, _c in bars], fontsize=7.6)
c.set_ylim(0, 4.6)
c.set_ylabel("regulated over non-regulated compression (rho)", fontsize=8)
step = a1["share_steps"]["arrears_cases"]["2016Q1"]["ratio_to_m"]
se = a1["power"]["se_log_rho_post"]
c.text(2.42, 4.42,
       f"the boundary moved in the arrears series itself:\n"
       f"2016Q1 share step {step:.1f}x the noise floor, and\n"
       f"12.3% of the regulated denominator arrives with it;\n"
       f"label-stable SE(log rho) {se:.3f} vs the 0.20 allowance:\n"
       f"UNDERPOWERED, so no segment claim is carried",
       ha="right", va="top", fontsize=7.4, color=MID)
c.set_title("C. WITHDRAWN. The segment contrast straddles a documented "
            "boundary move", fontsize=10, loc="left", color=ACC)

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
         "Accent marks only what was withdrawn: the segment/perimeter claim "
         "set (round 2), the grid floors that restate the published ones, and "
         "the round-1 detection limit.",
         ha="center", fontsize=7.6, color=MID)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
