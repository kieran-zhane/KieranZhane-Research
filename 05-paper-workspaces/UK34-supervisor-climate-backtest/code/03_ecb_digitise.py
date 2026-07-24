"""UK-34 G1 step 3: digitise ECB 2022 CST Chart 14 (22 sectors, cumulative
loan losses in bp of REA, short-term disorderly vs baseline by 2024) from the
PDF's vector layer, with a Monte Carlo perturbation certificate; also attempt
Chart 7 interest-income shares as a robustness weight.

Vector route (not raster): the chart is drawn as filled rectangles (18 bars)
and closed 4-line polygons (2 bars) on page 39 (0-indexed 38); bar tops are
exact path coordinates, so the dominant digitisation error is axis
calibration, not pixel segmentation. Calibration is least squares of value on
the y-midpoints of the printed axis labels 0..600.

Certificate (threshold pre-registered in 01: ranking stability >= 95 per cent
over 20,000 seeded draws): each draw jitters every bar top by U(-0.75, +0.75)
pt (about +-6 bp, several times any plausible path-coordinate error) and
refits the calibration on label positions jittered U(-0.3, +0.3) pt; the
certificate records the share of draws in which the 9-section aggregate
ranking (primary unweighted mean) is unchanged.

Outputs: data/processed/ecb_chart14_sectoral.csv,
         data/processed/ecb_chart7_income_share.csv (if recoverable),
         results/ecb_digitisation.json.
SEED = 0.
"""

import json
import os

import fitz
import numpy as np
import pandas as pd

SEED = 0
WS = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
      "Portfolio/Summer 2026 Research/05-paper-workspaces")
UK34 = os.path.join(WS, "UK34-supervisor-climate-backtest")
RAW = os.path.join(UK34, "data", "raw")
PROC = os.path.join(UK34, "data", "processed")
RESULTS = os.path.join(UK34, "results")

# Chart 14 sector order (left to right on the chart, as printed on the page;
# the same 22 labels stage-0 verified in the PDF text), with the NACE Rev 2
# section concordance pre-registered in 00_stage0.py.
SECTORS = [
    ("Crop and animal production", "A"),
    ("Forestry", "A"),
    ("Mining", "B"),
    ("Food, beverages and tobacco", "C"),
    ("Textiles, wood and paper", "C"),
    ("Refined petroleum products", "C"),
    ("Chemicals", "C"),
    ("Pharmaceutical and rubber", "C"),
    ("Minerals", "C"),
    ("Basic metals", "C"),
    ("Electronics and machinery", "C"),
    ("Motor vehicles", "C"),
    ("Furniture", "C"),
    ("Electricity and energy supply", "D"),
    ("Water collection", "E"),
    ("Constructions", "F"),
    ("Wholesale and retail trade", "G"),
    ("Land", "H"),
    ("Water", "H"),
    ("Air", "H"),
    ("Storage and post", "H"),
    ("Real estate", "L"),
]

PAGE_C14 = 38  # 0-indexed page carrying Chart 14 (top chart)
PAGE_C7 = 29   # 0-indexed page carrying Chart 7 (top chart)


def bars_from_group(items):
    """Bars drawn as 're' rects or closed 4-'l' polygons -> (x0, x1, ytop, ybase)."""
    bars = []
    buf = []
    for it in items:
        if it[0] == "re":
            r = it[1]
            bars.append((r.x0, r.x1, r.y0, r.y1))
        elif it[0] == "l":
            buf.append(it)
            if len(buf) == 4:
                pts = [p for seg in buf for p in (seg[1], seg[2])]
                xs = sorted({round(p.x, 3) for p in pts})
                ys = sorted({round(p.y, 3) for p in pts})
                if len(xs) == 2 and len(ys) == 2:
                    bars.append((xs[0], xs[1], ys[0], ys[1]))
                buf = []
    return bars


def axis_labels(page, x_right_max, y_lo, y_hi):
    """Numeric labels (optionally %-suffixed) left of the plot area."""
    out = []
    for w in page.get_text("words"):
        x0, y0, x1, y1, txt = w[:5]
        t = txt.strip().rstrip("%")
        if x1 <= x_right_max and y_lo <= (y0 + y1) / 2 <= y_hi and t.isdigit():
            out.append((float(t), (y0 + y1) / 2))
    return sorted(out, key=lambda t: t[1])


def fit_scale(labels):
    ys = np.array([y for _, y in labels])
    vs = np.array([v for v, _ in labels])
    b, a = np.polyfit(ys, vs, 1)
    resid = vs - (a + b * ys)
    return a, b, float(np.max(np.abs(resid)))


def main():
    rng = np.random.default_rng(SEED)
    os.makedirs(PROC, exist_ok=True)
    doc = fitz.open(os.path.join(RAW, "ecb_2022_cst_report.pdf"))

    # ------------------------------------------------------------ Chart 14
    page = doc[PAGE_C14]
    groups = page.get_drawings()
    # the bar group is the filled group whose rect spans the top plot area
    barg = [g for g in groups
            if g["fill"] and len(g["items"]) > 10 and g["rect"].y1 < 300]
    assert len(barg) == 1, f"expected 1 Chart 14 bar group, got {len(barg)}"
    bars = bars_from_group(barg[0]["items"])
    assert len(bars) == 22, f"expected 22 bars, got {len(bars)}"
    bars.sort(key=lambda b: b[0])
    base = float(np.median([b[3] for b in bars]))
    spacing = np.diff([b[0] for b in bars])
    labs = axis_labels(page, 200.0, 170.0, 265.0)
    assert [v for v, _ in labs] == [600, 500, 400, 300, 200, 100, 0], \
        f"unexpected Chart 14 axis labels: {labs}"
    a, b, maxres = fit_scale(labs)
    tops = np.array([bar[2] for bar in bars])
    values = a + b * tops
    base_value = a + b * base  # should be ~0
    values = values - base_value  # anchor to the bar base = 0 exactly

    print("Chart 14 digitisation (vector layer):")
    print(f"  bars found: {len(bars)}; base y = {base:.3f}; x-spacing "
          f"min/max = {spacing.min():.2f}/{spacing.max():.2f} pt")
    print(f"  calibration: value = {a:.2f} + {b:.4f} * y; max |label "
          f"residual| = {maxres:.3f} bp; base maps to {base_value:.2f} bp")
    c14 = pd.DataFrame({
        "sector": [s for s, _ in SECTORS],
        "nace_section": [n for _, n in SECTORS],
        "loss_bp_rea": np.round(values, 1),
    })
    print(c14.to_string(index=False))

    # in-text anchor check: the four sectors the report names at > 200 bp
    named = ["Refined petroleum products", "Mining", "Minerals", "Land"]
    named_vals = {s: float(c14.loc[c14.sector == s, "loss_bp_rea"].iloc[0])
                  for s in named}
    anchor_ok = all(v > 200 for v in named_vals.values())
    print(f"  in-text anchor ('more than 200 basis points' for refined "
          f"petroleum, mining, minerals, land transportation): {named_vals} "
          f"-> {'PASS' if anchor_ok else 'FAIL'}")
    assert anchor_ok, "in-text anchor failed; digitisation unusable"

    # ------------------------------------------- primary section aggregation
    agg = c14.groupby("nace_section")["loss_bp_rea"].mean().round(2)
    print("\nSection aggregates (primary unweighted mean, bp of REA):")
    print(agg.to_string())
    base_rank = tuple(agg.rank().values)
    srt = agg.sort_values()
    gaps = {f"{a}-{b}": round(float(v2 - v1), 2)
            for (a, v1), (b, v2) in zip(srt.items(), list(srt.items())[1:])}
    print("adjacent-pair gaps (bp):", gaps)

    # ------------------------------------------------ perturbation certificate
    NDRAW = 20000
    lab_y = np.array([y for _, y in labs])
    lab_v = np.array([v for v, _ in labs])
    sec_codes = pd.Categorical(c14["nace_section"]).codes
    nsec = sec_codes.max() + 1
    stable = 0
    val_draws = np.empty((NDRAW, 22))
    for i in range(NDRAW):
        jy = lab_y + rng.uniform(-0.3, 0.3, size=lab_y.shape)
        bb, aa = np.polyfit(jy, lab_v, 1)
        jt = tops + rng.uniform(-0.75, 0.75, size=tops.shape)
        v = (aa + bb * jt) - (aa + bb * base)
        val_draws[i] = v
        m = np.zeros(nsec)
        cnt = np.zeros(nsec)
        np.add.at(m, sec_codes, v)
        np.add.at(cnt, sec_codes, 1)
        m /= cnt
        if tuple(pd.Series(m).rank().values) == base_rank:
            stable += 1
    stability = stable / NDRAW
    sd_bp = val_draws.std(axis=0)
    print(f"\nPerturbation certificate, STRESS level ({NDRAW} draws, "
          f"SEED {SEED}, bar-top jitter +-0.75 pt ~ +-6 bp):")
    print(f"  section-ranking stability = {stability:.4f} "
          f"(threshold 0.95 pre-registered in 01): "
          f"{'PASS' if stability >= 0.95 else 'FAIL'}")
    print(f"  per-sector value sd: min {sd_bp.min():.2f} bp, "
          f"max {sd_bp.max():.2f} bp")
    c14["precision_sd_bp"] = np.round(sd_bp, 2)
    # save the stress draws so 05 can propagate them into rho (the object
    # actually used) rather than quoting the full ranking, which the failed
    # stress certificate voids
    np.save(os.path.join(PROC, "ecb_chart14_stress_draws.npy"), val_draws)

    # diagnostic certificate at vector-precision jitter (+-0.15 pt ~ +-1.2
    # bp, still 9x the calibration residual). NOT the pre-registered
    # certificate; reported alongside so the failure above is interpretable:
    # the source coordinates are exact vector paths, and the stress level
    # deliberately exceeds any plausible rendering error.
    stable2 = 0
    for i in range(NDRAW):
        jy = lab_y + rng.uniform(-0.15, 0.15, size=lab_y.shape)
        bb, aa = np.polyfit(jy, lab_v, 1)
        jt = tops + rng.uniform(-0.15, 0.15, size=tops.shape)
        v = (aa + bb * jt) - (aa + bb * base)
        m = np.zeros(nsec)
        cnt = np.zeros(nsec)
        np.add.at(m, sec_codes, v)
        np.add.at(cnt, sec_codes, 1)
        m /= cnt
        if tuple(pd.Series(m).rank().values) == base_rank:
            stable2 += 1
    stability2 = stable2 / NDRAW
    print(f"  diagnostic certificate at vector-precision jitter (+-0.15 "
          f"pt): stability = {stability2:.4f}")

    # ------------------------------------------------------------- Chart 7
    # income-share weights (robustness). Bars are the filled blue group on
    # page 30's top chart; labels under the chart identify sector order.
    page7 = doc[PAGE_C7]
    g7 = [g for g in page7.get_drawings()
          if g["fill"] and len(g["items"]) > 10 and g["rect"].y1 < 300 and
          tuple(round(c, 1) for c in g["fill"]) == (0.0, 0.2, 0.6)]
    chart7 = None
    if len(g7) == 1:
        bars7 = bars_from_group(g7[0]["items"])
        if len(bars7) == 22:
            bars7.sort(key=lambda b: b[0])
            base7 = float(np.median([b[3] for b in bars7]))
            labs7 = axis_labels(page7, 200.0, 180.0, 266.0)
            if len(labs7) >= 3:
                a7, b7, res7 = fit_scale(labs7)
                v7 = (a7 + b7 * np.array([b[2] for b in bars7]))
                v7 = v7 - (a7 + b7 * base7)
                # order check: Chart 7 uses the same 22-sector x order as the
                # exposure narrative; verify the three sectors the text names
                # as largest income shares are the top three
                s7 = pd.Series(v7, index=[s for s, _ in SECTORS])
                top3 = set(s7.nlargest(3).index)
                named3 = {"Constructions", "Wholesale and retail trade",
                          "Real estate"}
                if top3 == named3:
                    chart7 = s7
                    print(f"\nChart 7 income shares recovered (order check "
                          f"PASS: top three = {sorted(top3)}); max label "
                          f"residual {res7:.3f}")
                else:
                    print(f"\nChart 7 order check FAILED (top three "
                          f"{sorted(top3)} != narrative {sorted(named3)}); "
                          f"weighted variant DROPPED with flag")
    if chart7 is None and 'bars7' in dir():
        print(f"(Chart 7 groups: {len(g7)}, bars: {len(bars7) if g7 else 0})")

    c14.to_csv(os.path.join(PROC, "ecb_chart14_sectoral.csv"), index=False)
    if chart7 is not None:
        pd.DataFrame({"sector": chart7.index,
                      "income_share_pct": np.round(chart7.values, 2),
                      "nace_section": [n for _, n in SECTORS]}
                     ).to_csv(os.path.join(PROC,
                                           "ecb_chart7_income_share.csv"),
                              index=False)

    res = {
        "stage": "G1 digitisation",
        "paper": "UK-34",
        "seed": SEED,
        "chart14": {
            "n_bars": len(bars),
            "calibration_max_label_residual_bp": round(maxres, 3),
            "values_bp": {s: float(v) for s, v in
                          zip(c14["sector"], c14["loss_bp_rea"])},
            "in_text_anchor_gt200": named_vals,
            "in_text_anchor_pass": bool(anchor_ok),
            "section_aggregate_unweighted_mean_bp":
                {k: float(v) for k, v in agg.items()},
        },
        "certificate_stress_preregistered": {
            "n_draws": NDRAW,
            "bar_top_jitter_pt": 0.75,
            "label_jitter_pt": 0.3,
            "section_ranking_stability": stability,
            "threshold": 0.95,
            "pass": bool(stability >= 0.95),
            "per_sector_sd_bp_max": float(sd_bp.max()),
            "consequence_if_fail": (
                "full section-ranking statements are voided; 05 must "
                "propagate the stress draws into rho and may only report "
                "rank-correlation objects with that propagated interval"),
        },
        "certificate_vector_precision_diagnostic": {
            "n_draws": NDRAW,
            "jitter_pt": 0.15,
            "section_ranking_stability": stability2,
            "note": "diagnostic only, not the pre-registered certificate",
        },
        "section_adjacent_gaps_bp": gaps,
        "chart7_weights_recovered": chart7 is not None,
    }
    out = os.path.join(RESULTS, "ecb_digitisation.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
