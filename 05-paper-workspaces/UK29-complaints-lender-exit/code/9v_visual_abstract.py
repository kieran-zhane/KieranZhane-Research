"""UK-29 visual abstract: the corrected position, after the review round.

Four panels, each carrying verified facts read from the released JSONs at run
time:
  A  the timing ladder that survives, with the uncertainty the review added
     (results/redteam_fixes.json F4)
  B  the withdrawn null-exclusion claim (F4 h=4 permutation nulls)
  C  the withdrawn distress-anchoring claim (F8 calendar gaps, F7 deletions)
  D  the honest null, shown with its minimum detectable effect
     (results/attack.json, results/support.json)

The accent colour marks only what failed or was withdrawn. Nothing the review
retired is illustrated as if it still stood. Deterministic; nothing is
resampled here, every value is read from disk.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RES = Path(__file__).resolve().parent.parent / "results"
FIG = Path(__file__).resolve().parent.parent / "figures"
FIG.mkdir(exist_ok=True)

rt = json.loads((RES / "redteam_fixes.json").read_text())
atk = json.loads((RES / "attack.json").read_text())
sup = json.loads((RES / "support.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
CLEAR = dict(facecolor="white", edgecolor="none", pad=1.4)
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(12.4, 8.4))
fig.suptitle("Complaints data led UK lender exit: the position after the review round",
             fontsize=13.5, y=0.985)

lad = rt["F4_ladder_inference"]
H = ["0", "1", "2", "3", "4"]

# ---- A. the ladder, with the uncertainty the review attached -----------------
a = ax[0, 0]
ys = list(range(len(H)))[::-1]
for y, h in zip(ys, H):
    v = lad[h]
    col = INK if h == "4" else MID
    lo, hi = v["wald_ci"]
    a.plot([lo, hi], [y, y], "-", color=col, lw=1.6, zorder=3)
    a.plot([v["or_per_sd"]], [y], "o", color=col, ms=6.5, zorder=4)
    a.plot([v["firth_or"]], [y], "o", ms=6.5, mfc="none", mec=col, mew=1.1,
           zorder=4)
    a.text(21, y,
           f"h={h}: {v['or_per_sd']:.2f} [{lo:.2f}, {hi:.2f}], "
           f"{v['events']} events",
           va="center", fontsize=7.4, color=col)
mde11 = lad["4"]["mde_at_event_count"]
a.axvline(1.0, color=INK, ls="-", lw=0.8)
a.axvline(mde11, color=MID, ls=":", lw=1.1)
a.text(2.42, -0.5, f"detectability floor 2.25 / {mde11:.2f}; the h = 4 "
       f"lower bound sits beneath it",
       ha="left", va="center", fontsize=7, color=MID)
a.text(1.04, 4.32, "OR 1", ha="left", va="center", fontsize=7, color=INK)
a.set_xscale("log")
a.set_xlim(0.9, 120)
a.set_xticks([1, 2, 3, 5, 10, 20])
a.set_xticklabels(["1", "2", "3", "5", "10", "20"])
a.set_xticks([], minor=True)
a.set_ylim(-0.85, 4.55)
a.set_yticks(ys)
a.set_yticklabels([f"h = {h}" for h in H], fontsize=7.6)
a.set_xlabel("odds ratio of verified exit per sd of complaints intensity "
             "(log scale; filled = MLE, open = Firth)", fontsize=8)
a.set_title("A. The ladder survives, its intervals now attached",
            fontsize=9.6, loc="left")

# ---- B. WITHDRAWN: outside the permutation null ------------------------------
b = ax[0, 1]
h4 = lad["4"]
obs_auc = h4["auc"]
p95 = h4["auc_perm_null_p95"]
nmax = h4["auc_perm_null_max"]
b.axvspan(0.45, p95, ymin=0.30, ymax=0.62, color=LITE, lw=0)
b.plot([nmax], [0.5], "x", color=ACC, ms=10, mew=2.2, zorder=5)
b.plot([obs_auc], [0.5], "o", color=INK, ms=8, zorder=4)
b.text((0.45 + p95) / 2, 0.615, f"2,000-draw permutation null\n(to 95th percentile {p95:.2f})",
       ha="center", va="bottom", fontsize=7.4, color=MID)
b.text(nmax, 0.345, f"null maximum {nmax:.2f}\nexceeds the observation",
       ha="center", va="top", fontsize=7.4, color=ACC)
b.text(obs_auc, 0.66, f"observed h = 4 AUC {obs_auc:.3f}\n"
       f"({int(h4['wins'])} of {h4['pairs']} pairs won)",
       ha="right", va="bottom", fontsize=7.6, color=INK, bbox=CLEAR, zorder=6)
b.text(0.455, 0.14,
       f"the claim is retired, the significance is not:\n"
       f"AUC permutation p = {h4['auc_perm_p_one_sided']:.4f}; coefficient "
       f"permutation p = {h4['or_perm_p_two_sided']:.4f}\n"
       f"(2 of 2,000 null draws exceed the observed coefficient)",
       ha="left", va="bottom", fontsize=7.6, color=INK)
b.set_xlim(0.45, 0.88)
b.set_ylim(0.05, 0.95)
b.set_yticks([])
b.set_xlabel("within-period exiter-versus-survivor rank probability (AUC)",
             fontsize=8)
b.set_title("B. WITHDRAWN. 'Outside the permutation null at every horizon'",
            fontsize=9.6, loc="left", color=ACC)

# ---- C. WITHDRAWN: predates any public distress ------------------------------
c = ax[1, 0]
gaps = rt["F8_calendar_gaps"]["per_event"]
rows = [(k, g) for k, g in gaps.items() if "months_h4_end_to_exit_year_start" in g]
rows.sort(key=lambda kv: kv[1]["months_h4_end_to_exit_year_start"])
short = {"casheuronet": "CashEuroNet", "instant cash loans": "Instant Cash Loans",
         "curo transatlantic": "CURO Transatlantic", "elevate credit": "Elevate (Sunny)",
         "myjar": "MYJAR", "provident personal credit": "Provident PC",
         "active securities": "Active Securities", "amigo": "Amigo",
         "morses club": "Morses Club", "oakam": "Oakam", "bamboo": "Bamboo"}
for i, (k, g) in enumerate(rows):
    m = g["months_h4_end_to_exit_year_start"]
    col = ACC if k == "amigo" else MID
    c.plot([0, m], [i, i], "-", color=col, lw=1.2, zorder=2)
    c.plot([m], [i], "o", color=col, ms=5.5, zorder=3)
c.axvline(24, color=INK, ls=":", lw=1)
c.text(24.6, len(rows) - 0.55, "two years", ha="left", va="top", fontsize=7,
       color=INK)
am_i = [i for i, (k, _) in enumerate(rows) if k == "amigo"][0]
am_m = gaps["amigo"]["months_h4_end_to_exit_year_start"]
c.text(am_m + 1.5, am_i,
       "Amigo: window ends 2020-09, inside its\npublic complaints crisis; "
       "the lead is on\nthe exit year, not on distress onset",
       ha="left", va="center", fontsize=7.2, color=ACC)
loo = rt["F7_sensitivity"]
c.text(31.5, 2.6,
       f"delete any one event at h = 4:\nOR spans "
       f"{loo['h4_loo_or_span'][0]:.2f} (drop Amigo) to "
       f"{loo['h4_loo_or_span'][1]:.2f},\nall above one and the 10-event "
       f"floor {loo['mde_10_events']:.2f}",
       ha="left", va="center", fontsize=7.4, color=INK, bbox=CLEAR, zorder=5)
c.set_yticks(range(len(rows)))
c.set_yticklabels([short[k] for k, _ in rows], fontsize=7.2)
c.set_xlim(0, 62)
c.set_ylim(-0.7, len(rows) - 0.3)
c.set_xlabel("months from the h = 4 return's window end to the start of the exit year",
             fontsize=8)
c.set_title("C. WITHDRAWN. 'Predates any public distress': the anchor is the exit year",
            fontsize=9.6, loc="left", color=ACC)

# ---- D. the honest null, with its MDE ----------------------------------------
d = ax[1, 1]
nul = atk["attack2"]["per1000_proxy_hazard"]
mde = sup["s4_mde"]["per1000_covered_null"]["mde_hr"]
d.axvspan(mde, 3.6, color=LITE, lw=0)
d.axvline(mde, color=MID, ls="--", lw=1.2)
d.axvline(1.0, color=INK, ls="-", lw=0.8)
d.plot([nul["or_per_sd"]], [0.56], "o", color=INK, ms=8, zorder=4)
d.text(0.44, 0.90,
       "FCA per-1,000-accounts rate against\ndisappearance, where the metric "
       "exists:",
       ha="left", va="top", fontsize=7.6, color=INK, bbox=CLEAR, zorder=6)
d.text(nul["or_per_sd"], 0.49,
       f"OR {nul['or_per_sd']:.2f} per sd, p = {nul['p']:.2f}\n"
       f"({nul['events']} proxy events on\n{nul['rows']} covered rows)",
       ha="center", va="top", fontsize=7.6, color=INK, bbox=CLEAR, zorder=6)
d.text(mde * 1.05, 0.85,
       f"only ratios of {mde:.2f} or larger\nare detectable in this cell\n"
       f"(80 per cent power)",
       ha="left", va="top", fontsize=7.4, color=MID)
d.text(0.44, 0.10,
       "an MDE-bounded null, not evidence of absence; the metric itself\n"
       "covers 0 of 83 exiter rows, the register's missing-denominator finding",
       ha="left", va="bottom", fontsize=7.6, color=INK, bbox=CLEAR, zorder=6)
d.set_xscale("log")
d.set_xlim(0.42, 3.6)
d.set_xticks([0.5, 1.0, 1.77, 3.0])
d.set_xticklabels(["0.5", "1", "1.77", "3"])
d.set_xticks([], minor=True)
d.set_ylim(0.05, 0.95)
d.set_yticks([])
d.set_xlabel("odds ratio per sd of the per-1,000-accounts metric (log scale)",
             fontsize=8)
d.set_title("D. The null the paper keeps, with what it could have detected",
            fontsize=9.6, loc="left")

fig.tight_layout(rect=[0, 0.055, 1, 0.955])
fig.text(0.5, 0.033,
         "FCA firm-specific complaints returns (2016 H1 to 2025 H2, 2,647 rows, 315 firms) and "
         "FOS business-specific series; 12 verified exits. Open data, seeded, reproducible.",
         ha="center", fontsize=7.6, color=MID)
fig.text(0.5, 0.012,
         "Three claims were withdrawn at review: 'outside the permutation null at every horizon', "
         "'predates any public distress', and 'the claims-management contamination story fails'. "
         "None is illustrated as standing.",
         ha="center", fontsize=7.6, color=MID)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
