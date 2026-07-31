"""R2-A4. A few quarters and a few lenders.

Registered steps
  1  enumerate the candidate cut space PROGRAMMATICALLY from the dimensions the
     assembly code actually varies. This script calls the pipeline's own
     ast-based discovery (12_within_perimeter.discover_candidate_space) and
     then adds the dimensions the register names on top of it, each derived
     from a parsed literal or from the panel itself, never hand-written:
       instrument sheet, possession numerator item  <- pipeline D_sheet, D_num
       denominator depth                            <- pipeline D_base plus the
                                                       published bands in
                                                       v2common.MLAR_EXPECT
       annualisation / stock convention             <- pipeline D_conv, itself
                                                       parsed from
                                                       10_perimeter_panel.py
                                                       QUARTER_CONV
       base year, terminal year                     <- the register's step 3
                                                       anchor ranges
       inclusion or exclusion of each quarter       <- the panel's own index
  2  leave-one-quarter-out at the registered anchors.
  3  anchor matrix, base 2008-2012 x terminal 2021-term.
  4  moratorium exclusion, 2020Q1 to 2021Q2.
  5  entity concentration BOUND (MLAR is firm-aggregated, so this is a bound
     and not a test; the untestable part is recorded as a limitation).
  6  bootstrap calibration of the minimum, 2,000 draws at SEED=0.

Falsification (verbatim): OVERTURNED if the calibrated minimum of rho over the
derived candidate set is below 1.50, OR if dropping any single quarter moves
rho by more than 40 per cent, OR if rho excluding 2020Q1 to 2021Q2 is below
1.50. WEAKENED if the calibrated minimum lies in [1.50, 2.20).
"""

import importlib.util
import json
import sys

import numpy as np
import pandas as pd

import r2common as R

NB = 2000
MORATORIUM = ["2020Q1", "2020Q2", "2020Q3", "2020Q4", "2021Q1", "2021Q2"]
BASE_ANCHORS = list(range(2008, 2013))       # register step 3
DEPTH_MAP = {"item5": "item5", "accounts35": "accounts35",
             "ge1.5": "depth1.5", "ge2.5": "depth2.5", "ge5": "depth5",
             "ge7.5": "depth7.5", "ge10": "depth10"}


# ------------------------------------------------- step 1: the candidate set
def pipeline_dims(log):
    """Load the pipeline's own ast discovery and read its dimensions."""
    path = R.CODE / "12_within_perimeter.py"
    spec = importlib.util.spec_from_file_location("wp12", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["wp12"] = mod
    spec.loader.exec_module(mod)
    dims, prov, cells = mod.discover_candidate_space()
    log(f"  pipeline discovery: {len(cells)} non-year cells over "
        f"{len(dims)} dimensions")
    return dims, prov, cells


def derived_cutset(dims, panel, log):
    """The register's own dimensions, each derived rather than listed."""
    meta = R.panel_meta(panel)
    term = meta["term"]
    band_items = sorted(i for i in R.V.MLAR_EXPECT if 21 <= i <= 25)
    depths = ["item5", "accounts35"] + [
        {21: "ge1.5", 22: "ge2.5", 23: "ge5", 24: "ge7.5", 25: "ge10"}[i]
        for i in band_items]
    cut = {
        "sheet": list(dims["D_sheet"]),
        "num": [f"poss{i}" for i in dims["D_num"]],
        "depth": depths,
        "conv": list(dims["D_conv"]),
        "base_year": [y for y in BASE_ANCHORS if y in meta["years_complete"]],
        "term_year": [y for y in range(2021, term + 1)
                      if y in meta["years_complete"]],
        "drop_quarter": ["none"] + list(meta["quarters"]),
    }
    n = 1
    for k, v in cut.items():
        n *= len(v)
        log(f"    D_{k}: {len(v)} levels  {v if len(v) <= 8 else str(v[:6]) + ' ...'}")
    log(f"    derived candidate cells: {n:,}")
    return cut, n


# ------------------------------------------------------------- array engine
def panel_arrays(panels, quarters, draws=1, seed=R.SEED):
    """{sheet: {book: {column: array(draws, nq)}}}, Poisson-redrawn if draws>1.

    Redrawing the five band counts independently and item 5 and item 35
    independently preserves the nesting of the cumulative depths.
    """
    cols = ["poss29", "poss30", "item5", "accounts35",
            "b21", "b22", "b23", "b24", "b25"]
    rng = np.random.default_rng(seed)
    out = {}
    for sh, pan in panels.items():
        out[sh] = {}
        for b in R.BOOKS:
            d = pan[b].reindex(quarters)
            out[sh][b] = {}
            for c in cols:
                v = d[c].values.astype(float)
                if draws == 1:
                    out[sh][b][c] = v[None, :]
                else:
                    lam = np.where(np.isfinite(v) & (v > 0), v, 0.0)
                    a = rng.poisson(lam, size=(draws, len(quarters))
                                    ).astype(float)
                    a[:, ~np.isfinite(v)] = np.nan
                    out[sh][b][c] = a
            out[sh][b]["depth1.5"] = sum(out[sh][b][f"b{i}"]
                                         for i in R.BAND_ITEMS)
            out[sh][b]["depth2.5"] = sum(out[sh][b][f"b{i}"]
                                         for i in (22, 23, 24, 25))
            out[sh][b]["depth5"] = sum(out[sh][b][f"b{i}"]
                                       for i in (23, 24, 25))
            out[sh][b]["depth7.5"] = out[sh][b]["b24"] + out[sh][b]["b25"]
            out[sh][b]["depth10"] = out[sh][b]["b25"]
    return out


def year_PA(arr, qi, year, conv, depth, num, drop):
    """(P, A) arrays of shape (draws,) for one book-year under one cut."""
    yq = [f"{year}Q{n}" for n in (1, 2, 3, 4)]
    keep = [qi[q] for q in yq if q in qi and q != drop]
    if not keep:
        return None, None
    P = arr[num][:, keep].sum(axis=1) * 4.0 / len(keep)
    dq = [qi[q] for q in R.conv_quarters(year, conv) if q in qi and q != drop]
    if not dq:
        return None, None
    A = arr[DEPTH_MAP[depth]][:, dq].mean(axis=1)
    return P, A


def cut_min(arrays, quarters, cut, log=None, want_arg=False):
    """Minimum of rho over the derived cut set, vectorised over draws.

    log rho = h_base - h_term where h_y = log(I_R,y) - log(I_N,y), so the
    minimum over (base, terminal) pairs is a min over a small outer difference
    and the whole anchor block costs one pass per (sheet, num, depth, conv,
    drop) configuration.
    """
    qi = {q: i for i, q in enumerate(quarters)}
    ndraw = next(iter(next(iter(arrays.values())).values()))["poss29"].shape[0]
    best = np.full(ndraw, np.inf)
    arg = None
    years = sorted(set(cut["base_year"]) | set(cut["term_year"]))
    for sh in cut["sheet"]:
        for num in cut["num"]:
            for depth in cut["depth"]:
                for conv in cut["conv"]:
                    # quarters that can affect any anchor year under this cut
                    affect = set()
                    for y in years:
                        affect |= {f"{y}Q{n}" for n in (1, 2, 3, 4)}
                        affect |= set(R.conv_quarters(y, conv))
                    drops = ["none"] + [q for q in cut["drop_quarter"]
                                        if q in affect]
                    for drop in drops:
                        h = {}
                        ok = True
                        for y in years:
                            hh = None
                            for b in R.BOOKS:
                                P, A = year_PA(arrays[sh][b], qi, y, conv,
                                               depth, num, drop)
                                if P is None:
                                    ok = False
                                    break
                                with np.errstate(divide="ignore",
                                                 invalid="ignore"):
                                    t = np.log(P) - np.log(A)
                                hh = t if hh is None else hh - t
                            if not ok:
                                break
                            h[y] = hh
                        if not ok:
                            continue
                        B = np.stack([h[y] for y in cut["base_year"]], axis=1)
                        T = np.stack([h[y] for y in cut["term_year"]], axis=1)
                        with np.errstate(over="ignore"):
                            M = np.exp(B[:, :, None] - T[:, None, :])
                        M = np.where(np.isfinite(M), M, np.inf)
                        m = M.min(axis=(1, 2))
                        if want_arg:
                            i = int(np.argmin(M[0]) // M.shape[2])
                            j = int(np.argmin(M[0]) % M.shape[2])
                            if m[0] < best[0]:
                                arg = {"sheet": sh, "num": num,
                                       "depth": depth, "conv": conv,
                                       "drop_quarter": drop,
                                       "base_year": cut["base_year"][i],
                                       "term_year": cut["term_year"][j],
                                       "rho": float(m[0])}
                        best = np.minimum(best, m)
    return best, arg


# -------------------------------------------------------------- the attack
def attack_a4(panels, log, label, base=R.BASE_YEAR, term=None, nb=NB):
    panel = panels["1.7"]
    meta = R.panel_meta(panel)
    term = term if term is not None else meta["term"]
    quarters = meta["quarters"]
    log(f"\n--- R2-A4 on {label}: base {base}, term {term}")
    out = {"base": base, "term": term}

    rho0, cells0 = R.rho_cells(panel, base=base, term=term)
    lo0, hi0, _ = R.rho_poisson_ci(cells0)
    out["rho_headline"] = R.r2(rho0, 4)
    out["rho_headline_ci95"] = [R.r2(lo0, 4), R.r2(hi0, 4)]
    log(f"    headline rho {rho0:.4f} [{lo0:.4f}, {hi0:.4f}] "
        f"(cut: sheet 1.7 | poss29 | item5 | mean4Q | {base}->{term})")

    # ---- step 2 leave-one-quarter-out --------------------------------------
    loo = []
    for q in quarters:
        r = R.rho_of(panel, base=base, term=term, drop=frozenset([q]))
        if np.isfinite(r):
            loo.append({"quarter": q, "rho": R.r2(r, 4),
                        "rel_swing": R.r2(abs(r - rho0) / rho0, 4)})
    mn = min(loo, key=lambda x: x["rho"])
    sw = max(loo, key=lambda x: x["rel_swing"])
    out["leave_one_quarter_out"] = {
        "n_quarters": len(loo), "min_rho": mn["rho"],
        "min_quarter": mn["quarter"], "max_rel_swing": sw["rel_swing"],
        "max_swing_quarter": sw["quarter"],
        "swing_exceeds_0p40": bool(sw["rel_swing"] > 0.40),
        "all": loo}
    log(f"    leave-one-quarter-out over {len(loo)} quarters: min rho "
        f"{mn['rho']:.4f} at {mn['quarter']}; largest relative swing "
        f"{sw['rel_swing']:.4f} at {sw['quarter']} "
        f"({'EXCEEDS' if sw['rel_swing'] > 0.40 else 'does not exceed'} 0.40)")

    # ---- step 3 anchor matrix ----------------------------------------------
    mat, cellsm = {}, []
    for b in [y for y in BASE_ANCHORS if y in meta["years_complete"]]:
        mat[b] = {}
        for t in [y for y in range(2021, term + 1)
                  if y in meta["years_complete"]]:
            r = R.rho_of(panel, base=b, term=t)
            mat[b][t] = R.r2(r, 4)
            if np.isfinite(r):
                cellsm.append((r, b, t))
    wm = min(cellsm) if cellsm else (np.nan, None, None)
    out["anchor_matrix"] = {str(b): {str(t): v for t, v in row.items()}
                            for b, row in mat.items()}
    out["anchor_matrix_min"] = {"rho": R.r2(wm[0], 4), "base": wm[1],
                                "term": wm[2]}
    log("    anchor matrix (base rows 2008-2012, terminal columns "
        f"2021-{term}):")
    for b in sorted(mat):
        log("      base " + str(b) + "  "
            + "  ".join(f"{t}:{mat[b][t]:7.3f}" for t in sorted(mat[b])))
    log(f"    anchor-matrix minimum {wm[0]:.4f} at base {wm[1]}, term {wm[2]}")

    # ---- step 4 moratorium --------------------------------------------------
    mq = frozenset(q for q in MORATORIUM if q in quarters)
    r_mor = R.rho_of(panel, base=base, term=term, drop=mq)
    mor_mat = {}
    for b in sorted(mat):
        mor_mat[b] = {}
        for t in sorted(mat[b]):
            mor_mat[b][t] = R.r2(R.rho_of(panel, base=b, term=t, drop=mq), 4)
    mm = min((v for row in mor_mat.values() for v in row.values()
              if v is not None), default=np.nan)
    out["moratorium_excluded"] = {
        "quarters_removed": sorted(mq),
        "rho_registered_anchors": R.r2(r_mor, 4),
        "identical_to_headline": bool(np.isfinite(r_mor)
                                      and abs(r_mor - rho0) < 1e-9),
        "anchor_matrix_min": R.r2(mm, 4),
        "anchor_matrix": {str(b): {str(t): v for t, v in row.items()}
                          for b, row in mor_mat.items()},
        "below_1p50": bool(np.isfinite(r_mor) and r_mor < 1.50)}
    log(f"    moratorium excluded ({len(mq)} quarters): rho at the registered "
        f"anchors {r_mor:.4f} "
        f"({'unchanged' if out['moratorium_excluded']['identical_to_headline'] else 'changed'}: "
        f"neither anchor year overlaps the moratorium); anchor-matrix minimum "
        f"with those quarters removed {mm:.4f}")

    # ---- step 5 entity concentration bound ---------------------------------
    out["entity_bound"] = entity_bound(panel, log, base, term, rho0)

    # ---- steps 1 and 6 derived cut set and calibration ----------------------
    dims, prov, pcells = pipeline_dims(log)
    cut, ncell = derived_cutset(dims, panel, log)
    out["candidate_space"] = {
        "pipeline_dimensions": {k: [str(x) for x in v] for k, v in dims.items()},
        "pipeline_provenance": prov,
        "pipeline_non_year_cells": len(pcells),
        "derived_dimensions": {k: [str(x) for x in v] for k, v in cut.items()},
        "n_derived_cells": ncell}
    obs_arr = panel_arrays(panels, quarters, draws=1)
    obs_min, arg = cut_min(obs_arr, quarters, cut, want_arg=True)
    out["observed_min_over_cutset"] = R.r2(float(obs_min[0]), 4)
    out["observed_min_winning_cut"] = arg
    log(f"    observed minimum of rho over {ncell:,} derived cells: "
        f"{obs_min[0]:.4f}")
    log(f"      winning cut: {arg}")

    boot_arr = panel_arrays(panels, quarters, draws=nb, seed=R.SEED)
    bmin, _ = cut_min(boot_arr, quarters, cut)
    bmin = bmin[np.isfinite(bmin)]
    p5 = float(np.quantile(bmin, 0.05))
    med = float(np.median(bmin))
    bias_corrected = float(obs_min[0]) + (rho0 - med)
    out["bootstrap_calibration"] = {
        "draws": int(nb), "seed": R.SEED,
        "bootstrap_min_p5": R.r2(p5, 4),
        "bootstrap_min_median": R.r2(med, 4),
        "bootstrap_min_p95": R.r2(float(np.quantile(bmin, 0.95)), 4),
        "observed_min": R.r2(float(obs_min[0]), 4),
        "bias_corrected_min": R.r2(bias_corrected, 4),
        "calibrated_minimum_used": R.r2(p5, 4),
        "definition": ("calibrated minimum = 5th percentile of the bootstrap "
                       "distribution of the minimum over the derived cut set, "
                       "the quantity the register names; the observed minimum "
                       "and a bias-corrected minimum are reported beside it")}
    log(f"    bootstrap calibration ({nb} draws, SEED={R.SEED}): minimum "
        f"distribution p5 {p5:.4f}, median {med:.4f}, p95 "
        f"{np.quantile(bmin, 0.95):.4f}")
    log(f"      calibrated minimum (p5) {p5:.4f}; bias-corrected minimum "
        f"{bias_corrected:.4f}")

    # ---- verdict ------------------------------------------------------------
    cal = p5
    v = R.SURVIVES if cal >= 2.20 else (R.WEAKENED if cal >= 1.50
                                        else R.OVERTURNED)
    reasons = []
    if cal < 1.50:
        reasons.append("calibrated minimum below 1.50")
    elif cal < 2.20:
        reasons.append("calibrated minimum in [1.50, 2.20)")
    if out["leave_one_quarter_out"]["swing_exceeds_0p40"]:
        v = R.OVERTURNED
        reasons.append("a single quarter moves rho by more than 40 per cent")
    if out["moratorium_excluded"]["below_1p50"]:
        v = R.OVERTURNED
        reasons.append("rho excluding 2020Q1 to 2021Q2 below 1.50")
    out["verdict"] = v
    out["reasons"] = reasons
    log(f"    R2-A4 verdict on {label}: {v} "
        f"({'; '.join(reasons) or 'no clause fired'})")
    return out


def entity_bound(panel, log, base, term, rho0):
    """Negative-binomial dispersion plus the one-lender bound.

    MLAR is aggregated across firms, so this is a BOUND and not a test: a
    genuinely concentrated non-regulated book cannot be excluded from these
    data at all. That is recorded as an untestable limitation.
    """
    out = {"untestable_limitation":
           ("MLAR is firm-aggregated. Concentration of the non-regulated book "
            "in a few specialist, closed-book or inactive lenders cannot be "
            "tested from these data at all; what follows bounds it, and the "
            "confound remains open.")}
    for b in R.BOOKS:
        s = panel[b]["poss29"].dropna()
        mu, var = float(s.mean()), float(s.var(ddof=1))
        alpha = (var - mu) / (mu ** 2) if mu > 0 else np.nan
        med4 = s.rolling(4).median()
        resid = (s - med4).dropna()
        mu_r = float(s.reindex(resid.index).mean())
        var_r = float(resid.var(ddof=1))
        alpha_r = (var_r - mu_r) / (mu_r ** 2) if mu_r > 0 else np.nan
        out[f"dispersion_{b}"] = {
            "mean_quarterly_possessions": R.r2(mu, 1),
            "variance": R.r2(var, 1),
            "nb_alpha_raw": R.r2(alpha, 5),
            "nb_alpha_detrended_by_trailing_4q_median": R.r2(alpha_r, 5)}
        log(f"    quarterly possessions {b:14s} mean {mu:8.1f} var {var:12.1f} "
            f"NB alpha raw {alpha:.4f}, detrended {alpha_r:.4f}")

    d = panel["non_regulated"]
    exc = {}
    for yr in (base, term):
        best = None
        for n in (1, 2, 3, 4):
            q = f"{yr}Q{n}"
            if q not in d.index:
                continue
            i = list(d.index).index(q)
            if i < 4:
                continue
            m = float(d["poss29"].iloc[i - 4:i].median())
            e = float(d.loc[q, "poss29"]) - m
            if best is None or e > best[1]:
                best = (q, e)
        exc[yr] = best
    a0 = R.book_year(panel["regulated"], base)
    aT = R.book_year(panel["regulated"], term)
    b0 = R.book_year(panel["non_regulated"], base)
    bT = R.book_year(panel["non_regulated"], term)
    e0 = max(0.0, exc[base][1]) if exc[base] else 0.0
    eT = max(0.0, exc[term][1]) if exc[term] else 0.0
    IN0 = (b0["P"] - e0) / b0["A"]
    INT = (bT["P"] - eT) / bT["A"]
    r = ((a0["P"] / a0["A"]) / (aT["P"] / aT["A"])) / (IN0 / INT) \
        if INT > 0 and IN0 > 0 else np.nan
    out["one_lender_bound"] = {
        "largest_excess_base": {"quarter": exc[base][0] if exc[base] else None,
                                "excess_possessions": R.r2(e0, 1)},
        "largest_excess_term": {"quarter": exc[term][0] if exc[term] else None,
                                "excess_possessions": R.r2(eT, 1)},
        "rho_after_removal": R.r2(r, 4),
        "change_vs_headline": R.r2(r - rho0, 4)}
    log(f"    one-lender bound: largest non-regulated single-quarter excess "
        f"over its trailing four-quarter median, {exc[base][0]} {e0:.0f} and "
        f"{exc[term][0]} {eT:.0f}, removed -> rho {r:.4f} "
        f"(headline {rho0:.4f})")
    return out


# ------------------------------------------------------- positive controls
def _a4_panel(artefact_mult=None, artefact_q="2009Q3", compression=1.0,
              base=2009, term=2025, I0=0.050, A=200000.0):
    """Both books at identical constant intensity I0 in every quarter.

    artefact_mult injects one quarter of the regulated book's BASE year at that
    multiple of the normal possession count. compression > 1 lays a genuine
    regulated compression on, complete between the base anchor block
    (2008-2012) and the terminal anchor block (2021-term), so that it is
    present at BOTH anchors as the register's two-sided control requires.
    """
    qs = R.qlabels(2007, term)
    out = {}
    for b in R.BOOKS:
        arr, pos = [], []
        for q in qs:
            y = int(q[:4])
            if b == "regulated" and compression > 1.0:
                if y <= 2012:
                    f = 1.0
                elif y >= 2021:
                    f = compression
                else:
                    f = compression ** ((y - 2012) / (2021 - 2012))
            else:
                f = 1.0
            p = I0 * A / 4.0 / f
            if (b == "regulated" and artefact_mult is not None
                    and q == artefact_q):
                p *= artefact_mult
            arr.append(A)
            pos.append(p)
        out[b] = R.synth_frame(qs, arr, pos)
    return {sh: out for sh in ("1.4", "1.6", "1.7")}


def run(log):
    out = {"attack": "R2-A4", "seed": R.SEED}
    log("=" * 78)
    log("R2-A4  POSITIVE CONTROLS FIRST")
    log("=" * 78)
    p = _a4_panel(artefact_mult=3.2)
    out["control_false_literal"] = attack_a4(
        p, log, "A4 control 1 literal (claim FALSE, one base-year quarter at "
        "3.2x the normal possession count, exactly as registered)", nb=400)
    p = _a4_panel(artefact_mult=9.8)
    out["control_false_calibrated"] = attack_a4(
        p, log, "A4 control 1 calibrated (claim FALSE, artefact quarter scaled "
        "to 9.8x so that the HEADLINE is the 3.2 the register states and the "
        "swing is the 69 per cent it states)", nb=400)
    p = _a4_panel(compression=3.0)
    out["control_true"] = attack_a4(
        p, log, "A4 control 2 (claim TRUE, genuine threefold regulated "
        "compression present at both anchor blocks)", nb=400)
    for k, want in [("control_false_literal", R.OVERTURNED),
                    ("control_false_calibrated", R.OVERTURNED),
                    ("control_true", R.SURVIVES)]:
        out[k]["fires"] = out[k]["verdict"] == want
    out["admissible"] = bool(out["control_false_literal"]["fires"]
                             and out["control_false_calibrated"]["fires"])
    log(f"\n  control 1 literal    returns {out['control_false_literal']['verdict']}")
    log(f"  control 1 calibrated returns {out['control_false_calibrated']['verdict']}")
    log(f"  control 2 (TRUE)     returns {out['control_true']['verdict']} -> "
        f"{'two-sided control passes' if out['control_true']['fires'] else 'two-sided control FAILS'}")
    log(f"  admissible: {out['admissible']}")

    log("\n" + "=" * 78)
    log("R2-A4  REAL DATA")
    log("=" * 78)
    panels = {sh: R.mlar_panel(sh) for sh in ("1.4", "1.6", "1.7")}
    out["real"] = attack_a4(panels, log, "MLAR real panels 1.4, 1.6, 1.7")
    out["verdict"] = out["real"]["verdict"] if out["admissible"] else \
        "INADMISSIBLE"
    log(f"\nR2-A4 FINAL: {out['verdict']}")
    return out


if __name__ == "__main__":
    lg = R.Tee(R.INTER / "a4_log.txt")
    res = run(lg)
    with open(R.INTER / "a4.json", "w") as f:
        json.dump(res, f, indent=1, default=float)
    lg.close()
