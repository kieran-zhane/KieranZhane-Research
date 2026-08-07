#!/usr/bin/env python3
"""UK-1 stage 04: the five figures. Every N is read from the stage 01-03 JSON.

  Figure_1  matching funnel, real N at each stage
  Figure_2  EPC band distribution by SIC section
  Figure_3  registered-office concentration (the identification problem)
  Figure_4  insolvency rate and adjusted odds by EPC band
  Figure_5  event rate by registered-office concentration: the inverted U
            (Rev 2 headline: the corrected mechanism)

Rev 2 (post-red-team): Figure 4b carries premises-clustered 95% CIs (iid CIs
are wrong by construction here -- the band is a premises-level regressor);
Figure 4c reports band G alongside A and F and no longer clips the no-filter
inversion point.

300 dpi, Okabe-Ito colour-blind-safe palette, SI units on axes.
Captions live in RESULTS.md and are self-contained.

Run:  .venv/bin/python code/04_figures.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter, MaxNLocator, NullFormatter  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FIGS, OKABE_ITO, PROC, SECTION_LABEL  # noqa: E402

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})

# Band colours: perceptually ordered, colour-blind safe (Okabe-Ito subset).
BAND_ORDER = ["A", "B", "C", "D", "E", "F", "G"]
BAND_COLOUR = {
    "A": OKABE_ITO["blue"], "B": OKABE_ITO["sky"], "C": OKABE_ITO["green"],
    "D": OKABE_ITO["yellow"], "E": OKABE_ITO["orange"], "F": OKABE_ITO["vermillion"],
    "G": OKABE_ITO["purple"],
}


def _thousands(x, _pos):
    return f"{int(x):,}"


def fig1(s1: dict, s2: dict, s3: dict) -> None:
    """Matching funnel with the real N surviving each stage."""
    stages = [
        ("EPC certificates lodged\n2012-2026 (raw rows)", s1["raw_rows"]),
        ("after dedup D1+D2\n(premises x certificate-date)", s1["epc_certificates_rows"]),
        ("distinct premises", s1["epc_premises_rows"]),
        ("premises with usable\npostcode + address", s2["epc_premises_matchable"]),
        ("premises matched to >=1 company\n(T1 exact address)",
         s2["match"]["by_tier"]["T1_exact"]["distinct_premises"]),
        ("premises surviving concentration\nfilter (address hosts <=5 firms)",
         s2["primary_sample"]["T1_and_addr_le_5"]["distinct_premises"]),
    ]
    comp = [
        ("companies on register\n(2026-07-01 snapshot)", s2["ch_rows"]),
        ("companies with usable\npostcode + address", s2["ch_matchable"]),
        ("companies T1-matched\nto an EPC premises",
         s2["match"]["by_tier"]["T1_exact"]["distinct_companies"]),
        ("PRIMARY SAMPLE: also at an address\nhosting <=5 companies",
         s2["primary_sample"]["T1_and_addr_le_5"]["distinct_companies"]),
        ("estimation sample (missing SIC\nretained as explicit category)",
         s3["models"][0]["n"]),
    ]

    fig, axes = plt.subplots(1, 2, figsize=(11, 5.6))
    for ax, data, title, col in [
        (axes[0], stages, "A. Premises side: the EPC register", OKABE_ITO["blue"]),
        (axes[1], comp, "B. Firm side: Companies House", OKABE_ITO["vermillion"]),
    ]:
        labels = [d[0] for d in data]
        vals = [d[1] for d in data]
        y = np.arange(len(vals))[::-1]
        top = vals[0]
        ax.barh(y, vals, color=col, alpha=0.85, height=0.62)
        for yi, v in zip(y, vals):
            ax.text(v + top * 0.015, yi, f"{v:,}  ({v / top * 100:.1f}%)",
                    va="center", fontsize=8)
        ax.set_yticks(y)
        ax.set_yticklabels(labels, fontsize=7.6)
        ax.set_xlim(0, top * 1.42)
        ax.set_xlabel("count")
        ax.set_title(title, loc="left", fontweight="bold")
        ax.xaxis.set_major_locator(MaxNLocator(nbins=4))
        ax.xaxis.set_major_formatter(FuncFormatter(_thousands))
    fig.suptitle(
        "Figure 1. Matching funnel: EPC non-domestic premises to Companies House firms",
        x=0.01, ha="left", fontsize=11, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(FIGS / "Figure_1_matching_funnel.png")
    plt.close(fig)
    print("  Figure_1_matching_funnel.png")


def fig2(s3: dict) -> None:
    """EPC band composition by SIC section (matched primary sample)."""
    rows = s3["descriptive"]["band_by_sic_section_rowpct"]
    counts = s3["descriptive"]["band_by_sic_section_counts"]
    tot = {k: sum(v.values()) for k, v in counts.items()}
    # Order sections by share of D-G (worst-rated) descending; drop tiny sections.
    keep = [k for k in rows if tot.get(k, 0) >= 500]
    order = sorted(keep, key=lambda k: -sum(rows[k].get(b, 0) for b in ["D", "E", "F", "G"]))

    fig, ax = plt.subplots(figsize=(9.2, 6.2))
    left = np.zeros(len(order))
    for b in BAND_ORDER:
        vals = np.array([rows[k].get(b, 0.0) for k in order])
        ax.barh(np.arange(len(order)), vals, left=left, height=0.72,
                color=BAND_COLOUR[b], label=b, edgecolor="white", linewidth=0.4)
        left += vals
    ax.set_yticks(np.arange(len(order)))
    ax.set_yticklabels([f"{SECTION_LABEL.get(k, k)}  (n={tot[k]:,})" for k in order],
                       fontsize=8)
    ax.set_xlabel("share of matched premises within SIC section (%)")
    ax.set_xlim(0, 100)
    ax.invert_yaxis()
    ax.legend(title="EPC asset\nrating band", bbox_to_anchor=(1.01, 1), loc="upper left",
              fontsize=8, title_fontsize=8, frameon=False)
    ax.set_title("Figure 2. EPC asset-rating band composition by SIC section\n"
                 "(primary matched sample: exact address match, registered address "
                 "hosting <=5 companies)",
                 loc="left", fontweight="bold", fontsize=10)
    fig.tight_layout()
    fig.savefig(FIGS / "Figure_2_band_by_sector.png")
    plt.close(fig)
    print("  Figure_2_band_by_sector.png")


def fig3(s2: dict) -> None:
    """The registered-office concentration problem, visualised."""
    conc = pd.read_parquet(PROC / "regoffice_concentration.parquet",
                           columns=["n_companies", "postcode", "addr_norm"])
    nc = conc["n_companies"].to_numpy()
    r = s2["regoffice"]

    fig = plt.figure(figsize=(13.4, 5.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.0, 1.5], wspace=0.62)

    # (a) CCDF on log-log axes
    ax = fig.add_subplot(gs[0, 0])
    vals = np.sort(nc)
    ccdf = 1.0 - np.arange(len(vals)) / len(vals)
    ax.loglog(vals, ccdf, color=OKABE_ITO["blue"], lw=1.6)
    ax.set_xlabel("companies sharing one registered address")
    ax.set_ylabel("P(X $\\geq$ x)  [share of addresses]")
    ax.set_title(f"a. Extreme-tailed distribution\nmax = {r['max_companies_per_address']:,}"
                 f" at one address", loc="left", fontsize=8.5, fontweight="bold")
    ax.grid(alpha=0.25, which="both", lw=0.4)
    ax.axvline(5, color=OKABE_ITO["vermillion"], ls="--", lw=1.1)
    ax.text(5.6, 0.35, "exclusion\nrule N=5", fontsize=7.5, color=OKABE_ITO["vermillion"])

    # (b) share of COMPANIES at addresses hosting > N
    ax = fig.add_subplot(gs[0, 1])
    tt = r["threshold_table"]
    xs = [t["N"] for t in tt]
    ys = [t["share_of_companies_pct"] for t in tt]
    ax.semilogx(xs, ys, "o-", color=OKABE_ITO["vermillion"], lw=1.6, ms=4)
    ax.set_xlabel("N (companies hosted at a registered address)")
    ax.set_ylabel("% of all companies at addresses hosting > N")
    ax.set_ylim(0, 65)
    ax.grid(alpha=0.25, lw=0.4)
    ax.set_title("b. Most companies share an address\n"
                 f"{ys[0]:.1f}% sit with >=1 other firm",
                 loc="left", fontsize=8.5, fontweight="bold")
    for t, dx, dy in [(tt[3], 7, 9), (tt[7], -34, -13)]:
        ax.annotate(f"N={t['N']}: {t['share_of_companies_pct']:.1f}%",
                    (t["N"], t["share_of_companies_pct"]),
                    textcoords="offset points", xytext=(dx, dy), fontsize=7.5)

    # (c) top hosting addresses
    ax = fig.add_subplot(gs[0, 2])
    top = conc.nlargest(12, "n_companies")
    lab = [f"{a[:34]}\n{p}" for a, p in zip(top["addr_norm"], top["postcode"])]
    yy = np.arange(len(top))[::-1]
    ax.barh(yy, top["n_companies"], color=OKABE_ITO["purple"], height=0.66)
    for yi, v in zip(yy, top["n_companies"]):
        ax.text(v * 1.02, yi, f"{v:,}", va="center", fontsize=7)
    ax.set_yticks(yy)
    ax.set_yticklabels(lab, fontsize=6.0)
    ax.tick_params(axis="y", pad=1)
    ax.set_xlabel("companies registered at the address")
    ax.set_xlim(0, top["n_companies"].max() * 1.24)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=4))
    ax.xaxis.set_major_formatter(FuncFormatter(_thousands))
    ax.set_title("c. The agent addresses\n(formation agents, not trading premises)",
                 loc="left", fontsize=8.5, fontweight="bold")

    fig.suptitle("Figure 3. The registered-office problem: Companies House records an "
                 "agent's address, not the trading premises",
                 x=0.01, y=0.995, ha="left", fontsize=11, fontweight="bold")
    fig.savefig(FIGS / "Figure_3_regoffice_concentration.png")
    plt.close(fig)
    print("  Figure_3_regoffice_concentration.png")


def fig4(s3: dict) -> None:
    """Insolvency by EPC band: raw rate, adjusted odds, threshold sensitivity."""
    desc = s3["descriptive"]["open_insolvency_rate_by_band"]
    m1 = next(m for m in s3["models"] if m["model"].startswith("M1 "))
    sens = s3["threshold_sensitivity_band_gradient"]

    fig, axes = plt.subplots(1, 3, figsize=(12.8, 4.7))

    # (a) raw rate by band
    ax = axes[0]
    bands = [b for b in BAND_ORDER if b in desc]
    rates = [desc[b]["rate_pct"] for b in bands]
    ns = [desc[b]["n"] for b in bands]
    # Wilson 95% interval for a proportion
    lo, hi = [], []
    for b in bands:
        k, n = desc[b]["events"], desc[b]["n"]
        p = k / n
        z = 1.96
        den = 1 + z**2 / n
        cen = (p + z**2 / (2 * n)) / den
        half = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / den
        lo.append(max(0, (cen - half)) * 100)
        hi.append((cen + half) * 100)
    ax.bar(bands, rates, color=[BAND_COLOUR[b] for b in bands], alpha=0.9)
    ax.errorbar(bands, rates, yerr=[np.array(rates) - np.array(lo),
                                    np.array(hi) - np.array(rates)],
                fmt="none", ecolor="black", elinewidth=0.9, capsize=2.5)
    for i, (b, r_) in enumerate(zip(bands, rates)):
        ax.text(i, hi[i] + 0.06, f"n={ns[i]:,}", ha="center", fontsize=6.4, rotation=90)
    ax.set_ylabel("firms with an open insolvency process (%)")
    ax.set_xlabel("EPC asset-rating band")
    ax.set_ylim(0, max(hi) * 1.35)
    ax.set_title("a. Unadjusted rate\n(primary matched sample)", loc="left",
                 fontsize=9, fontweight="bold")

    # (b) adjusted odds ratios. CIs are PREMISES-CLUSTERED (Rev 2): the band is
    # a premises-level regressor, so iid intervals are wrong by construction.
    ax = axes[1]
    terms = m1["terms"]
    clu_terms = m1.get("clustered", {}).get("premises_key", {}).get("terms", terms)
    show = [b for b in BAND_ORDER if f"band_{b}" in terms or b == "C"]
    ors, los, his = [], [], []
    for b in show:
        if b == "C":
            ors.append(1.0); los.append(1.0); his.append(1.0)
        else:
            t = terms[f"band_{b}"]
            tc = clu_terms.get(f"band_{b}", t)
            ors.append(t["odds_ratio"]); los.append(tc["or_ci_low"]); his.append(tc["or_ci_high"])
    xx = np.arange(len(show))
    ax.axhline(1.0, color="grey", lw=0.9, ls="--")
    ax.errorbar(xx, ors, yerr=[np.array(ors) - np.array(los), np.array(his) - np.array(ors)],
                fmt="o", ms=5, color="black", ecolor="black", elinewidth=1.1, capsize=3,
                zorder=3)
    for i, b in enumerate(show):
        ax.plot(xx[i], ors[i], "o", ms=5, color=BAND_COLOUR[b], zorder=4)
    ax.set_xticks(xx)
    ax.set_xticklabels([f"{b}\n(ref)" if b == "C" else b for b in show])
    ax.set_yscale("log")
    ax.set_yticks([0.4, 0.6, 1.0, 1.5, 2.0, 3.0])
    ax.set_yticklabels(["0.4", "0.6", "1.0", "1.5", "2.0", "3.0"])
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.minorticks_off()
    ax.set_ylabel("odds ratio vs band C (log scale)")
    ax.set_xlabel("EPC asset-rating band")
    ax.set_title(f"b. Adjusted odds ratio, premises-\nclustered 95% CI (n={m1['n']:,}, "
                 f"{m1['events']:,} events)", loc="left", fontsize=9, fontweight="bold")

    # (c) sensitivity to the exclusion threshold. Band G is shown alongside A
    # and F (its converged path is erratic and is reported, not omitted), and
    # the y-limits are computed from the data so the no-filter inversion point
    # is never clipped.
    ax = axes[2]
    xs = list(range(len(sens)))
    labs = [str(s["N"]) for s in sens]
    all_ys = []
    for key, b, col, ls in [("band_F_or", "F", BAND_COLOUR["F"], "-"),
                            ("band_A_or", "A", BAND_COLOUR["A"], "-"),
                            ("band_G_or", "G", BAND_COLOUR["G"], ":")]:
        ys = [s[key] for s in sens]
        all_ys += [v for v in ys if v is not None]
        ax.plot(xs, ys, "o" + ls, color=col, lw=1.5, ms=4, label=f"band {b} vs C")
    ax.axhline(1.0, color="grey", lw=0.9, ls="--")
    ax.set_xticks(xs)
    ax.set_xticklabels(labs, fontsize=7.5, rotation=45)
    ax.set_xlabel("exclusion rule: drop addresses hosting > N companies")
    ax.set_ylabel("odds ratio vs band C")
    ax.set_title("c. The gradient depends on excluding hub\naddresses, and inverts "
                 "without it", loc="left", fontsize=9, fontweight="bold")
    ax.legend(fontsize=7.5, frameon=False)
    ax.set_ylim(min(all_ys) * 0.85, max(all_ys) * 1.08)
    ax.annotate("no filter:\ngradient inverts", (len(sens) - 1, sens[-1]["band_A_or"]),
                textcoords="offset points", xytext=(-52, -22), fontsize=7,
                color=OKABE_ITO["vermillion"])

    fig.suptitle("Figure 4. Open insolvency by EPC asset-rating band "
                 "(association, not hazard: see RESULTS.md on survivorship)",
                 x=0.01, ha="left", fontsize=11, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(FIGS / "Figure_4_insolvency_by_band.png")
    plt.close(fig)
    print("  Figure_4_insolvency_by_band.png")


def fig5(s3: dict) -> None:
    """Rev 2 headline: event rate by registered-office concentration.

    The inverted U is the corrected mechanism. The 101-1000 stratum
    (addresses whose other residents are already in an insolvency process)
    carries the inversion; the 1001+ mega-agents, the population the paper's
    title leads with, have the LOWEST event rate in the table. The institutional
    label on those addresses is untested (v2 adjudication) and is not asserted
    on the figure.
    """
    curve = s3["mechanism"]["event_rate_by_concentration_T1"]
    ip = s3["mechanism"]["ip_screen"]
    labs = list(curve.keys())
    rates = [curve[k]["rate_pct"] for k in labs]
    ns = [curve[k]["n"] for k in labs]
    evs = [curve[k]["events"] for k in labs]
    ip_evs = [curve[k]["events_at_ip_addresses"] for k in labs]

    colours = [OKABE_ITO["blue"]] * len(labs)
    colours[labs.index("101-1000")] = OKABE_ITO["vermillion"]
    colours[labs.index("1001+")] = OKABE_ITO["grey"]

    fig, ax = plt.subplots(figsize=(8.0, 5.2))
    xx = np.arange(len(labs))
    ax.bar(xx, rates, color=colours, width=0.62)
    for i, r_ in enumerate(rates):
        ax.text(i, r_ + 0.09, f"{r_:.2f}%", ha="center", fontsize=9,
                fontweight="bold")
    ax.annotate(
        "addresses whose OTHER residents\nare already insolvent\n("
        f"{curve['101-1000']['events_at_ip_addresses']:,} of "
        f"{curve['101-1000']['events']:,} events\nat majority-insolvent addresses)",
        (labs.index("101-1000"), rates[labs.index("101-1000")]),
        textcoords="offset points", xytext=(-160, -12), fontsize=7.5,
        color=OKABE_ITO["vermillion"],
        arrowprops=dict(arrowstyle="->", color=OKABE_ITO["vermillion"], lw=1.0))
    ax.annotate(
        "mega-agents (the '75,522\ncompanies' address class):\nLOWEST event rate",
        (labs.index("1001+"), rates[labs.index("1001+")]),
        textcoords="offset points", xytext=(-30, 24), fontsize=7.5, color="dimgrey",
        arrowprops=dict(arrowstyle="->", color="dimgrey", lw=1.0))
    ax.set_xticks(xx)
    ax.set_xticklabels([f"{lab}\nn={n_:,}\n{e_:,} ev." for lab, n_, e_ in
                        zip(labs, ns, evs)], fontsize=7.6)
    ax.set_xlabel("companies registered at the firm's registered address",
                  labelpad=10)
    ax.set_ylabel("share of firms in an open insolvency process (%)")
    ax.set_ylim(0, max(rates) * 1.22)
    ax.set_title(
        "Figure 5. The corrected mechanism: event rate by registered-office "
        "concentration\nis an inverted U "
        f"({ip['t1_events_at_ip_pct']}% of unfiltered T1 events sit at "
        "majority-insolvent (IP-signature) addresses)",
        loc="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    fig.savefig(FIGS / "Figure_5_event_rate_by_concentration.png")
    plt.close(fig)
    print("  Figure_5_event_rate_by_concentration.png")


def main() -> None:
    FIGS.mkdir(parents=True, exist_ok=True)
    s1 = json.load(open(PROC / "01_epc_stats.json"))
    s2 = json.load(open(PROC / "02_match_stats.json"))
    s3 = json.load(open(PROC / "03_analysis_stats.json"))
    print("Figures ->", FIGS)
    fig1(s1, s2, s3)
    fig2(s3)
    fig3(s2)
    fig4(s3)
    fig5(s3)


if __name__ == "__main__":
    main()
