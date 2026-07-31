"""R2-A5. Securitisation, portfolio sales and servicing cut across the
perimeter, so the regulated book may shed its worst loans rather than compress.

Registered steps
  1  extract MLAR's securitised, off-balance-sheet and administered splits at
     the arrears and possession grain, per book. MLAR publishes the split as
     THREE SEPARATE ARREARS-IN-DETAIL TABLES: 1.4 unsecuritised, 1.6
     securitised, 1.7 both. Table 1.5 carries the administered-for-others
     counts (loans administered for firms without a lender's permission and for
     SPVs) by book, and table 1.11 carries the on and off balance sheet
     balances by book. The register's feared failure mode, that the split
     exists for balances only, does not arise for the securitised dimension.
  2  recompute the estimand on three perimeters: unsecuritised only, both
     (the headline), securitised only. Counts printed.
  3  attrition measurement on account counts, with new lending from the MLAR
     lending rows; cumulative unexplained exit; X = unexplained_R /
     unexplained_N.
  4  attrition bound, the arm that adjudicates: re-add the arrears cases that
     left the reported regulated book at the 90th percentile of the observed
     book-quarter intensity distribution, with the whole percentile curve and
     the crossing percentile printed.
  5  external enumerator cross-check against MoJ mortgage possession claims,
     orders and repossessions for England and Wales.

Falsification (verbatim): OVERTURNED if rho_bound at the 90th percentile is
below 1.50, OR if rho on the on-balance-sheet-only perimeter is below 1.50, OR
if the regulated book's cumulative unexplained exit exceeds the non-regulated
book's by X > 2.0 while rho on the securitised-only perimeter is below 1.50.
WEAKENED if rho_bound lies in [1.50, 2.20), or if the MoJ cross-check shows
repossessions-per-claim compression below 1.30 while the MLAR regulated book
shows above 2.20 (a documented external inconsistency carried into the
abstract either way).
"""

import json

import numpy as np
import pandas as pd

import r2common as R

PCTS = [50, 60, 70, 75, 80, 85, 90, 95, 97.5, 99]
ADJ_PCT = 90


def attack_a5(panels, log, label, base=R.BASE_YEAR, term=None, moj=None,
              lending=None):
    panel = panels["1.7"]
    term = term if term is not None else R.panel_meta(panel)["term"]
    log(f"\n--- R2-A5 on {label}: base {base}, term {term}")
    out = {"base": base, "term": term}

    # ---- step 2: perimeters -------------------------------------------------
    perim = {"unsecuritised_only": "1.4", "unsecuritised_plus_securitised":
             "1.7", "securitised_only": "1.6"}
    out["perimeters"] = {}
    for nm, sh in perim.items():
        r, c = R.rho_cells(panels[sh], base=base, term=term)
        lo, hi, _ = R.rho_poisson_ci(c)
        minP = R.min_possession_count(c)
        out["perimeters"][nm] = {
            "sheet": sh, "rho": R.r2(r, 4),
            "rho_ci95": [R.r2(lo, 4), R.r2(hi, 4)],
            "C_regulated": R.r2(R.compression(panels[sh]["regulated"],
                                              base, term), 4),
            "C_non_regulated": R.r2(R.compression(panels[sh]["non_regulated"],
                                                  base, term), 4),
            "min_possession_cell": R.r2(minP, 1),
            "poisson_rule_in_force": bool(np.isfinite(minP) and minP < 50),
            "counts": {k: (None if v is None else
                           {"P": R.r2(v["P"], 1), "A": R.r2(v["A"], 1),
                            "per_1000": R.r2(1000 * v["P"] / v["A"], 2)})
                       for k, v in c.items()}}
        log(f"    perimeter {nm:32s} (table {sh})  rho {r:8.4f} "
            f"[{lo:7.4f}, {hi:7.4f}]  smallest possession cell {minP:.0f}")
        for k, v in c.items():
            if v is not None:
                log(f"        {k:22s} P {v['P']:9.1f}  A {v['A']:11.1f}  "
                    f"{1000 * v['P'] / v['A']:9.2f} per 1,000")

    # ---- step 3: attrition on account counts -------------------------------
    out["account_attrition"] = account_attrition(panel, log, base, term,
                                                 lending)

    # ---- step 4: the adjudicating bound ------------------------------------
    out["attrition_bound"] = attrition_bound(panel, log, base, term)

    # ---- step 5: MoJ --------------------------------------------------------
    out["moj_cross_check"] = moj_check(panel, log, base, term, moj)

    # ---- verdict ------------------------------------------------------------
    rb = out["attrition_bound"]["rho_bound_at_p90"]
    v = R.SURVIVES if (rb is not None and rb >= 2.20) else \
        (R.WEAKENED if (rb is not None and rb >= 1.50) else R.OVERTURNED)
    reasons = []
    if rb is None:
        reasons.append("attrition bound undecidable")
    elif rb < 1.50:
        reasons.append("rho_bound at the 90th percentile below 1.50")
    elif rb < 2.20:
        reasons.append("rho_bound at the 90th percentile in [1.50, 2.20)")
    ub = out["perimeters"]["unsecuritised_only"]["rho"]
    if ub is not None and ub < 1.50:
        v = R.OVERTURNED
        reasons.append("on-balance-sheet-only (unsecuritised) perimeter rho "
                       "below 1.50")
    sec = out["perimeters"]["securitised_only"]["rho"]
    X = out["account_attrition"].get("X_unexplained_exit_ratio")
    if X is not None and X > 2.0 and sec is not None and sec < 1.50:
        v = R.OVERTURNED
        reasons.append("regulated unexplained exit exceeds non-regulated by "
                       "more than a factor of two while the securitised-only "
                       "perimeter rho is below 1.50")
    for nm, r in out["perimeters"].items():
        if r["rho"] is not None and rb is not None and r["rho"] < rb:
            # the register withholds SURVIVES when a perimeter re-estimate
            # falls below the bound; the only registered OVERTURNED triggers on
            # a perimeter are the two handled explicitly above.
            reasons.append(f"perimeter re-estimate {nm} ({r['rho']}) falls "
                           f"below the bound ({rb}), so SURVIVES is withheld")
            v = R.worse(v, R.WEAKENED)
    mj = out["moj_cross_check"]
    if mj.get("triggers_weakened"):
        v = R.worse(v, R.WEAKENED)
        reasons.append("MoJ repossessions-per-claim compression below 1.30 "
                       "while the MLAR regulated book exceeds 2.20")
    out["verdict"] = v
    out["reasons"] = reasons
    log(f"    R2-A5 verdict on {label}: {v} "
        f"({'; '.join(reasons) or 'no clause fired'})")
    return out


def account_attrition(panel, log, base, term, lending):
    """log change in account counts decomposed into new lending and exits.

    MLAR publishes new lending in pounds (table 1.21 item 1, gross advances)
    and not in accounts, so new-lending ACCOUNTS are approximated as gross
    advances divided by the book's own average balance per account. New loans
    are larger than the average outstanding loan, so this understates new
    accounts and therefore understates gross exits on both books; the ratio X
    is the reported statistic and the bias is common in direction.
    """
    q0, q1 = f"{base}Q1", f"{term}Q4"
    res = {"method": ("arrears-case flow identity X_t = A_{t-1} + New_t - A_t "
                      "- Poss_t, with a cure and redemption rate assumed "
                      "COMMON across the two books, which the register names "
                      "as the assumption most favourable to the claim")}
    rates = []
    per = {}
    for b in R.BOOKS:
        d = panel[b]
        idx = [q for q in d.index if q0 <= q <= q1]
        A = d.loc[idx, "arrears5"].values.astype(float)
        N = d.loc[idx, "new1"].values.astype(float)
        P = d.loc[idx, "poss29"].values.astype(float)
        X = A[:-1] + N[1:] - A[1:] - P[1:]
        with np.errstate(divide="ignore", invalid="ignore"):
            rate = X / A[:-1]
        per[b] = {"idx": idx, "A": A, "N": N, "P": P, "X": X, "rate": rate}
        rates.append(rate[np.isfinite(rate)])
    c = float(np.median(np.concatenate(rates)))
    res["common_cure_and_redemption_rate_per_quarter"] = R.r2(c, 5)
    for b in R.BOOKS:
        p = per[b]
        unexp = np.maximum(0.0, p["X"] - c * p["A"][:-1])
        res[f"cumulative_unexplained_exit_{b}"] = R.r2(float(
            np.nansum(unexp)), 1)
        res[f"arrears_cases_{b}"] = {str(base): R.r2(float(p["A"][0]), 1),
                                     str(term): R.r2(float(p["A"][-1]), 1)}
        per[b]["unexp"] = unexp
    uR = res["cumulative_unexplained_exit_regulated"]
    uN = res["cumulative_unexplained_exit_non_regulated"]
    res["X_unexplained_exit_ratio"] = (None if not uN else R.r2(uR / uN, 4))
    log(f"    arrears-case attrition, common quarterly cure and redemption "
        f"rate {c:.4f}")
    log(f"      cumulative unexplained exit: regulated {uR:,.0f}, "
        f"non-regulated {uN:,.0f}; X = {res['X_unexplained_exit_ratio']}")

    if lending is not None:
        acc = {}
        for b in R.BOOKS:
            d = panel[b]
            idx = [q for q in d.index if q0 <= q <= q1]
            accounts = d.loc[idx, "accounts35"].values.astype(float)
            bal = d.loc[idx, "balances36"].values.astype(float)
            adv = lending[b].reindex(idx).values.astype(float)
            avg = bal / accounts                    # GBP millions per account
            new_acc = adv[1:] / avg[1:]
            exits = accounts[:-1] + new_acc - accounts[1:]
            acc[b] = {"log_change_accounts":
                      R.r2(float(np.log(accounts[-1] / accounts[0])), 5),
                      "new_lending_accounts_est": R.r2(float(
                          np.nansum(new_acc)), 1),
                      "implied_total_exits": R.r2(float(np.nansum(exits)), 1)}
            log(f"      accounts {b:14s} log change "
                f"{acc[b]['log_change_accounts']:+.4f}; estimated new-lending "
                f"accounts {acc[b]['new_lending_accounts_est']:,.0f}; implied "
                f"exits {acc[b]['implied_total_exits']:,.0f}")
        res["account_decomposition"] = acc
    return res


def attrition_bound(panel, log, base, term):
    """Re-add the arrears cases that left the reported regulated book."""
    q0, q1 = f"{base}Q1", f"{term}Q4"
    d = panel["regulated"]
    idx = [q for q in d.index if q0 <= q <= q1]
    A = d.loc[idx, "arrears5"].values.astype(float)
    N = d.loc[idx, "new1"].values.astype(float)
    P = d.loc[idx, "poss29"].values.astype(float)
    X = A[:-1] + N[1:] - A[1:] - P[1:]
    rates = []
    for b in R.BOOKS:
        dd = panel[b]
        ii = [q for q in dd.index if q0 <= q <= q1]
        AA = dd.loc[ii, "arrears5"].values.astype(float)
        NN = dd.loc[ii, "new1"].values.astype(float)
        PP = dd.loc[ii, "poss29"].values.astype(float)
        with np.errstate(divide="ignore", invalid="ignore"):
            rr = (AA[:-1] + NN[1:] - AA[1:] - PP[1:]) / AA[:-1]
        rates.append(rr[np.isfinite(rr)])
    c = float(np.median(np.concatenate(rates)))
    E = float(np.nansum(np.maximum(0.0, X - c * A[:-1])))
    E_flow = float(np.nansum(np.maximum(
        0.0, (X - c * A[:-1])[[k for k, q in enumerate(idx[1:])
                               if q.startswith(str(term))]])))

    inten = []
    for b in R.BOOKS:
        dd = panel[b]
        s = (4.0 * dd["poss29"] / dd["arrears5"]).replace(
            [np.inf, -np.inf], np.nan).dropna()
        inten.append(s.values.astype(float))
    inten = np.concatenate(inten)

    a0 = R.book_year(panel["regulated"], base)
    aT = R.book_year(panel["regulated"], term)
    b0 = R.book_year(panel["non_regulated"], base)
    bT = R.book_year(panel["non_regulated"], term)
    if None in (a0, aT, b0, bT):
        return {"status": "UNDECIDABLE"}

    def bound(p, Ecases):
        ip = float(np.percentile(inten, p))
        IR = (aT["P"] + Ecases * ip) / (aT["A"] + Ecases)
        return (((a0["P"] / a0["A"]) / IR)
                / ((b0["P"] / b0["A"]) / (bT["P"] / bT["A"]))), ip

    curve = []
    for p in PCTS:
        v, ip = bound(p, E)
        vf, _ = bound(p, E_flow)
        curve.append({"percentile": p, "assumed_intensity_per_year": R.r2(ip, 5),
                      "rho_bound_cumulative": R.r2(v, 4),
                      "rho_bound_terminal_year_flow_only": R.r2(vf, 4)})
    cross = None
    for p in np.arange(1.0, 100.0, 0.1):
        v, _ = bound(p, E)
        if v < 1.50:
            cross = float(round(p, 1))
            break
    rb, ip90 = bound(ADJ_PCT, E)
    rmax, imax = bound(100.0, E)
    log(f"    arrears cases that left the reported regulated book, "
        f"cumulative {base}-{term}: {E:,.0f} "
        f"(terminal-year flow only {E_flow:,.0f})")
    log(f"    observed book-quarter intensity distribution: p50 "
        f"{np.percentile(inten, 50):.4f}, p90 {np.percentile(inten, 90):.4f}, "
        f"p99 {np.percentile(inten, 99):.4f} per arrears case per year "
        f"({len(inten)} book-quarters)")
    for r in curve:
        log(f"      p{r['percentile']:<5} intensity "
            f"{r['assumed_intensity_per_year']:.4f}  rho_bound "
            f"{r['rho_bound_cumulative']:8.4f}  (terminal-flow variant "
            f"{r['rho_bound_terminal_year_flow_only']:8.4f})")
    log(f"    ADJUDICATING rho_bound at the {ADJ_PCT}th percentile "
        f"(intensity {ip90:.4f}): {rb:.4f}")
    log(f"    crossing percentile at which rho_bound first falls to 1.50: "
        f"{cross}")
    log(f"    rho_bound at the HIGHEST intensity any book-quarter in the panel "
        f"records ({imax:.4f}): {rmax:.4f}")
    return {"status": "run",
            "exited_arrears_cases_cumulative": R.r2(E, 1),
            "exited_arrears_cases_terminal_year_flow": R.r2(E_flow, 1),
            "n_book_quarters_in_intensity_distribution": int(len(inten)),
            "intensity_p50": R.r2(float(np.percentile(inten, 50)), 5),
            "intensity_p90": R.r2(float(np.percentile(inten, 90)), 5),
            "intensity_p99": R.r2(float(np.percentile(inten, 99)), 5),
            "percentile_curve": curve,
            "rho_bound_at_p90": R.r2(rb, 4),
            "max_observed_intensity": R.r2(float(imax), 5),
            "rho_bound_at_max_observed_intensity": R.r2(float(rmax), 4),
            "crossing_percentile_rho_1p50": cross}


def moj_check(panel, log, base, term, moj):
    if moj is None:
        log("    MoJ cross-check: not supplied for this panel")
        return {"status": "not run"}
    need = [base, term]
    if any(y not in moj.index for y in need):
        return {"status": "UNDECIDABLE"}
    rpc = moj["Repossessions"] / moj["Claims"]
    comp = float(rpc[base] / rpc[term])
    a0 = R.book_year(panel["regulated"], base)
    aT = R.book_year(panel["regulated"], term)
    cpa0 = float(moj.loc[base, "Claims"]) / a0["A"]
    cpaT = float(moj.loc[term, "Claims"]) / aT["A"]
    cpa_comp = cpa0 / cpaT
    C_R = R.compression(panel["regulated"], base, term)
    log(f"    MoJ England and Wales: claims {moj.loc[base, 'Claims']:,.0f} "
        f"({base}) -> {moj.loc[term, 'Claims']:,.0f} ({term}); repossessions "
        f"{moj.loc[base, 'Repossessions']:,.0f} -> "
        f"{moj.loc[term, 'Repossessions']:,.0f}")
    log(f"      repossessions per claim {rpc[base]:.4f} -> {rpc[term]:.4f}, "
        f"compression {comp:.4f}")
    log(f"      claims per MLAR regulated arrears case {cpa0:.4f} -> "
        f"{cpaT:.4f}, compression {cpa_comp:.4f}")
    log(f"      MLAR regulated-book compression {C_R:.4f}")
    trig = bool(comp < 1.30 and C_R > 2.20)
    log(f"      registered WEAKENED trigger (MoJ below 1.30 while MLAR above "
        f"2.20): {trig}")
    return {"status": "run",
            "claims": {str(base): float(moj.loc[base, "Claims"]),
                       str(term): float(moj.loc[term, "Claims"])},
            "orders": {str(base): float(moj.loc[base, "Orders"]),
                       str(term): float(moj.loc[term, "Orders"])},
            "repossessions": {str(base): float(moj.loc[base, "Repossessions"]),
                              str(term): float(moj.loc[term, "Repossessions"])},
            "repossessions_per_claim": {str(base): R.r2(float(rpc[base]), 5),
                                        str(term): R.r2(float(rpc[term]), 5)},
            "repossessions_per_claim_compression": R.r2(comp, 4),
            "claims_per_mlar_regulated_arrears_case_compression":
                R.r2(cpa_comp, 4),
            "mlar_regulated_compression": R.r2(C_R, 4),
            "triggers_weakened": trig}


# ---------------------------------------------------------------- loaders
def mlar_lending(log):
    t = R.V.MLARSheet("1.21", expect={1: "gross advances"})
    out = {}
    for book, sec in R.SECTION.items():
        out[book] = t.item(sec, 1)
        log(f"  MLAR 1.21 section {sec} item 1 "
            f"'{t.labels[(sec, 1)]}' -> {book}")
    return out


def moj_annual(log):
    df = pd.read_csv(R.V.MOJ_CSV, low_memory=False)
    m = df["possession_type"] == "Mortgage"
    g = df[m].groupby(["Year", "possession_action"])["value"].sum().unstack()
    out = pd.DataFrame({
        "Claims": g["Claims"],
        "Orders": g["Outright_Orders"].fillna(0) + g["Suspended_Orders"].fillna(0),
        "Repossessions": g["Repossessions"]}).dropna()
    log(f"  MoJ mortgage possession series, England and Wales: "
        f"{int(out.index.min())} to {int(out.index.max())}, "
        f"{len(out)} years")
    return out


def _flex_sheet(sheet):
    """Reader for MLAR sheets whose year and quarter header rows are not on the
    rows v2common.MLARSheet assumes (table 1.11 puts them one row lower)."""
    t = pd.read_excel(R.V.MLAR_XLSX, sheet_name=sheet, header=None)
    hdr = None
    for i in range(6, 20):
        row = t.iloc[i]
        n = sum(1 for v in row if isinstance(v, str) and v.strip().startswith("Q"))
        if n > 20:
            hdr = i
            break
    if hdr is None:
        raise RuntimeError(f"{sheet}: no quarter header row found")
    years = t.iloc[hdr - 1].ffill()
    qcols, qlab = [], []
    for j in range(t.shape[1]):
        v = t.iloc[hdr, j]
        if isinstance(v, str) and v.strip().startswith("Q"):
            try:
                qlab.append(f"{int(years.iloc[j])}{v.strip()}")
                qcols.append(j)
            except (TypeError, ValueError):
                pass
    return t, hdr, qcols, qlab


def _flex_item(t, qcols, qlab, item, label_contains):
    """First row whose column 0 is `item` and whose column 2 label matches."""
    for i in range(len(t)):
        try:
            n = int(float(str(t.iloc[i, 0])))
        except (TypeError, ValueError):
            continue
        if n != item:
            continue
        lab = str(t.iloc[i, 2]).lower()
        if label_contains not in lab:
            continue
        vals = pd.to_numeric(
            pd.Series([t.iloc[i, c] for c in qcols], index=qlab)
            .astype(str).str.replace(",", "", regex=False)
            .str.replace(r"^\s*\((?:[a-z]|r|p)\)\s*", "", regex=True),
            errors="coerce")
        return vals
    raise RuntimeError(f"item {item} '{label_contains}' not found")


def mlar_admin_split(log):
    """Table 1.5: loans administered for firms without a lender's permission
    and for SPVs, by book. Table 1.11: balances on and off balance sheet."""
    t5 = R.V.MLARSheet("1.5", expect={3: 'all "securitised"'})
    out = {}
    for book, sec in R.SECTION.items():
        s = t5.item(sec, 3)
        out[f"administered_securitised_accounts_{book}"] = {
            y: R.r2(float(s[[f"{y}Q{n}" for n in (1, 2, 3, 4)]].mean()), 1)
            for y in (2009, 2016, 2025)
            if all(f"{y}Q{n}" in t5.qi for n in (1, 2, 3, 4))}
    t, hdr, qcols, qlab = _flex_sheet("1.11")
    rows = {"regulated": (1, 2), "non_regulated": (4, 5)}
    for book, (uns, sec_) in rows.items():
        u = _flex_item(t, qcols, qlab, uns, "unsecuritised")
        s = _flex_item(t, qcols, qlab, sec_, "securitised")
        out[f"balances_{book}"] = {}
        for y in (2009, 2016, 2025):
            qs = [f"{y}Q{n}" for n in (1, 2, 3, 4)]
            if not all(q in u.index for q in qs):
                continue
            uu, ss = float(u[qs].mean()), float(s[qs].mean())
            out[f"balances_{book}"][y] = {
                "unsecuritised_GBPm": R.r2(uu, 1),
                "securitised_GBPm": R.r2(ss, 1),
                "securitised_share": R.r2(ss / (uu + ss), 5)}
            log(f"  MLAR 1.11 {book:14s} {y}: unsecuritised {uu:,.0f}m, "
                f"securitised {ss:,.0f}m, securitised share "
                f"{ss / (uu + ss):.4f}")
    log("  MLAR 1.5 administered-for-others counts loaded by book")
    return out


# ------------------------------------------------------- positive controls
def _a5_panel(sold_frac=0.55, retained_intensity=0.019, I0=0.050,
              conduct_compression=1.0, base=2009, term=2025,
              sale_start="2015Q1", sale_end="2020Q4", A0=200000.0,
              AN=170000.0, cure=0.30):
    """Both books at identical constant TRUE intensity I0 at every date.

    Between sale_start and sale_end the regulated book sells sold_frac of its
    arrears cases off the reported perimeter, selected as the highest-intensity
    ones, leaving a retained book at retained_intensity. The sold segment's
    intensity is solved from the mixture, which is what makes the construction
    internally consistent: the register states both a 0.090 sold intensity and
    a 0.019 retained intensity with a 2.6-fold measured compression, and those
    three numbers cannot all hold at once. The retained intensity and the
    measured compression are the pair reproduced here.
    conduct_compression > 1 lays a genuine regulated conduct compression on
    top, applied to sold and retained cases alike.
    """
    qs = R.qlabels(2007, term)
    lo = qs.index(sale_start)
    hi = qs.index(sale_end)
    h = (I0 - (1 - sold_frac) * retained_intensity) / sold_frac
    out = {}
    for b in R.BOOKS:
        A, P, N = [], [], []
        prevA = None
        for k, q in enumerate(qs):
            g = 1.0
            if b == "regulated" and conduct_compression > 1.0:
                y = int(q[:4])
                f = min(max((y - base) / (term - base), 0.0), 1.0)
                g = conduct_compression ** f
            if b == "regulated":
                s = 0.0 if k < lo else (sold_frac if k > hi else
                                        sold_frac * (k - lo + 1) / (hi - lo + 1))
                a = (1 - s) * A0
                p = ((sold_frac - s) * h + (1 - sold_frac)
                     * retained_intensity) * A0 / 4.0 / g
            else:
                s, a = 0.0, AN
                p = I0 * AN / 4.0
            # new arrears cases that would hold the stock flat given the cure
            # and possession outflow; the sale then shows up as unexplained
            # exit in the flow identity, which is what step 4 must recover
            n = np.nan if prevA is None else (cure * prevA + p)
            A.append(a)
            P.append(p)
            N.append(n)
            prevA = a
        out[b] = R.synth_frame(qs, A, P, new_cases=N)
    return {sh: out for sh in ("1.4", "1.6", "1.7")}


def run(log):
    out = {"attack": "R2-A5", "seed": R.SEED}
    log("=" * 78)
    log("R2-A5  POSITIVE CONTROLS FIRST")
    log("=" * 78)
    p = _a5_panel()
    out["control_false"] = attack_a5(p, log, "A5 control 1 (claim FALSE: "
                                     "selective portfolio sale off the "
                                     "reported perimeter, no conduct change)")
    p = _a5_panel(conduct_compression=3.0)
    out["control_true"] = attack_a5(p, log, "A5 control 2 (claim TRUE: the "
                                    "same selective sale with a genuine "
                                    "threefold regulated conduct compression "
                                    "laid on top)")
    out["control_false"]["fires"] = (out["control_false"]["verdict"]
                                     == R.OVERTURNED)
    out["control_true"]["fires"] = (out["control_true"]["verdict"]
                                    == R.SURVIVES)
    out["admissible"] = bool(out["control_false"]["fires"])
    log(f"\n  control 1 (claim FALSE) returns {out['control_false']['verdict']}"
        f"  -> {'ADMISSIBLE' if out['admissible'] else 'INADMISSIBLE'}")
    log(f"  control 2 (claim TRUE)  returns {out['control_true']['verdict']} -> "
        f"{'two-sided control passes' if out['control_true']['fires'] else 'two-sided control FAILS'}")

    log("\n" + "=" * 78)
    log("R2-A5  REAL DATA")
    log("=" * 78)
    panels = {sh: R.mlar_panel(sh) for sh in ("1.4", "1.6", "1.7")}
    lending = mlar_lending(log)
    moj = moj_annual(log)
    out["mlar_splits"] = mlar_admin_split(log)
    out["real"] = attack_a5(panels, log, "MLAR real panels 1.4, 1.6, 1.7",
                            moj=moj, lending=lending)
    out["verdict"] = out["real"]["verdict"] if out["admissible"] else \
        "INADMISSIBLE"
    log(f"\nR2-A5 FINAL: {out['verdict']}")
    return out


if __name__ == "__main__":
    lg = R.Tee(R.INTER / "a5_log.txt")
    res = run(lg)
    with open(R.INTER / "a5.json", "w") as f:
        json.dump(res, f, indent=1, default=float)
    lg.close()
