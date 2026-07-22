"""UK-22 visual abstract: the corrected position, after the adversarial verification pass.

Four panels, each carrying one verified fact read from the released JSONs:
  A  the measurement that survives   results/headline.json, results/attack.json
  B  the withdrawn behavioural leg   results/redteam_fixes.json (M1 leave-one-out)
  C  the inverted tier B result      results/redteam_fixes.json (M2)
  D  the honest null, with its MDE   results/redteam_fixes.json (M4)

The accent colour is used only to mark what failed or was withdrawn. Nothing the
verification pass retired is illustrated as if it still stood: panels B and C show the
naive value beside the corrected one, because the correction is the point. Deterministic;
nothing is resampled here, every value is read from disk.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RES = Path(__file__).resolve().parent.parent / "results"
FIG = Path(__file__).resolve().parent.parent / "figures"
FIG.mkdir(exist_ok=True)

head = json.loads((RES / "headline.json").read_text())
atk = json.loads((RES / "attack.json").read_text())
rt = json.loads((RES / "redteam_fixes.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
# opaque backing for any label a reference line would otherwise run through
CLEAR = dict(facecolor="white", edgecolor="none", pad=1.4)
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(12.4, 8.2))
fig.suptitle("Who holds the GB connection queue: the position after adversarial verification",
             fontsize=13.5, y=0.983)

# ---- A. the measurement, across the pre-specified detector range -------------
a = ax[0, 0]
sp = atk["attack_1_spv"]
rows = [
    ("maximal detector\n(quoted in the abstract)", sp["maximal"]["residual_share"] * 100,
     sp["maximal"]["residual_standalone_gw"], INK),
    ("primary detector and\n3-year age test jointly", atk["joint_attack"]["share"] * 100,
     atk["joint_attack"]["thin_standalone_gw"], MID),
    ("primary detector\n(pre-specified verdict)", sp["primary"]["residual_share"] * 100,
     sp["primary"]["residual_standalone_gw"], MID),
    ("strict detector", sp["strict"]["residual_share"] * 100,
     sp["strict"]["residual_standalone_gw"], MID),
    ("raw measure, ignores\ngroup affiliation", head["headline"]["share_of_full_register"] * 100,
     head["headline"]["thin_gw"], LITE),
]
ys = list(range(len(rows)))
a.barh(ys, [r[1] for r in rows], color=[r[3] for r in rows], height=0.58)
for y, (_lab, v, gw, _c) in zip(ys, rows):
    a.text(v + 0.4, y, f"{v:.2f} pc, {gw:.2f} GW", va="center", fontsize=8, color=INK,
           bbox=CLEAR, zorder=5)
a.set_yticks(ys)
a.set_yticklabels([r[0] for r in rows], fontsize=7.6)
for xv, lab in ((atk["threshold_overturned"] * 100, "overturn\nthreshold"),
                (atk["threshold_survives"] * 100, "survives\nthreshold")):
    a.axvline(xv, color=MID, ls=":", lw=1)
    a.text(xv - 0.3, 5.05, lab, ha="right", va="top", fontsize=7, color=MID)
a.set_xlim(0, 22.5)
a.set_ylim(-0.65, 5.15)
a.set_xlabel("share of the 691.37 GW register held behind a thin balance sheet (per cent)",
             fontsize=8)
a.set_title("A. The measurement survives, cut to a quarter to a half",
            fontsize=10, loc="left")

# ---- B. the withdrawn behavioural leg: one holder of 103 --------------------
b = ax[0, 1]
m1 = rt["M1_behavioural_validation"]
pub1 = m1["baseline_thin_standalone"]
loo = m1["leave_one_out_top12"]
BIG = "548 UK INVESTMENT HOLDINGS LIMITED"
big_rr = m1["excl_largest_holder"]["rate_ratio"]
others = [e["rate_ratio"] for e in loo if e["dropped"] != BIG]
olo, ohi = min(others), max(others)

b.axvspan(olo, ohi, ymin=0.24, ymax=0.42, color=LITE, lw=0)
b.plot(others, [0.0] * len(others), "o", color=MID, ms=5, mec="none", zorder=3)
b.plot([big_rr], [0.0], "o", color=ACC, ms=8.5, mec="none", zorder=4)
b.plot([pub1["rate_ratio"]], [1.0], "o", color=LITE, ms=8.5, mec=MID, mew=0.9, zorder=3)
b.axvline(1.0, color=INK, ls="--", lw=1, ymin=0.33, ymax=1.0)

b.text(pub1["rate_ratio"] + 0.14, 1.0,
       f"{pub1['rate_ratio']:.2f}   {pub1['exits']} exits on {pub1['at_risk']},\n"
       f"but from only {pub1['distinct_developers_exiting']} of "
       f"{pub1['distinct_developers_at_risk']} developers",
       ha="left", va="center", fontsize=7.4, color=MID)
b.text(1.06, 1.62, "no difference from\nsubstantive filers", ha="left", va="top",
       fontsize=7, color=INK)
b.text((olo + ohi) / 2, 0.26, f"other 102 holders\n{olo:.2f} to {ohi:.2f}",
       ha="center", va="bottom", fontsize=7.4, color=MID)
b.text(0.30, -0.20,
       f"drop {BIG}\n{big_rr:.2f}   ({m1['excl_largest_holder']['exits']} exits on "
       f"{m1['excl_largest_holder']['at_risk']}, Fisher p = "
       f"{m1['excl_largest_holder']['fisher_p']:.2f})",
       ha="left", va="top", fontsize=7.4, color=ACC)
b.set_xlim(0, 5.0)
b.set_ylim(-0.95, 1.75)
b.set_yticks([0.0, 1.0])
b.set_yticklabels(["leave one\nholder out", "as first\ncomputed"], fontsize=7.6)
b.set_xlabel("thin-standalone exit rate ratio against substantive filers", fontsize=8)
b.set_title("B. WITHDRAWN. 14 of 17 exits are a single company",
            fontsize=10, loc="left", color=ACC)

# ---- C. the tier B result inverts -------------------------------------------
c = ax[1, 0]
m2 = rt["M2_tier_b"]
pub2, exc2 = m2["baseline_B_minimal"], m2["tierB_excl_largest_holder"]
base = pub2["baseline_rate"] * 100
xs = [0.0, 0.9]
c.bar(xs, [pub2["rate"] * 100, exc2["rate"] * 100], color=[ACC, INK], width=0.42)
c.axhline(base, color=MID, ls="--", lw=1.1)
c.text(1.45, base + 0.07,
       f"tier C baseline {base:.2f} pc\n{pub2['baseline_exits']} exits on "
       f"{pub2['baseline_at_risk']:,}",
       va="bottom", ha="left", fontsize=7.4, color=MID)
c.text(xs[0], pub2["rate"] * 100 + 0.10,
       f"{pub2['rate']*100:.2f} pc\nrate ratio {pub2['rate_ratio']:.2f}\n"
       f"Fisher p = {pub2['fisher_p']:.5f}",
       ha="center", va="bottom", fontsize=7.6, color=ACC)
c.text(xs[1], exc2["rate"] * 100 + 0.10,
       f"{exc2['rate']*100:.2f} pc\nrate ratio {exc2['rate_ratio']:.2f}\n"
       f"Fisher p = {exc2['fisher_p']:.2f}",
       ha="center", va="bottom", fontsize=7.6, color=INK, bbox=CLEAR, zorder=5)
c.set_xticks(xs)
c.set_xticklabels([f"as published\n{pub2['exits']} exits on {pub2['at_risk']},\n"
                   f"{pub2['distinct_developers_exiting']} developers",
                   f"excluding that one holder\n{exc2['exits']} exits on {exc2['at_risk']},\n"
                   f"{exc2['distinct_developers_exiting']} developers"], fontsize=7.6)
c.set_xlim(-0.45, 2.6)
c.set_ylim(0, 4.6)
c.set_ylabel("queue-exit rate per snapshot interval (per cent)", fontsize=8)
c.set_title("C. WITHDRAWN. Tier B inverts to below the substantive rate",
            fontsize=10, loc="left", color=ACC)

# ---- D. the honest null, reported with its minimum detectable effect ---------
d = ax[1, 1]
m4 = rt["M4_carveout_null_mde"]
rate, lo, hi = m4["rate"] * 100, m4["wilson_lo"] * 100, m4["wilson_hi"] * 100
b0 = m4["baseline_rate"] * 100
mde_rate = b0 * m4["mde_rate_ratio_80pc"]

d.axvspan(mde_rate, 5.4, color=ACC, alpha=0.10, lw=0)
d.axvline(mde_rate, color=ACC, ls="--", lw=1.2)
d.axvline(b0, color=MID, ls="--", lw=1.1)
d.errorbar([rate], [1.05], xerr=[[rate - lo], [hi - rate]], fmt="o", color=INK,
           ms=7, capsize=4, lw=1.4, zorder=4)
d.text(rate, 1.17,
       f"carved-out entities {rate:.2f} pc\n{m4['exits']} exits on {m4['at_risk']} intervals, "
       f"{m4['distinct_developers_exiting']} of {m4['distinct_developers_at_risk']} developers",
       ha="center", va="bottom", fontsize=7.6, color=INK, bbox=CLEAR, zorder=5)
d.text(rate, 0.94,
       f"Wilson 95 per cent {lo:.2f} to {hi:.2f}\n"
       f"rate ratio {m4['rate_ratio']:.2f}, Fisher p = {m4['fisher_p']:.2f}",
       ha="center", va="top", fontsize=7.4, color=MID, bbox=CLEAR, zorder=5)
d.text(b0 - 0.08, 1.94, "substantive\nfilers 1.10 pc", ha="right", va="top",
       fontsize=7.4, color=MID)
d.text(mde_rate + 0.10, 1.94,
       f"only a difference of {m4['mde_rate_ratio_80pc']:.2f}-fold\nor larger is detectable "
       f"in this cell\n(80 per cent power, alpha 0.05)",
       ha="left", va="top", fontsize=7.4, color=ACC)
d.set_xlim(0, 5.4)
d.set_ylim(0.35, 2.0)
d.set_yticks([])
d.set_xlabel("queue-exit rate per snapshot interval (per cent)", fontsize=8)
d.set_title("D. The null the paper keeps, with what it could have detected",
            fontsize=10, loc="left")

fig.tight_layout(rect=[0, 0.045, 1, 0.952])
fig.text(0.5, 0.026,
         "NESO TEC Register, 7 snapshots from 2023-02-14 to 2026-07-17; DESNZ REPD; "
         "Companies House bulk register. Open data, seeded, reproducible.",
         ha="center", fontsize=7.6, color=MID)
fig.text(0.5, 0.008,
         "Attack thresholds in panel A were fixed before the attacked values were computed. "
         "Seven claims were withdrawn at verification; none of them is illustrated as standing.",
         ha="center", fontsize=7.6, color=MID)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
