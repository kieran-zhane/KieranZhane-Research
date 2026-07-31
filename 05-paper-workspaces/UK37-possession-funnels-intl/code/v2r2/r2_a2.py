"""R2-A2. The arrears denominator is balance-based and drifts differently in
the two books.

Registered steps
  1  full published band vector per book and quarter, plus possessions.
     MLAR 1.7 items 21-25 are the bands as a per cent of the number of loans;
     multiplied by item 35 they are counts. The bands ARE published separately
     for the regulated (section A) and non-regulated (section B) books, so the
     primary arm is identified and the "band split only for the total book"
     failure mode named in the register does not arise.
  2  recompute the estimand at three denominator depths: at least 1.5 per cent
     (bands 21-25), at least 5 per cent (23-25), at least 7.5 per cent (24-25).
     Counts printed at every cell.
  3  mix-drift diagnostic D_b = deep share (at least 7.5 per cent among all at
     least 1.5 per cent) at term over base; report log(D_R / D_N).
  4  rate mechanism: quarterly dlog A_b,t on dlog pi_t, book-interacted, book
     fixed effects, Newey-West at four lags. pi_t is MLAR's OWN reported
     average interest rate on the book (table 1.22 item 16, "Overall weighted
     average interest rates / Balances outstanding / All loans"), which the
     panel does carry, so the Bank Rate fallback is not needed; it is reported
     alongside.

Falsification (verbatim): OVERTURNED if rho < 1.50 at ANY of the three depths,
and in particular if rho at the at-least-7.5-per-cent depth is below 1.50.
WEAKENED if the minimum of rho over the three depths lies in [1.50, 2.20).
SURVIVES only if the minimum over the three depths is at least 2.20.
Mandatory abstract caveat, not adjudicating: |log(D_R / D_N)| > 0.22.
"""

import json

import numpy as np
import pandas as pd

import r2common as R

DEPTHS_A2 = [("ge1.5", "depth1.5"), ("ge5", "depth5"), ("ge7.5", "depth7.5")]


def attack_a2(panel, log, label, base=R.BASE_YEAR, term=None, rates=None):
    term = term if term is not None else R.panel_meta(panel)["term"]
    log(f"\n--- R2-A2 on {label}: base {base}, term {term}")
    out = {"base": base, "term": term, "depths": {}}

    # step 2 -----------------------------------------------------------------
    for name, col in DEPTHS_A2:
        rho, cells = R.rho_cells(panel, base=base, term=term, depth=col)
        lo, hi, _ = R.rho_poisson_ci(cells)
        cr = R.compression(panel["regulated"], base, term, depth=col)
        cn = R.compression(panel["non_regulated"], base, term, depth=col)
        minP = R.min_possession_count(cells)
        small = bool(np.isfinite(minP) and minP < 50)
        out["depths"][name] = {
            "denominator": col, "C_regulated": R.r2(cr, 4),
            "C_non_regulated": R.r2(cn, 4), "rho": R.r2(rho, 4),
            "rho_ci95": [R.r2(lo, 4), R.r2(hi, 4)],
            "min_possession_cell": R.r2(minP, 1),
            "poisson_rule_in_force": small,
            "counts": {k: (None if c is None else
                           {"P": R.r2(c["P"], 1), "A": R.r2(c["A"], 1),
                            "per_1000": R.r2(1000 * c["P"] / c["A"], 2)})
                       for k, c in cells.items()}}
        log(f"    depth {name:6s} ({col:9s})  C_R {cr:7.4f}  C_N {cn:7.4f}  "
            f"rho {rho:7.4f} [{lo:6.4f}, {hi:6.4f}]")
        for k, c in cells.items():
            if c is not None:
                log(f"        {k:22s} P {c['P']:9.1f}  A {c['A']:11.1f}  "
                    f"{1000 * c['P'] / c['A']:9.2f} per 1,000")

    rhos = {n: out["depths"][n]["rho"] for n, _ in DEPTHS_A2}
    finite = {n: v for n, v in rhos.items() if v is not None}
    if len(finite) < 3:
        log("    one or more depths undecidable")
    mn_name = min(finite, key=lambda n: finite[n]) if finite else None
    mn = finite[mn_name] if finite else np.nan
    out["rho_by_depth"] = rhos
    out["min_rho_over_depths"] = R.r2(mn, 4)
    out["min_rho_depth"] = mn_name

    # step 3 -----------------------------------------------------------------
    D = {}
    for b in R.BOOKS:
        d = panel[b]
        sh = {}
        for yr in (base, term):
            deep = R.book_year(d, yr, depth="depth7.5")
            all15 = R.book_year(d, yr, depth="depth1.5")
            sh[yr] = (deep["A"] / all15["A"]) if deep and all15 else np.nan
        D[b] = sh[term] / sh[base]
        out[f"deep_share_{b}"] = {str(base): R.r2(sh[base], 5),
                                  str(term): R.r2(sh[term], 5),
                                  "D": R.r2(D[b], 4)}
        log(f"    deep share (>=7.5% among >=1.5%) {b:14s} "
            f"{sh[base]:.4f} -> {sh[term]:.4f}   D = {D[b]:.4f}")
    logD = np.log(D["regulated"] / D["non_regulated"])
    out["log_D_ratio"] = R.r2(logD, 4)
    out["mix_drift_caveat_triggered"] = bool(abs(logD) > 0.22)
    log(f"    log(D_R / D_N) = {logD:+.4f}; mandatory abstract caveat "
        f"{'TRIGGERED' if abs(logD) > 0.22 else 'not triggered'} "
        f"(threshold 0.22)")

    # step 4 -----------------------------------------------------------------
    out["rate_mechanism"] = rate_mechanism(panel, log, rates)

    # verdict ----------------------------------------------------------------
    v = R.SURVIVES if mn >= 2.20 else (R.WEAKENED if mn >= 1.50
                                       else R.OVERTURNED)
    for n, _ in DEPTHS_A2:
        r = out["depths"][n]
        if r["rho"] is not None and r["rho"] < 1.50:
            v = R.OVERTURNED
        if r["poisson_rule_in_force"] and r["rho"] is not None:
            v = R.worse(v, R.verdict(r["rho"], r["rho_ci95"][0],
                                     r["rho_ci95"][1]))
    out["verdict"] = v
    log(f"    minimum rho over the three depths: {mn:.4f} at {mn_name}")
    log(f"    R2-A2 verdict on {label}: {v}")
    return out


def rate_mechanism(panel, log, rates):
    """dlog A_b,t = a_b + (beta + delta*1[non-regulated]) dlog pi_t + e."""
    if rates is None:
        log("    rate mechanism: no rate series supplied, arm skipped")
        return {"status": "not run"}
    rows = []
    for b in R.BOOKS:
        d = panel[b]
        pi = rates[b].reindex(d.index)
        A = d["arrears5"]
        dA = np.log(A).diff()
        dpi = np.log(pi).diff()
        m = dA.notna() & dpi.notna() & np.isfinite(dA) & np.isfinite(dpi)
        for q in d.index[m]:
            rows.append({"book": b, "q": q, "dA": float(dA[q]),
                         "dpi": float(dpi[q])})
    df = pd.DataFrame(rows)
    if len(df) < 20:
        log("    rate mechanism: too few usable quarters, UNDECIDABLE")
        return {"status": "UNDECIDABLE", "n": len(df)}
    df = df.sort_values(["q", "book"]).reset_index(drop=True)
    nonreg = (df["book"] == "non_regulated").astype(float).values
    X = np.column_stack([1.0 - nonreg, nonreg, df["dpi"].values,
                         df["dpi"].values * nonreg])
    beta, se, e = R.hac_se(X, df["dA"].values, lags=4)
    lo, hi = beta[3] - 1.96 * se[3], beta[3] + 1.96 * se[3]
    log(f"    rate mechanism: dlog A on dlog pi, book fixed effects, "
        f"Newey-West(4), n = {len(df)}")
    log(f"      regulated slope   {beta[2]:+.4f} (se {se[2]:.4f})")
    log(f"      interaction       {beta[3]:+.4f} (se {se[3]:.4f})  "
        f"95% [{lo:+.4f}, {hi:+.4f}]  "
        f"{'excludes' if lo > 0 or hi < 0 else 'includes'} zero")
    return {"status": "run", "n_obs": int(len(df)),
            "slope_regulated": R.r2(beta[2], 4),
            "se_regulated": R.r2(se[2], 4),
            "interaction_non_regulated": R.r2(beta[3], 4),
            "se_interaction": R.r2(se[3], 4),
            "interaction_ci95": [R.r2(lo, 4), R.r2(hi, 4)],
            "interaction_excludes_zero": bool(lo > 0 or hi < 0)}


# ------------------------------------------------------- positive controls
def _band_panel(deep_share_base, deep_share_term, deep_intensity_base,
                deep_intensity_term, A_deep=40000.0, base=R.BASE_YEAR,
                term=2025):
    """Book whose deep (>=7.5%) case count is fixed and whose band mix drifts.

    Possessions are generated ONLY from the deep cases at the stated deep
    intensity, so the truth is a deep-severity intensity and the headline
    (>=1.5%) rate is a mechanical function of the deep share.
    The >=5% count is held at a fixed multiple of the deep count so that the
    middle depth carries the same truth as the deepest one.
    """
    qs = R.qlabels(base, term)
    arr, pos, bands = [], [], []
    for q in qs:
        y = int(q[:4])
        f = 0.0 if term == base else (y - base) / (term - base)
        share = deep_share_base + (deep_share_term - deep_share_base) * f
        inten = deep_intensity_base * (deep_intensity_term
                                       / deep_intensity_base) ** f
        deep = A_deep
        total = deep / share
        mid = 1.5 * deep                       # the >=5% band = 1.5 x deep
        shallow = total - mid
        b24, b25 = 0.5 * deep, 0.5 * deep
        b23 = mid - deep
        b21 = 0.6 * shallow
        b22 = shallow - b21
        bands.append([b21, b22, b23, b24, b25])
        arr.append(total)
        pos.append(inten * deep / 4.0)
    return R.synth_frame(qs, arr, pos, bands=np.array(bands))


def control_false(log):
    """Claim FALSE by construction, exactly as registered: both books carry the
    same constant true deep intensity 0.050 in base and term; only the band
    distributions drift. Regulated deep share 0.40 -> 0.1333, non-regulated
    flat at 0.40. Headline (>=1.5%) then gives C_R = 3.00, C_N = 1.00,
    rho = 3.00; the >=7.5% computation gives 1.00 both sides."""
    return {"regulated": _band_panel(0.40, 0.40 / 3.0, 0.050, 0.050),
            "non_regulated": _band_panel(0.40, 0.40, 0.050, 0.050)}, \
        "A2 control 1 (claim FALSE)"


def control_true(log):
    """Two-sided control: the same band drift, with the regulated book's true
    deep intensity genuinely falling threefold. The attack must return rho at
    depth = 3.00, therefore SURVIVES."""
    return {"regulated": _band_panel(0.40, 0.40 / 3.0, 0.050, 0.050 / 3.0),
            "non_regulated": _band_panel(0.40, 0.40, 0.050, 0.050)}, \
        "A2 control 2 (claim TRUE)"


# -------------------------------------------------------------- rate series
def mlar_book_rates(log):
    """MLAR 1.22 item 16: weighted average interest rate on balances, all
    loans, by book. The register's primary pi_t."""
    t = R.V.MLARSheet("1.22", expect={13: "all loans", 16: "all loans"})
    out = {}
    for book, sec in R.SECTION.items():
        lab = t.labels[(sec, 16)]
        out[book] = t.item(sec, 16)
        log(f"  MLAR 1.22 section {sec} item 16 '{lab}' -> {book}: "
            f"{float(out[book].dropna().iloc[0]):.2f} to "
            f"{float(out[book].dropna().iloc[-1]):.2f} per cent")
    return out


def bank_rate_fallback(log):
    p = R.V.UK16 / "data" / "raw" / "boe" / "IUMABEDR.csv"
    s = pd.read_csv(p)
    s["d"] = pd.to_datetime(s["DATE"], format="%d %b %Y")
    s["q"] = s["d"].dt.to_period("Q").astype(str).str.replace("Q", "Q")
    q = s.groupby("q")["IUMABEDR"].mean() + 1.0
    log(f"  Bank Rate fallback (IUMABEDR + 1pp): {len(q)} quarters")
    return q


def run(log):
    out = {"attack": "R2-A2", "seed": R.SEED}
    log("=" * 78)
    log("R2-A2  POSITIVE CONTROLS FIRST")
    log("=" * 78)
    p, lab = control_false(log)
    out["control_false"] = attack_a2(p, log, lab)
    out["control_false"]["fires"] = (out["control_false"]["verdict"]
                                     == R.OVERTURNED)
    p, lab = control_true(log)
    out["control_true"] = attack_a2(p, log, lab)
    out["control_true"]["fires"] = (out["control_true"]["verdict"]
                                    == R.SURVIVES)
    log(f"\n  control 1 (claim FALSE) returns {out['control_false']['verdict']}"
        f"  -> {'ADMISSIBLE' if out['control_false']['fires'] else 'INADMISSIBLE'}")
    log(f"  control 2 (claim TRUE)  returns {out['control_true']['verdict']}"
        f"  -> {'two-sided control passes' if out['control_true']['fires'] else 'two-sided control FAILS'}")
    out["admissible"] = bool(out["control_false"]["fires"])

    log("\n" + "=" * 78)
    log("R2-A2  REAL DATA")
    log("=" * 78)
    panel = R.mlar_panel("1.7")
    rates = mlar_book_rates(log)
    br = bank_rate_fallback(log)
    out["rate_source"] = ("MLAR table 1.22 item 16, weighted average interest "
                          "rate on balances outstanding, all loans, by book")
    out["real"] = attack_a2(panel, log, "MLAR 1.7 real panel", rates=rates)
    out["real_bank_rate_fallback"] = rate_mechanism(
        panel, log, {b: br for b in R.BOOKS})
    out["verdict"] = out["real"]["verdict"] if out["admissible"] else \
        "INADMISSIBLE"
    log(f"\nR2-A2 FINAL: {out['verdict']}")
    return out


if __name__ == "__main__":
    lg = R.Tee(R.INTER / "a2_log.txt")
    res = run(lg)
    with open(R.INTER / "a2.json", "w") as f:
        json.dump(res, f, indent=1, default=float)
    lg.close()
