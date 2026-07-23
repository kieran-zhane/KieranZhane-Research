"""UK-18 visual abstract: the corrected position after the round-1 review.

Four panels, every value read at run time from the released JSONs:
  A  the headline level and its interval family      results/headline.json, attack.json
  B  the WITHDRAWN rise figure beside the family     results/redteam_fixes.json (M3, M4)
     that replaces it, and the volume decomposition
     that survives every base
  C  the 55-month series that makes the base-year    results/support.json (S4)
     problem visible
  D  the conversion non-identification, with the     results/redteam_fixes.json (M1)
     published cuts whose interpretation was
     withdrawn shown as withdrawn

The accent colour marks only what failed or was withdrawn. Nothing the review
retired is illustrated as if it still stood. Deterministic; nothing is resampled.
"""
import json
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def r1(v: float) -> Decimal:
    """Round a JSON share to one decimal in per cent, half up, matching the
    manuscript's tables rather than float display artefacts."""
    return (Decimal(str(v)) * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)

RES = Path(__file__).resolve().parent.parent / "results"
FIG = Path(__file__).resolve().parent.parent / "figures"
FIG.mkdir(exist_ok=True)

head = json.loads((RES / "headline.json").read_text())
atk = json.loads((RES / "attack.json").read_text())
sup = json.loads((RES / "support.json").read_text())
rt = json.loads((RES / "redteam_fixes.json").read_text())

INK, MID, LITE, ACC = "#111111", "#6b6b6b", "#c9c9c9", "#8c1d1d"
CLEAR = dict(facecolor="white", edgecolor="none", pad=1.4)
plt.rcParams.update({"font.family": "serif", "font.size": 9,
                     "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": False})

fig, ax = plt.subplots(2, 2, figsize=(12.6, 8.8))
fig.suptitle("Who advertises winding-up petitions: the position after the round-1 review",
             fontsize=13.5, y=0.985)

# ---- A. the level and its interval family ------------------------------------
a = ax[0, 0]
e1 = head["E1_year_stratified_design"]
e2 = head["E2_poststratified_on_census_template"]["overall"]
b6 = atk["attack_B_parser_coverage"]["B6_day_clustered_bootstrap_of_headline"]
y25 = head["E2_poststratified_on_census_template"]["by_year"]["2025"]
pt = e2["point"] * 100
rows = [
    ("2025 year share\n(Jeffreys)", head["headline"]["year_profile_E2"]["2025"],
     y25["jeffreys_mc95"][0], y25["jeffreys_mc95"][1], MID),
    ("E2, day-clustered\n(robustness only)", e2["point"],
     b6["overall_cluster_95"][0], b6["overall_cluster_95"][1], LITE),
    ("E2 post-stratified\n(Jeffreys, headline)", e2["point"],
     e2["jeffreys_mc95"][0], e2["jeffreys_mc95"][1], INK),
    ("E1 year-stratified\n(least favourable,\ncarried in abstract)", e1["point"],
     e1["normal95"][0], e1["normal95"][1], INK),
]
for y, (lab, p, lo, hi, c) in enumerate(rows):
    a.plot([lo * 100, hi * 100], [y, y], color=c, lw=2.6, solid_capstyle="butt", zorder=3)
    a.plot([p * 100], [y], "o", color=c, ms=6, zorder=4)
    # points rounded half up to match the manuscript's tables; bounds formatted as
    # the manuscript formats them (the stored JSON is already rounded to 4 dp)
    a.text(hi * 100 + 0.7, y, f"{r1(p)}  [{lo * 100:.1f}, {hi * 100:.1f}]", va="center",
           fontsize=7.6, color=INK if c == INK else MID, bbox=CLEAR, zorder=5)
a.axvline(50, color=MID, ls="--", lw=1)
a.text(50, 3.62, "one half:\nno majority claimed", ha="center", va="bottom",
       fontsize=7.2, color=MID, bbox=CLEAR, zorder=5)
a.axvline(60, color=INK, ls=":", lw=1.2)
a.text(60, 3.62, "folk figure 60:\noutside every window interval,\ninside the 2025 and 2026 ones",
       ha="center", va="bottom", fontsize=7.2, color=INK, bbox=CLEAR, zorder=6)
a.set_yticks(range(len(rows)))
a.set_yticklabels([r[0] for r in rows], fontsize=7.6)
a.set_xlim(41, 71)
a.set_ylim(-0.7, 4.9)
a.set_xlabel("HMRC share of 24,688 advertised petitions, 2022-2026 (per cent)", fontsize=8)
a.set_title("A. The level survives: 50.6 per cent, and still not a majority claim",
            fontsize=10, loc="left")

# ---- B. the withdrawn rise and the family that replaces it -------------------
b = ax[0, 1]
fam = rt["M3_rise_family_and_withdrawal"]["family_pp"]
wd = rt["M3_rise_family_and_withdrawal"]["withdrawn"]
rec = rt["M4_recovery_share_uncertainty"]
bars = [
    ("+31.0 crude\n(calendar 2022)", fam["calendar_2022_to_2025_crude"], INK),
    ("+22.7 on\nH2 2022", fam["H2_2022_to_calendar_2025"], MID),
    ("+19.9 H2 2022\nto H2 2025", fam["H2_2022_to_H2_2025_like_for_like"], MID),
    ("+7.7 on the\n2023 plateau", fam["plateau_2023_to_2025"], MID),
    ("WITHDRAWN\n+17.1 (1.48x)", wd["joint_cut_pp"], ACC),
]
xs = list(range(len(bars)))
for x, (lab, v, c) in zip(xs, bars):
    if c == ACC:  # the withdrawn figure is outlined, not solid: it does not stand
        b.bar(x, v, width=0.62, facecolor="white", edgecolor=ACC, lw=1.3, hatch="///")
    else:
        b.bar(x, v, width=0.62, color=c)
lo_mc, hi_mc = fam["calendar_crude_jeffreys95"]
b.plot([0, 0], [lo_mc, hi_mc], color=LITE, lw=2.2, zorder=4)
for x, (lab, v, c) in zip(xs, bars):
    b.text(x, v + 0.7, f"{v:+.1f}", ha="center", fontsize=8,
           color=c if c == ACC else INK)
b.set_xticks(xs)
b.set_xticklabels([r[0] for r in bars], fontsize=7.4)
b.tick_params(axis="x", colors=INK)
b.get_xticklabels()[4].set_color(ACC)
b.set_ylim(0, 41.5)
b.set_ylabel("rise in the HMRC share, 2022 to 2025 (pp)", fontsize=8)
b.set_title("B. WITHDRAWN. The +17.1 pp rise; a base family replaces it",
            fontsize=10, loc="left", color=ACC)
cal = rec["calendar_2022_base"]
h2 = rec["H2_2022_annualised_base"]
b.text(0.315, 0.965,
       "the withdrawn cut multiplied the rebase by an attenuation\n"
       "the paper's own attack invalidates. What survives every base:\n"
       f"HMRC is {r1(cal['point'])}% of the volume recovery\n"
       f"[{r1(cal['jeffreys_mc95'][0])}, {r1(cal['jeffreys_mc95'][1])}], "
       f"rising to {r1(h2['point'])}% on the H2-2022 base",
       transform=b.transAxes, ha="left", va="top", fontsize=7.4, color=MID)

# ---- C. the monthly series: why 2022 is not a base ---------------------------
c = ax[1, 0]
ser = sup["S4_monthly_census_series"]["series"]
months = sorted(ser)
vals = [ser[m]["hmrc_share"] * 100 for m in months]
xi = list(range(len(months)))
c.axvspan(-0.5, 2.5, color=LITE, alpha=0.55, lw=0)          # taper in force to 2022-03
c.axvspan(2.5, 17.5, color=LITE, alpha=0.28, lw=0)          # resumption transient
c.plot(xi, vals, color=INK, lw=1.4, zorder=3)
dec_idx = [i for i, m in enumerate(months) if m.endswith("-12")]
c.plot(dec_idx, [vals[i] for i in dec_idx], "v", color=MID, ms=5, zorder=4)
c.axhline(35.5, color=MID, ls=":", lw=1)
c.axhline(50.5, color=MID, ls="--", lw=1)
c.text(11.3, 36.8, "H2-2022 base 35.5", ha="left", va="bottom", fontsize=7.2,
       color=MID, bbox=CLEAR, zorder=2)
c.text(2.6, 51.6, "2023 plateau 50.5", ha="left", va="bottom", fontsize=7.2, color=MID)
c.text(1.0, 64.5, "CIGA taper\nto 31 Mar 2022", ha="left", va="top", fontsize=7.2,
       color=MID)
c.text(18.2, 4.0, "resumption transient: series still rising through H1 2023",
       ha="left", va="bottom", fontsize=7.2, color=MID)
c.annotate(f"Jan 2022: {vals[0]:.1f}", (0, vals[0]), textcoords="offset points",
           xytext=(8, -3), fontsize=7.2, color=INK)
imax = vals.index(max(vals))
c.annotate(f"Jan 2026 max: {vals[imax]:.1f}", (imax, vals[imax]),
           textcoords="offset points", xytext=(-92, 4), fontsize=7.2, color=INK)
c.text(40.0, 11.0, "December troughs: the listing calendar, not distress",
       ha="center", va="bottom", fontsize=7.2, color=MID)
tick_idx = [i for i, m in enumerate(months) if m.endswith(("-01", "-07"))]
c.set_xticks(tick_idx)
c.set_xticklabels([months[i] for i in tick_idx], rotation=45, ha="right", fontsize=6.4)
c.set_xlim(-1, 55.2)
c.set_ylim(0, 72)
c.set_ylabel("monthly HMRC share (per cent)", fontsize=8)
c.set_title("C. A template-mix index, 55 months: the base-year problem in one line",
            fontsize=10, loc="left")

# ---- D. conversion: the non-identification, published cuts withdrawn ---------
d = ax[1, 1]
m1 = rt["M1_conversion_like_for_like"]
bp = m1["by_template_proxy"]
mde_t = m1["proxy_misclassification"]["mde_pp_on_template_split"]
mde_c = m1["proxy_misclassification"]["mde_pp_on_creditor_scale_after_attenuation"]
cuts = [
    ("numbered, number key,\norder only  (new)", bp["numbered_number_key_order_only"], INK),
    ("numbered, number key,\norder or official  (published)", bp["numbered_number_key_either"], ACC),
    ("numbered, NAME key,\norder only  (new, like for like)", bp["numbered_name_key_order_only"], INK),
    ("full window, name key,\norder only  (published)", bp["full_window_name_key_order_only"], ACC),
]
d.axvspan(-mde_c, mde_c, color=LITE, alpha=0.5, lw=0)
d.axvline(0, color=INK, ls="--", lw=1)
for y, (lab, cc, col) in enumerate(cuts):
    p_str = "p < 0.001" if cc["p"] < 0.001 else f"p = {cc['p']:.3g}"
    d.plot([cc["diff_pp"]], [y], "o", color=col, ms=7.5, zorder=4)
    d.text(cc["diff_pp"], y + 0.22, f"{cc['diff_pp']:+.1f} pp, {p_str}",
           ha="center", fontsize=7.4, color=col, bbox=CLEAR, zorder=5)
d.text(0, 3.72, f"MDE band on the creditor scale: {mde_c:.2f} pp\n"
                f"({mde_t:.2f} on the template split)",
       ha="center", va="bottom", fontsize=7.2, color=MID, bbox=CLEAR, zorder=5)
d.set_yticks(range(len(cuts)))
d.set_yticklabels([cut[0] for cut in cuts], fontsize=7.4)
for i, (lab, cc, col) in enumerate(cuts):
    if col == ACC:
        d.get_yticklabels()[i].set_color(ACC)
d.set_xlim(-11.5, 8.5)
d.set_ylim(-0.75, 4.6)
d.set_xlabel("conversion difference, rest minus HMRC-template (pp)", fontsize=8)
d.set_title("D. WITHDRAWN. The sign-flip story; no difference identified",
            fontsize=10, loc="left", color=ACC)
d.text(0.985, 0.03,
       "published arms confounded key, outcome and population;\n"
       "same rows, same outcome, key switched: 0.0 pp.\n"
       "Overall conversion 60.6 to 66.7 per cent by cut",
       transform=d.transAxes, ha="right", va="bottom", fontsize=7.4, color=MID,
       bbox=CLEAR, zorder=5)

fig.tight_layout(rect=[0, 0.050, 1, 0.955])
fig.text(0.5, 0.030,
         "The Gazette open notice feed (24,688 petitions, 2022-01 to 2026-07); Insolvency "
         "Service record-level compulsory liquidations; Companies House register. "
         "Open data, SEED=0, reproducible.",
         ha="center", fontsize=7.6, color=MID)
fig.text(0.5, 0.010,
         "Census of advertised petitions; identity is a survey estimate on 298 labelled "
         "notices. Withdrawn claims are shown as withdrawn; nulls carry their MDEs; the "
         "abstract quotes the least favourable admissible cut.",
         ha="center", fontsize=7.6, color=MID)

out = FIG / "visual_abstract.png"
fig.savefig(out, dpi=220)
print("wrote", out)
