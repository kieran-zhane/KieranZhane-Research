"""UK-42 visual abstract: the position after adversarial verification.

Four panels, every value read from the paper's own JSONs at run time:
  A  the recording failure, by region   results/support.json
  B  what the correction does to the commitment strata   results/v2/a1.json
  C  the cross-register ratio over its derived product space   code/v2/_envelope.json
  D  what survived, what did not, and what could not be tested   results/v2/*.json

The accent colour marks only what was withdrawn or could not be tested. Panel C
prints the previously published cut as WITHDRAWN and never as if it still stood,
which is the whole point of the panel. Deterministic; nothing is resampled here
and every number comes from disk.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WS = Path(__file__).resolve().parent.parent
RES = WS / "results"
FIG = WS / "figures"
FIG.mkdir(exist_ok=True)

sup = json.loads((RES / "support.json").read_text())
a1 = json.loads((RES / "v2" / "a1.json").read_text())
a2 = json.loads((RES / "v2" / "a2.json").read_text())
a4 = json.loads((RES / "v2" / "a4.json").read_text())
env = json.loads((WS / "code" / "v2" / "_envelope.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(12.6, 8.8))
fig.suptitle("Three connection-queue registers, and why they cannot yet be "
             "compared", fontsize=13.5, y=0.985)

# ---- A. the recording failure ---------------------------------------------
a = ax[0, 0]
diag = sup["agreement_date_recording_diagnostic"]
by = diag["share_missing_by_region"]
regions = sorted(by, key=lambda k: by[k])
vals = [by[r] for r in regions]
overall = diag["share_missing_agreement_date"]
a.barh(range(len(regions)), vals, color=[ACC if v >= overall else MID for v in vals],
       height=0.62)
a.set_yticks(range(len(regions)))
a.set_yticklabels(regions, fontsize=8)
a.axvline(overall, color=INK, lw=1.1, ls="--")
a.text(overall + 0.015, len(regions) - 1.4, f"overall {overall:.4f}",
       fontsize=8, color=INK)
a.set_xlim(0, 1.08)
a.set_xlabel("share of rows in commercial operation with no agreement date")
a.set_title(f"A. The commitment field is missing on {overall:.4f} of the "
            f"{diag['n_operational']:,} rows\nwhose commitment status is certain",
            fontsize=10, loc="left")
for i, v in enumerate(vals):
    a.text(v + 0.012, i, f"{v:.4f}", va="center", fontsize=7.4, color=MID)

# ---- B. what the correction does ------------------------------------------
b = ax[0, 1]
raw = [a1["real"]["pi_raw"], a1["real"]["A_never_raw"], a1["real"]["A_comm_raw"]]
cor = [a1["real"]["pi_corr"], a1["real"]["A_never_corr"], a1["real"]["A_comm_corr"]]
labs = ["share with no\nagreement date", "withdrawn share,\nno agreement date",
        "withdrawn share,\nagreement date"]
ys = [2, 1, 0]
for y, r0, c0 in zip(ys, raw, cor):
    b.annotate("", xy=(c0, y), xytext=(r0, y),
               arrowprops=dict(arrowstyle="->", color=ACC, lw=1.6))
    b.plot([r0], [y], "o", color=INK, ms=7, zorder=4)
    b.plot([c0], [y], "o", color=ACC, ms=7, zorder=4)
    b.text(r0, y + 0.20, f"{r0:.4f}", fontsize=8, color=INK, ha="center")
    b.text(c0, y - 0.30, f"{c0:.4f}", fontsize=8, color=ACC, ha="center")
b.set_yticks(ys)
b.set_yticklabels(labs, fontsize=8)
b.set_xlim(0, 1.0)
b.set_ylim(-0.7, 2.7)
b.set_xlabel("share of the 2000 to 2020 cohort, n = 22,279")
b.set_title("B. Correcting the recording failure within region moves every\n"
            "stratum statistic. Black as recorded, red corrected", fontsize=10,
            loc="left")

# ---- C. the envelope -------------------------------------------------------
c = ax[1, 0]
star = env["extremes"]["star_comparison"]
lo, hi = star["true_min"], star["true_max"]
slo, shi = star["star_min"], star["star_max"]
base = env["base_cell_value"]
c.axhspan(0.55, 0.95, xmin=0, xmax=1, color="none")
c.hlines(1.0, lo, hi, color=INK, lw=6, alpha=0.25)
c.hlines(1.0, slo, shi, color=INK, lw=6)
c.plot([base], [1.0], "o", color=ACC, ms=10, zorder=5)
c.text(base, 1.13, f"WITHDRAWN: published cut {base:.4f}", color=ACC, fontsize=9,
       ha="center")
c.text(lo, 0.80, f"true minimum {lo:.4f}", fontsize=8.4, color=INK, ha="left")
c.text(hi, 0.80, f"true maximum {hi:.4f}", fontsize=8.4, color=INK, ha="right")
c.text((slo + shi) / 2, 0.58,
       f"one-at-a-time star: {star['n_star_cells_evaluated']} of "
       f"{star['n_product_cells_evaluated']} cells, "
       f"{slo:.4f} to {shi:.4f}", fontsize=8, color=MID, ha="center")
c.text((lo + hi) / 2, 0.40,
       f"full derived product space: {star['n_product_cells_evaluated']} cells, "
       f"{lo:.4f} to {hi:.4f}", fontsize=8, color=MID, ha="center")
c.set_xlim(-0.6, hi + 1.2)
c.set_ylim(0.25, 1.35)
c.set_yticks([])
c.set_xlabel("cross-register attrition ratio, United States over Ireland")
c.set_title("C. The ratio a comparison would rest on is a property of the cut",
            fontsize=10, loc="left")

# ---- D. the scoreboard -----------------------------------------------------
d = ax[1, 1]
d.axis("off")
rows = [
    ("C1  never-committed stratum is real", "OVERTURNED",
     f"missing on {sup['agreement_date_recording_diagnostic']['share_missing_agreement_date']:.4f} "
     f"of known-positive rows", ACC),
    ("C2  date-complete footprint is not selected", "SURVIVES",
     f"difference {a2['real']['delta']:.4f}, band 0.0200", INK),
    ("C3  cross-register ratio is non-identified", "OVERTURNED",
     "identified in whichever direction the cut selects", ACC),
    ("C4  released crosswalk is true as delivered", "SURVIVES",
     f"lexicon matches {a4['real']['gb_scan']['n_matched_rows']} of "
     f"{a4['real']['gb_scan']['n_rows']:,} British rows", INK),
    ("C5  British rate is not a snapshot artefact", "UNTESTED",
     "the attack failed its own claim-true control", ACC),
]
d.text(0, 1.02, "D. Five registered claims, two survivors", fontsize=10,
       transform=d.transAxes)
for k, (name, verdict, note, col) in enumerate(rows):
    y = 0.86 - k * 0.185
    d.text(0.0, y, name, fontsize=9, color=INK, transform=d.transAxes)
    d.text(0.0, y - 0.055, verdict, fontsize=9.5, color=col,
           transform=d.transAxes)
    d.text(0.30, y - 0.055, note, fontsize=8, color=MID, transform=d.transAxes)
    d.plot([0.0, 1.0], [y - 0.10, y - 0.10], color=LITE, lw=0.7,
           transform=d.transAxes, clip_on=False)

fig.tight_layout(rect=[0, 0.01, 1, 0.965])
out = FIG / "visual_abstract.png"
before = out.stat().st_size if out.exists() else None
fig.savefig(out, dpi=220)
print("wrote", out, "bytes", out.stat().st_size, "(was", before, ")")
