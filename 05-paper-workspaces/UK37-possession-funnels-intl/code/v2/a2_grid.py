"""ATTACK A2, adversarial protocol v2, implemented exactly as registered.

Confound: definitional degrees of freedom in both numerator and denominator.
The grid is enumerated programmatically in gridcore.discover_dimensions; the
anti-truncation guard (at least 24 non-year cells, abort otherwise) is
asserted here.

POSITIVE CONTROLS RUN FIRST.
"""

import json

import numpy as np
import pandas as pd

import v2common as V
import gridcore as G

SEED = 0
NB = 2000
EVENT_FLOOR = 20
ORDER_REVERSAL_FLOOR = 30


# ------------------------------------------------------------- the statistic
def a2_statistics(rates, d1_map, dims, years, log, label):
    rows = []
    for y in years:
        r = G.min_over_grid(rates, d1_map, dims, y, EVENT_FLOOR)
        if r is None:
            continue
        rows.append({"year": y, **r})
    excl = []
    for r in rows:
        c = r["min_P_cell"]
        if c is None:
            continue
        if c["IE_events"] < EVENT_FLOOR or c["EW_events"] < EVENT_FLOOR:
            excl.append((int(r["year"]), float(c["IE_events"]), float(c["EW_events"])))
    excl_years = {y for y, _, _ in excl}
    inc = [r for r in rows if r["year"] not in excl_years]
    nP = len(inc)
    n_below2 = sum(1 for r in inc if r["min_P"] < 2.0)
    n_in_1_2 = sum(1 for r in inc if 1.0 <= r["min_P"] < 2.0)
    gvals = [r for r in inc if np.isfinite(r["min_G"])]
    n_g_below2 = sum(1 for r in gvals if r["min_G"] < 2.0)
    reversal = []
    for r in rows:
        c = r["min_P_cell"]
        if c and r["min_P"] < 1.0 and c["IE_events"] > ORDER_REVERSAL_FLOOR \
                and c["EW_events"] > ORDER_REVERSAL_FLOOR:
            reversal.append(int(r["year"]))

    log(f"\n--- A2 min-over-grid, {label} ---")
    log(f"{'year':>6} {'min P':>9} {'min G':>9}  winning P cell")
    for r in rows:
        c = r["min_P_cell"]
        cell = ""
        if c:
            cell = (f"D1={c['D1']} D8={c['D8']} | IE {c['IE']} "
                    f"r={c['IE_rate']:.2f} n={c['IE_events']:.0f} | EW {c['EW']} "
                    f"r={c['EW_rate']:.2f} n={c['EW_events']:.0f}")
        log(f"{int(r['year']):>6} {r['min_P']:>9.4f} {r['min_G']:>9.4f}  {cell}")
    for r in rows:
        c = r["min_G_cell"]
        if c:
            log(f"  {int(r['year'])} winning G cell: D1={c['D1']} D8={c['D8']} "
                + " | ".join(f"{k} r={v['rate']:.2f} n={v['events']:.0f} {v['cell']}"
                             for k, v in c["picks"].items()))
    log(f"event-floor exclusions (<{EVENT_FLOOR} events at the winning cell): {excl}")
    log(f"min-over-grid P < 2.0 in {n_below2}/{nP} covered years "
        f"({n_below2 / nP if nP else float('nan'):.1%})")
    log(f"min-over-grid P in [1,2) in {n_in_1_2}/{nP} covered years")
    log(f"min-over-grid G < 2.0 in {n_g_below2}/{len(gvals)} covered years "
        f"({n_g_below2 / len(gvals) if gvals else float('nan'):.1%})")
    log(f"order reversals (min P < 1.0 with both numerators above "
        f"{ORDER_REVERSAL_FLOOR}): {reversal}")

    return {
        "label": label,
        "per_year": [{"year": int(r["year"]),
                      "min_P": round(float(r["min_P"]), 5),
                      "min_G": round(float(r["min_G"]), 5),
                      "min_P_cell": _jsonable(r["min_P_cell"]),
                      "min_G_cell": _jsonable(r["min_G_cell"])} for r in rows],
        "n_covered": nP,
        "frac_P_below_2": (n_below2 / nP) if nP else float("nan"),
        "n_P_below_2": n_below2,
        "n_P_in_1_2": n_in_1_2,
        "frac_G_below_2": (n_g_below2 / len(gvals)) if gvals else float("nan"),
        "n_G_below_2": n_g_below2, "n_G_covered": len(gvals),
        "order_reversal_years": reversal,
        "event_floor_exclusions": excl,
    }


def _jsonable(o):
    if o is None:
        return None
    return json.loads(json.dumps(o, default=lambda x: (list(x) if isinstance(x, tuple)
                                                       else float(x))))


def a2_verdict(res):
    over = []
    if res["frac_P_below_2"] > 0.5:
        over.append("min-over-grid P below 2.0 in more than 50 per cent of covered years")
    if res["order_reversal_years"]:
        over.append(f"order reversal (min-over-grid P below 1.0 at numerators "
                    f"above 30) in {res['order_reversal_years']}")
    if res["frac_G_below_2"] > 0.5:
        over.append("min-over-grid G below 2.0 in more than 50 per cent of covered years")
    if over:
        return "OVERTURNED", over
    if res["n_P_in_1_2"] >= 1:
        return "WEAKENED", [f"min-over-grid P in [1.0, 2.0) in "
                            f"{res['n_P_in_1_2']} of {res['n_covered']} covered years"]
    if res["n_P_below_2"] == 0 and res["frac_G_below_2"] <= 0.5:
        return "SURVIVES", []
    return "WEAKENED", ["min-over-grid P below 2.0 in at least one covered year"]


# =========================================================== POSITIVE CONTROL
def synthetic_grid(log, permute=None, seed=SEED):
    """Registered control: every regime has the same true dispossession rate of
    12 per 1,000 matched-severity accounts per year; each regime is then passed
    through its own definitional filter at a known magnitude (Irish numerator
    inflated 2.2 by voluntary events, US numerator deflated 0.55 by dropping
    short and note sales, England and Wales denominator inflated 1.8 by a
    shallower band). The correctly matched cell is inside the grid.
    """
    rng = np.random.default_rng(seed)
    TRUE, EXPOSURE, YEARS = 12.0, 200000.0, list(range(2010, 2026))
    filt = {
        "IE": [1.0, 2.2, 2.6],          # D2 numerator scope
        "EW": {1.0: 1 / 1.8, 2.0: 1.0, 3.0: 2.0},   # D1 band edge (denominator)
        "US_JUD": [0.55, 0.80, 1.0],    # D5 zero-balance set
        "US_NONJUD": [0.55, 0.80, 1.0],
    }
    if permute is not None:
        keys = ["IE", "EW", "US_JUD", "US_NONJUD"]
        filt = {k: filt[permute[i]] for i, k in enumerate(keys)}
    dims = {
        "D1": [(0.0, 0, 1.0), (0.0, 0, 2.0), (0.0, 0, 3.0)],
        "D2": [0, 1, 2], "D3": ["x"], "D4": ["x"],
        "D5": [("02", "09"), ("02", "09", "03"), ("02", "09", "03", "15", "16")],
        "D6": [0], "D7": ["spliced"], "D8": ["arrears_cases"],
        "D10_perimeter": ["A"],
    }
    d1_map = {d: ("gt90", d[2], 180, 75.0) for d in dims["D1"]}
    rates = {r: {y: [] for y in YEARS} for r in G.REGIMES}
    for y in YEARS:
        for j in range(3):
            mult = filt["IE"][j] if isinstance(filt["IE"], list) else list(filt["IE"].values())[j]
            k = rng.poisson(TRUE * mult * EXPOSURE / 1000.0)
            rates["IE"][y].append(({"D1cut": "gt90", "D2": j, "D6": 0,
                                    "D7": "spliced", "D8": "arrears_cases"},
                                   1000.0 * k / EXPOSURE, float(k)))
        for edge in [1.0, 2.0, 3.0]:
            f = filt["EW"]
            mult = f[edge] if isinstance(f, dict) else f[[1.0, 2.0, 3.0].index(edge)]
            k = rng.poisson(TRUE * mult * EXPOSURE / 1000.0)
            rates["EW"][y].append(({"D1edge": edge, "D3": "x", "D4": "x",
                                    "D10": "A", "D8": "arrears_cases"},
                                   1000.0 * k / EXPOSURE, float(k)))
        for r in ["US_JUD", "US_NONJUD"]:
            f = filt[r]
            for j, zbset in enumerate(dims["D5"]):
                mult = f[j] if isinstance(f, list) else list(f.values())[j]
                k = rng.poisson(TRUE * mult * EXPOSURE / 1000.0)
                rates[r][y].append(({"D1dpd": 180, "D5": "+".join(zbset),
                                     "D8": "arrears_cases"},
                                    1000.0 * k / EXPOSURE, float(k)))
    return rates, d1_map, dims, YEARS


def run(log):
    out = {"attack": "A2", "seed": SEED}

    log("=" * 78)
    log("A2 POSITIVE CONTROL 1: synthetic definitional grid, claim false by "
        "construction")
    log("=" * 78)
    sr, sm, sd, sy = synthetic_grid(log)
    ctl = a2_statistics(sr, sm, sd, sy, log, "SYNTHETIC CONTROL")
    v_ctl, why_ctl = a2_verdict(ctl)
    log(f"control verdict: {v_ctl}  {why_ctl}")
    out["positive_control_synthetic"] = ctl
    out["positive_control_synthetic_verdict"] = v_ctl

    log("\nA2 POSITIVE CONTROL 2: permute the definitional filters across "
        "regimes 500 times, SEED=0")
    rng = np.random.default_rng(SEED)
    keys = ["IE", "EW", "US_JUD", "US_NONJUD"]
    n_exceed = 0
    for i in range(500):
        perm = list(rng.permutation(keys))
        pr, pm, pd_, py = synthetic_grid(log, permute=perm, seed=SEED + 1 + i)
        rr = []
        for y in py:
            g = G.min_over_grid(pr, pm, pd_, y, EVENT_FLOOR)
            if g:
                rr.append(g["min_P"])
        if rr and (sum(1 for v in rr if v > 2.0) / len(rr)) > 0.5:
            n_exceed += 1
    frac_exceed = n_exceed / 500
    log(f"permutations in which min-over-grid P exceeds 2.0 in a majority of "
        f"years: {n_exceed}/500 = {frac_exceed:.2%} (registered requirement: "
        f"below 5 per cent)")
    out["positive_control_permutation"] = {"n_exceed": n_exceed, "n_perm": 500,
                                           "frac_exceed": frac_exceed,
                                           "passes": bool(frac_exceed < 0.05)}
    out["admissible"] = bool(v_ctl == "OVERTURNED")
    log(f"\nA2 ADMISSIBLE (returns OVERTURNED on the control): {out['admissible']}")

    log("\n" + "=" * 78)
    log("A2 ON THE REAL DATA")
    log("=" * 78)
    dims, prov = G.discover_dimensions(log)
    n_cells = G.grid_size(dims)
    log(f"enumerated grid size excluding the calendar dimension: {n_cells:,} cells")
    assert n_cells >= 24, (f"ANTI-TRUNCATION GUARD: enumerated grid has "
                           f"{n_cells} non-year cells, fewer than 24; A2 is VOID")
    required = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8"]
    missing = [d for d in required if d not in dims or len(dims[d]) < 2]
    assert not missing, f"ANTI-TRUNCATION GUARD: dimensions dropped: {missing}"
    out["grid"] = {"size_excluding_year": n_cells,
                   "levels": {k: len(v) for k, v in dims.items()},
                   "provenance": prov}

    us_entry, us_thresholds = load_us_entry(log)
    out["us_thresholds_available"] = sorted(us_thresholds)
    years = list(range(2010, 2026))
    rates, d1_map = G.build_rates(dims, log, us_thresholds=us_thresholds,
                                  us_entry=us_entry)
    res = a2_statistics(rates, d1_map, dims, years, log, "REAL")
    v, why = a2_verdict(res)
    out["result"] = res
    out["verdict"] = {"verdict": v, "reasons": why}
    log(f"\nA2 verdict: {v}  {why}")

    # diagnostics: which registered dimension carries the minimum. These do not
    # enter the verdict; they are reported so the ADJUDICATOR can see whether
    # the discovered dimension D10 or any single D8 level is doing the work.
    log("\nA2 diagnostics: min-over-grid P with one dimension pinned")
    diags = {}
    variants = {"D10 pinned to the pipeline perimeter A":
                dict(dims, D10_perimeter=["A"])}
    for lvl in dims["D8"]:
        variants[f"D8 pinned to {lvl}"] = dict(dims, D8=[lvl])
    for name, dv in variants.items():
        rr = a2_statistics(rates, d1_map, dv, years, log, name)
        diags[name] = {"frac_P_below_2": rr["frac_P_below_2"],
                       "n_P_below_2": rr["n_P_below_2"],
                       "n_covered": rr["n_covered"],
                       "order_reversal_years": rr["order_reversal_years"],
                       "frac_G_below_2": rr["frac_G_below_2"],
                       "min_P_by_year": {p["year"]: p["min_P"]
                                         for p in rr["per_year"]},
                       "verdict": a2_verdict(rr)[0]}
        log(f"  [{name}] verdict {diags[name]['verdict']}, "
            f"P<2 in {rr['n_P_below_2']}/{rr['n_covered']}, "
            f"reversals {rr['order_reversal_years']}")
    out["diagnostics"] = diags
    # cache for A3
    import pickle
    with open(V.INTER / "grid_rates.pkl", "wb") as f:
        pickle.dump({"rates": rates, "d1_map": d1_map, "dims": dims,
                     "years": years}, f)
    return out


def load_us_entry(log):
    """Alternative Freddie days-past-due entry months, if the extraction from
    the raw SFLLD monthly files completed. Falls back to the D180 field the
    shared builder supplies."""
    d = V.INTER / "freddie_dpd_entry"
    parts = sorted(V.FREDDIE_PARTS.glob("*.parquet"))
    files = sorted(d.glob("*.psv")) if d.exists() else []
    if len(files) < len(parts):
        log(f"US days-past-due grid: {len(files)}/{len(parts)} raw extraction "
            f"files present; falling back to the shared builder's D180 field "
            f"only (recorded as an implementation deviation)")
        fr = V.load_freddie(("property_state", "ever_d180", "terminal_zb",
                             "default_period", "last_reporting", "first_reporting"))
        fr = fr[~fr["property_state"].isin(V.TERRITORY)
                & ~fr["property_state"].isin(V.AMBIGUOUS)]
        e = np.where(fr["ever_d180"].values,
                     fr["default_period"].fillna(-1).astype("int64").values, -1)
        return {180: e}, [180]
    log(f"US days-past-due grid: raw extraction complete ({len(files)} files); "
        f"entry months at 90, 120 and 180 days past due are used")
    frames = []
    for p in parts:
        q = p.stem
        s = pd.read_parquet(p, columns=["loan_sequence_number", "property_state"])
        t = pd.read_csv(d / f"{q}.psv", sep="|", header=None,
                        names=["loan_sequence_number", "e90", "e120", "e180"])
        frames.append(s.merge(t, on="loan_sequence_number", how="left"))
    fr = pd.concat(frames, ignore_index=True)
    fr = fr[~fr["property_state"].isin(V.TERRITORY)
            & ~fr["property_state"].isin(V.AMBIGUOUS)]
    ent = {90: fr["e90"].fillna(-1).astype("int64").values,
           120: fr["e120"].fillna(-1).astype("int64").values,
           180: fr["e180"].fillna(-1).astype("int64").values}
    return ent, [90, 120, 180]


if __name__ == "__main__":
    lg = V.Tee(V.INTER / "a2_log.txt")
    r = run(lg)
    with open(V.INTER / "a2.json", "w") as f:
        json.dump(r, f, indent=1, default=float)
    lg.close()
