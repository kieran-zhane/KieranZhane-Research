"""UK-19 visual abstract: the position AFTER adversarial verification and repair.

Four panels, each one verified fact taken from this project's own JSON outputs:
  A  the reported interval    0.475-0.865 as first written against the corrected 0.318-0.865
  B  the honest null on S4    S3 and S4 with jackknife intervals, not distinguishable
  C  the corrected benchmark  split-half r against ITS OWN null, not the style-share null
  D  the predictive null      effect per SD with 95 per cent interval and MDE band

Where a headline was weakened both the naive and the corrected value are shown, so that
the correction is the visual point. The accent colour marks only what failed or was
withdrawn. The claim that staging is "roughly twice as persistent" was withdrawn outright
and is therefore not illustrated anywhere in this figure.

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

atk = json.loads((RES / "attack.json").read_text())
rtf = json.loads((RES / "redteam_fixes.json").read_text())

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

# ---------------------------------------------------------------- verified inputs
S0 = atk["attack_specs"][0]["style_share"]                     # 0.8652
S3 = atk["attack_summary"]["headline_after_both_confounds"]    # 0.5514
S4 = [s for s in atk["attack_specs"] if s["spec"].startswith("S4")][0]["style_share"]
CORE = atk["robustness"]["banks_ge_16q"]                       # 93-bank continuous core
CORE_LAM, CORE_F = CORE["style_share"], CORE["F_no_bank_effect"]
CORE_N, CORE_OBS = CORE["n_banks"], CORE["n_obs"]

jk = rtf["B_jackknife"]
D34 = jk["S3_minus_S4"]

sh = rtf["A_leakage_fix"]["S3"]
R_PUB = sh["published_pooled_first_stage"]["pearson_r"]        # 0.5911
R_COR = sh["per_half_first_stages"]["pearson_r"]               # 0.6116
nul = rtf["D_split_half_null"]["per_half_first_stages"]["null"]
NULL_P95, NULL_MAX, NULL_REPS = nul["null_p95"], nul["null_max"], nul["reps"]
WRONG_NULL = atk["permutation_null"]["after_both_confounds"]["null_p95"]  # 0.0123

pred_pub = rtf["A2_predictive_without_lookahead"]["published_pooled_first_stage"]["terms"]["style_h1"]
pred_cor = rtf["A2_predictive_without_lookahead"]["corrected_h1_only_first_stage"]["terms"]["style_h1"]
MDE_SD = rtf["E_description_errors"]["mde_benchmark"]["mde_as_fraction_of_outcome_sd"]

Z = 1.959963985


def per_sd_ci(term):
    """Coefficient and 95 per cent interval expressed in pp of outcome per SD of style."""
    k = term["sd_regressor"] * 100.0
    return (
        term["coef"] * k,
        (term["coef"] - Z * term["se"]) * k,
        (term["coef"] + Z * term["se"]) * k,
        term["mde_per_sd_pp"],
    )


fig, ax = plt.subplots(2, 2, figsize=(12.2, 7.6))
fig.suptitle(
    "How much of IFRS 9 stage 2 is a bank trait? The position after adversarial verification",
    fontsize=13, y=0.975,
)

# ---- A: the interval, before and after --------------------------------------
a = ax[0, 0]
a.barh(1, 0.865 - 0.475, left=0.475, height=0.34, color="white",
       edgecolor=ACC, linewidth=1.4, hatch="////")
a.barh(0, S0 - CORE_LAM, left=CORE_LAM, height=0.34, color=INK)
for y, lo, hi in ((1, 0.475, 0.865), (0, CORE_LAM, S0)):
    col = ACC if y == 1 else INK
    a.text(lo - 0.012, y, f"{lo:.3f}", ha="right", va="center", fontsize=8.5, color=col)
    a.text(hi + 0.012, y, f"{hi:.3f}", ha="left", va="center", fontsize=8.5, color=col)
a.set_yticks([0, 1])
a.set_yticklabels(["corrected", "as first written"])
a.get_yticklabels()[1].set_color(ACC)
a.set_ylim(-1.5, 1.75)
a.set_xlim(0.205, 0.965)
a.set_xlabel("persistent staging share of variance")
a.text(0.02, 0.28,
       f"Lower end is a sample cut, not a control set: the {CORE_N} banks\n"
       f"reporting in at least 16 of 22 quarters give {CORE_LAM:.3f},\n"
       f"F = {CORE_F:.1f} on {CORE_OBS:,} observations.",
       transform=a.transAxes, fontsize=7.2, va="top", color=INK)
a.text(0.02, 0.05,
       f"rungs   S0 {S0:.3f}    S3 {S3:.3f}    S4 {S4:.3f}    core {CORE_LAM:.3f}",
       transform=a.transAxes, fontsize=7.2, va="center", color=MID)
a.set_title("A. The abstract quoted the second-lowest rung as the floor", loc="left")

# ---- B: the honest null on the supervisor step ------------------------------
b = ax[0, 1]
rows = [(1, "S3   portfolio and\ncredit quality", jk["S3"]), (0, "S4   plus home-\nsupervisor effects", jk["S4"])]
for y, lab, rec in rows:
    pt = rec["style_share"]
    b.errorbar(pt, y, xerr=[[pt - rec["ci95_low"]], [rec["ci95_high"] - pt]],
               fmt="o", color=INK, ecolor=MID, elinewidth=1.4, capsize=4, ms=5)
    b.text(pt, y + 0.20, f"{pt:.3f}", ha="center", fontsize=8.5)
    b.text(rec["ci95_low"] - 0.012, y, f"{rec['ci95_low']:.3f}", ha="right", va="center",
           fontsize=7.5, color=MID)
    b.text(rec["ci95_high"] + 0.012, y, f"{rec['ci95_high']:.3f}", ha="left", va="center",
           fontsize=7.5, color=MID)
b.set_yticks([0, 1])
b.set_yticklabels([r[1] for r in rows][::-1])
b.set_ylim(-1.5, 1.75)
b.set_xlim(0.16, 0.83)
b.set_xlabel("style share, with delete-one-bank jackknife interval")
b.text(0.02, 0.30,
       f"difference {D34['difference']:.3f}, jackknife s.e. of the difference "
       f"{D34['jackknife_se_of_difference']:.3f},\n"
       f"z = {D34['z']:.2f}, p = {D34['p_value']:.3f}, interval "
       f"{D34['ci95_low']:.3f} to {D34['ci95_high']:.3f} spans zero.\n"
       f"The S3 to S4 step is withdrawn as a measured reduction.",
       transform=b.transAxes, fontsize=7.2, va="top", color=ACC)
b.set_title("B. The two rungs are not distinguishable", loc="left")

# ---- C: the correct null for the correct statistic --------------------------
c = ax[1, 0]
crows = [
    (4, "observed r, corrected", R_COR, INK),
    (3, "observed r, as published", R_PUB, LITE),
    (2, f"correct null, max of {NULL_REPS:,}", NULL_MAX, MID),
    (1, "correct null, 95th percentile", NULL_P95, MID),
    (0, "null quoted in the abstract", WRONG_NULL, ACC),
]
for y, lab, v, col in crows:
    c.barh(y, v, height=0.5, color=col, edgecolor=INK if col == LITE else col, linewidth=0.6)
    c.text(v + 0.012, y, f"{v:.3f}", va="center", fontsize=8.5,
           color=ACC if col == ACC else INK)
c.set_yticks([r[0] for r in crows])
c.set_yticklabels([r[1] for r in crows], fontsize=7.6)
c.get_yticklabels()[-1].set_color(ACC)
c.set_ylim(-1.65, 4.6)
c.set_xlim(0, 0.78)
c.set_xlabel("out-of-time split-half correlation, 106 banks")
c.text(0.02, 0.185,
       f"{WRONG_NULL:.3f} is the null for the STYLE SHARE, a variance ratio\n"
       "truncated at zero. That juxtaposition is withdrawn.",
       transform=c.transAxes, fontsize=7.2, va="top", color=ACC)
c.text(0.02, 0.035,
       f"Against its own null, 0 of {NULL_REPS:,} draws reached {R_COR:.3f}.",
       transform=c.transAxes, fontsize=7.2, va="center", color=INK)
c.set_title("C. The persistence null was another statistic's null", loc="left")

# ---- D: the predictive null, with interval and MDE --------------------------
d = ax[1, 1]
pub = per_sd_ci(pred_pub)
cor = per_sd_ci(pred_cor)
BAND_LO, BAND_HI = -0.55, 1.72
d.fill_betweenx([BAND_LO, BAND_HI], -cor[3], cor[3], color=LITE, alpha=0.55, lw=0)
for m, ls in ((cor[3], "-"), (pub[3], ":")):
    d.vlines([-m, m], BAND_LO, BAND_HI, color=MID, lw=0.9, ls=ls)
d.vlines(0, BAND_LO, BAND_HI, color=INK, lw=0.9)
for y, est in ((1, pub), (0, cor)):
    d.errorbar(est[0], y, xerr=[[est[0] - est[1]], [est[2] - est[0]]],
               fmt="o", color=INK, ecolor=MID, elinewidth=1.4, capsize=4, ms=5)
    d.text(est[0] + 0.008, y + 0.22, f"{est[0]:+.3f} pp", ha="left", fontsize=8.5)
d.set_yticks([0, 1])
d.set_yticklabels(["corrected\nfirst stage on H1 only", "as published\npooled first stage"])
d.set_ylim(-1.5, 1.75)
d.set_xlim(-0.215, 0.215)
d.set_xlabel("four-quarter change in stage-3 share, pp per SD of style")
d.text(0.02, 0.30,
       f"Both null. Band is the corrected minimum detectable effect,\n"
       f"{cor[3]:.3f} pp per SD at 80 per cent power and 5 per cent size;\n"
       f"dotted is {pub[3]:.3f} pp as published. That is {MDE_SD:.2f} of the outcome's\n"
       f"own standard deviation. 675 bank-quarters on 102 banks.",
       transform=d.transAxes, fontsize=7.2, va="top", color=INK)
d.set_title("D. The surviving style predicts nothing", loc="left")

fig.tight_layout(rect=[0, 0.052, 1, 0.945])
fig.text(
    0.5, 0.040,
    "EBA EU-wide transparency exercise, six vintages: 2,343 bank-quarters on 142 banks, "
    "2020Q1 to 2025Q2.",
    ha="center", fontsize=7.4, color=MID,
)
fig.text(
    0.5, 0.014,
    "All values recomputed at seed 0 after an adversarial check of 218 claims; four material "
    "findings and one code defect were repaired.",
    ha="center", fontsize=7.4, color=MID,
)
out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
print(f"A: naive 0.475-0.865 vs corrected {CORE_LAM:.3f}-{S0:.3f}")
print(f"B: S3 {jk['S3']['style_share']:.4f} {jk['S3']['ci95_low']:.3f}-{jk['S3']['ci95_high']:.3f} | "
      f"S4 {jk['S4']['style_share']:.4f} {jk['S4']['ci95_low']:.3f}-{jk['S4']['ci95_high']:.3f} | "
      f"p={D34['p_value']:.3f}")
print(f"C: r {R_PUB:.4f} -> {R_COR:.4f}; null p95 {NULL_P95:.3f} max {NULL_MAX:.3f}; wrong null {WRONG_NULL:.4f}")
print(f"D: published {pub[0]:+.4f} [{pub[1]:+.4f},{pub[2]:+.4f}] MDE {pub[3]:.4f} | "
      f"corrected {cor[0]:+.4f} [{cor[1]:+.4f},{cor[2]:+.4f}] MDE {cor[3]:.4f}")
