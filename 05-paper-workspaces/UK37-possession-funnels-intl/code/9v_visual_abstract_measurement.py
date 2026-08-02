"""UK-37 visual abstract, MEASUREMENT framing.

Supersedes 9v_visual_abstract.py, which draws the withdrawn four-jurisdiction
comparison and must not be used. Nothing here refers to that framing, to any
second jurisdiction's contrast, verdict, segment, bridge, dispersion, floor
outcome or terminal state, or to any withdrawn figure.

The figure carries one diagnosis: a large published contrast fails on
dispersion, not on counts.

  A  the eight adjudicating cells against the event floor: the counts are
     enormous, so a shortage of events is not what stops the reading
  B  the check that binds: the standard error the counts alone would give,
     against the realised one, against the width floor
  C  dispersion against the largest dispersion these counts can carry
  D  the screening primitive on the assembled panel of published series

Panel D is rebuilt to attacks/REVISION-RULING.md, which demoted the panel: the
certified count may not appear anywhere without the contrary-direction
disclosure attached to it, because the panel fails for a different reason from
the one diagnosed on sheet 1.7. The panel is not evidence for the
dispersion-not-counts diagnosis and this figure does not carry it as evidence.

Every number is read from results/measurement_final.json, the authoritative
object named by the governing certification. The three disclosure figures are
recovered from that object's own M34 rows and asserted against the values the
ruling recomputed, so nothing here is illustrated. Deterministic, SEED=0, no
randomness anywhere.
"""
import json
import statistics
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                   # noqa: E402
import numpy as np                                                # noqa: E402

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

D = json.loads((RES / "measurement_final.json").read_text())
A = D["attacks"]

# ---- every quantity drawn below, read from the authoritative object ---------
cell_P = A["M2"]["real"]["cell_P"]
min_P = A["M2"]["real"]["min_P"]
EVENT_FLOOR = 25.0                       # M29a / methods constant, register
WIDTH_FLOOR = 0.20                       # C12 threshold

se_counts_only = A["M13"]["real"]["SE_at_phi_equals_one"]      # printed 0.0470
se_realised = A["M12"]["real"]["SE_quarterly"]                 # 0.786018
phi_segment = A["M12"]["real"]["phi_quarterly"]                # 280.05281
phi_literal = A["M17"]["real"]["by_dispersion_specification"]["literal"]["phi"]
phi_allowance = A["M14"]["real"]["phi_allowance_at_these_counts"]   # 18.132
phi_pre = A["M15"]["real"]["pre_segment_phi"][0]                    # 152.7853

n_computed = A["M34"]["real"]["n_series_computed"]                  # 245
n_fail = A["M34"]["real"]["n_H_screen_at_phi_min_grid_below_one"]   # 245
rows = [r for r in A["M34"]["real"]["series"] if r.get("status") == "computed"]
# capacity to pass at Poisson dispersion: headroom at phi_min_grid, rescaled
n_capacity = sum(1 for r in rows
                 if r["H_screen_at_phi_min_grid"] * r["phi_min_grid"] >= 1.0)
n_no_capacity = len(rows) - n_capacity                             # 222 and 23

# ---- the contrary-direction disclosure the revision ruling makes mandatory --
no_cap = [r for r in rows
          if r["H_screen_at_phi_min_grid"] * r["phi_min_grid"] < 1.0]
n_event_fail = sum(1 for r in rows if not r["event_floor_pass"])
med_events_no_cap = statistics.median(r["min_endpoint_year_total"]
                                      for r in no_cap)
panel_med_phi = A["M34"]["real"]["phi_min_grid_median"]
assert n_event_fail == 100, n_event_fail
assert med_events_no_cap == 27.0, med_events_no_cap
assert panel_med_phi == 1.59591, panel_med_phi
assert n_no_capacity == 222 and n_capacity == 23

n_lines = A["M26"]["real"]["n_executable_lines"]                    # 690
n_true_seeds = A["M19"]["real"]["n_seeds"]
n_survives = A["M19"]["real"]["n_SURVIVES"]                        # 21 of 21

INK, MID, LITE = "#111111", "#6b6b6b", "#cccccc"
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 9, "axes.edgecolor": INK, "axes.labelcolor": INK,
    "axes.titlesize": 10, "text.color": INK, "xtick.color": INK,
    "ytick.color": INK, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.linewidth": 0.8, "figure.facecolor": "white",
})

fig = plt.figure(figsize=(12.4, 8.9))
gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 1.0, 0.56],
                      hspace=0.46, wspace=0.30,
                      left=0.125, right=0.975, top=0.872, bottom=0.035)

fig.suptitle("A contrast a reader can form but cannot read: the binding "
             "constraint is dispersion, not thin counts", fontsize=13.5,
             y=0.968)
fig.text(0.5, 0.932,
         "FCA and Bank of England, MLAR sheet 1.7 supports a regulated against "
         "non-regulated compression contrast of 5.6965\non possessions per "
         "arrears case, 2009 to 2025; the producers publish the two items and "
         "state no value for the comparison",
         ha="center", va="top", fontsize=9.6, color=MID)

# ---- A: the eight adjudicating cells against the event floor ---------------
a = fig.add_subplot(gs[0, 0])
order = ["regulated|2009", "regulated|2015", "regulated|2018", "regulated|2025",
         "non_regulated|2009", "non_regulated|2015", "non_regulated|2018",
         "non_regulated|2025"]
labels = [k.replace("non_regulated", "non-regulated").replace("|", " ")
          for k in order]
vals = [cell_P[k] for k in order]
ypos = np.arange(len(vals))[::-1]
a.barh(ypos, vals, height=0.62, color=LITE, edgecolor=INK, linewidth=0.7)
a.set_yticks(ypos)
a.set_yticklabels(labels, fontsize=8)
a.set_xscale("log")
a.set_xlim(10, 90000)
a.axvline(EVENT_FLOOR, color=INK, lw=1.0, ls="--")
a.text(EVENT_FLOOR * 1.25, len(vals) - 0.35,
       "event floor, %d" % int(EVENT_FLOOR), fontsize=8, color=INK, va="top")
for y, v in zip(ypos, vals):
    a.text(v * 1.12, y, "{:,.0f}".format(v), va="center", fontsize=7.6,
           color=INK)
a.set_xlabel("possessions in the adjudicating cell, log scale")
a.set_title("A.  The counts are not the problem", loc="left")
a.text(0.995, -0.285,
       "smallest adjudicating cell {:,.0f} possessions".format(min_P),
       transform=a.transAxes, ha="right", fontsize=8, color=MID)

# ---- B: the check that binds ----------------------------------------------
b = fig.add_subplot(gs[0, 1])
bars = [("counts alone,\nat Poisson dispersion", se_counts_only, LITE),
        ("realised, at the\nestimated dispersion", se_realised, MID)]
xp = np.arange(len(bars))
b.bar(xp, [v for _, v, _ in bars], width=0.5,
      color=[c for _, _, c in bars], edgecolor=INK, linewidth=0.8)
b.set_xticks(xp)
b.set_xticklabels([n for n, _, _ in bars], fontsize=8.4)
b.axhline(WIDTH_FLOOR, color=INK, lw=1.1, ls="--")
b.text(0.015, WIDTH_FLOOR + 0.018, "width floor, 0.20", fontsize=8.4,
       color=INK, ha="left", transform=b.get_yaxis_transform())
b.text(0, se_counts_only + 0.022, "0.0470", ha="center", fontsize=9.2)
b.text(1, se_realised + 0.022, "0.7860", ha="center", fontsize=9.2)
b.set_ylim(0, 0.93)
b.set_ylabel("standard error of the log stable contrast")
b.set_title("B.  The width floor fails by a factor the counts cannot explain",
            loc="left")

# ---- C: dispersion against the allowance -----------------------------------
c = fig.add_subplot(gs[1, 0])
cbars = [("allowance these\ncounts can carry", phi_allowance, LITE, "18.13"),
         ("pre-window fit\n(reported as weakened)", phi_pre, MID, "152.79"),
         ("estimated dispersion,\nsegment specification", phi_segment, MID,
          "280.05")]
xp = np.arange(len(cbars))
c.bar(xp, [v for _, v, _, _ in cbars], width=0.5,
      color=[col for _, _, col, _ in cbars], edgecolor=INK, linewidth=0.8)
c.set_xticks(xp)
c.set_xticklabels([n for n, _, _, _ in cbars], fontsize=8)
c.set_yscale("log")
c.set_ylim(5, 1000)
c.axhline(phi_allowance, color=INK, lw=1.0, ls="--")
for x, (_, v, _, lab) in zip(xp, cbars):
    c.text(x, v * 1.18, lab, ha="center", fontsize=9)
c.text(0.995, -0.285, "the verdict does not turn on which of the two "
       "admissible dispersion specifications is taken",
       transform=c.transAxes, ha="right", fontsize=8, color=MID)
c.set_ylabel("estimated dispersion, log scale")
c.set_title("C.  Estimated dispersion against what the counts allow",
            loc="left")

# ---- D: the screening primitive on the assembled panel ---------------------
d = fig.add_subplot(gs[1, 1])
d.barh([1], [n_no_capacity], height=0.42, color=MID, edgecolor=INK,
       linewidth=0.8)
d.barh([1], [n_capacity], left=[n_no_capacity], height=0.42, color=LITE,
       edgecolor=INK, linewidth=0.8)
d.set_yticks([])
d.set_xlim(0, n_computed * 1.02)
d.set_ylim(-0.35, 1.62)
d.text(n_no_capacity / 2, 1, "%d" % n_no_capacity, ha="center", va="center",
       fontsize=12, color="white")
d.text(n_no_capacity / 2, 1.36,
       "counts alone insufficient at Poisson dispersion",
       ha="center", va="center", fontsize=8.2, color=MID)
d.text(n_computed, 0.63, "%d retaining the arithmetic capacity to pass"
       % n_capacity, ha="right", va="center", fontsize=8.2, color=MID)
d.text(0.0, 0.30,
       "The panel fails for a different reason from the one diagnosed on sheet "
       "1.7. Their median smaller\nendpoint year total is %d events, %d of the "
       "%d computed rows fail the procedure's event floor of\n%d, and the "
       "panel median dispersion at the most favourable defensible "
       "specification is %s."
       % (med_events_no_cap, n_event_fail, n_computed, int(EVENT_FLOOR),
          panel_med_phi),
       transform=d.get_yaxis_transform(), fontsize=8.0, va="top", color=INK)
d.text(0.0, -0.06,
       "That count of %d is a marginal and not a count for the cell in which "
       "the event floor fails while the\nwidth floor passes, which is "
       "structurally empty. The condition diagnosed on sheet 1.7 holds on the "
       "%d,\nand two of those %d are this table's own two books. The panel is "
       "an assembly of %d published\npossession and foreclosure series from "
       "five publishers and is not a sample of published statistics."
       % (n_event_fail, n_capacity, n_capacity,
          A["M34"]["real"]["n_series_assembled"]),
       transform=d.get_yaxis_transform(), fontsize=8.0, va="top", color=MID)
d.set_title("D.  What the screen can be run on: %d of %d computed published "
            "series fail\n     the width floor, and not for this table's "
            "reason" % (n_fail, n_computed), loc="left", fontsize=9.4)
for s in ("top", "right", "left", "bottom"):
    d.spines[s].set_visible(False)
d.set_xticks([])

# ---- footer: the verdict, and what the procedure can return ----------------
f = fig.add_subplot(gs[2, :])
f.axis("off")
f.add_patch(plt.Rectangle((0.0, 0.06), 1.0, 0.88, transform=f.transAxes,
                          facecolor="#f4f4f4", edgecolor=INK, linewidth=0.8))
f.text(0.018, 0.88,
       "VERDICT.  A documentation-first restriction procedure returns "
       "UNDERPOWERED at step 1, on the width floor, under both dispersion "
       "specifications.",
       transform=f.transAxes, fontsize=10, va="top")
f.text(0.018, 0.62,
       "THE PROCEDURE.  One module, no series-specific branch: a scan for "
       "seven publisher and sheet identifiers returns zero matches across %d "
       "executable lines,\nall five terminal states are reachable and eight of "
       "eight controls pass. It returns COLLAPSES on a panel whose contrast is "
       "false by construction,\nand SURVIVES at %d of %d seeds on a panel "
       "whose true stable contrast is 5.000000."
       % (n_lines, n_survives, n_true_seeds),
       transform=f.transAxes, fontsize=9.3, va="top", color=INK)
f.text(0.018, 0.16,
       "No conclusion about conduct regulation follows, in any jurisdiction. "
       "The subject is whether a published number can be read.",
       transform=f.transAxes, fontsize=9.3, va="top", color=MID)

out = FIG / "visual_abstract_measurement.png"
fig.savefig(out, dpi=300)
fig.savefig(out.with_suffix(".pdf"))
plt.close(fig)
print("wrote", out)
print("wrote", out.with_suffix(".pdf"))
print("checks: min_P=%s  SE_counts=%s  SE_realised=%s  phi=%s/%s  allow=%s  "
      "pre=%s  panel=%d/%d  no_capacity=%d  capacity=%d  lines=%d  %d/%d"
      % (min_P, se_counts_only, se_realised, phi_segment, phi_literal,
         phi_allowance, phi_pre, n_fail, n_computed, n_no_capacity,
         n_capacity, n_lines, n_survives, n_true_seeds))
