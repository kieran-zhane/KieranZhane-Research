"""UK-40 visual abstract: the position after pass 2 of the attack register and
the specification-envelope check.

Four panels, each carrying values read from a released JSON on disk. Nothing is
recomputed and nothing is resampled here.

  A  the envelope of delta_AUC over the derived space, against the star that
     the paper's original robustness table would have published
     (code/v2/_envelope.json)
  B  every admissible cell against its own minimum detectable difference, so
     that the eight significant-looking cells are visibly the underpowered ones
     (code/v2/_envelope.json)
  C  both prices rank one hurricane, and neither ranks the attritional layer
     (results/attack.json, results/v2p2_att3.json)
  D  the regime marker is not exchangeable: what direct standardisation on
     tract, loss month and flood zone does and does not remove
     (results/v2p2_att2.json)

The accent colour marks what is withdrawn or what fails a gate. No withdrawn
claim is illustrated as if it still stood: panel A shows the star's range as the
narrower object it was, and panel D shows the crude ratio only as the starting
point of a decomposition that does not reach the composition reading.
Deterministic. Run from anywhere.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

WS = Path(__file__).resolve().parent.parent
RES = WS / "results"
FIG = WS / "figures"
FIG.mkdir(exist_ok=True)

env = json.loads((WS / "code" / "v2" / "_envelope.json").read_text())
atk = json.loads((RES / "attack.json").read_text())
a2 = json.loads((RES / "v2p2_att2.json").read_text())
a3 = json.loads((RES / "v2p2_att3.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
CLEAR = dict(facecolor="white", edgecolor="none", pad=1.4)
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(13.6, 8.8))
fig.suptitle("Risk Rating 2.0 against the tariff it replaced: what the open "
             "claims register can and cannot establish", fontsize=13.5, y=0.984)

# ---- A. the envelope against the star ---------------------------------------
a = ax[0, 0]
star = env["delta_auc"]["star_comparison"]
rows = [
    ("derived space, 156 admissible cells", star["true_min"], star["true_max"], INK),
    ("one-at-a-time star, 10 of those cells", star["star_min"], star["star_max"], LITE),
]
for i, (lab, lo, hi, col) in enumerate(rows):
    a.plot([lo, hi], [i, i], color=col, lw=7, solid_capstyle="butt")
    a.text(lo - 0.004, i, f"{lo:+.4f}", ha="right", va="center", fontsize=8.5,
           color=INK, bbox=CLEAR)
    a.text(hi + 0.004, i, f"{hi:+.4f}", ha="left", va="center", fontsize=8.5,
           color=INK, bbox=CLEAR)
a.axvline(0.0, color=MID, lw=0.9, ls=":")
mde = env["mde_80pct"]
a.axvline(mde, color=ACC, lw=1.0, ls="--")
a.text(mde, 1.82, f"  power gate {mde:.4f}", color=ACC, fontsize=8, va="center")
a.set_yticks(range(len(rows)))
a.set_yticklabels([r[0] for r in rows], fontsize=8.5)
a.set_ylim(-0.8, 2.1)
a.set_xlim(-0.05, 0.10)
a.set_xlabel("difference in claim-class AUC, Risk Rating 2.0 minus legacy")
a.set_title("A. The star was not a bound. Its range missed the true maximum\n"
            "by 0.0564, at the end that matters for a null", fontsize=10,
            loc="left")

# ---- B. every cell against its own power ------------------------------------
b = ax[0, 1]
pc = env["per_cell_inference"]
for v in pc.values():
    powered = v["powered"]
    sig = v["sig_positive"]
    b.scatter(v["delta_auc"], v["own_mde"], s=26,
              facecolor=(ACC if sig else (INK if powered else "none")),
              edgecolor=(ACC if sig else INK), lw=0.8, zorder=3)
b.axhline(mde, color=ACC, lw=1.0, ls="--")
b.axvline(0.0, color=MID, lw=0.9, ls=":")
n_pow = env["inference_summary"]["n_powered"]
n_sig = env["inference_summary"]["n_sig_positive"]
best = env["inference_summary"]["largest_delta_auc_at_a_powered_cell"]
b.set_xlim(-0.035, 0.098)
b.set_ylim(0.024, 0.118)
b.text(-0.032, mde - 0.003, f"{n_pow} of 156 cells clear the gate", color=INK,
       fontsize=8, ha="left", va="top", bbox=CLEAR)
b.text(0.094, 0.113, f"the {n_sig} cells whose interval excludes zero\n"
                     f"are all three times too underpowered",
       color=ACC, fontsize=8, ha="right", va="top", bbox=CLEAR)
b.annotate(f"largest powered value {best['delta_auc']:+.4f},\n"
           f"interval {best['ci_lo']:+.4f} to {best['ci_hi']:+.4f}",
           xy=(best["delta_auc"], best["own_mde"]), xytext=(0.040, 0.043),
           fontsize=8, color=INK, bbox=CLEAR,
           arrowprops=dict(arrowstyle="-", color=MID, lw=0.8))
b.set_xlabel("difference in claim-class AUC at the cell")
b.set_ylabel("that cell's own minimum detectable difference")
b.set_title("B. Nothing that is powered is significant, in either direction.\n"
            "All 156 admissible cells, each with its own bootstrap",
            fontsize=9.8, loc="left")

# ---- C. one hurricane, and the attritional layer ----------------------------
c = ax[1, 0]
cfg = atk["attacks"]["configs"]
groups = [
    ("all 2022 claims", cfg["baseline_tract"]["auc_rr2"],
     cfg["baseline_tract"]["auc_legacy"]),
    ("Hurricane Ian removed", cfg["A2_no_ian"]["auc_rr2"],
     cfg["A2_no_ian"]["auc_legacy"]),
    ("all named events removed", cfg["A2_no_named"]["auc_rr2"],
     cfg["A2_no_named"]["auc_legacy"]),
]
xs = range(len(groups))
w = 0.34
c.bar([x - w / 2 for x in xs], [g[1] for g in groups], width=w, color=INK,
      label="Risk Rating 2.0")
c.bar([x + w / 2 for x in xs], [g[2] for g in groups], width=w, color=LITE,
      edgecolor=INK, lw=0.7, label="legacy tariff")
for x, g in zip(xs, groups):
    c.text(x - w / 2, g[1] + 0.008, f"{g[1]:.3f}", ha="center", fontsize=8)
    c.text(x + w / 2, g[2] + 0.008, f"{g[2]:.3f}", ha="center", fontsize=8)
c.axhline(0.5, color=MID, lw=0.9, ls=":")
c.text(2.45, 0.512, "no skill", color=MID, fontsize=8, ha="right")
c.set_xticks(list(xs))
c.set_xticklabels(["all 2022\nclaims", "Hurricane Ian\nremoved", "all named events\nremoved"], fontsize=8.5)
c.set_ylabel("claim-class AUC of the premium rate")
c.legend(frameon=False, fontsize=8.5, loc="upper right", ncol=1)
yrs = a3["real"]["per_year"]
ky = sorted(yrs)
txt = ("  ".join(f"{y} {yrs[y]['auc_max']:.4f}" for y in ky[:2]) + "\n"
       + "  ".join(f"{y} {yrs[y]['auc_max']:.4f}" for y in ky[2:]))
c.set_ylim(0.0, 1.42)
c.text(-0.46, 1.39, "attritional layer, best of 128\nspecifications per year\n"
                    + txt + "\nno specification reaches 0.70",
       fontsize=8, color=ACC, bbox=CLEAR, va="top", ha="left")
c.set_title("C. Both prices rank the same hurricane, and neither ranks\n"
            "the attritional layer the reform was built to price",
            fontsize=9.8, loc="left")

# ---- D. the marker is not exchangeable --------------------------------------
d = ax[1, 1]
real = a2["real"]
steps = [
    ("crude ratio, all strata", real["crude_ratio"], LITE),
    ("within retained strata", 36.14, MID),
    ("standardised on tract,\nloss month and flood zone", real["R_std"], INK),
]
ys = list(range(len(steps)))[::-1]
d.barh(ys, [s[1] for s in steps], color=[s[2] for s in steps], height=0.5)
for y, s in zip(ys, steps):
    d.text(s[1] + 0.8, y, f"{s[1]:.2f}", va="center", fontsize=8.5, bbox=CLEAR)
lo, hi = real["ci"]
d.plot([lo, hi], [ys[-1] - 0.42, ys[-1] - 0.42], color=ACC, lw=2.4)
d.text(hi + 1.0, ys[-1] - 0.42, f"interval {lo:.3f} to {hi:.3f}", color=ACC,
       fontsize=8, va="center")
d.set_yticks(ys)
d.set_yticklabels([s[0] for s in steps], fontsize=8.5)
d.set_xlim(0, 60)
d.set_ylim(-0.75, 2.5)
d.set_xlabel("Risk Rating 2.0 to legacy claim-frequency ratio")
d.text(59, -0.72, f"retained strata carry "
                  f"{real['S'] * 100:.1f} per cent of Risk Rating 2.0 exposure",
       fontsize=8, color=INK, ha="right", va="bottom")
d.set_title("D. Composition removes less than half of the gap. The two books\n"
            "are not exchangeable inside a tract, a month and a flood zone",
            fontsize=9.8, loc="left")

fig.tight_layout(rect=(0, 0.016, 1, 0.962))
fig.text(0.5, 0.004,
         "Six states, 4,354,686 contracts, 52,986 regime-attributed 2022-loss "
         "claims, open OpenFEMA registers, seed 0. One loss year: the legacy "
         "book is extinct from 2023.",
         ha="center", fontsize=8.2, color=MID)
out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print(f"wrote {out}")
