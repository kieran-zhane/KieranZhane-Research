"""ATTACK A3, adversarial protocol v2, implemented exactly as registered.

Confound: measurement variance masquerading as institutional variance.
T(y) = Db(y)/Dw(y) on the grid A2 enumerates.

POSITIVE CONTROLS RUN FIRST.
"""

import json
import pickle

import numpy as np
import pandas as pd

import v2common as V
import gridcore as G

SEED = 0
N_PERM = 1000
EVENT_FLOOR = 20

# The central cell, READ FROM THE PIPELINE and printed, not chosen by A3.
#   04_severity_crosswalk.py   CENTRAL = (0.04, 20); crosswalk.json
#                              matched_cuts.gt90.variant_loose -> band edge 1.5
#   06_headline.py / 10_perimeter_panel.py
#                              Irish numerator = repo_on_order + repo_voluntary
#                              Irish scope     = PDH, banks and non-banks
#                              E&W numerator   = MLAR item 29 (new possessions)
#                              E&W instrument  = table 1.7, sub-table A
#                              denominator     = MLAR item 5 arrears cases
#   09_us_km.py                US forced sale  = terminal_zb in {02, 09}
CENTRAL = {
    "D1": (0.04, 20, 1.5),
    "IE": {"D2": 1, "D6": 2, "D7": "spliced", "D8": "arrears_cases"},
    "EW": {"D3": "mlar_new_possessions_item29", "D4": "1.7", "D10": "A",
           "D8": "arrears_cases"},
    "US": {"D5": "02+09", "D8": "arrears_cases"},
}
FREE = {  # dimensions admissible for each regime, exactly as registered
    "IE": ["D1cut", "D8", "D2", "D6", "D7"],
    "EW": ["D1edge", "D8", "D3", "D4"],
    "US_JUD": ["D1dpd", "D8", "D5"],
    "US_NONJUD": ["D1dpd", "D8", "D5"],
}


def central_rates(rates, d1_map, year):
    ie_cut, ew_edge, us_dpd, _ = d1_map[CENTRAL["D1"]]
    out = {}
    for cell, r, n in rates["IE"].get(year, []):
        if (cell["D1cut"] == ie_cut and cell["D2"] == CENTRAL["IE"]["D2"]
                and cell["D6"] == CENTRAL["IE"]["D6"]
                and cell["D7"] == CENTRAL["IE"]["D7"]
                and cell["D8"] == CENTRAL["IE"]["D8"]):
            out["IE"] = (r, n)
    for cell, r, n in rates["EW"].get(year, []):
        if (cell["D1edge"] == ew_edge and cell["D3"] == CENTRAL["EW"]["D3"]
                and cell["D4"] == CENTRAL["EW"]["D4"]
                and cell["D10"] == CENTRAL["EW"]["D10"]
                and cell["D8"] == CENTRAL["EW"]["D8"]):
            out["EW"] = (r, n)
    for reg in ["US_JUD", "US_NONJUD"]:
        for cell, r, n in rates[reg].get(year, []):
            if (cell["D1dpd"] == us_dpd and cell["D5"] == CENTRAL["US"]["D5"]
                    and cell["D8"] == CENTRAL["US"]["D8"]):
                out[reg] = (r, n)
    return out


def free_cells(rates, regime, year, pin=None):
    """All admissible cells for a regime, restricted to the registered free
    dimension list (any dimension not in FREE is pinned to its central level)."""
    pin = pin or {}
    keep = []
    for cell, r, n in rates[regime].get(year, []):
        ok = True
        for k, v in cell.items():
            if k in FREE[regime] and k not in pin:
                continue
            if k in pin:
                if cell[k] != pin[k]:
                    ok = False
                    break
                continue
            # not free and not pinned: hold at the pipeline central level
            cen = (CENTRAL["EW"] if regime == "EW"
                   else CENTRAL["IE"] if regime == "IE" else CENTRAL["US"])
            if k in cen and cell[k] != cen[k]:
                ok = False
                break
        if ok and r > 0:
            keep.append((cell, r, n))
    return keep


def a3_statistics(rates, d1_map, years, log, label, pin=None):
    rows, dw_detail = [], {}
    for y in years:
        cen = central_rates(rates, d1_map, y)
        if len(cen) < 4:
            continue
        lr = {r: np.log(v[0]) for r, v in cen.items() if v[0] > 0}
        if len(lr) < 4:
            continue
        Db = max(lr.values()) - min(lr.values())
        spreads, counts = {}, {}
        for r in G.REGIMES:
            cells = free_cells(rates, r, y, pin)
            vals = [np.log(t[1]) for t in cells if t[1] > 0]
            if not vals:
                spreads[r] = np.nan
                continue
            spreads[r] = max(vals) - min(vals)
            counts[r] = len(vals)
        sv = [v for v in spreads.values() if np.isfinite(v)]
        Dw = float(np.median(sv)) if len(sv) == 4 else np.nan
        T = Db / Dw if (np.isfinite(Dw) and Dw > 0) else np.nan
        rows.append({"year": int(y), "Db": Db, "Dw": Dw, "T": T,
                     "central": {r: [round(v[0], 4), float(v[1])]
                                 for r, v in cen.items()},
                     "within_spreads": {r: (round(float(v), 4)
                                            if np.isfinite(v) else None)
                                        for r, v in spreads.items()},
                     "n_cells": counts,
                     "min_events_at_central": float(min(v[1] for v in cen.values()))})
        dw_detail[int(y)] = spreads

    inc = [r for r in rows if r["min_events_at_central"] >= EVENT_FLOOR
           and np.isfinite(r["T"])]
    excl = [r["year"] for r in rows if r["min_events_at_central"] < EVENT_FLOOR]
    n = len(inc)
    n_below1 = sum(1 for r in inc if r["T"] < 1.0)
    n_1_2 = sum(1 for r in inc if 1.0 <= r["T"] < 2.0)
    n_ge2 = sum(1 for r in inc if r["T"] >= 2.0)

    # pooled T on inverse-variance weighted log rates (Poisson: var(log R) ~ 1/k)
    pooled = {}
    for r in G.REGIMES:
        num = den = 0.0
        for row in inc:
            v, k = row["central"][r]
            if v > 0 and k > 0:
                num += k * np.log(v)
                den += k
        pooled[r] = num / den if den > 0 else np.nan
    Db_p = max(pooled.values()) - min(pooled.values())
    sp = []
    for r in G.REGIMES:
        agg = {}
        for y in [row["year"] for row in inc]:
            for cell, rate, k in free_cells(rates, r, y, pin):
                if rate <= 0 or k <= 0:
                    continue
                key = tuple(sorted(cell.items()))
                a, b = agg.get(key, (0.0, 0.0))
                agg[key] = (a + k * np.log(rate), b + k)
        vals = [a / b for a, b in agg.values() if b > 0]
        sp.append(max(vals) - min(vals) if vals else np.nan)
    Dw_p = float(np.median(sp))
    T_p = Db_p / Dw_p if Dw_p > 0 else np.nan

    log(f"\n--- A3 statistics, {label} ---")
    log(f"central cell (read from the pipeline): {json.dumps(CENTRAL, default=str)}")
    log(f"{'year':>6} {'Db':>8} {'Dw':>8} {'T':>8}  within-regime log spreads")
    for r in rows:
        log(f"{r['year']:>6} {r['Db']:>8.4f} {r['Dw']:>8.4f} {r['T']:>8.4f}  "
            + " ".join(f"{k}={v}" for k, v in r["within_spreads"].items()))
    log(f"years excluded on the {EVENT_FLOOR}-event floor: {excl}")
    log(f"T < 1.0 in {n_below1}/{n} covered years "
        f"({n_below1 / n if n else float('nan'):.1%})")
    log(f"T in [1,2) in {n_1_2}/{n}; T >= 2.0 in {n_ge2}/{n}")
    log(f"pooled T = {T_p:.4f} (Db {Db_p:.4f} / Dw {Dw_p:.4f})")
    return {"label": label, "per_year": rows, "n_covered": n,
            "frac_T_below_1": (n_below1 / n) if n else float("nan"),
            "frac_T_in_1_2": (n_1_2 / n) if n else float("nan"),
            "frac_T_ge_2": (n_ge2 / n) if n else float("nan"),
            "pooled_T": float(T_p), "pooled_Db": float(Db_p),
            "pooled_Dw": float(Dw_p), "excluded_years": excl,
            "median_T": float(np.median([r["T"] for r in inc])) if inc else float("nan")}


def a3_verdict(res):
    if res["frac_T_below_1"] > 0.5:
        return "OVERTURNED", ["T below 1.0 in more than 50 per cent of covered years"]
    if res["frac_T_in_1_2"] > 0.5:
        return "WEAKENED", ["T in [1.0, 2.0) in more than 50 per cent of covered years"]
    if res["frac_T_ge_2"] > 0.5:
        return "SURVIVES", []
    return "WEAKENED", ["T neither below 1.0 nor at or above 2.0 in a majority "
                        "of covered years"]


# =========================================================== POSITIVE CONTROL
def synthetic_a3(log, seed=SEED):
    """All four regimes share one true rate (Db zero in expectation) and each
    regime's definitional variants span a factor of 5 (Dw = log 5), with
    Poisson sampling noise at realistic event counts."""
    rng = np.random.default_rng(seed)
    YEARS = list(range(2010, 2026))
    TRUE, EXPOSURE = 12.0, 150000.0
    dims = {"D1": [(0.04, 20, 1.5)], "D8": ["arrears_cases"]}
    d1_map = {(0.04, 20, 1.5): ("gt90", 1.5, 180, 75.0)}
    span = np.array([1 / np.sqrt(5), 1.0, np.sqrt(5)])   # factor of 5 end to end
    rates = {r: {y: [] for y in YEARS} for r in G.REGIMES}
    for y in YEARS:
        for i, m in enumerate(span):
            k = rng.poisson(TRUE * m * EXPOSURE / 1000.0)
            rates["IE"][y].append(({"D1cut": "gt90", "D2": i, "D6": 2,
                                    "D7": "spliced", "D8": "arrears_cases"},
                                   1000.0 * k / EXPOSURE, float(k)))
            k = rng.poisson(TRUE * m * EXPOSURE / 1000.0)
            rates["EW"][y].append(({"D1edge": 1.5,
                                    "D3": ["mlar_new_possessions_item29",
                                           "mlar_possession_sales_item30",
                                           "moj_court_repossessions"][i],
                                    "D4": "1.7", "D10": "A",
                                    "D8": "arrears_cases"},
                                   1000.0 * k / EXPOSURE, float(k)))
            for r in ["US_JUD", "US_NONJUD"]:
                k = rng.poisson(TRUE * m * EXPOSURE / 1000.0)
                rates[r][y].append(({"D1dpd": 180,
                                     "D5": ["02+09", "02+09+03",
                                            "02+09+03+15+16"][i],
                                     "D8": "arrears_cases"},
                                    1000.0 * k / EXPOSURE, float(k)))
    # the central cell must exist in the synthetic grid
    for y in YEARS:
        rates["IE"][y][1][0]["D2"] = 1
    return rates, d1_map, YEARS


def permutation_null(rates, d1_map, years, log, n_perm=N_PERM, seed=SEED):
    """Registered second control: randomly reassign the four regime labels
    across the regime-by-definition cells, recompute T, report the null."""
    rng = np.random.default_rng(seed)
    pools, sizes = {}, {}
    for y in years:
        vals, sz = [], []
        ok = True
        for r in G.REGIMES:
            c = free_cells(rates, r, y)
            v = [np.log(t[1]) for t in c if t[1] > 0]
            if not v:
                ok = False
                break
            vals.append(v)
            sz.append(len(v))
        if not ok:
            continue
        pools[y] = np.concatenate(vals)
        sizes[y] = sz
    null = []
    for _ in range(n_perm):
        ts = []
        for y in pools:
            p = rng.permutation(pools[y])
            i, groups = 0, []
            for s in sizes[y]:
                groups.append(p[i:i + s])
                i += s
            Db = max(g[0] for g in groups) - min(g[0] for g in groups)
            Dw = float(np.median([g.max() - g.min() for g in groups]))
            if Dw > 0:
                ts.append(Db / Dw)
        if ts:
            null.append(float(np.median(ts)))
    null = np.array(null)
    log(f"permutation null on T (median over years), {n_perm} draws: "
        f"mean {null.mean():.4f}, median {np.median(null):.4f}, "
        f"95th percentile {np.quantile(null, 0.95):.4f}")
    return null


def run(log):
    out = {"attack": "A3", "seed": SEED, "central_cell": CENTRAL,
           "free_dimensions": FREE}

    log("=" * 78)
    log("A3 POSITIVE CONTROL 1: synthetic panel, no institutional signal, "
        "definitional spread a factor of 5")
    log("=" * 78)
    sr, sm, sy = synthetic_a3(log)
    ctl = a3_statistics(sr, sm, sy, log, "SYNTHETIC CONTROL")
    v_ctl, why_ctl = a3_verdict(ctl)
    log(f"control verdict: {v_ctl}  {why_ctl}")
    out["positive_control_synthetic"] = ctl
    out["positive_control_synthetic_verdict"] = v_ctl

    log("\nA3 POSITIVE CONTROL 2: permutation null on the synthetic grid")
    null_syn = permutation_null(sr, sm, sy, log)
    out["positive_control_permutation_synthetic"] = {
        "mean": float(null_syn.mean()), "median": float(np.median(null_syn)),
        "centred_below_1": bool(np.median(null_syn) < 1.0)}
    out["admissible"] = bool(v_ctl == "OVERTURNED")
    log(f"\nA3 ADMISSIBLE (returns OVERTURNED on the control): {out['admissible']}")

    log("\n" + "=" * 78)
    log("A3 ON THE REAL DATA")
    log("=" * 78)
    with open(V.INTER / "grid_rates.pkl", "rb") as f:
        cache = pickle.load(f)
    rates, d1_map, years = cache["rates"], cache["d1_map"], cache["years"]
    res = a3_statistics(rates, d1_map, years, log, "REAL")
    v, why = a3_verdict(res)
    out["result"] = res
    out["verdict"] = {"verdict": v, "reasons": why}
    log(f"\nA3 verdict: {v}  {why}")

    null = permutation_null(rates, d1_map, years, log)
    obs = res["median_T"]
    p = float((null >= obs).mean())
    log(f"observed median T = {obs:.4f}; permutation p-value = {p:.4f}; "
        f"null centred below 1.0: {bool(np.median(null) < 1.0)}")
    out["permutation"] = {"observed_median_T": obs, "p_value": p,
                          "null_mean": float(null.mean()),
                          "null_median": float(np.median(null)),
                          "null_centred_below_1": bool(np.median(null) < 1.0),
                          "null_q05": float(np.quantile(null, 0.05)),
                          "null_q95": float(np.quantile(null, 0.95))}

    log("\nA3 diagnostic: D8 pinned to the pipeline's arrears-case denominator")
    diag = a3_statistics(rates, d1_map, years, log,
                         "REAL, D8 pinned to arrears_cases",
                         pin={"D8": "arrears_cases"})
    out["diagnostic_D8_pinned"] = {"verdict": a3_verdict(diag)[0],
                                   "frac_T_below_1": diag["frac_T_below_1"],
                                   "pooled_T": diag["pooled_T"],
                                   "median_T": diag["median_T"]}
    log(f"  diagnostic verdict: {out['diagnostic_D8_pinned']['verdict']}")
    return out


if __name__ == "__main__":
    lg = V.Tee(V.INTER / "a3_log.txt")
    r = run(lg)
    with open(V.INTER / "a3.json", "w") as f:
        json.dump(r, f, indent=1, default=float)
    lg.close()
