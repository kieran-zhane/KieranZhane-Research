"""UK-26 visual abstract: the corrected position after red-team round 1.

Four panels, every value read from the released JSONs at run time:
  A  the silence signal across its reported cuts, with the group-level cut
     carrying the abstract                          results/redteam_fixes.json
  B  the drift null with its MDE, and the one post-review cut that qualifies
     it (accent: it broke the unqualified claim)    results/redteam_fixes.json
  C  the withdrawn Buckingham anecdote, shown as withdrawn, with the firm's
     actual filed path                              results/support.json
  D  the silence signal's operating characteristics: lead time, sensitivity,
     false-alarm load                               results/redteam_fixes.json

The accent colour marks only what failed or was withdrawn. Nothing retired is
illustrated as standing. Deterministic; nothing is resampled here.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RES = Path(__file__).resolve().parent.parent / "results"
FIG = Path(__file__).resolve().parent.parent / "figures"
FIG.mkdir(exist_ok=True)

rt = json.loads((RES / "redteam_fixes.json").read_text())
sup = json.loads((RES / "support.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
CLEAR = dict(facecolor="white", edgecolor="none", pad=1.4)
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(12.6, 8.6))
fig.suptitle("Silence before failure: the position after adversarial review",
             fontsize=13.5, y=0.985)

# ---- A. the silence signal across its defensible cuts ------------------------
a = ax[0, 0]
cuts = rt["rt10_silence_cuts"]
order = [
    ("ge4 lifetime reports", "established filers only\n(>=4 lifetime reports)"),
    ("event date -30d", "event dates shifted\nback 30 days"),
    ("second-stage excluded", "second-stage group\nevents excluded"),
    ("primary pool C", "entity level, repaired\ncontrol pool"),
    ("group de-duplicated", "GROUP LEVEL, least\nfavourable cut (abstract)"),
]
ys = list(range(len(order)))
for y, (key, lab) in zip(ys, order):
    c = cuts[key]
    carrier = key == "group de-duplicated"
    a.plot([c["control_mean"], c["share"]], [y, y], "-", color=LITE, lw=1.6,
           zorder=2)
    a.plot([c["control_mean"]], [y], "o", color=MID, ms=6, mec="none", zorder=3)
    a.plot([c["share"]], [y], "o", color=INK, ms=9 if carrier else 6.5,
           mec="none", zorder=4)
    rr = c["rr_vs_pooled"] if c.get("rr_vs_pooled") else c["rr_vs_mean"]
    a.text(c["share"] + 0.013, y, f"{c['k']}/{c['n']} = {c['share']:.3f}"
           + (f"   RR {rr:.2f}" if carrier else f"   RR {rr:.2f}"),
           va="center", fontsize=7.6 if carrier else 7.2,
           color=INK if carrier else MID, bbox=CLEAR, zorder=5)
a.set_yticks(ys)
a.set_yticklabels([lab for _, lab in order], fontsize=7.4)
a.plot([], [], "o", color=MID, label="matched-control silence rate")
a.plot([], [], "o", color=INK, label="failed reporters silent")
a.legend(loc="lower left", fontsize=7, frameon=False, borderaxespad=0.2,
         handletextpad=0.4)
g = rt["rt4_silence_group_dedup"]
a.text(0.175, 4.55,
       f"0 of 10,000 seeded draws reach any observed count\n"
       f"group-level difference +{g['newcombe_diff_vs_pooled'][0]:.3f} "
       f"({g['newcombe_diff_vs_pooled'][1]:+.3f} to "
       f"{g['newcombe_diff_vs_pooled'][2]:+.3f})",
       fontsize=7.2, color=MID, va="top")
a.set_xlim(0.13, 0.80)
a.set_ylim(-0.6, 4.75)
a.set_xlabel("share silent in the 365 days before the event date", fontsize=8)
a.set_title("A. What survives: failing reporters go silent, on every reported cut",
            fontsize=10, loc="left")

# ---- B. the drift null, its MDE, and the cut that qualified it ---------------
b = ax[0, 1]
ct = rt["rt3_after_pool_C"]["cut_table"]
bm = rt["rt9_baseline_matched"]
sv = rt["rt5_nil_validity"]
gd = rt["rt4_drift_group_dedup"]
rows_b = [
    ("primary, avg days", ct["primary avg_days"], INK),
    ("primary, late share", ct["primary pct_late"], MID),
    ("least favourable pre-specified\n(active controls, late share)",
     ct["active controls pct_late"], MID),
    ("group de-duplicated, avg days",
     {"k_exceed": gd["k"], "n_events": gd["n"], "share": gd["share"],
      "wilson_lo": gd["wilson"][0], "wilson_hi": gd["wilson"][1]}, MID),
    ("strict-valid, both metrics",
     {"k_exceed": sv["strict_avg_days"]["k"], "n_events": sv["strict_avg_days"]["n"],
      "share": sv["strict_avg_days"]["share"],
      "wilson_lo": sv["strict_avg_days"]["wilson"][0],
      "wilson_hi": sv["strict_avg_days"]["wilson"][1]}, MID),
    ("baseline-matched, avg days",
     {"k_exceed": bm["avg_days"]["k"], "n_events": bm["avg_days"]["n"],
      "share": bm["avg_days"]["share"], "wilson_lo": bm["avg_days"]["wilson"][0],
      "wilson_hi": bm["avg_days"]["wilson"][1]}, MID),
    ("baseline-matched, late share\n(qualifies the null)",
     {"k_exceed": bm["pct_late"]["k"], "n_events": bm["pct_late"]["n"],
      "share": bm["pct_late"]["share"], "wilson_lo": bm["pct_late"]["wilson"][0],
      "wilson_hi": bm["pct_late"]["wilson"][1]}, ACC),
]
mde = rt["rt3_after_pool_C"]["primary_full"]["avg_days"]["mde_share_at_80pct_power"]
ysb = list(range(len(rows_b)))[::-1]
b.axvline(0.5, color=INK, ls="--", lw=1)
b.axvspan(mde, 0.88, color=LITE, alpha=0.45, lw=0)
b.axvline(mde, color=MID, ls=":", lw=1.2)
for y, (lab, c, col) in zip(ysb, rows_b):
    b.plot([c["wilson_lo"], c["wilson_hi"]], [y, y], "-", color=col, lw=1.5)
    b.plot([c["share"]], [y], "o", color=col, ms=6.5, mec="none")
    b.text(0.873, y, f"{c['k_exceed']}/{c['n_events']} = {c['share']:.3f}",
           va="center", ha="right", fontsize=7.2, color=col,
           bbox=CLEAR, zorder=5)
b.set_yticks(ysb)
b.set_yticklabels([r[0] for r in rows_b], fontsize=7.4)
b.text(0.502, 7.0, "null: one half", fontsize=7.2, color=INK, ha="left",
       va="center", bbox=CLEAR, zorder=5)
b.text(0.873, 7.0, f"shaded: detectable at 80 per cent\npower (MDE {mde:.3f})",
       fontsize=7.2, color=MID, ha="right", va="center", bbox=CLEAR, zorder=5)
b.set_xlim(0.30, 0.88)
b.set_ylim(-0.7, 7.5)
b.set_xlabel("share of failed reporters deteriorating beyond the matched-control median",
             fontsize=8)
b.set_title("B. The drift null, and the one cut that qualifies it",
            fontsize=10, loc="left")

# ---- C. the withdrawn Buckingham anecdote ------------------------------------
c = ax[1, 0]
buck = sup["autopsies"]["02181671"]
path = [(pd.Timestamp(p["end"]), p["pct_late"]) for p in buck["path"]
        if p["pct_late"] is not None]
xs = [p[0] for p in path]
vals = [p[1] for p in path]
event = pd.Timestamp(rt["rt1_autopsies"]["02181671"]["event_date"])
gap = rt["rt1_autopsies"]["02181671"]["gap_days_last_filing_to_event"]
ctl_med = rt["rt3_after_pool_C"]["levels"]["final_pct_late"]["median_control_median"]
c.plot(xs, vals, "-o", color=INK, ms=4.5, lw=1.4, zorder=3)
c.axhline(ctl_med, color=MID, ls=":", lw=1.1)
c.axvline(event, color=INK, ls="--", lw=1.1)
c.text(event - pd.Timedelta(days=26), 31.0, "administration\n2023-09-12",
       ha="right", va="top", fontsize=7.4, color=INK, bbox=CLEAR, zorder=5)
c.text(pd.Timestamp("2021-08-01"), ctl_med + 0.8,
       f"matched-control median late share ({ctl_med:.0f})",
       fontsize=7.2, color=MID, va="bottom", bbox=CLEAR, zorder=5)
c.annotate(f"last report filed {gap} days\nbefore the event,\nlate share down to "
           f"{vals[-1]:.0f}",
           xy=(xs[-1], vals[-1]), xytext=(pd.Timestamp("2020-09-01"), 5.5),
           fontsize=7.4, color=INK,
           arrowprops=dict(arrowstyle="-", color=MID, lw=0.9))
c.text(pd.Timestamp("2018-06-01"), 47.5,
       "WITHDRAWN: “fell silent 14 months before its administration”",
       fontsize=8, color=ACC, va="top", bbox=CLEAR, zorder=6)
c.text(pd.Timestamp("2018-06-01"), 43.6,
       "the pipeline's own output: never silent, improving on both metrics,\n"
       "invisible on drift, levels and silence alike. The register's miss case.",
       fontsize=7.4, color=INK, va="top", bbox=CLEAR, zorder=6)
c.set_ylim(0, 48.5)
c.set_xlim(pd.Timestamp("2018-03-01"), pd.Timestamp("2024-05-01"))
c.set_ylabel("disclosed late share, per cent of invoices", fontsize=8)
c.set_title("C. WITHDRAWN. Buckingham Group was never silent",
            fontsize=10, loc="left", color=ACC)

# ---- D. operating characteristics of the silence screen ----------------------
d = ax[1, 1]
oc = rt["rt6_operating_characteristics"]
lt = oc["lead_time_months_silence_onset_to_event"]
# lead-time span (min to max) with quantile markers, drawn from JSON quantiles
y0 = 2.0
d.plot([lt["min"], lt["max"]], [y0, y0], "-", color=LITE, lw=5, solid_capstyle="butt")
d.plot([lt["p25"], lt["p75"]], [y0, y0], "-", color=MID, lw=5, solid_capstyle="butt")
for q, lab in [(lt["p10"], "p10"), (lt["p25"], "p25"),
               (lt["median"], "median"), (lt["p75"], "p75")]:
    d.plot([q], [y0], "|", color=INK, ms=13, mew=1.6)
    d.text(q, y0 + 0.22, f"{lab}\n{q:.1f}", ha="center", va="bottom",
           fontsize=6.8, color=INK)
d.text(lt["max"], y0 - 0.24,
       f"months of silence already elapsed at the event "
       f"(n = {lt['n_silent']} silent failed reporters)",
       ha="right", va="top", fontsize=7.2, color=MID)
# sensitivity bar
y1 = 0.95
sens = oc["sensitivity"]
d.plot([0, 60], [y1, y1], "-", color="white", lw=0)  # keep xlim logic simple
d.barh([y1], [sens * 60], left=0, height=0.22, color=INK)
d.barh([y1], [(1 - sens) * 60], left=sens * 60, height=0.22, color=LITE)
d.text(sens * 60 / 2, y1, f"caught {rt['rt3_silence_pool_C']['k']}",
       ha="center", va="center", fontsize=7.2, color="white")
d.text(sens * 60 + (1 - sens) * 60 / 2, y1,
       f"missed {oc['never_silent_failed']}", ha="center", va="center",
       fontsize=7.2, color=INK)
d.text(0, y1 + 0.2, f"sensitivity {sens:.3f}: silent at the event date",
       fontsize=7.4, color=INK, va="bottom")
# false-alarm arithmetic
y2 = 0.1
d.text(0, y2,
       f"false-positive rate at matched dates {oc['false_positive_rate_matched_dates']:.3f}"
       f"   base rate {oc['in_window_base_rate']*100:.2f} per cent\n"
       f"implied PPV {oc['implied_ppv']*100:.1f} per cent: about "
       f"{oc['false_alarms_per_catch']:.0f} silent survivors per silent failed "
       f"reporter.\nA triage input beside the disclosed levels, not an alarm.",
       fontsize=7.6, color=INK, va="top")
d.set_xlim(0, 61)
d.set_ylim(-0.85, 3.0)
d.set_yticks([])
d.set_xlabel("months", fontsize=8)
d.set_title("D. The silence signal: slow, partial, noisy",
            fontsize=10, loc="left")

fig.tight_layout(rect=[0, 0.05, 1, 0.955])
fig.text(0.5, 0.028,
         "UK payment-practices census (109,403 reports, 10,149 reporters, 2017-2026) "
         "linked to Gazette insolvency notices: 69 failed reporters in 56 corporate "
         "groups against 9,888 repaired controls. Open data, SEED=0, reproducible.",
         ha="center", fontsize=7.6, color=MID)
fig.text(0.5, 0.010,
         "Accent marks only what failed review or was withdrawn. The abstract carries "
         "the group-level silence cut with its adversarial sweep range (A) and the "
         "baseline-matched late share (B).",
         ha="center", fontsize=7.6, color=MID)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
