"""UK-39 visual abstract: the position AFTER adversarial verification.

Four panels, every number read from this project's own JSON outputs. The four
pre-named demonstrations SURVIVED both attacks; the census is WEAKENED; the red
team CORRECTED the Freddie detector-ranking claim and added a forecasting payoff.

  A  four registers manufacture the break on cue     (results/headline.json)
  B  the forecasting cost, the new IJF payoff         (results/forecasting_demo.json)
  C  the Freddie detector correction (red-team point) (results/headline.json detector_reading)
  D  what survived / what weakened, with HAC warrant  (results/attack.json, robustness_sc.json,
                                                        schema_chronology.json)

The accent colour marks ONLY the withdrawn/corrected claim: the "birthday ranks
first / binseg F = 1280" reading is shown struck through and tagged WITHDRAWN in
Panel C, not omitted. Deterministic, SEED=0, no randomness, no network: byte-
identical on re-run.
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
fc = json.loads((RES / "forecasting_demo.json").read_text())
rb = json.loads((RES / "robustness_sc.json").read_text())
sc = json.loads((RES / "schema_chronology.json").read_text())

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


def ym_to_year(s):
    """'YYYYMM' or 'YYYY-MM' -> decimal year at mid-month."""
    s = s.replace("-", "")
    y, m = int(s[:4]), int(s[4:6])
    return y + (m - 0.5) / 12.0


# ---------------------------------------------------------------- verified inputs
# Panel A: manufactured jumps, documented true change zero
JUMPS = hl["headline"]["manufactured_jumps_pp"]            # freddie/hmda/epc/dpe
FR_J, HM_J = JUMPS["freddie"], JUMPS["hmda"]
EP_J, DP_J = JUMPS["epc"], JUMPS["dpe"]
LF_REG = hl["headline"]["least_favourable_register"]      # "freddie"
LF_J = hl["headline"]["least_favourable_jump_pp"]         # 0.231
HM_2P = hl["registers"]["hmda"]["two_point_discontinuity"]  # True
HM_17 = hl["registers"]["hmda"]["value_2017"] * 100.0     # 0.0 pp
HM_18 = hl["registers"]["hmda"]["value_2018"] * 100.0     # 15.25 pp
NPERM = hl["permutations"]                                # 9999

# Panel B: forecasting cost
fh = fc["headline"]
RMSE_A, RMSE_N = fh["rmse_aware"], fh["rmse_naive"]       # 0.02638 / 0.03097
PCT_H1 = fh["rmse_pct_increase"]                          # 17.43
N_FC = fh["n_forecasts"]                                  # 64
DM = fh["dm_stat"]                                        # 1.577
P_A, P_N = fh["p_aware_mode"], fh["p_naive_mode"]         # 2 / 1
PCT_H3 = fc["robustness"]["longer_horizon_h3"]["rmse_pct_increase"]     # 14.72
PCT_12 = fc["robustness"]["alt_start_2012_h1"]["rmse_pct_increase"]     # 17.54
AR1_NOTE = fc["honesty_notes"][2]  # "For a plain AR(1) the reset is roughly neutral..."

# Panel C: the corrected Freddie detector reading
dr = hl["registers"]["freddie"]["detector_reading"]
DOM_BREAK = dr["dominant_break"]                          # "202004"
DOM_SUPF = dr["dominant_break_supF"]                      # 146.6
CUSUM = dr["cusum_argmax"]                                # "202003"
BD_BREAK = dr["birthday_break"]                           # "201402"
BD_LOCAL_SUPF = dr["birthday_local_supF"]                 # 760.5
BD_IS_DOM = dr["birthday_is_dominant_break"]              # False
BD_BINSEG_F = dr["birthday_binseg_node"]["F_on_subsample"]        # 1280.1  (WITHDRAWN)
BD_BINSEG_SD = dr["birthday_binseg_node"]["subsample_resid_sd_pp"]  # 0.044
ROOT_SD = hl["registers"]["freddie"]["global_battery"]["binseg_detection_order"][0]["subsample_resid_sd_pp"]  # 0.559

# Panel D: survives / weakened + HAC warrant
OUTCOME = atk["overall_attack_outcome"]                   # "WEAKENED"
ALL_PASS = atk["attack2_backfill"]["all_demonstration_fields_pass"]  # True
N_BACKFILL = len(atk["attack2_backfill"]["exhibits_where_backfill_breaks_the_reading"])  # 3
# Freddie instrument births: reporting_only + phenomenon_linked rows; count phenomenon_linked
fr_rows = [c for c in sc["classification"] if c["register"] == "Freddie"]
fr_instr = [c for c in fr_rows if c["class"] in ("reporting_only", "phenomenon_linked")]
FR_INSTR_N = len(fr_instr)                                # 4
FR_PHEN_N = sum(c["class"] == "phenomenon_linked" for c in fr_instr)  # 2
N_DEMOS = len(atk["attack2_backfill"]["demonstration_field_tests"])  # 4
EP_WALD = rb["epc_mains_gas_flag"]["hac_wald_chi2_1"]     # 10085.6
DP_WALD = rb["dpe_surface_habitable_logement"]["hac_wald_chi2_1"]  # 51090.1
WALD_THRESH = rb["threshold"]["chi2_1_95"]               # 3.841459

# =============================================================================
fig, ax = plt.subplots(2, 2, figsize=(12.6, 8.4))
fig.suptitle(
    "Field birthdays manufacture structural breaks: the position after adversarial verification",
    fontsize=13.5, y=0.978,
)

# ---- A: four registers manufacture the break on cue -------------------------
a = ax[0, 0]
rows = [
    (3, "France DPE\nsurface_habitable_logement", DP_J, INK, "break test"),
    (2, "UK EPC\nmains_gas_flag", EP_J, INK, "break test"),
    (1, "HMDA (DC)\napplicant_age_above_62", HM_J, MID, "2-point discontinuity"),
    (0, f"Freddie SFLLD\nborrower_assistance  (least fav.)", FR_J, MID, "break test"),
]
XMIN = 0.1
for y, lab, v, col, kind in rows:
    a.hlines(y, XMIN, v, color=col, lw=2.0, zorder=2)
    a.scatter([v], [y], s=42, color=col, zorder=3)
    a.text(v * 1.18, y, f"+{v:.2f} pp", va="center", ha="left", fontsize=8.8, color=INK)
    a.text(XMIN * 1.05, y + 0.30, kind, va="center", ha="left", fontsize=6.6,
           color=MID, style="italic")
a.set_xscale("log")
a.set_xlim(XMIN, 700)
a.set_ylim(-0.75, 3.9)
a.set_yticks([r[0] for r in rows])
a.set_yticklabels([r[1] for r in rows], fontsize=7.4)
a.set_xlabel("manufactured jump at the documented schema event (pp, log scale)")
a.axvline(1.0, color=LITE, lw=0.6, ls=":")
a.text(0.02, 0.135,
       f"Documented true change = 0.000 pp at every event, witnessed within register.\n"
       f"HMDA: two annual points ({HM_17:.2f} pp in 2017, {HM_18:.2f} pp in 2018) host a\n"
       f"discontinuity, not a break battery. Freddie is the least-favourable register.",
       transform=a.transAxes, fontsize=6.9, va="top", color=INK)
a.set_title("A. Four registers break on cue against a true change of zero", loc="left")

# ---- B: the forecasting cost (the new IJF payoff) ---------------------------
b = ax[0, 1]
bars = [(1, "schema-aware\n(no window reset)", RMSE_A, INK),
        (0, "schema-naive\n(resets on the artefact break)", RMSE_N, MID)]
for y, lab, v, col in bars:
    b.barh(y, v, height=0.5, color=col)
    b.text(v + 0.0006, y, f"{v:.4f}", va="center", ha="left", fontsize=9, color=INK)
b.set_yticks([0, 1])
b.set_yticklabels([bars[1][1], bars[0][1]], fontsize=7.6)
b.set_ylim(-1.55, 1.55)
b.set_xlim(0, 0.041)
b.set_xlabel("one-step D90+ RMSFE, pseudo-real-time, pre-COVID eval")
b.annotate(
    f"+{PCT_H1:.1f}%",
    xy=(RMSE_N, 0), xytext=(RMSE_A, 0.5),
    fontsize=11, color=INK, fontweight="bold",
    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.1),
)
b.text(0.02, 0.30,
       f"The reset is pure information loss: RMSFE +{PCT_H1:.1f}% (n={N_FC}, DM={DM:.2f}).\n"
       f"Robust to horizon (h=3: +{PCT_H3:.1f}%) and start (2012: +{PCT_12:.1f}%).\n"
       f"Honest condition: post-crisis, same-regime start; AR({P_A}) chosen by AIC.\n"
       f"A plain AR(1) reset is roughly neutral (persistence forgives the loss).",
       transform=b.transAxes, fontsize=6.9, va="top", color=INK)
b.set_title("B. The artefact reset costs a real-time forecaster 17% RMSFE", loc="left")

# ---- C: the Freddie detector correction (red-team point) --------------------
c = ax[1, 0]
c.axis("off")
xb, xd = ym_to_year(BD_BREAK), ym_to_year(DOM_BREAK)
xc = ym_to_year(CUSUM)
X0, X1 = 2013.0, 2022.6
BASE = 0.30

def X(v):
    return (v - X0) / (X1 - X0)

# timeline
c.annotate("", xy=(X(X1), BASE), xytext=(X(X0), BASE),
           xycoords="axes fraction", textcoords="axes fraction",
           arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0))
for yr in range(2014, 2023, 2):
    c.text(X(yr), BASE - 0.055, str(yr), transform=c.transAxes,
           ha="center", va="top", fontsize=7, color=MID)
    c.vlines(X(yr), BASE - 0.02, BASE, transform=c.transAxes, color=MID, lw=0.6)

# dominant break marker (COVID 2020, INK)
c.vlines(X(xd), BASE, BASE + 0.34, transform=c.transAxes, color=INK, lw=2.2)
c.scatter([X(xd)], [BASE + 0.34], s=60, color=INK, transform=c.transAxes, zorder=4)
c.text(X(xd), BASE + 0.40,
       f"DOMINANT break {DOM_BREAK[:4]}-{DOM_BREAK[4:]} (COVID)\n"
       f"single-shift sup-F {DOM_SUPF:.1f}\n"
       f"OLS-CUSUM {CUSUM[:4]}-{CUSUM[4:]}, binseg root split {DOM_BREAK[:4]}-{DOM_BREAK[4:]}",
       transform=c.transAxes, ha="center", va="bottom", fontsize=6.9, color=INK)

# birthday marker (secondary, 2014, MID)
c.vlines(X(xb), BASE, BASE + 0.22, transform=c.transAxes, color=MID, lw=2.0)
c.scatter([X(xb)], [BASE + 0.22], s=42, color=MID, transform=c.transAxes, zorder=4)
c.text(X(xb), BASE + 0.26,
       f"birthday {BD_BREAK[:4]}-{BD_BREAK[4:]}\nSECONDARY break\nlocal sup-F {BD_LOCAL_SUPF:.1f}",
       transform=c.transAxes, ha="center", va="bottom", fontsize=6.9, color=INK)

# WITHDRAWN claim, in ACCENT, struck through, anchored to the birthday
wl = f"WITHDRAWN:  “birthday ranks first,  binseg F = {BD_BINSEG_F:.0f}”"
c.text(X(xb) - 0.01, BASE - 0.14, wl, transform=c.transAxes,
       ha="left", va="center", fontsize=8.2, color=ACC, fontweight="bold")
# strike-through line over the withdrawn text
c.plot([X(xb) - 0.01, X(xb) + 0.475], [BASE - 0.14, BASE - 0.14],
       transform=c.transAxes, color=ACC, lw=0.9)
c.text(X(xb) - 0.01, BASE - 0.30,
       f"F = {BD_BINSEG_F:.0f} is a CHILD-segment F on the pre-COVID subsample\n"
       f"(residual sd {BD_BINSEG_SD:.3f} pp vs full-sample {ROOT_SD:.3f} pp, ~13x smaller);\n"
       f"cross-recursion-level F values are not comparable.",
       transform=c.transAxes, ha="left", va="top", fontsize=6.7, color=ACC)
c.text(0.0, 0.015,
       "Correction strengthens the thesis: no standard detector ranks the birthday first —\n"
       "only a schema chronology separates the manufactured birthday from the genuine COVID break.",
       transform=c.transAxes, ha="left", va="bottom", fontsize=6.9, color=INK, style="italic")
c.set_title("C. Corrected: the dominant Freddie break is COVID, the birthday is secondary",
            loc="left")

# ---- D: what survived / what weakened, with the HAC warrant -----------------
d = ax[1, 1]
d.axis("off")
d.text(0.0, 0.985, f"Overall attack outcome:  {OUTCOME}", transform=d.transAxes,
       ha="left", va="top", fontsize=10.5, fontweight="bold", color=INK)

d.text(0.0, 0.885, "SURVIVES  —  the demonstrations", transform=d.transAxes,
       ha="left", va="top", fontsize=9, fontweight="bold", color=INK)
d.text(0.0, 0.815,
       f"All {N_DEMOS} pre-named demonstration fields pass BOTH attacks:\n"
       f"genuine-change screening and backfill ("
       f"{'all pass' if ALL_PASS else 'not all pass'}). Each was\n"
       f"named from the schema chronology before any break test.",
       transform=d.transAxes, ha="left", va="top", fontsize=7.3, color=INK)

d.text(0.0, 0.615, "WEAKENED  —  the census around them, three ways",
       transform=d.transAxes, ha="left", va="top", fontsize=9, fontweight="bold", color=ACC)
d.text(0.0, 0.545,
       f"(i)  {FR_PHEN_N} of {FR_INSTR_N} Freddie instrument births are phenomenon-linked and\n"
       f"     leave the clean set (including the UK-M4 exemplar, payment_deferral).\n"
       f"(ii)  population history alone fails in {N_BACKFILL} of 5 registers under backfill,\n"
       f"     so the audit must join population history to release documentation.\n"
       f"(iii) NL EP-Online now computed: four verified countries, five registers.",
       transform=d.transAxes, ha="left", va="top", fontsize=7.3, color=INK)

# HAC magnitude warrant, log-scale inset
ins = d.inset_axes([0.03, 0.03, 0.94, 0.20])
hac = [(1, "EPC mains_gas_flag", EP_WALD), (0, "DPE surface_habitable", DP_WALD)]
for y, lab, v in hac:
    ins.barh(y, v, height=0.55, color=INK)
    ins.text(v * 1.25, y, f"{v:,.0f}", va="center", ha="left", fontsize=7.2, color=INK)
ins.axvline(WALD_THRESH, color=ACC, lw=1.1)
ins.text(WALD_THRESH * 1.1, 1.6, f"χ²(1) 5% = {WALD_THRESH:.2f}",
         fontsize=6.6, color=ACC, va="center")
ins.set_xscale("log")
ins.set_xlim(1, 3e5)
ins.set_ylim(-0.7, 2.1)
ins.set_yticks([0, 1])
ins.set_yticklabels([hac[1][1], hac[0][1]], fontsize=6.6)
ins.tick_params(axis="x", labelsize=6)
ins.set_title("magnitude warrant: HAC (Newey-West) Wald at the documented break",
              fontsize=6.8, loc="left", color=INK, pad=2)
for s in ("top", "right"):
    ins.spines[s].set_visible(False)
d.set_title("D. Demonstrations survive; the census is weakened", loc="left")

# ---------------------------------------------------------------- provenance
fig.tight_layout(rect=[0, 0.030, 1, 0.945])
fig.text(
    0.5, 0.011,
    f"All values read from results/*.json at seed 0 ({NPERM:,}-draw permutation battery); "
    "recomputed after an adversarial check that corrected the Freddie detector claim and added the forecasting payoff. "
    "No randomness, no network: byte-identical on re-run.",
    ha="center", fontsize=7.0, color=MID,
)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=300)
print("wrote", out)
print(f"A: jumps freddie {FR_J} hmda {HM_J} epc {EP_J} dpe {DP_J}; least-fav {LF_REG} {LF_J}")
print(f"B: aware {RMSE_A} naive {RMSE_N} +{PCT_H1}% (h3 +{PCT_H3}%, 2012 +{PCT_12}%); DM {DM} n {N_FC}")
print(f"C: dominant {DOM_BREAK} supF {DOM_SUPF} cusum {CUSUM}; birthday {BD_BREAK} local supF "
      f"{BD_LOCAL_SUPF}; WITHDRAWN binseg F {BD_BINSEG_F} (sd {BD_BINSEG_SD} vs {ROOT_SD})")
print(f"D: {OUTCOME}; demos pass {ALL_PASS}; freddie phen {FR_PHEN_N}/{FR_INSTR_N}; "
      f"backfill {N_BACKFILL}/5; HAC EPC {EP_WALD} DPE {DP_WALD} vs {WALD_THRESH}")
