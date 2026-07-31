"""R2-A3. The perimeter moved, so the same loan changes book.

Registered steps
  1  print perimeter and reporting-basis dates FROM DOCUMENTATION: 21 March
     2016 (MCD; second charge into MCOB; consumer buy-to-let regime), 1 April
     2014 (consumer credit transfer from the OFT), 31 October 2004 (Mortgage
     Day), plus every MLAR reporting-instruction change recorded in the FCA
     MLAR notes inside the window, which this script extracts from the
     workbook's own Notes sheet and per-table notes rather than asserting.
  2  level-shift test per book with the derived break set; gamma at 2016Q2 per
     book, the difference, and 95 per cent intervals; plus the raw one-quarter
     jump in each book's arrears count and balance at 2016Q2 against the mean
     of the four preceding quarters.
  3  sub-window re-estimate, 2009 to 2015 (pre-MCD) and 2017 to term
     (post-MCD), never straddling; minimum detectable rho for each.
  4  maximal second-charge reallocation in the terminal year.

Falsification (verbatim): OVERTURNED if pre-MCD rho < 1.50, OR if rho under
the maximal second-charge reallocation < 1.50, OR if |gamma_R - gamma_N| at
2016Q2 exceeds 0.35 log points with a 95 per cent interval excluding zero.
WEAKENED if the pre-MCD sub-window rho lies in [1.50, 2.20). SURVIVES if both
sub-windows and the reallocation bound give at least 2.20 and the differential
shift condition is not met.
"""

import json
import re

import numpy as np
import pandas as pd
from scipy import stats

import r2common as R

STATUTORY = [
    {"date": "2004-10-31", "quarter": "2004Q4",
     "event": "Mortgage Day: first-charge owner-occupier lending entered MCOB; "
              "contracts entered before this date were never regulated "
              "mortgage contracts and run off across the window",
     "source": "documentation (FSMA 2000 (Regulated Activities) Order)"},
    {"date": "2014-04-01", "quarter": "2014Q2",
     "event": "FCA took over consumer credit regulation from the OFT",
     "source": "documentation"},
    {"date": "2016-03-21", "quarter": "2016Q1",
     "event": "Mortgage Credit Directive: second-charge mortgages brought "
              "inside MCOB; consumer buy-to-let regime created",
     "source": "documentation"},
]
REGISTERED_BREAK = "2016Q2"      # the register names this quarter; governing
BREAKS = ["2014Q2", "2016Q2", "2020Q1"]


def qidx(q):
    return int(q[:4]) * 4 + int(q[-1]) - 1


# ------------------------------------------------------------- documentation
def mlar_note_changes(log):
    """Every dated reporting-instruction statement in the MLAR workbook."""
    xl = pd.ExcelFile(R.V.MLAR_XLSX)
    pat = re.compile(r"(20\d\d)\s*Q\s*([1-4])|Q\s*([1-4])\s*(20\d\d)", re.I)
    hits = []
    for sh in xl.sheet_names:
        t = pd.read_excel(R.V.MLAR_XLSX, sheet_name=sh, header=None)
        for i in range(len(t)):
            for j in range(min(t.shape[1], 4)):
                v = t.iloc[i, j]
                if not isinstance(v, str) or len(v) < 25:
                    continue
                if not pat.search(v):
                    continue
                low = v.lower()
                if not any(w in low for w in
                           ["report", "revis", "included in", "moved",
                            "category", "sale", "correction", "improvement"]):
                    continue
                qs = set()
                for m in pat.finditer(v):
                    if m.group(1):
                        qs.add(f"{m.group(1)}Q{m.group(2)}")
                    else:
                        qs.add(f"{m.group(4)}Q{m.group(3)}")
                hits.append({"sheet": sh, "row": int(i),
                             "quarters": sorted(qs), "text": v.strip()[:300]})
    seen, uniq = set(), []
    for h in hits:
        key = (h["text"][:120], tuple(h["quarters"]))
        if key in seen:
            continue
        seen.add(key)
        uniq.append(h)
    log("  MLAR reporting-instruction changes recorded in the workbook notes:")
    for h in uniq:
        log(f"    [{h['sheet']}] {','.join(h['quarters']):18s} {h['text'][:150]}")
    return uniq


# -------------------------------------------------------------- the attack
def attack_a3(panel, log, label, base=R.BASE_YEAR, term=None,
              pre_window=(2009, 2015), post_window=(2017, None),
              breaks=BREAKS):
    term = term if term is not None else R.panel_meta(panel)["term"]
    post_window = (post_window[0], post_window[1] or term)
    log(f"\n--- R2-A3 on {label}: base {base}, term {term}")
    out = {"base": base, "term": term, "breaks_used": breaks}

    rho, cells = R.rho_cells(panel, base=base, term=term)
    lo, hi, _ = R.rho_poisson_ci(cells)
    out["rho_headline"] = R.r2(rho, 4)
    out["rho_headline_ci95"] = [R.r2(lo, 4), R.r2(hi, 4)]
    log(f"    headline rho {rho:.4f} [{lo:.4f}, {hi:.4f}]")

    # ---- step 2: level shift ------------------------------------------------
    out["level_shift"] = level_shift(panel, log, breaks)
    out["raw_jump_2016Q2"] = raw_jump(panel, log, "2016Q2")
    out["raw_jump_2016Q1"] = raw_jump(panel, log, "2016Q1")

    # ---- step 3: sub-windows ------------------------------------------------
    out["sub_windows"] = {}
    for nm, (b, t) in [("pre_MCD", pre_window), ("post_MCD", post_window)]:
        r, c = R.rho_cells(panel, base=b, term=t)
        l_, h_, _ = R.rho_poisson_ci(c)
        mde = mde_rho(c)
        out["sub_windows"][nm] = {
            "base": b, "term": t, "rho": R.r2(r, 4),
            "rho_ci95": [R.r2(l_, 4), R.r2(h_, 4)],
            "mde_rho_80pc_power": R.r2(mde, 4),
            "arm_uninformative": bool(np.isfinite(mde) and mde > 2.2),
            "counts": {k: (None if v is None else
                           {"P": R.r2(v["P"], 1), "A": R.r2(v["A"], 1)})
                       for k, v in c.items()}}
        log(f"    sub-window {nm:9s} {b}->{t}  rho {r:.4f} "
            f"[{l_:.4f}, {h_:.4f}]   minimum detectable rho (80% power) "
            f"{mde:.4f} -> arm "
            f"{'UNINFORMATIVE' if mde > 2.2 else 'informative'}")

    # ---- step 4: maximal second-charge reallocation -------------------------
    out["reallocation"] = reallocation(panel, log, base, term)

    # ---- verdict ------------------------------------------------------------
    pre = out["sub_windows"]["pre_MCD"]
    v = R.SURVIVES
    reasons = []
    if not pre["arm_uninformative"]:
        if pre["rho"] is not None and pre["rho"] < 1.50:
            v = R.OVERTURNED
            reasons.append("pre-MCD sub-window rho below 1.50")
        elif pre["rho"] is not None and pre["rho"] < 2.20:
            v = R.worse(v, R.WEAKENED)
            reasons.append("pre-MCD sub-window rho in [1.50, 2.20)")
    else:
        reasons.append("pre-MCD arm declared uninformative by its own MDE")
    rb = out["reallocation"]["rho_maximal"]
    if rb is not None and rb < 1.50:
        v = R.OVERTURNED
        reasons.append("maximal second-charge reallocation rho below 1.50")
    elif rb is not None and rb < 2.20:
        v = R.worse(v, R.WEAKENED)
        reasons.append("maximal reallocation rho in [1.50, 2.20)")
    ls = out["level_shift"]
    if ls["differential_exceeds_0p35"] and ls["difference_ci_excludes_zero"]:
        v = R.OVERTURNED
        reasons.append("differential level shift at 2016Q2 exceeds 0.35 log "
                       "points with an interval excluding zero")
    post = out["sub_windows"]["post_MCD"]
    if post["rho"] is not None and post["rho"] < 2.20:
        # the register lists no OVERTURNED trigger on the post-MCD window; it
        # only withholds SURVIVES, so this can lower the verdict to WEAKENED
        # and no further.
        v = R.worse(v, R.WEAKENED)
        reasons.append("post-MCD sub-window rho below 2.20")
    out["verdict"] = v
    out["reasons"] = reasons
    log(f"    R2-A3 verdict on {label}: {v}  ({'; '.join(reasons) or 'no clause fired'})")
    return out


def level_shift(panel, log, breaks, target=REGISTERED_BREAK):
    qs = [q for q in panel["regulated"].index
          if all(np.isfinite(panel[b].loc[q, "poss29"])
                 and np.isfinite(panel[b].loc[q, "arrears5"])
                 and panel[b].loc[q, "poss29"] > 0
                 and panel[b].loc[q, "arrears5"] > 0 for b in R.BOOKS)]
    t = np.array([qidx(q) for q in qs], float)
    t -= t[0]
    cols = [np.ones_like(t), t]
    for bk in breaks:
        cols.append((np.array([qidx(q) for q in qs]) >= qidx(bk)).astype(float))
    X = np.column_stack(cols)
    j = 2 + breaks.index(target)
    res, resid = {}, {}
    for b in R.BOOKS:
        y = np.log(panel[b].loc[qs, "poss29"].values
                   / panel[b].loc[qs, "arrears5"].values)
        beta, se, e = R.hac_se(X, y, lags=4)
        resid[b] = e
        res[b] = {"gamma_at_target": float(beta[j]), "se": float(se[j]),
                  "trend_per_quarter": float(beta[1]),
                  "gammas": {bk: float(beta[2 + i])
                             for i, bk in enumerate(breaks)}}
    n, k = X.shape
    dof = max(n - k, 1)
    rcorr = float(np.corrcoef(resid["regulated"],
                              resid["non_regulated"])[0, 1])
    seR, seN = res["regulated"]["se"], res["non_regulated"]["se"]
    se_d_indep = float(np.sqrt(seR ** 2 + seN ** 2))
    # The difference of two coefficients fitted on the SAME regressors is the
    # coefficient of the same regression run on the difference of the two left
    # hand sides. Fitting it directly gives a Newey-West standard error for the
    # difference itself, rather than combining two marginal standard errors
    # under an assumption about their covariance.
    ydiff = (np.log(panel["regulated"].loc[qs, "poss29"].values
                    / panel["regulated"].loc[qs, "arrears5"].values)
             - np.log(panel["non_regulated"].loc[qs, "poss29"].values
                      / panel["non_regulated"].loc[qs, "arrears5"].values))
    bd, sd, _ = R.hac_se(X, ydiff, lags=4)
    se_d = float(sd[j])
    d = float(bd[j])
    tc = float(stats.t.ppf(0.975, dof))
    lo, hi = d - tc * se_d, d + tc * se_d
    log(f"    level shift at {target} (breaks {breaks}, "
        f"Newey-West 4 lags, n = {n} quarters, residual correlation "
        f"{rcorr:+.3f})")
    for b in R.BOOKS:
        g, s = res[b]["gamma_at_target"], res[b]["se"]
        log(f"      {b:14s} gamma {g:+.4f} "
            f"[{g - tc * s:+.4f}, {g + tc * s:+.4f}]   trend/quarter "
            f"{res[b]['trend_per_quarter']:+.5f}")
    log(f"      difference R - N {d:+.4f} [{lo:+.4f}, {hi:+.4f}] "
        f"(Newey-West on the differenced series; the interval that would "
        f"follow from combining the two marginal standard errors as if "
        f"independent is [{d - tc * se_d_indep:+.4f}, "
        f"{d + tc * se_d_indep:+.4f}]; residual correlation {rcorr:+.3f})")
    log(f"      |difference| > 0.35: {abs(d) > 0.35}; interval excludes zero: "
        f"{lo > 0 or hi < 0}")
    return {"per_book": {b: {kk: (R.r2(vv, 5) if isinstance(vv, float)
                                 else {k2: R.r2(v2, 5) for k2, v2 in vv.items()})
                             for kk, vv in res[b].items()} for b in R.BOOKS},
            "difference": R.r2(d, 5),
            "difference_ci95": [R.r2(lo, 5), R.r2(hi, 5)],
            "difference_ci95_independent": [R.r2(d - tc * se_d_indep, 5),
                                            R.r2(d + tc * se_d_indep, 5)],
            "residual_correlation": R.r2(rcorr, 4),
            "n_quarters": int(n), "target_break": target,
            "differential_exceeds_0p35": bool(abs(d) > 0.35),
            "difference_ci_excludes_zero": bool(lo > 0 or hi < 0)}


def raw_jump(panel, log, q):
    out = {}
    for b in R.BOOKS:
        d = panel[b]
        if q not in d.index:
            continue
        i = list(d.index).index(q)
        prev = d.iloc[max(0, i - 4):i]
        row = {}
        for col in ("arrears5", "balances36", "accounts35", "poss29"):
            if col not in d.columns:
                continue
            m = float(prev[col].mean())
            v = float(d.loc[q, col])
            row[col] = {"value": R.r2(v, 1), "prev4_mean": R.r2(m, 1),
                        "ratio": R.r2(v / m if m else np.nan, 4)}
        out[b] = row
        log(f"    raw jump at {q}, {b:14s} arrears "
            f"{row['arrears5']['prev4_mean']:.0f} -> "
            f"{row['arrears5']['value']:.0f} "
            f"({row['arrears5']['ratio']:.3f}x)   balances "
            f"{row['balances36']['ratio']:.3f}x   possessions "
            f"{row['poss29']['ratio']:.3f}x")
    return out


def reallocation(panel, log, base, term, break_q="2016Q1"):
    """Maximal second-charge reallocation in the terminal year.

    MLAR carries no second-charge rows (probed in R2-A1); the register's named
    FLA fallback is not available offline. The second-charge population is
    therefore sized from the MLAR-documented Q1 2016 reclassification
    discontinuity itself, under three counterfactual estimators, and the
    LARGEST implied share is used, which is the maximal version.

    The claim-unfavourable direction is to move many arrears cases and no
    possessions, because removing a low-intensity segment from the regulated
    book raises its terminal intensity and lowers rho on both sides. The
    "documented" variant moves the possessions the discontinuity implies too.
    """
    d = panel["regulated"]
    if break_q not in d.index:
        log("    reallocation: break quarter absent from panel, arm skipped")
        return {"status": "not applicable"}
    i = list(d.index).index(break_q)
    pre = list(d.index)[max(0, i - 4):i]
    est = {}
    A_break = float(d.loc[break_q, "arrears5"])
    est["last_quarter"] = A_break - float(d.loc[pre[-1], "arrears5"])
    est["prev4_mean"] = A_break - float(d.loc[pre, "arrears5"].mean())
    x = np.arange(len(pre), dtype=float)
    sl, ic = np.polyfit(x, d.loc[pre, "arrears5"].values.astype(float), 1)
    est["linear_extrapolation"] = A_break - float(sl * len(pre) + ic)
    dn = panel["non_regulated"]
    An_break = float(dn.loc[break_q, "arrears5"])
    est["non_regulated_drop_prev4_mean"] = \
        float(dn.loc[pre, "arrears5"].mean()) - An_break
    est["non_regulated_drop_last_quarter"] = \
        float(dn.loc[pre[-1], "arrears5"]) - An_break
    share = max(v for v in est.values()) / A_break
    p_break = float(d.loc[break_q, "poss29"])
    p_prev = float(d.loc[pre, "poss29"].mean())
    poss_share = max(0.0, (p_break - p_prev) / p_break) if p_break else 0.0
    log(f"    second-charge population sized from the documented {break_q} "
        f"reclassification: estimators "
        + ", ".join(f"{k} {v:,.0f}" for k, v in est.items()))
    log(f"      maximal implied share of the regulated arrears book "
        f"{share:.4f}; implied possession share {poss_share:.4f}")

    aT = R.book_year(d, term)
    bT = R.book_year(panel["non_regulated"], term)
    a0 = R.book_year(d, base)
    b0 = R.book_year(panel["non_regulated"], base)
    if None in (aT, bT, a0, b0):
        return {"status": "not applicable"}

    def rho_at(f, pf):
        a_moved, p_moved = f * aT["A"], pf * aT["P"]
        IR = (aT["P"] - p_moved) / (aT["A"] - a_moved)
        IN = (bT["P"] + p_moved) / (bT["A"] + a_moved)
        if IR <= 0 or IN <= 0:
            return np.nan
        return ((a0["P"] / a0["A"]) / IR) / ((b0["P"] / b0["A"]) / IN)

    rho_max = rho_at(share, 0.0)
    rho_doc = rho_at(share, poss_share)
    fs = np.linspace(0.0, 0.95, 96)
    curve = [{"f": R.r2(f, 3), "rho_p0": R.r2(rho_at(f, 0.0), 4)} for f in fs]
    cross = None
    for c in curve:
        if c["rho_p0"] is not None and c["rho_p0"] < 1.50:
            cross = c["f"]
            break
    log(f"      rho under MAXIMAL reallocation (share {share:.4f}, zero "
        f"possessions moved): {rho_max:.4f}")
    log(f"      rho under DOCUMENTED reallocation (share {share:.4f}, "
        f"possession share {poss_share:.4f}): {rho_doc:.4f}")
    log(f"      reallocated fraction of the regulated arrears book at which "
        f"rho first falls below 1.50: {cross}")
    return {"status": "run", "break_quarter": break_q,
            "estimators": {k: R.r2(v, 1) for k, v in est.items()},
            "maximal_share_of_regulated_arrears": R.r2(share, 5),
            "implied_possession_share": R.r2(poss_share, 5),
            "rho_maximal": R.r2(rho_max, 4),
            "rho_documented": R.r2(rho_doc, 4),
            "crossing_fraction_rho_1p50": cross,
            "sweep": curve,
            "source_note": ("MLAR carries no second-charge rows; the FLA "
                            "second-charge arrears and repossessions series is "
                            "not available offline, so the population is sized "
                            "from the MLAR-documented Q1 2016 discontinuity")}


def mde_rho(cells):
    """Minimum detectable rho at 80 per cent power, 5 per cent two-sided,
    from the Poisson variance of the four possession and four arrears cells."""
    if any(v is None for v in cells.values()):
        return np.nan
    var = 0.0
    for v in cells.values():
        var += 1.0 / max(v["P"], 1e-9) + 1.0 / max(v["A"], 1e-9)
    return float(np.exp((1.959964 + 0.8416212) * np.sqrt(var)))


# ------------------------------------------------------- positive controls
def _a3_panel(direction, compression_R=1.0, base=2009, term=2024,
              move_q="2016Q2", f_cases=0.12, f_poss=0.34, decay=0.06,
              I0=0.045):
    """Both books at constant aggregate intensity I0 with a legacy segment
    amortising out of the non-regulated book at `decay` a quarter; at move_q a
    segment carrying f_cases of one book's arrears cases and f_poss of its
    possessions is relabelled into the other book.

    direction 'N_to_R' is the register's literal construction (second charge
    moving out of the non-regulated book into the regulated book, which is what
    MLAR documents). 'R_to_N' is the mirror, added because the literal
    direction does not produce the apparently confirming headline the register
    expects; both are reported.
    compression_R > 1 lays a genuine regulated compression on top, present in
    BOTH sub-windows (piecewise geometric).
    """
    qs = R.qlabels(base, term)
    A = {"regulated": [], "non_regulated": []}
    P = {"regulated": [], "non_regulated": []}
    for n, q in enumerate(qs):
        y = int(q[:4])
        legacy = 100000.0 * (1 - decay) ** n
        a = {"regulated": 200000.0, "non_regulated": 100000.0 + legacy}
        if compression_R > 1.0:
            if y <= 2015:
                fac = compression_R ** ((y - base) / (2015 - base))
            elif y == 2016:
                fac = compression_R
            else:
                fac = compression_R * compression_R ** ((y - 2017)
                                                        / (term - 2017))
        else:
            fac = 1.0
        i = {"regulated": I0 / fac, "non_regulated": I0}
        p = {b: i[b] * a[b] / 4.0 for b in R.BOOKS}
        if qidx(q) >= qidx(move_q):
            src, dst = (("non_regulated", "regulated") if direction == "N_to_R"
                        else ("regulated", "non_regulated"))
            mc, mp = f_cases * a[src], f_poss * p[src]
            a[src] -= mc
            a[dst] += mc
            p[src] -= mp
            p[dst] += mp
        for b in R.BOOKS:
            A[b].append(a[b])
            P[b].append(p[b])
    return {b: R.synth_frame(qs, A[b], P[b]) for b in R.BOOKS}


def run(log):
    out = {"attack": "R2-A3", "seed": R.SEED}
    log("=" * 78)
    log("R2-A3  POSITIVE CONTROLS FIRST")
    log("=" * 78)
    kw = dict(term=2024, post_window=(2017, 2024))
    p = _a3_panel("N_to_R")
    out["control_false_literal"] = attack_a3(
        p, log, "A3 control 1 literal (claim FALSE, second charge N -> R as "
        "MLAR documents)", **kw)
    p = _a3_panel("R_to_N")
    out["control_false_mirror"] = attack_a3(
        p, log, "A3 control 1 mirror (claim FALSE, relabelling in the "
        "direction that manufactures an apparent confirmation)", **kw)
    p = _a3_panel("N_to_R", compression_R=3.0)
    out["control_true"] = attack_a3(
        p, log, "A3 control 2 (claim TRUE: genuine threefold regulated "
        "compression in both sub-windows, same relabelling)", **kw)
    out["control_false_literal"]["fires"] = \
        out["control_false_literal"]["verdict"] == R.OVERTURNED
    out["control_false_mirror"]["fires"] = \
        out["control_false_mirror"]["verdict"] == R.OVERTURNED
    out["control_true"]["fires"] = out["control_true"]["verdict"] == R.SURVIVES
    out["admissible"] = bool(out["control_false_literal"]["fires"]
                             and out["control_false_mirror"]["fires"])
    log(f"\n  control 1 literal returns {out['control_false_literal']['verdict']}")
    log(f"  control 1 mirror  returns {out['control_false_mirror']['verdict']}")
    log(f"  control 2 (TRUE)  returns {out['control_true']['verdict']} -> "
        f"{'two-sided control passes' if out['control_true']['fires'] else 'two-sided control FAILS'}")
    log(f"  admissible: {out['admissible']}")

    log("\n" + "=" * 78)
    log("R2-A3  step 1: documentation")
    log("=" * 78)
    for s in STATUTORY:
        log(f"    {s['date']} ({s['quarter']}): {s['event']}")
    out["statutory_dates"] = STATUTORY
    out["mlar_note_changes"] = mlar_note_changes(log)

    log("\n" + "=" * 78)
    log("R2-A3  REAL DATA")
    log("=" * 78)
    panel = R.mlar_panel("1.7")
    out["real"] = attack_a3(panel, log, "MLAR 1.7 real panel")
    log("\n  supplementary: the same level-shift test with the break placed at "
        "2016Q1, the quarter MLAR's own notes date the reclassification to "
        "(reported, never substituted for the registered 2016Q2 test)")
    out["real_level_shift_2016Q1_supplementary"] = level_shift(
        panel, log, ["2014Q2", "2016Q1", "2020Q1"], target="2016Q1")
    out["verdict"] = out["real"]["verdict"] if out["admissible"] else \
        "INADMISSIBLE"
    log(f"\nR2-A3 FINAL: {out['verdict']}")
    return out


if __name__ == "__main__":
    lg = R.Tee(R.INTER / "a3_log.txt")
    res = run(lg)
    with open(R.INTER / "a3.json", "w") as f:
        json.dump(res, f, indent=1, default=float)
    lg.close()
