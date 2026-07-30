"""UK-35 visual abstract: EPC test-retest reliability, the position AFTER adversarial verification.

Four panels, every number read from this project's own results/*.json (no recomputation,
no randomness). The result was WEAKENED by its pre-specified attacks; the red team NARROWED
an overclaimed novelty and SPLIT a conflated renovation-proof floor. The accent colour marks
ONLY what was corrected, narrowed or split by adversarial verification:

  A  the attack walk-down          raw 51.5/39.9% -> characteristics-identical 31.5/17.4%
                                    -> register-reweighted, retrofit-stripped 24.8/17.8%
                                    (WEAKENED but not overturned; the ladder is honest, no accent)
  B  the split renovation-proof     ACCENT: the single "renovation-proof 7.0%" is split into an
     floor                          assumption-free floor s_G (3.5/3.3%) and a symmetry-assumption
                                    floor 2*s_G (6.96/6.52%) that holds only under symmetric noise
  C  the boundary is where the      ACCENT: raw mandate flip (any cause, 12.4-14.3% E&W band C)
     noise lives                    vs the noise-attributable floor (~2.3%) that is renovation-proof
  D  the reliability verdict        ACCENT foil: quadratic-weighted kappa 0.82/0.89 flatters; the
                                    verdict is unweighted Cohen kappa 0.574/0.757; Landis-Koch does
                                    not transfer. Novelty narrowed to cross-register (Crawley 2019
                                    already did census-scale E&W).

Deterministic, SEED=0, no network: byte-identical on re-run. Writes figures/visual_abstract.png
(separate from the main-text figures/Figure_1_transition.png, which is not touched).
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
rel = json.loads((RES / "reliability.json").read_text())
relx = json.loads((RES / "reliability_extra.json").read_text())
head = json.loads((RES / "headline.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
ACC_FILL = "#e7d3d3"  # pale wash of the accent, colour-blind-safe against the greys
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

def pct(x):
    return f"{x * 100:.1f}%"

# ---------------------------------------------------------------- verified inputs
# Panel A: restriction ladders (attack.json) + least-favourable reweighted cuts.
ew_lad = atk["attack1_england_wales"]["restriction_ladder"]
fr_lad = atk["attack1_france"]["restriction_ladder"]
ew_reweight = atk["attack2_england_wales"]["least_favourable_combined_reweighted_excl_retrofit"]["disagree"]["reweighted_rate"]  # 0.24819
fr_reweight = atk["attack2_france"]["least_favourable_reweighted"]["disagree"]["reweighted_rate"]  # 0.17809
EW_REL_FALL = ew_lad["relative_fall_vs_raw"]  # 0.3886
FR_REL_FALL = fr_lad["relative_fall_vs_raw"]  # 0.5635

# rows top(raw) -> bottom(reweighted); each entry (label, ew_rate, ew_n, fr_rate, fr_n)
LADDER = [
    ("raw, 1-730 days", ew_lad["raw_le2y"]["rate"], ew_lad["raw_le2y"]["n"],
     fr_lad["raw_le2y"]["rate"], fr_lad["raw_le2y"]["n"]),
    ("+ within-method / era", ew_lad["within_method"]["rate"], ew_lad["within_method"]["n"],
     fr_lad["within_era_key_ok"]["rate"], fr_lad["within_era_key_ok"]["n"]),
    ("+ coarse geometry / surface", ew_lad["within_method_core_strict"]["rate"], ew_lad["within_method_core_strict"]["n"],
     fr_lad["plus_surface_strict"]["rate"], fr_lad["plus_surface_strict"]["n"]),
    ("+ full fabric (HEADLINE)", ew_lad["within_method_fabric_strict_HEADLINE"]["rate"], ew_lad["within_method_fabric_strict_HEADLINE"]["n"],
     fr_lad["plus_char_full_strict_HEADLINE"]["rate"], fr_lad["plus_char_full_strict_HEADLINE"]["n"]),
    ("+ register-reweight,\n  retrofit-stripped", ew_reweight, None, fr_reweight, None),
]

# Panel B: split renovation-proof floor (attack.json direction_headline).
ew_dir = atk["attack1_england_wales"]["direction_headline"]
fr_dir = atk["attack1_france"]["direction_headline"]
EW_sG, EW_2sG = ew_dir["share_towards_G"], ew_dir["symmetric_noise_floor_2min"]   # 0.03478, 0.06955
FR_sG, FR_2sG = fr_dir["share_towards_G"], fr_dir["symmetric_noise_floor_2min"]   # 0.03260, 0.06521

# Panel C: per-threshold raw flip vs noise-attributable floor (reliability_extra headline populations).
ew_bf = relx["boundary_noise_floors"]["england_wales"]["headline_char_identical_within_method"]
fr_bf = relx["boundary_noise_floors"]["france"]["headline_char_identical_within_era"]
# carried lower-bound reweighted PRS-C flip (attack2) for the annotation band
EW_PRS_reweight = atk["attack2_england_wales"]["least_favourable_combined_reweighted_excl_retrofit"]["flip_PRS_C_2030"]["reweighted_rate"]  # 0.12442
THRESH = [
    ("E&W  PRS EPC C", ew_bf["band_C_PRS_2030"]["raw_flip_share"], ew_bf["band_C_PRS_2030"]["noise_attributable_floor_2xdown"]),
    ("E&W  MEES E", ew_bf["MEES_E_in_force"]["raw_flip_share"], ew_bf["MEES_E_in_force"]["noise_attributable_floor_2xdown"]),
    ("FR  E-ban 2034", fr_bf["E_ban_2034"]["raw_flip_share"], fr_bf["E_ban_2034"]["noise_attributable_floor_2xdown"]),
    ("FR  F-ban 2028", fr_bf["F_ban_2028"]["raw_flip_share"], fr_bf["F_ban_2028"]["noise_attributable_floor_2xdown"]),
    ("FR  G-ban 2025", fr_bf["G_ban_2025"]["raw_flip_share"], fr_bf["G_ban_2025"]["noise_attributable_floor_2xdown"]),
]

# Panel D: agreement coefficients on the headline populations (reliability_extra).
ew_ac = relx["agreement_coefficients"]["england_wales"]["headline_char_identical_within_method"]
fr_ac = relx["agreement_coefficients"]["france"]["headline_char_identical_within_era"]
# coefficient sets per register: (Cohen, quad-weighted [foil], Gwet AC1, Gwet AC2 quad)
COEF = {
    "England & Wales": (ew_ac["kappa_cohen"], ew_ac["kappa_quadratic_weighted"], ew_ac["gwet_ac1"], ew_ac["gwet_ac2_quadratic"]),
    "France (pooled)": (fr_ac["kappa_cohen"], fr_ac["kappa_quadratic_weighted"], fr_ac["gwet_ac1"], fr_ac["gwet_ac2_quadratic"]),
}
EW_N = ew_ac["n"]
FR_N = fr_ac["n"]

# ================================================================ figure
fig, ax = plt.subplots(2, 2, figsize=(12.6, 9.2))
fig.suptitle(
    "Does the energy label survive being measured twice? EPC test-retest reliability,\n"
    "the position after adversarial verification (result WEAKENED; two claims split / narrowed)",
    fontsize=12.5, y=0.985,
)

# ---- A: the attack walk-down ------------------------------------------------
a = ax[0, 0]
ys = list(range(len(LADDER)))[::-1]  # raw at top
for y, (lab, ew_r, ew_n, fr_r, fr_n) in zip(ys, LADDER):
    a.plot(ew_r, y, marker="o", ms=6, color=INK, zorder=3)
    a.plot(fr_r, y, marker="s", ms=6, color=MID, zorder=3)
# connect
a.plot([r[1] for r in LADDER], ys, color=INK, lw=1.3, zorder=2)
a.plot([r[3] for r in LADDER], ys, color=MID, lw=1.3, ls="--", zorder=2)
for y, (lab, ew_r, ew_n, fr_r, fr_n) in zip(ys, LADDER):
    a.text(ew_r + 0.012, y + 0.14, pct(ew_r), ha="left", va="bottom", fontsize=7.8, color=INK)
    a.text(fr_r - 0.012, y - 0.16, pct(fr_r), ha="right", va="top", fontsize=7.8, color=MID)
a.set_yticks(ys)
a.set_yticklabels([r[0] for r in LADDER], fontsize=7.4)
a.set_ylim(-0.7, len(LADDER) - 0.3)
a.set_xlim(0.10, 0.585)
a.xaxis.set_major_formatter(lambda v, _: f"{v*100:.0f}%")
a.set_xlabel("same-dwelling band-disagreement rate")
a.plot([], [], marker="o", color=INK, lw=1.3, label=f"England & Wales (n {LADDER[0][2]:,} raw)")
a.plot([], [], marker="s", color=MID, lw=1.3, ls="--", label=f"France, 34 dept (n {LADDER[0][4]:,} raw)")
a.legend(loc="upper left", bbox_to_anchor=(0.015, 0.99), fontsize=6.9, frameon=False,
         ncol=1, handlelength=2.4)
a.text(0.015, 0.62,
       f"WEAKENED, not overturned. Both pre-specified\n"
       f"attacks bite: the full-fabric match strips a relative\n"
       f"{EW_REL_FALL*100:.0f}% (E&W) / {FR_REL_FALL*100:.0f}% (France) off the raw rate, and\n"
       f"selection reweighting pulls it lower still — yet a fifth\n"
       f"to a third of identical-fabric repeats still change letter.",
       transform=a.transAxes, fontsize=6.8, va="top", color=INK)
a.set_title("A. The attack walk-down: the number is weakened, honestly", loc="left")

# ---- B: the split renovation-proof floor (RED-TEAM CORRECTION) --------------
b = ax[0, 1]
groups = ["England & Wales", "France (pooled)"]
xg = np.arange(len(groups))
w = 0.34
sG_vals = [EW_sG, FR_sG]
s2_vals = [EW_2sG, FR_2sG]
b.bar(xg - w / 2, sG_vals, w, color=INK)
b.bar(xg + w / 2, s2_vals, w, color=ACC_FILL, edgecolor=ACC, hatch="////", linewidth=1.2)
for x, v in zip(xg - w / 2, sG_vals):
    b.text(x, v + 0.0022, pct(v), ha="center", va="bottom", fontsize=8, color=INK)
for x, v in zip(xg + w / 2, s2_vals):
    b.text(x, v + 0.0022, pct(v), ha="center", va="bottom", fontsize=8, color=ACC, fontweight="bold")
b.set_xticks(xg)
b.set_xticklabels(groups)
b.set_ylim(0, 0.118)
b.yaxis.set_major_formatter(lambda v, _: f"{v*100:.0f}%")
b.set_ylabel("renovation-proof disagreement floor")
b.text(0.015, 0.985,
       "SPLIT by the red team. The single \"renovation-proof 7.0%\" was one number\n"
       "doing two jobs, now separated:\n"
       "   left bar,  solid  —  assumption-free floor s_G (downward moves): needs NO\n"
       "        assumption, since renovation cannot make a dwelling worse.\n"
       "   right bar, hatched  —  symmetry-assumption floor 2·s_G: the symmetric\n"
       "        assessor-noise floor, holds ONLY if noise is symmetric.",
       transform=b.transAxes, fontsize=6.7, va="top", color=ACC)
b.set_title("B. The renovation-proof floor, split into its two claims", loc="left")

# ---- C: the boundary is where the noise lives (RED-TEAM DISTINCTION) --------
c = ax[1, 0]
yc = np.arange(len(THRESH))[::-1]
hw = 0.36
raw_vals = [t[1] for t in THRESH]
noi_vals = [t[2] for t in THRESH]
c.barh(yc + hw / 2, raw_vals, hw, color=LITE, edgecolor=MID, linewidth=0.6,
       label="raw mandate flip — legal status differs, ANY cause")
c.barh(yc - hw / 2, noi_vals, hw, color=ACC_FILL, edgecolor=ACC, hatch="\\\\\\\\", linewidth=1.1,
       label="noise-attributable floor (2×downward) — renovation-proof")
for y, v in zip(yc + hw / 2, raw_vals):
    c.text(v + 0.0016, y, pct(v), va="center", ha="left", fontsize=7.6, color=INK)
for y, v in zip(yc - hw / 2, noi_vals):
    c.text(v + 0.0016, y, pct(v), va="center", ha="left", fontsize=7.6, color=ACC)
c.set_yticks(yc)
c.set_yticklabels([t[0] for t in THRESH], fontsize=7.6)
c.set_ylim(-0.7, len(THRESH) - 0.3)
c.set_xlim(0, 0.175)
c.xaxis.set_major_formatter(lambda v, _: f"{v*100:.0f}%")
c.set_xlabel("share of characteristics-identical pairs")
c.legend(loc="lower right", fontsize=6.9, frameon=False)
c.text(0.30, 0.965,
       f"The mandate boundary is where the wobble lands. At the proposed EPC C line,\n"
       f"{EW_PRS_reweight*100:.1f}% (reweighted) to {THRESH[0][1]*100:.1f}% (unweighted) of E&W pairs flip legal status for\n"
       f"any cause; only ~{THRESH[0][2]*100:.1f}% is the renovation-proof noise floor at that boundary.",
       transform=c.transAxes, fontsize=6.8, va="top", ha="left", color=INK)
c.set_title("C. The mandate boundary: any-cause flip vs the renovation-proof floor", loc="left")

# ---- D: the reliability verdict and the kappa paradox -----------------------
d = ax[1, 1]
labels = ["Cohen κ\n(verdict)", "quad-weighted κ\n(FOIL)", "Gwet AC1", "Gwet AC2 (quad)"]
xd = np.arange(len(labels))
wD = 0.38
ew_c = COEF["England & Wales"]
fr_c = COEF["France (pooled)"]
# bar colours: verdict INK, foil ACC-hatch, AC1 MID, AC2 LITE
face_ew = [INK, ACC_FILL, MID, LITE]
face_fr = [INK, ACC_FILL, MID, LITE]
for i, (v_ew, v_fr) in enumerate(zip(ew_c, fr_c)):
    kw = dict(edgecolor=ACC, hatch="////", linewidth=1.1) if i == 1 else dict(edgecolor=INK, linewidth=0.5)
    d.bar(i - wD / 2, v_ew, wD, color=face_ew[i], **kw)
    d.bar(i + wD / 2, v_fr, wD, color=face_fr[i], **{**kw, "linewidth": kw["linewidth"]})
    d.text(i - wD / 2, v_ew + 0.012, f"{v_ew:.3f}", ha="center", va="bottom", fontsize=6.9,
           color=ACC if i == 1 else INK)
    d.text(i + wD / 2, v_fr + 0.012, f"{v_fr:.3f}", ha="center", va="bottom", fontsize=6.9,
           color=ACC if i == 1 else MID)
d.set_xticks(xd)
d.set_xticklabels(labels, fontsize=7.0)
d.get_xticklabels()[1].set_color(ACC)
d.set_ylim(0, 1.06)
d.set_ylabel("agreement beyond chance")
d.axhline(0.60, color=MID, lw=0.7, ls=":")
d.text(3.48, 0.61, "Landis-Koch\n“substantial” line", fontsize=6.2, color=MID, va="bottom", ha="right")
d.plot([], [], "s", color=INK, ms=7, label=f"England & Wales (n {EW_N:,})")
d.plot([], [], "s", color=MID, ms=7, label=f"France, pooled (n {FR_N:,})")
d.legend(loc="upper left", fontsize=6.8, frameon=False)
d.text(0.015, 0.60,
       "Kappa paradox. Quadratic-weighted κ (0.82 / 0.89) forgives the one-band wobble\n"
       "that is exactly what flips the mandate — it is a FOIL, not the verdict. The verdict is\n"
       "unweighted Cohen κ: 0.574 (E&W) / 0.757 (France). Landis-Koch labels do not transfer\n"
       "to a policy boundary. Novelty NARROWED: cross-register, not “first census-scale”\n"
       "(Crawley 2019 already measured census-scale E&W).",
       transform=d.transAxes, fontsize=6.6, va="top", color=INK)
d.set_title("D. The reliability verdict, with the weighted-kappa foil", loc="left")

fig.tight_layout(rect=[0, 0.052, 1, 0.935])
fig.text(
    0.5, 0.036,
    "Two national repeat-certificate registers: England & Wales domestic EPC (23,568,263 certificates) and the French ADEME DPE "
    "open register (3,857,497 rows, 34 departements).",
    ha="center", fontsize=7.2, color=MID,
)
fig.text(
    0.5, 0.014,
    "Short-interval (1-730 day) same-dwelling repeats, within-method and characteristics-identical. Every value read at seed 0 from "
    "results/{attack,reliability,reliability_extra,headline}.json; accent marks only what was split or narrowed by the red team.",
    ha="center", fontsize=7.2, color=MID,
)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=300)
print("wrote", out)
print(f"A  E&W raw {LADDER[0][1]:.4f} -> headline {LADDER[3][1]:.4f} -> reweighted {ew_reweight:.4f}; "
      f"FR raw {LADDER[0][3]:.4f} -> headline {LADDER[3][3]:.4f} -> reweighted {fr_reweight:.4f}")
print(f"B  s_G E&W {EW_sG:.4f} / FR {FR_sG:.4f}   2*s_G E&W {EW_2sG:.4f} / FR {FR_2sG:.4f}  (SPLIT)")
print(f"C  E&W PRS-C raw {THRESH[0][1]:.4f} noise {THRESH[0][2]:.4f} (reweighted flip {EW_PRS_reweight:.4f}); "
      f"MEES-E raw {THRESH[1][1]:.4f} noise {THRESH[1][2]:.4f}")
print(f"D  Cohen E&W {ew_c[0]:.4f} / FR {fr_c[0]:.4f}; quad-weighted foil {ew_c[1]:.4f} / {fr_c[1]:.4f}; "
      f"AC1 {ew_c[2]:.4f}/{fr_c[2]:.4f}; AC2 {ew_c[3]:.4f}/{fr_c[3]:.4f}")
