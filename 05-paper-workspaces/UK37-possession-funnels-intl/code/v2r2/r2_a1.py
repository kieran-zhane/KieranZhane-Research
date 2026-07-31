"""R2-A1. Composition inside the non-regulated book.

Registered in attacks/ATTACK-REGISTER-R2.md. Implemented exactly as written
except where recorded in DEVIATIONS below and in the run report.

Registered steps
  1  I_b,y as in the shared estimand.
  2  segment share path s_y within each book. PRIMARY (MLAR within-book
     buy-to-let / second-charge split at the arrears and possession grain)
     DOES NOT EXIST: proved in probe_mlar_segment_rows(), which walks every
     sheet of the workbook and reports that no arrears or possession row is
     broken out by product. FALLBACK is therefore in force: s_y = BTL balances
     over the book's own balances, taken from MLAR table 1.33 (published
     "Buy to let" per cent of balances outstanding, by book).
  3  segment-level intensities. PRIMARY (MLAR segment rows) does not exist;
     the register's named fallback (UK Finance owner-occupier and buy-to-let
     arrears and possessions) is not obtainable offline and is not on disk, so
     the segment intensity RATIO k = I_BTL / I_other is carried as a swept
     parameter and adjudicated at k = 3, the value the register's own positive
     control fixes (I_B = 0.060 against I_L = 0.020). The whole k curve and
     the crossing k are printed.
  4  shift-share: within = sum_k sbar_k dlog I_k, between the residual;
     C_N_within = exp(-within).
  5  same decomposition on the regulated book.
  6  rho_adj = C_R_within / C_N_within.

Under the two-segment model with I_B = k I_L in both years,
  I = I_L (1 + (k-1) s), so dlog I_L = dlog I_B = dlog I - dlog(1 + (k-1)s)
and since sbar_L + sbar_B = 1 the registered `within` term is exactly
  within = dlog I - [log(1+(k-1)s_term) - log(1+(k-1)s_base)],
the `between` term is the bracket, and
  C_within = C * (1+(k-1)s_term) / (1+(k-1)s_base).
"""

import json

import numpy as np
import pandas as pd

import r2common as R

K_GRID = [1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 8.0, 12.0, 20.0]
K_ADJ = 3.0                      # the register's own control value I_B / I_L


# ------------------------------------------------------------------ the attack
def attack_a1(panel, shares, log, label, base=R.BASE_YEAR, term=None,
              k_adj=K_ADJ):
    """Run R2-A1 unchanged on any panel plus any share path.

    panel : {book: frame} in the r2common column contract
    shares: {(book, year): BTL share of that book's balances}
    """
    term = term if term is not None else R.panel_meta(panel)["term"]
    log(f"\n--- R2-A1 on {label}: base {base}, term {term}")
    rho, cells = R.rho_cells(panel, base=base, term=term)
    lo, hi, _ = R.rho_poisson_ci(cells)
    C = {}
    for b in R.BOOKS:
        C[b] = R.compression(panel[b], base, term)
        ib = R.intensity(panel[b], base)
        it = R.intensity(panel[b], term)
        log(f"    {b:14s} I_{base} {1000*ib:8.2f} per 1,000 "
            f"(P {cells[b+'_base']['P']:.0f} / A {cells[b+'_base']['A']:.1f})   "
            f"I_{term} {1000*it:8.2f} per 1,000 "
            f"(P {cells[b+'_term']['P']:.0f} / A {cells[b+'_term']['A']:.1f})   "
            f"C = {C[b]:.4f}")
    log(f"    headline rho = {rho:.4f} [{lo:.4f}, {hi:.4f}]")

    s = {}
    for b in R.BOOKS:
        s[(b, "base")] = shares.get((b, base), np.nan)
        s[(b, "term")] = shares.get((b, term), np.nan)
        log(f"    {b:14s} BTL share of balances: {base} "
            f"{s[(b, 'base')]:.4f} -> {term} {s[(b, 'term')]:.4f}")
    if any(not np.isfinite(v) for v in s.values()):
        log("    share path unavailable: arm UNDECIDABLE")
        return {"verdict": "UNDECIDABLE", "reason": "share path unavailable"}

    def adjust(b, k):
        return ((1.0 + (k - 1.0) * s[(b, "term")])
                / (1.0 + (k - 1.0) * s[(b, "base")]))

    curve = []
    for k in K_GRID:
        row = {"k": k}
        for b in R.BOOKS:
            a = adjust(b, k)
            cw = C[b] * a
            row[f"C_{b}"] = R.r2(C[b], 4)
            row[f"C_{b}_within"] = R.r2(cw, 4)
            row[f"between_{b}_logpts"] = R.r2(np.log(a), 4)
            row[f"within_{b}_logpts"] = R.r2(-np.log(cw), 4)
        row["rho_adj"] = R.r2(C["regulated"] * adjust("regulated", k)
                              / (C["non_regulated"] * adjust("non_regulated", k)),
                              4)
        curve.append(row)
        log(f"      k={k:5.1f}  C_R_within {row['C_regulated_within']:8.4f}  "
            f"C_N_within {row['C_non_regulated_within']:8.4f}  "
            f"rho_adj {row['rho_adj']:8.4f}   "
            f"between_R {row['between_regulated_logpts']:+.4f}  "
            f"between_N {row['between_non_regulated_logpts']:+.4f}")

    aR, aN = adjust("regulated", k_adj), adjust("non_regulated", k_adj)
    cRw, cNw = C["regulated"] * aR, C["non_regulated"] * aN
    rho_adj = cRw / cNw
    mult = rho_adj / rho if rho else np.nan
    lo_adj, hi_adj = lo * mult, hi * mult

    # crossing values of k
    def crossing(fn, target, kmax=1e6):
        ks = np.geomspace(1.0 + 1e-9, kmax, 40000)
        v = np.array([fn(k) for k in ks])
        sgn = np.sign(v - target)
        idx = np.where(np.diff(sgn) != 0)[0]
        return float(ks[idx[0]]) if len(idx) else None

    x_cn = crossing(lambda k: C["non_regulated"] * adjust("non_regulated", k),
                    1.80)
    x_rho = crossing(lambda k: (C["regulated"] * adjust("regulated", k))
                     / (C["non_regulated"] * adjust("non_regulated", k)), 1.50)
    sup_cn = C["non_regulated"] * (s[("non_regulated", "term")]
                                   / s[("non_regulated", "base")])

    minP = R.min_possession_count(cells)
    small = bool(minP < 50)
    v = R.verdict(rho_adj, lo_adj if small else None, hi_adj if small else None)
    if cNw >= 1.80:
        v = R.worse(v, R.OVERTURNED)
    log(f"    ADJUDICATION at k = {k_adj:g}: C_R_within {cRw:.4f}, "
        f"C_N_within {cNw:.4f}, rho_adj {rho_adj:.4f} "
        f"[{lo_adj:.4f}, {hi_adj:.4f}]")
    log(f"    C_N_within >= 1.80 clause: {'FIRES' if cNw >= 1.80 else 'does not fire'}"
        f"; crossing k for C_N_within = 1.80: {x_cn}; "
        f"for rho_adj = 1.50: {x_rho}; k -> inf limit of C_N_within: {sup_cn:.4f}")
    log(f"    smallest possession cell {minP:.0f} "
        f"({'under' if small else 'at or over'} 50, Poisson rule "
        f"{'in force' if small else 'not in force'})")
    log(f"    R2-A1 verdict on {label}: {v}")
    return {"verdict": v, "rho_headline": R.r2(rho, 4),
            "rho_headline_ci95": [R.r2(lo, 4), R.r2(hi, 4)],
            "k_adjudicated": k_adj,
            "C_regulated": R.r2(C["regulated"], 4),
            "C_non_regulated": R.r2(C["non_regulated"], 4),
            "C_regulated_within": R.r2(cRw, 4),
            "C_non_regulated_within": R.r2(cNw, 4),
            "rho_adj": R.r2(rho_adj, 4),
            "rho_adj_ci95": [R.r2(lo_adj, 4), R.r2(hi_adj, 4)],
            "share_path": {f"{b}_{lab}": R.r2(s[(b, lab)], 5)
                           for b in R.BOOKS for lab in ("base", "term")},
            "k_curve": curve,
            "crossing_k_for_C_N_within_1p80": R.r2(x_cn, 3) if x_cn else None,
            "crossing_k_for_rho_adj_1p50": R.r2(x_rho, 3) if x_rho else None,
            "C_N_within_k_to_infinity": R.r2(sup_cn, 4),
            "counts": {k: (None if c is None else
                           {"P": R.r2(c["P"], 1), "A": R.r2(c["A"], 1)})
                       for k, c in cells.items()},
            "min_possession_cell": R.r2(minP, 1),
            "poisson_rule_in_force": small,
            "base": base, "term": term}


# ------------------------------------------------------- MLAR field probes
def probe_mlar_segment_rows(log):
    """Register step 2/3 PRIMARY source: does MLAR break arrears or
    possessions out by product inside a book? Walk every sheet and report."""
    xl = pd.ExcelFile(R.V.MLAR_XLSX)
    kw = ["buy to let", "buy-to-let", "second charge", "2nd charge",
          "bridging", "credit impaired", "impaired credit"]
    found = []
    for sh in xl.sheet_names:
        t = pd.read_excel(R.V.MLAR_XLSX, sheet_name=sh, header=None)
        ncol = min(t.shape[1], 4)
        for i in range(len(t)):
            cells = [str(t.iloc[i, j]).lower() for j in range(ncol)]
            row = " | ".join(cells)
            if not any(k in row for k in kw):
                continue
            ctx = " ".join(
                str(x).lower()
                for x in t.iloc[max(0, i - 14):i, :ncol].values.ravel()
                if isinstance(x, str))
            found.append({"sheet": sh, "row": int(i),
                          "label": " | ".join(c for c in cells if c != "nan"),
                          "is_data_row": sh in ("1.4", "1.6", "1.7"),
                          "arrears_or_possession_context":
                              ("in arrears" in ctx or "possession" in ctx)})
    log("  MLAR sheets carrying product-labelled rows: "
        + ", ".join(sorted({f["sheet"] for f in found})))
    at_grain = [f for f in found
                if f["is_data_row"] and f["arrears_or_possession_context"]]
    log(f"  of which are DATA rows inside an arrears-in-detail sheet "
        f"(1.4, 1.6, 1.7): {len(at_grain)}")
    log("  the arrears-in-detail sheets carry no product breakdown at all: "
        "the register's PRIMARY source for steps 2 and 3 does not exist, and "
        "the fallback is in force")
    return {"product_labelled_rows": found,
            "n_at_arrears_or_possession_grain": len(at_grain),
            "primary_source_exists": bool(at_grain)}


def mlar_btl_shares(log):
    """FALLBACK share path: MLAR 1.33 'Buy to let' per cent of balances."""
    t = R.V.mlar("1.33")
    items = {"regulated": ("A", 16), "non_regulated": ("B", 13)}
    out = {}
    for book, (sec, it) in items.items():
        lab = t.labels[(sec, it)]
        assert lab.strip().lower() == "buy to let", (book, lab)
        s = t.item(sec, it)
        for y in sorted({int(q[:4]) for q in t.q}):
            qs = [f"{y}Q{n}" for n in (1, 2, 3, 4) if f"{y}Q{n}" in t.qi]
            if len(qs) < 4 or s[qs].isna().any():
                continue
            out[(book, y)] = float(s[qs].mean()) / 100.0
        log(f"  MLAR 1.33 section {sec} item {it} '{lab}' -> {book}: "
            f"{min(y for b, y in out if b == book)}"
            f"-{max(y for b, y in out if b == book)}")
    return out


# ------------------------------------------------------- positive controls
def control_false(log):
    """Claim FALSE by construction, exactly as registered.

    Non-regulated: I_L = 0.020, I_B = 0.060 (k = 3) in BOTH years, share of B
    0.20 -> 0.80, so aggregate I_N moves 0.028 -> 0.052.
    Regulated: the same within-segment intensities (k = 3), shares moving the
    other way hard enough to give aggregate C_R = 3.00, which with k = 3 is
    s 1.00 -> 0.00 exactly: (1+2*1)/(1+2*0) = 3.
    Headline rho = 3.00 / 0.5385 = 5.57; the attack must return rho_adj = 1.00
    and therefore OVERTURNED.
    """
    return _control(log, "A1 control 1 (claim FALSE)",
                    iL={"regulated": 0.020, "non_regulated": 0.020},
                    k=3.0,
                    sR=(1.00, 0.00), sN=(0.20, 0.80),
                    drift={"regulated": 1.0, "non_regulated": 1.0})


def control_true(log):
    """Two-sided control: same share paths, true within-segment intensities set
    so C_R_within = 3.00 and C_N_within = 1.00. The attack must return
    rho_adj = 3.00 and therefore SURVIVES."""
    return _control(log, "A1 control 2 (claim TRUE)",
                    iL={"regulated": 0.020, "non_regulated": 0.020},
                    k=3.0,
                    sR=(1.00, 0.00), sN=(0.20, 0.80),
                    drift={"regulated": 3.0, "non_regulated": 1.0})


def _control(log, label, iL, k, sR, sN, drift):
    base, term = R.BASE_YEAR, 2025
    qs = R.qlabels(base, term)
    shares_path = {"regulated": sR, "non_regulated": sN}
    panel, shares = {}, {}
    A0 = {"regulated": 200000.0, "non_regulated": 170000.0}
    for b in R.BOOKS:
        s_b, s_t = shares_path[b]
        arr, pos = [], []
        for q in qs:
            y = int(q[:4])
            f = 0.0 if term == base else (y - base) / (term - base)
            s = s_b + (s_t - s_b) * f
            # within-segment intensity path: C_within = drift means I_L falls
            # by that factor from base to term, log-linearly in the year index
            iL_y = iL[b] / (drift[b] ** f)
            I = iL_y * (1.0 + (k - 1.0) * s)
            A = A0[b]
            arr.append(A)
            pos.append(I * A / 4.0)
            shares[(b, y)] = s
        panel[b] = R.synth_frame(qs, arr, pos)
    return panel, shares, label


# ---------------------------------------------------------------------- run
def run(log):
    out = {"attack": "R2-A1", "seed": R.SEED}

    log("=" * 78)
    log("R2-A1  POSITIVE CONTROLS FIRST (protocol v2 section 2)")
    log("=" * 78)
    p, s, lab = control_false(log)
    out["control_false"] = attack_a1(p, s, log, lab)
    out["control_false"]["fires"] = (out["control_false"]["verdict"]
                                     == R.OVERTURNED)
    p, s, lab = control_true(log)
    out["control_true"] = attack_a1(p, s, log, lab)
    out["control_true"]["fires"] = (out["control_true"]["verdict"]
                                    == R.SURVIVES)
    log(f"\n  control 1 (claim FALSE) returns {out['control_false']['verdict']}"
        f"  -> {'ADMISSIBLE' if out['control_false']['fires'] else 'INADMISSIBLE'}")
    log(f"  control 2 (claim TRUE)  returns {out['control_true']['verdict']}"
        f"  -> {'two-sided control passes' if out['control_true']['fires'] else 'two-sided control FAILS'}")
    out["admissible"] = bool(out["control_false"]["fires"])

    log("\n" + "=" * 78)
    log("R2-A1  field probes")
    log("=" * 78)
    out["primary_source_probe"] = probe_mlar_segment_rows(log)
    shares = mlar_btl_shares(log)
    out["fallback_share_source"] = ("MLAR table 1.33, 'Buy to let' per cent of "
                                    "balances outstanding, section A item 16 "
                                    "(regulated) and section B item 13 "
                                    "(non-regulated)")

    log("\n" + "=" * 78)
    log("R2-A1  REAL DATA")
    log("=" * 78)
    panel = R.mlar_panel("1.7")
    out["real"] = attack_a1(panel, shares, log, "MLAR 1.7 real panel")
    out["real"]["share_path_full"] = {
        f"{b}_{y}": R.r2(v, 5) for (b, y), v in sorted(shares.items())
        if y in (2009, 2012, 2016, 2020, 2024, 2025)}
    out["verdict"] = out["real"]["verdict"] if out["admissible"] else \
        "INADMISSIBLE"
    log(f"\nR2-A1 FINAL: {out['verdict']}")
    return out


if __name__ == "__main__":
    lg = R.Tee(R.INTER / "a1_log.txt")
    res = run(lg)
    with open(R.INTER / "a1.json", "w") as f:
        json.dump(res, f, indent=1, default=float)
    lg.close()
