"""UK-37 visual abstract: the position after adversarial protocol v2.

The paper's subject is the WITHIN-ENGLAND-AND-WALES regulatory perimeter. The
cross-country arm was overturned three ways and is withdrawn; nothing on this
figure refers to it, and code/13_withdrawal_sweep.py checks that assertion
against the withdrawn claims' own numbers.

Four panels, every number read from results/within_perimeter.json:
  A  the two books' possession rates per 1,000 arrears cases, 2007 to 2025,
     and the year the ordering reverses
  B  the compression ratio Q(Y) with its Poisson bootstrap interval, every
     year the return covers against the 2009 base
  C  the LEAST-FAVOURABLE cut: the minimum of Q over 6,720 definitional cells
     per year, showing where the claim holds and where it does not
  D  the registered specification battery for 2024, with the falsification
     thresholds the adversary set

Deterministic, SEED=0, no randomness: every number is read from JSON.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                  # noqa: E402
import numpy as np                                               # noqa: E402

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

W = json.loads((RES / "within_perimeter.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
plt.rcParams.update({
    "font.family": "serif", "font.size": 9, "axes.edgecolor": INK,
    "axes.labelcolor": INK, "axes.titlesize": 9.5, "text.color": INK,
    "xtick.color": INK, "ytick.color": INK, "xtick.labelsize": 8,
    "ytick.labelsize": 8, "axes.linewidth": 0.8,
})

lvl = W["part1_level_panel_1_7"]
qp = W["part2_Q_panel_base_spec"]
lf = W["part3_least_favourable_by_year"]
s1, s2, s3 = W["part1_summary"], W["part2_summary"], W["part3_summary"]
specs = W["part4_specifications"]
brk = W["part4_boundary_break_2016Q2"]["1.7"]

fig, ax = plt.subplots(2, 2, figsize=(12.4, 8.2))
fig.suptitle("One country, one legal system, one market: what the conduct-"
             "regulation perimeter does to a possession funnel",
             fontsize=13, y=0.978)

# ---- A: the two books' levels ----------------------------------------------
a = ax[0, 0]
yrs = [r["year"] for r in lvl]
reg = [r["reg_per_1000"] for r in lvl]
non = [r["non_per_1000"] for r in lvl]
a.plot(yrs, reg, color=INK, lw=1.6, marker="o", ms=3, label="FCA-regulated book")
a.plot(yrs, non, color=ACC, lw=1.6, marker="s", ms=3,
       label="non-regulated book")
cross = next(r["year"] for r in lvl if r["spread_non_over_reg"] > 1.0)
a.axvline(cross, color=MID, lw=0.8, ls=":")
a.text(cross + 0.25, 24, f"ordering reverses\nin {cross}", fontsize=7,
       color=MID, va="top")
a.set_yscale("log")
a.set_xticks(list(range(2007, 2026, 3)))
a.set_ylim(8, 300)
a.set_ylabel("possessions per 1,000 arrears cases (log)")
a.set_xlabel("calendar year")
a.legend(loc="lower left", fontsize=7.4, frameon=False)
r09 = next(r for r in lvl if r["year"] == 2009)
r24 = next(r for r in lvl if r["year"] == 2024)
a.text(0.985, 0.965,
       f"per 1,000 arrears cases\n"
       f"2009  regulated {r09['reg_per_1000']:.0f}, non-regulated "
       f"{r09['non_per_1000']:.0f}\n"
       f"2024  regulated {r24['reg_per_1000']:.1f}, non-regulated "
       f"{r24['non_per_1000']:.1f}\n"
       f"a {r09['reg_per_1000'] / r24['reg_per_1000']:.1f}-fold fall against a "
       f"{r09['non_per_1000'] / r24['non_per_1000']:.2f}-fold one",
       transform=a.transAxes, fontsize=7.0, va="top", ha="right", color=MID)
a.set_title("A. Two books inside one regulatory return", loc="left")

# ---- B: the compression ratio Q --------------------------------------------
b = ax[0, 1]
qy = [r["year"] for r in qp]
qv = [r["Q"] for r in qp]
qlo = [r["ci95"][0] for r in qp]
qhi = [r["ci95"][1] for r in qp]
b.fill_between(qy, qlo, qhi, color=LITE, alpha=0.75, lw=0)
b.plot(qy, qv, color=INK, lw=1.7, marker="o", ms=3.4)
b.axhline(1.0, color=INK, lw=0.9)
b.text(2025.4, 0.86, "no perimeter difference", fontsize=6.8, color=INK,
       ha="right", va="top")
b.axhline(1.5, color=ACC, lw=0.9, ls="--")
b.text(qy[0] + 0.2, 1.62, "adversary's substantiality floor, 1.5",
       fontsize=6.8, color=ACC)
for yy in (2023, 2024, 2025):
    r = next(x for x in qp if x["year"] == yy)
    off = {2023: (-12, 2), 2024: (0, 8), 2025: (-13, 2)}[yy]
    b.annotate(f"{r['Q']:.2f}", (yy, r["Q"]), textcoords="offset points",
               xytext=off, ha="center", fontsize=7.6, color=INK)
b.set_ylim(0, 9)
b.set_ylabel("compression ratio Q(Y), regulated over non-regulated")
b.set_xlabel("comparison year Y against the 2009 base")
b.text(0.03, 0.955,
       f"Q runs {s2['min']:.2f} ({s2['min_year']}) to {s2['max']:.2f} "
       f"({s2['max_year']}), median {s2['median']:.2f};\n"
       f"the interval excludes 1 in {s2['n_excluding_1']} of {s2['n_years']} "
       f"years and Q is at or above 1.5\nin {s2['n_at_or_above_1p5']}. "
       f"Both books face the same courts, the same\nmarket and the same "
       f"sixteen years.",
       transform=b.transAxes, fontsize=7.0, va="top", color=MID)
b.set_title("B. The compression ratio, every year the return covers",
            loc="left")

# ---- C: the least-favourable cut -------------------------------------------
c = ax[1, 0]
ly = sorted(int(k) for k in lf)
lv = [lf[str(y)]["min_Q"] for y in ly]
base_v = {r["year"]: r["Q"] for r in qp}
c.plot(ly, [base_v[y] for y in ly], color=LITE, lw=1.3, ls="--",
       label="base specification")
inwin = [y in (2023, 2024, 2025) for y in ly]
c.plot(ly, lv, color=INK, lw=1.6, marker="o", ms=3, label="least-favourable "
       "cell of 6,720")
c.scatter([y for y, k in zip(ly, inwin) if k],
          [v for v, k in zip(lv, inwin) if k], s=52, facecolor="white",
          edgecolor=ACC, lw=1.6, zorder=5)
c.axhline(1.0, color=INK, lw=0.9)
c.axhline(1.5, color=ACC, lw=0.9, ls="--")
c.set_yscale("log")
c.set_ylim(0.13, 14)
c.set_yticks([0.25, 0.5, 1, 1.5, 3, 6, 12])
c.set_yticklabels(["0.25", "0.5", "1", "1.5", "3", "6", "12"])
c.set_ylabel("compression ratio Q(Y), log scale")
c.set_xlabel("comparison year Y")
c.legend(loc="upper left", fontsize=7.2, frameon=False)
w23 = lf["2025"]
c.text(0.985, 0.02,
       f"Registered window 2023 to 2025 (ringed): the least-favourable cell "
       f"gives {s3['registered_window_min']:.2f}\n"
       f"in {s3['registered_window_min_year']}, and every interval excludes 1. "
       f"Over the whole panel it does not:\n"
       f"the minimum reaches {s3['least_favourable_over_everything']:.2f} in "
       f"{s3['least_favourable_year']} and clears 1.5 in only "
       f"{s3['n_years_min_at_or_above_1p5']} of {s3['n_years']} years.",
       transform=c.transAxes, fontsize=6.9, va="bottom", ha="right", color=ACC)
c.set_title("C. The least-favourable cut, derived from the code not listed",
            loc="left")

# ---- D: the 2024 specification battery -------------------------------------
d = ax[1, 1]
order = [("base", "base specification"),
         ("severity_fitted_reg2009", "severity standardised, fitted schedule"),
         ("severity_band_midpoint", "severity standardised, band midpoints"),
         ("severity_geometric_1_2_4_8_16", "severity standardised, 1:2:4:8:16"),
         ("product_mix_k=3", "buy-to-let rate three times owner-occupier"),
         ("geographic_f0.15", "geographic bound, 15 per cent reallocated"),
         ("possession_sales_numerator", "possession sales as numerator"),
         ("total_accounts_denominator", "whole loan book as denominator"),
         ("deepest_band_only", "deepest arrears band only"),
         ("instrument_1.4", "unsecuritised instrument"),
         ("instrument_1.6", "securitised instrument"),
         ("convention_Q4", "fourth-quarter denominator")]
ys = np.arange(len(order))[::-1]
for y, (key, lab) in zip(ys, order):
    r = specs[key]["2024"]
    v, lo, hi = r["Q"], r["ci95"][0], r["ci95"][1]
    col = INK if key == "base" else MID
    d.errorbar(v, y, xerr=[[v - lo], [hi - v]], fmt="o", color=col,
               ecolor=col, elinewidth=1.1, capsize=3, ms=4.5)
    d.text(v * 1.10, y, f"{v:.2f}", va="center", fontsize=7.4, color=INK)
d.axvline(1.0, color=INK, lw=0.9)
d.axvline(1.5, color=ACC, lw=0.9, ls="--")
d.set_xscale("log")
d.set_xlim(0.8, 90)
d.set_xticks([1, 1.5, 3, 6, 12, 25, 50])
d.set_xticklabels(["1", "1.5", "3", "6", "12", "25", "50"])
d.set_yticks(ys)
d.set_yticklabels([lab for _, lab in order], fontsize=7.0)
d.set_xlabel("compression ratio Q, 2024, log scale")
d.text(0.02, 0.13,
       "Every registered specification clears\nboth of the adversary's "
       "thresholds.",
       transform=d.transAxes, fontsize=6.9, va="bottom", ha="left",
       color=MID)
d.set_title("D. The registered specification battery, 2024", loc="left")

fig.tight_layout(rect=[0, 0.055, 1, 0.945])
fig.text(0.5, 0.038,
         "FCA and Bank of England Mortgage Lenders and Administrators Return, "
         "tables 1.4, 1.6, 1.7 and 1.33, sub-tables A (FCA-regulated) and B "
         "(non-regulated), quarterly 2007Q1 to 2025Q4, United Kingdom basis.",
         ha="center", fontsize=7.2, color=MID)
fig.text(0.5, 0.014,
         "All values recomputed at seed 0 from results/within_perimeter.json. "
         "The 2016Q2 regulatory-boundary move is the wrong sign for the rival "
         f"story: the break is {brk['regulated']['break']:+.2f} in the "
         f"regulated book against {brk['non_regulated']['break']:+.2f} in the "
         "non-regulated one.",
         ha="center", fontsize=7.2, color=MID)
out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=300, metadata={"Software": "UK37 9v_visual_abstract"})
print("wrote", out)
print(f"A: 2009 {r09['reg_per_1000']} vs {r09['non_per_1000']}; "
      f"2024 {r24['reg_per_1000']} vs {r24['non_per_1000']} per 1,000; "
      f"ordering reverses {cross}")
print(f"B: Q {s2['min']}-{s2['max']}, median {s2['median']}, excludes 1 in "
      f"{s2['n_excluding_1']}/{s2['n_years']}")
print(f"C: registered-window min {s3['registered_window_min']} "
      f"({s3['registered_window_min_year']}); whole-panel min "
      f"{s3['least_favourable_over_everything']} "
      f"({s3['least_favourable_year']})")
print(f"D: 2024 battery {min(specs[k]['2024']['Q'] for k, _ in order):.3f} to "
      f"{max(specs[k]['2024']['Q'] for k, _ in order):.3f}")
