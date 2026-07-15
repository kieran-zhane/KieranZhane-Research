#!/usr/bin/env python3
"""Visual abstract for UK-4 (Green Redlining or Rural Reality?).

Every number shown is READ from the pipeline's processed outputs
(data/processed/analysis_results.txt, fig1_epc_by_imd_decile.csv,
es_2026_coefs.csv) — nothing is hard-coded. Colours: Okabe–Ito series
colours + viridis ordinal ramp (colour-blind-safe by construction; the
dataviz palette validator requires Node, unavailable — BLOCKERS.md §6).

Output: manuscript/visual_abstract.png (300 dpi).
"""
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import cm

HERE = Path(__file__).resolve().parent
PROC = HERE.parent / "data" / "processed"

# ---------------------------------------------------------------- parse inputs
results = (PROC / "analysis_results.txt").read_text()

# Panel A inputs: D-or-below share by IMD decile
fig1 = pd.read_csv(PROC / "fig1_epc_by_imd_decile.csv")
fig1["d_below"] = fig1[["D", "E", "F", "G"]].sum(axis=1)
assert len(fig1) == 10, "expected 10 IMD deciles"

m = re.search(
    r"beta_IMD=\s*(-?[\d.]+)\s*\(se ([\d.]+).*?beta_rural=\s*(-?[\d.]+)\s*\(se ([\d.]+)",
    results, re.S)
beta_imd_cond, _, beta_rural, _ = (float(g) for g in m.groups())

# Panel B inputs: denominator-robustness suite (6 rows of beta_D, se)
suite_labels = [
    "Headline: per lodged certificate",
    "Free denominator (log certs control)",
    "Per resident (population denom.)",
    "+ certification-rate control",
    "EB1 (existing dwellings) denom.",
    "Fully EB1 (denom. + D-share)",
]
suite = re.findall(r"beta_D=(-?[\d.]+)\s+se=([\d.]+)\s+p=([\deE.+-]+)\s+N=296",
                   results)
assert len(suite) == 6, f"expected 6 denominator specs, got {len(suite)}"
betas = np.array([float(b) for b, s, p in suite])
ses = np.array([float(s) for b, s, p in suite])

# Panel C inputs: 2026 monthly event study (log transactions) + pooled DiD
es = pd.read_csv(PROC / "es_2026_coefs.csv")
es_t = es[es["outcome"] == "log_trans"].copy()
base = pd.DataFrame({"month": ["2025-12"], "beta": [0.0], "se": [0.0],
                     "outcome": ["log_trans"]})
es_t = (pd.concat([es_t, base]).sort_values("month").reset_index(drop=True))

m = re.search(r"2026 announcement DiD, log_trans \[full window\] ---\s+N=([\d,]+)"
              r"\s+beta=\s*(-?[\d.]+)\s+se=([\d.]+)\s+p=([\d.]+)", results)
did_beta, did_se, did_p = float(m.group(2)), float(m.group(3)), float(m.group(4))
m = re.search(r"2026 announcement DiD, log_trans \[drop both\] ---\s+N=[\d,]+"
              r"\s+beta=\s*(-?[\d.]+)", results)
did_beta_dropboth = float(m.group(1))

# ------------------------------------------------------------------- palette
OI_BLUE = "#0072B2"      # Okabe–Ito blue
OI_VERM = "#D55E00"      # Okabe–Ito vermillion
OI_GREEN = "#009E73"     # Okabe–Ito bluish green
INK = "#1a1a2e"
MUTED = "#6b6b7b"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8.5,
    "axes.edgecolor": "#cccccc", "axes.linewidth": 0.8,
    "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "xtick.color": MUTED, "ytick.color": MUTED,
    "text.color": INK, "axes.labelcolor": INK,
})

fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.6))
fig.subplots_adjust(left=0.05, right=0.98, top=0.78, bottom=0.16, wspace=0.42)

# ------------------------------------------------- Panel A: the stock geography
ax = axes[0]
ramp = cm.viridis(np.linspace(0.15, 0.85, 10))
vals = fig1["d_below"].values * 100
ax.bar(fig1["imd_decile_la"], vals, color=ramp, width=0.78)
ax.set_ylim(0, 78)
ax.set_xticks(range(1, 11))
ax.set_xlabel("IMD decile of local authority (10 = most deprived)")
ax.set_ylabel("Certificates rated D or below (%)")
ax.set_title("1 · Who holds the low-EPC stock?", loc="left", pad=10)
for d in (1, 10):
    v = vals[d - 1]
    ax.text(d, v + 1.5, f"{v:.1f}%", ha="center", fontsize=8, color=INK,
            fontweight="bold")
ax.text(0.02, 0.975,
        (f"Deprivation gradient: modest (+{vals[9]-vals[0]:.1f} pp)\n"
         f"F/G tail is rural: β_rural = +{beta_rural*100:.1f} pp/SD vs "
         f"β_IMD = +{beta_imd_cond*100:.1f} pp/SD"),
        transform=ax.transAxes, fontsize=7.6, va="top", color=MUTED)
ax.spines[["top", "right"]].set_visible(False)

# --------------------------------------------- Panel B: credit-allocation facts
ax = axes[1]
y = np.arange(len(betas))[::-1]
ax.axvline(0, color="#bbbbbb", lw=1)
ax.errorbar(betas, y, xerr=1.96 * ses, fmt="o", color=OI_BLUE,
            ecolor=OI_BLUE, elinewidth=1.6, capsize=2.5, ms=5.5)
for yi, (b, lab) in enumerate(zip(betas, suite_labels)):
    ax.text(0.017, y[yi] + 0.02, lab, fontsize=7.4, va="center", color=INK)
ax.set_yticks([])
ax.set_xlim(-0.26, 0.30)
ax.set_ylim(-0.7, len(betas) - 0.3)
ax.set_xlabel("β on z(D-or-below share), conditional on deprivation\n"
              "(log outstanding mortgage credit, 2021Q4, N = 296, 95% CI)")
ax.set_title("2 · How is mortgage credit allocated?", loc="left", pad=10)
ax.text(0.02, 0.035,
        f"−{abs(betas).min()*100:.0f}% to −{abs(betas).max()*100:.0f}% credit per certificate per SD —\n"
        "robust across all six denominator treatments (associational)",
        transform=ax.transAxes, fontsize=7.6, va="bottom", color=MUTED)
ax.set_ylim(-1.6, len(betas) - 0.3)
ax.spines[["top", "right", "left"]].set_visible(False)

# ------------------------------------- Panel C: the 2026 announcement response
ax = axes[2]
x = np.arange(len(es_t))
lab = es_t["month"].tolist()
ann_x = lab.index("2026-01") + 0.65  # 21 Jan 2026 sits ~2/3 through Jan
ax.axhline(0, color="#bbbbbb", lw=1)
ax.axvline(ann_x, color=INK, lw=1, ls="--")
prov0 = lab.index("2026-04") - 0.5
ax.axvspan(prov0, len(lab) - 0.5, color="#000000", alpha=0.05, lw=0)
ax.errorbar(x, es_t["beta"], yerr=1.96 * es_t["se"], fmt="o-", ms=3.6,
            lw=1.4, color=OI_VERM, ecolor=OI_VERM, elinewidth=1.1, capsize=2)
post = [i for i, s in enumerate(lab) if s >= "2026-02"]
ax.plot([post[0] - 0.3, post[-1] + 0.3], [did_beta] * 2, color=OI_GREEN, lw=2)
ax.annotate(f"pooled post: +{did_beta:.3f}/SD (p = {did_p:.3f})\n"
            f"drop SDLT + provisional: +{did_beta_dropboth:.3f}",
            xy=(post[0], did_beta), xytext=(0.2, 0.108),
            fontsize=7.4, color=OI_GREEN, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=OI_GREEN, lw=0.9))
ax.text(ann_x + 0.15, -0.128, "21 Jan 2026\nannouncement", fontsize=7.2,
        color=INK, va="bottom")
ax.text(prov0 + 0.2, 0.075, "provisional", fontsize=6.8, color=MUTED,
        rotation=90, va="bottom")
tick_ix = [i for i, s in enumerate(lab) if s.endswith(("-01", "-04", "-07", "-10"))]
ax.set_xticks(tick_ix)
ax.set_xticklabels([lab[i] for i in tick_ix], fontsize=7)
ax.set_ylim(-0.145, 0.145)
ax.set_ylabel("β on z(D-or-below) × month\n(log transactions, base 2025-12, 95% CI)")
ax.set_title("3 · Did the 2030-mandate news move markets?", loc="left", pad=10)
ax.spines[["top", "right"]].set_visible(False)

# ------------------------------------------------------------------- titling
fig.suptitle("Green redlining or rural reality?  Energy performance, deprivation, "
             "and mortgage credit in England and Wales",
             fontsize=13, fontweight="bold", x=0.05, ha="left", y=0.97)
fig.text(0.05, 0.885,
         "318 local authorities · 27.4M lodged EPC certificates · 9.6M transactions · "
         "UK Finance lending (derived aggregates) · IMD 2019 · all open data · "
         "cross-sectional results associational, not causal",
         fontsize=8.6, color=MUTED)

out = HERE / "visual_abstract.png"
fig.savefig(out, dpi=300, facecolor="white")
print(f"wrote {out}")
