"""Attacks M1 to M12 of attacks/ATTACK-REGISTER-MEASUREMENT.md.

Every attack is one function of a CASE. The real application and both controls
are three cases fed to the same function with no parameter changed.
"""

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import meascore as M                                             # noqa: E402
import panels as P                                               # noqa: E402
import syn as S                                                  # noqa: E402

OVER, WEAK, SURV = "OVERTURNED", "WEAKENED", "SURVIVES"


def res(v, **d):
    d["verdict"] = v
    return d


# =============================================================== independent
_FOOT = re.compile(r"[^0-9.\-]+$")
_LEAD = re.compile(r"^[^0-9.\-]+")
_SEC = re.compile(r"^\s*([ABC])\s*$")
_IND = {}


def read_sheet_independent(path, sheet):
    """A second, independently written reader for a published arrears sheet.

    Deliberately shares no code with the headline loader: it finds the year
    and quarter header rows by scanning, and the sub-table sections and item
    rows by scanning column 0.
    """
    key = (str(path), sheet)
    if key in _IND:
        return _IND[key]
    t = pd.read_excel(path, sheet_name=sheet, header=None)
    yr_row = None
    for i in range(min(30, len(t))):
        vals = pd.to_numeric(t.iloc[i], errors="coerce")
        if ((vals >= 1990) & (vals <= 2100)).sum() >= 3:
            yr_row = i
            break
    if yr_row is None:
        raise RuntimeError(f"{sheet}: no year header row")
    q_row = yr_row + 1
    years = pd.to_numeric(t.iloc[yr_row], errors="coerce").ffill()
    cols, labs = [], []
    for j in range(t.shape[1]):
        v = t.iloc[q_row, j]
        if isinstance(v, str) and re.match(r"^Q[1-4]$", v.strip()):
            y = years.iloc[j]
            if pd.notna(y):
                cols.append(j)
                labs.append(f"{int(y)}{v.strip()}")
    out, section = {}, None
    for i in range(q_row + 1, len(t)):
        v0 = t.iloc[i, 0]
        if isinstance(v0, str) and _SEC.match(v0):
            section = _SEC.match(v0).group(1)
            continue
        if section is None:
            continue
        try:
            item = int(float(str(v0)))
        except (TypeError, ValueError):
            continue
        if not 1 <= item <= 36 or (section, item) in out:
            continue
        vals = np.full(len(cols), np.nan)
        for kk, c in enumerate(cols):
            x = t.iloc[i, c]
            if isinstance(x, str):
                s = _LEAD.sub("", x.strip().replace(",", ""))
                s = _FOOT.sub("", s)
                n = pd.to_numeric(s, errors="coerce")
                if pd.notna(n):
                    vals[kk] = float(n)
            else:
                n = pd.to_numeric(x, errors="coerce")
                if pd.notna(n):
                    vals[kk] = float(n)
        out[(section, item)] = pd.Series(vals, index=labs)
    _IND[key] = out
    return out


def indep_panel(sheet, first_year=2009):
    d = read_sheet_independent(P.UK16RAW / "mlar-statistics-detailed-long-run.xlsx",
                               sheet)
    out = {}
    for book, sec in (("regulated", "A"), ("non_regulated", "B")):
        idx = [q for q in d[(sec, 29)].index if int(q[:4]) >= first_year]
        f = pd.DataFrame(index=pd.Index(idx, name="quarter"))
        f["num"] = d[(sec, 29)].reindex(idx).astype(float)
        f["den"] = d[(sec, 5)].reindex(idx).astype(float)
        out[book] = f
    return out


def rho_conv(panel, y0, y1, stock_conv, num_conv):
    """rho under one published-convention cell."""
    bl = M.books_of(panel)
    cells = {}
    for b in bl:
        for y in (y0, y1):
            v = M.book_year(panel[b], y, stock_conv)
            if v is None:
                return np.nan, None
            P_ = v["P"]
            if num_conv == "Q4x4":
                q4 = panel[b].loc[f"{y}Q4", "num"]
                if not np.isfinite(q4):
                    return np.nan, None
                P_ = 4.0 * float(q4)
            cells[f"{b}|{y}"] = {"P": P_, "A": v["A"]}
    return M.rho_of(cells, bl, y0, y1), cells


# ================================================================== M1
def m1(case):
    got = {}
    for lab, pan in case["sheets"].items():
        for sc in ("mean4Q", "Q4"):
            for nc in ("sum4Q", "Q4x4"):
                r, _ = rho_conv(pan, case["y0"], case["y1"], sc, nc)
                got[f"{lab}|{sc}|{nc}"] = M.rnd(r, 6)
    reg = f"{case['registered_sheet']}|mean4Q|sum4Q"
    rec = got[reg]
    asserted = case["asserted_rho"]
    rel = abs(rec - asserted) / asserted if rec and asserted else np.inf
    vals = [v for v in got.values() if v is not None and np.isfinite(v)]
    med = float(np.median(vals)) if vals else np.nan
    below = [k for k, v in got.items()
             if v is not None and np.isfinite(v) and v < 2.20]
    v = SURV
    if rel > 0.005 or med < 2.20:
        v = OVER
    elif below:
        v = WEAK
    return res(v, recomputed_registered_convention=rec, asserted=asserted,
               relative_difference=M.rnd(rel, 8), convention_cells=got,
               median_over_conventions=M.rnd(med, 6),
               cells_below_2p20=below, n_convention_cells=len(got))


# ================================================================== M2
def m2(case):
    c = M.cells_for(case["panel"], case["years"], "mean4Q")
    rec_P = {k: M.rnd(v["P"], 3) for k, v in c.items()}
    rec_A = {k: M.rnd(v["A"], 3) for k, v in c.items()}
    aP, aA = case["asserted_P"], case["asserted_A"]
    worst = 0.0
    for k in rec_P:
        for rec, ass in ((rec_P, aP), (rec_A, aA)):
            if k in ass and ass[k]:
                worst = max(worst, abs(rec[k] - ass[k]) / abs(ass[k]))
    mnP, mnA = min(rec_P.values()), min(rec_A.values())
    v = SURV
    if worst > 0.005 or mnP < 1000:
        v = OVER
    elif mnP / 25.0 < 40:
        v = WEAK
    return res(v, cell_P=rec_P, cell_A=rec_A, min_P=mnP, min_A=mnA,
               max_relative_difference=M.rnd(worst, 8),
               min_P_over_event_floor=M.rnd(mnP / 25.0, 4),
               min_A_over_denominator_floor=M.rnd(mnA / 500.0, 4))


# ================================================================== M3
def m3(case):
    pan = case["panel"]
    bl = M.books_of(pan)
    out = {}
    for nm, (a, b) in case["pairs"].items():
        c = M.cells_for(pan, sorted({a, b}), "mean4Q")
        out[nm] = M.rnd(M.rho_of(c, bl, a, b), 6)
    rho_pre, rho_post = out["pre_primary"], out["post_primary"]
    rho_full = out["full"]
    r_prim = max(rho_pre, rho_post) / rho_full
    r_alt = {}
    for nm in ("pre_fallback", "post_alt"):
        if out.get(nm):
            other = rho_post if nm == "pre_fallback" else rho_pre
            r_alt[nm] = M.rnd(max(out[nm], other) / rho_full, 6)
    dp = abs(rho_pre - case["asserted_pre"]) / case["asserted_pre"]
    dq = abs(rho_post - case["asserted_post"]) / case["asserted_post"]
    v = SURV
    if dp > 0.005 or dq > 0.005 or r_prim >= 0.5:
        v = OVER
    elif any(x >= 0.5 for x in r_alt.values()):
        v = WEAK
    return res(v, rho=out, r_primary=M.rnd(r_prim, 6), r_alternatives=r_alt,
               rel_diff_pre=M.rnd(dp, 8), rel_diff_post=M.rnd(dq, 8))


# ================================================================== M4
def tiling_residual(panel, pre, post, term, conv_seg, conv_full,
                    perturb=None):
    bl = M.books_of(panel)
    pan_full = panel
    if perturb is not None:
        pan_full = {b: panel[b].copy() for b in bl}
        book, year, mult = perturb
        for n in (1, 2, 3, 4):
            q = f"{year}Q{n}"
            if q in pan_full[book].index:
                pan_full[book].loc[q, "den"] *= mult
    cs = M.cells_for(panel, [pre[0], pre[1], post[0], post[1]], conv_seg)
    cf = M.cells_for(pan_full, [pre[0], post[1]], conv_full)
    rp = M.rho_of(cs, bl, pre[0], pre[1])
    rb = M.rho_of(cs, bl, pre[1], post[0])
    rq = M.rho_of(cs, bl, post[0], post[1])
    rf = M.rho_of(cf, bl, pre[0], post[1])
    return abs(np.log(rf) - (np.log(rp) + np.log(rb) + np.log(rq)))


def m4(case):
    pan, pre, post, term = case["panel"], case["pre"], case["post"], case["T"]
    out = {}
    if case["run_fixity"]:
        out["held_fixed"] = M.rnd(tiling_residual(pan, pre, post, term,
                                                  "mean4Q", "mean4Q"), 15)
    for nm in case["non_fixity"]:
        if nm == "mixed_convention":
            out[nm] = M.rnd(tiling_residual(pan, pre, post, term,
                                            "mean4Q", "Q4"), 15)
        elif nm == "interior_cell_perturbation":
            out[nm] = M.rnd(tiling_residual(
                pan, pre, post, term, "mean4Q", "mean4Q",
                perturb=(M.books_of(pan)[0], pre[1], 1.02)), 15)
    undetected = [nm for nm in case["non_fixity"]
                  if out.get(nm) is not None and out[nm] <= M.TILING_TOLERANCE]
    void = (case["run_fixity"]
            and out.get("held_fixed", 0.0) > M.TILING_TOLERANCE)
    v = OVER if (undetected or void) else SURV
    return res(v, residuals=out, undetected_non_fixity=undetected,
               held_fixed_run_void=bool(void),
               tolerance=M.TILING_TOLERANCE)


# ================================================================== M5
QPAT = [re.compile(r"(20\d\d)\s*Q\s*([1-4])", re.I),
        re.compile(r"Q\s*([1-4])\s*(20\d\d)", re.I)]
MONTHS = {m: i + 1 for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"])}
MON3 = {m[:3]: i + 1 for i, m in enumerate(MONTHS)}


def quarters_in(text):
    qs = set()
    for m in QPAT[0].finditer(text):
        qs.add(f"{m.group(1)}Q{m.group(2)}")
    for m in QPAT[1].finditer(text):
        qs.add(f"{m.group(2)}Q{m.group(1)}")
    for mn, num in list(MONTHS.items()) + list(MON3.items()):
        for m in re.finditer(rf"\b{mn}\w*\s+(20\d\d)", text, re.I):
            qs.add(f"{m.group(1)}Q{(num - 1)//3 + 1}")
    return sorted(qs)


def m5(case):
    hits = []
    for row in case["notes_rows"]:
        qs = quarters_in(row["text"])
        if qs:
            hits.append({"row": row["row"], "quarters": qs,
                         "text": row["text"][:200]})
    tok_rows = [h for h in hits
                if re.search(r"2nd charge|second charge", h["text"], re.I)
                and re.search(r"regulated", h["text"], re.I)
                and case["asserted_quarter"] in h["quarters"]]
    ev = case["convention_evidence"]
    established = bool(ev.get("established"))
    lo, hi = ev["interval_for_asserted_quarter"]
    stat = pd.Timestamp(case["statutory_date"])
    inside = bool(pd.Timestamp(lo) <= stat <= pd.Timestamp(hi))
    v = SURV
    if inside or not tok_rows:
        v = OVER
    elif not established:
        v = WEAK
    return res(v, notes_rows_with_a_quarter=hits,
               rows_carrying_both_tokens=tok_rows,
               convention_established_mechanically=established,
               convention_evidence=ev,
               asserted_quarter=case["asserted_quarter"],
               statutory_date=case["statutory_date"],
               statutory_date_inside_asserted_quarter=inside)


# ================================================================== M6
RECLASS_TOK = ["reclassif", "moved from", "moved to", "included in",
               "transferred"]


def enumerate_notes(cells, family):
    """cells: list of dicts with sheet, row, text."""
    out = []
    for c in cells:
        t = c["text"]
        qs = set()
        if family in ("F1", "union"):
            for m in QPAT[0].finditer(t):
                qs.add(f"{m.group(1)}Q{m.group(2)}")
        if family in ("F2", "union"):
            for m in QPAT[1].finditer(t):
                qs.add(f"{m.group(2)}Q{m.group(1)}")
        if family in ("F3", "union"):
            for mn, num in list(MONTHS.items()) + list(MON3.items()):
                for m in re.finditer(rf"\b{mn}\w*\s+(20\d\d)", t, re.I):
                    qs.add(f"{m.group(1)}Q{(num - 1)//3 + 1}")
        if qs:
            out.append({"sheet": c["sheet"], "row": c["row"],
                        "quarters": sorted(qs), "text": t[:300]})
    seen, ded = set(), []
    for h in out:
        k = (h["text"][:120], tuple(h["quarters"]))
        if k in seen:
            continue
        seen.add(k)
        ded.append(h)
    return ded


def m6(case):
    counts, sets = {}, {}
    for fam in ("F1", "F2", "F3", "union"):
        e = enumerate_notes(case["cells"], fam)
        counts[fam] = len(e)
        sets[fam] = e
    union = sets["union"]
    reclass = sum(1 for c in case["cells"]
                  if any(t in c["text"].lower() for t in RECLASS_TOK))
    material = [h for h in union
                if h["sheet"] in case["headline_sheets"]
                or any(int(q[:4]) in case["endpoint_years"]
                       for q in h["quarters"])]
    mat2 = [h for h in union
            if h["sheet"] in case["headline_sheets"]
            and any(int(q[:4]) in case["endpoint_years"]
                    for q in h["quarters"])]
    n = counts["union"]
    v = SURV
    if abs(n - 9) >= 3 or len(mat2) != 2:
        v = OVER
    elif abs(n - 9) in (1, 2):
        v = WEAK
    return res(v, counts_by_family=counts, union_entries=union,
               reclassification_token_rows=reclass,
               material_landing=mat2, material_landing_broad=len(material),
               union_count=n)


# ================================================================== M7
def m7(case):
    note = case["note"]
    t = note["text"].lower()
    names_arrears = bool(re.search(r"arrears case|accounts in arrears|arrears",
                                   t))
    names_new_poss = bool(re.search(r"new possession|possessions in the quarter"
                                    r"|reclassified as possession", t))
    names_stock = bool(re.search(r"stock|at end of quarter|in possession at"
                                 r"|balances outstanding", t))
    stock_only = bool(not names_arrears and not names_new_poss)
    bl = M.books_of(case["panel"])
    c_a = M.cells_for(case["panel"], [case["base"], case["T"]], "mean4Q")
    c_b = M.cells_for(case["panel"], [case["base"], case["T_alt"]], "mean4Q")
    rf_a = M.rho_of(c_a, bl, case["base"], case["T"])
    rf_b = M.rho_of(c_b, bl, case["base"], case["T_alt"])
    c_p = M.cells_for(case["panel"], [case["post_base"], case["T"]], "mean4Q")
    c_q = M.cells_for(case["panel"], [case["post_base"], case["T_alt"]],
                      "mean4Q")
    rp_a = M.rho_of(c_p, bl, case["post_base"], case["T"])
    rp_b = M.rho_of(c_q, bl, case["post_base"], case["T_alt"])
    move_full = abs(rf_b - rf_a) / rf_a
    move_post = abs(rp_b - rp_a) / rp_a
    v = SURV
    if stock_only or move_full < 0.02:
        v = OVER
    elif names_arrears and not names_new_poss:
        v = WEAK
    return res(v, note_quarter=note.get("quarter"), note_text=note["text"][:300],
               names_arrears_input=names_arrears,
               names_new_possessions_input=names_new_poss,
               names_possession_stock=names_stock,
               names_neither_estimand_input=stock_only,
               rho_full_with_T=M.rnd(rf_a), rho_full_with_T_alt=M.rnd(rf_b),
               rho_full_relative_move=M.rnd(move_full, 6),
               rho_post_with_T=M.rnd(rp_a), rho_post_with_T_alt=M.rnd(rp_b),
               rho_post_relative_move=M.rnd(move_post, 6))


# ================================================================== M8
def m8(case):
    pan = case["panel"]
    bsets = case["breaksets"]
    prov = case.get("breakset_provenance", {})
    out = {}
    for bname, bs in bsets.items():
        for date in case["dates"]:
            if date not in bs:
                bs2 = sorted(set(list(bs) + [date]), key=M.qidx)
            else:
                bs2 = list(bs)
            plain = M.level_shift(pan, bs2, date)
            corr = M.level_shift(pan, bs2, date, corr_correct=True)
            out[f"{bname}|{date}"] = {
                "breaks": bs2,
                "breakset_provenance": prov.get(bname),
                "difference": plain.get("difference"),
                "se_registered": plain.get("difference_se"),
                "se_registered_formula": plain.get("difference_se_formula"),
                "ci95_registered": plain.get("difference_ci95"),
                "se_hac_differenced": plain.get(
                    "difference_se_hac_differenced"),
                "ci95_hac_differenced": plain.get(
                    "difference_ci95_hac_differenced"),
                "residual_correlation": plain.get("residual_correlation"),
                "difference_corr": corr.get("difference"),
                "se_corr": corr.get("difference_se"),
                "ci95_corr": corr.get("difference_ci95")}
    d1, d2 = case["dates"]
    b2 = case["registered_breakset"]
    c1 = out[f"{b2}|{d1}"]["ci95_corr"]
    c2 = out[f"{b2}|{d2}"]["ci95_corr"]
    both_include_zero = (c1[0] < 0 < c1[1]) and (c2[0] < 0 < c2[1])
    small_all = {}
    for bname in bsets:
        small_all[bname] = all(
            abs(out[f"{bname}|{d}"]["difference"]) < M.LEVEL_SHIFT_TRIGGER
            for d in case["dates"])
    any_breakset_small = any(small_all.values())
    one_include = ((c1[0] < 0 < c1[1]) != (c2[0] < 0 < c2[1]))
    one_small = sum(small_all.values()) == 1
    v = SURV
    if both_include_zero or any_breakset_small:
        v = OVER
    elif one_include or one_small:
        v = WEAK
    return res(v, estimates=out,
               breakset_provenance=prov,
               breakset_members={k: list(vv) for k, vv in bsets.items()},
               m6_quarters_inside_span=case.get("m6_quarters_inside_span", []),
               corrected_interval_includes_zero_at_both=bool(both_include_zero),
               small_under_breakset=small_all,
               any_breakset_all_below_trigger=bool(any_breakset_small),
               standard_errors_reported=("se_registered is sqrt(se_R^2 + "
                                         "se_N^2), the register's section 2.3 "
                                         "quantity and the primary one; "
                                         "se_hac_differenced is the HAC error "
                                         "of the differenced regression; "
                                         "se_corr is the M8 correlation "
                                         "correction the falsification "
                                         "conditions read"))


# ================================================================== M9
def m9(case):
    pan = case["panel"]
    out = {}
    for date in case["dates"]:
        bs = sorted(set(list(case["breakset"]) + [date]), key=M.qidx)
        r = M.level_shift(pan, bs, date)
        se = r["difference_se"]
        se_h = r["difference_se_hac_differenced"]
        mds = 2.802 * se
        d = abs(r["difference"])
        lo_abs = max(0.0, d - 1.96 * se)
        hi_abs = d + 1.96 * se
        out[date] = {"difference": r["difference"],
                     "se_registered": se,
                     "se_registered_formula": r["difference_se_formula"],
                     "se_hac_differenced": se_h,
                     "ci95_registered": r["difference_ci95"],
                     "ci95_hac_differenced": r["difference_ci95_hac_differenced"],
                     "MDS80": M.rnd(mds, 6),
                     "MDS80_hac_differenced": M.rnd(2.802 * se_h, 6),
                     "abs_ci95": [M.rnd(lo_abs, 6), M.rnd(hi_abs, 6)],
                     "abs_interval_contains_trigger":
                         bool(lo_abs <= M.LEVEL_SHIFT_TRIGGER <= hi_abs),
                     "fires": r["fires"],
                     "fires_hac_differenced": r["fires_hac_differenced"]}
    v = SURV
    if any(o["MDS80"] > M.LEVEL_SHIFT_TRIGGER for o in out.values()):
        v = OVER
    elif any(o["abs_interval_contains_trigger"] for o in out.values()):
        v = WEAK
    return res(v, per_date=out, trigger=M.LEVEL_SHIFT_TRIGGER,
               MDS80_computed_on=("se_registered = sqrt(se_R^2 + se_N^2), "
                                  "register section 2.3; the HAC error of the "
                                  "differenced regression is printed beside "
                                  "it as se_hac_differenced"))


# ================================================================== M10
def m10(case):
    pan = case["panel"]
    bl = M.books_of(pan)
    cells = {}
    for q in case["dates"]:
        for conv in ("stock", "mean4Q_stock"):
            idx = list(pan[bl[0]].index)
            if q not in idx:
                continue
            i = idx.index(q)
            if i < 4:
                continue
            prev4 = idx[i - 4:i]
            prev1 = idx[i - 1:i]
            for base_name, prev in (("mean_prev_4Q", prev4),
                                    ("prev_Q", prev1)):
                rec = {}
                for b in bl:
                    v = float(pan[b].loc[q, "den"])
                    if conv == "mean4Q_stock":
                        v = float(pan[b].loc[idx[max(0, i - 3):i + 1],
                                             "den"].mean())
                    m_ = float(pan[b].loc[prev, "den"].mean())
                    rec[b] = {"level": M.rnd(v, 3), "baseline": M.rnd(m_, 3),
                              "change": M.rnd(v - m_, 3),
                              "pct": M.rnd(100.0 * (v - m_) / m_, 4)
                              if m_ else None,
                              "share_of_level": M.rnd((v - m_) / v, 6)
                              if v else None}
                cells[f"{q}|{conv}|{base_name}"] = rec
    reg = f"{case['registered_date']}|stock|mean_prev_4Q"
    gain = cells[reg][bl[0]]["change"]
    rel = abs(gain - case["asserted_gain"]) / abs(case["asserted_gain"])
    doc = f"{case['documented_date']}|stock|mean_prev_4Q"
    gain_doc = cells[doc][bl[0]]["change"] if doc in cells else None
    largest = max(
        [k for k in cells if k.endswith("|stock|mean_prev_4Q")],
        key=lambda k: abs(cells[k][bl[0]]["change"]))
    opposite = (np.sign(cells[largest][bl[0]]["change"])
                != np.sign(cells[largest][bl[1]]["change"]))
    shares = [c[bl[0]]["share_of_level"] for c in cells.values()
              if c[bl[0]]["share_of_level"] is not None]
    outside = [s for s in shares if not (0.10 <= s <= 0.18)]
    v = SURV
    if rel > 0.01 or (gain_doc is not None and gain_doc < 5000) \
            or not opposite:
        v = OVER
    elif outside:
        v = WEAK
    return res(v, cells=cells, registered_cell=reg,
               registered_gain=gain, asserted_gain=case["asserted_gain"],
               relative_difference=M.rnd(rel, 8),
               gain_at_documented_date=gain_doc,
               largest_cell=largest, opposite_signs_at_largest=bool(opposite),
               implied_shares=[M.rnd(s, 6) for s in shares],
               shares_outside_10_to_18=[M.rnd(s, 6) for s in outside])


# ================================================================== M11
def m11(case):
    pan = case["panel"]
    bl = M.books_of(pan)
    pre_end, post_base = case["bridge"]
    c = M.cells_for(pan, [pre_end, post_base], "mean4Q")
    rb = M.rho_of(c, bl, pre_end, post_base)
    bridge_qs = [q for q in M.qlabels(pre_end, post_base - 1)
                 if q in M.common_quarters(pan)]
    span_qs = M.common_quarters(pan)
    phis = {"registered": case["phi_registered"]}
    cell = M.phi_cell({b: pan[b].loc[bridge_qs] for b in bl}, bridge_qs, [],
                      "quarterly", "included", "linear", "max_over_books")
    df_b = cell["df"]
    if cell["phi"] is not None and df_b >= 4:
        phis["phi_bridge"] = max(1.0, cell["phi"])
    else:
        phis["phi_bridge"] = None
    cs = M.phi_cell({b: pan[b].loc[span_qs] for b in bl}, span_qs, [],
                    "quarterly", "included", "linear", "max_over_books")
    phis["phi_span"] = max(1.0, cs["phi"]) if cs["phi"] else None
    Ps = [c[f"{b}|{y}"]["P"] for b in bl for y in (pre_end, post_base)]
    si = float(np.sum([1.0 / p for p in Ps]))
    out = {}
    for nm, ph in phis.items():
        if ph is None:
            out[nm] = None
            continue
        se = float(np.sqrt(ph * si))
        lo = float(np.exp(np.log(rb) - 1.96 * se))
        hi = float(np.exp(np.log(rb) + 1.96 * se))
        out[nm] = {"phi": M.rnd(ph, 5), "se": M.rnd(se, 6),
                   "ci95": [M.rnd(lo), M.rnd(hi)],
                   "excludes_one": bool(lo > 1.0 or hi < 1.0),
                   "lower_bound": M.rnd(lo)}
    v = SURV
    if any(out[nm] and out[nm]["excludes_one"]
           for nm in ("phi_bridge", "phi_span")):
        v = OVER
    elif any(o and o["lower_bound"] > 0.90 for o in out.values()):
        v = WEAK
    return res(v, rho_bridge=M.rnd(rb), bridge_quarters=len(bridge_qs),
               bridge_residual_df=df_b, sum_inverse_P_bridge=M.rnd(si, 9),
               by_dispersion=out)


# ================================================================== M12
def annual_phi(panel, pre, post):
    """Quasi-Poisson at annual grain, constant, linear year trend and a
    post-bridge indicator, over the adjudicating years."""
    yrs = list(range(pre[0], pre[1] + 1)) + list(range(post[0], post[1] + 1))
    per = {}
    for b in M.books_of(panel):
        y = np.array([float(panel[b].loc[[f"{yy}Q{n}" for n in (1, 2, 3, 4)],
                                         "num"].sum()) for yy in yrs])
        t = np.array(yrs, float) - yrs[0]
        post_ind = np.array([yy >= post[0] for yy in yrs], float)
        X = np.column_stack([np.ones_like(t), t, post_ind])
        ph, n, df = M.pois_phi(y, X)
        per[b] = {"phi": M.rnd(ph, 5), "n": n, "df": df,
                  "counts": [M.rnd(v, 1) for v in y]}
    vals = [per[b]["phi"] for b in per if per[b]["phi"] is not None]
    return max(1.0, max(vals)), per


def block_bootstrap_se(panel, pre, post, k, n_rep=2000, block=3, seed=0):
    """Moving-block bootstrap on the annual log-intensity difference."""
    bl = M.books_of(panel)
    yrs = list(range(pre[0], pre[1] + 1)) + list(range(post[0], post[1] + 1))
    d = []
    for yy in yrs:
        qs = [f"{yy}Q{n}" for n in (1, 2, 3, 4)]
        iR = float(panel[bl[0]].loc[qs, "num"].sum()) / \
            float(panel[bl[0]].loc[qs, "den"].mean())
        iN = float(panel[bl[1]].loc[qs, "num"].sum()) / \
            float(panel[bl[1]].loc[qs, "den"].mean())
        d.append(np.log(iR) - np.log(iN))
    d = np.array(d)
    t = np.arange(len(yrs), dtype=float)
    post_ind = np.array([yy >= post[0] for yy in yrs], float)
    X = np.column_stack([np.ones_like(t), t, post_ind])
    beta = np.linalg.lstsq(X, d, rcond=None)[0]
    fit = X @ beta
    e = d - fit
    n = len(e)
    nb = int(np.ceil(n / block))
    starts = np.arange(0, n - block + 1)
    rng = np.random.default_rng(seed)
    pos = {yy: i for i, yy in enumerate(yrs)}
    i0, i1 = pos[pre[0]], pos[pre[1]]
    i2, i3 = pos[post[0]], pos[post[1]]
    draws = np.empty(n_rep)
    for r in range(n_rep):
        s = rng.choice(starts, nb)
        eb = np.concatenate([e[a:a + block] for a in s])[:n]
        ds = fit + eb
        draws[r] = k * ((ds[i0] - ds[i1]) + (ds[i2] - ds[i3]))
    return float(np.std(draws, ddof=1)), d.tolist(), float(np.std(e, ddof=1))


def m12(case):
    pan, pre, post = case["panel"], case["pre"], case["post"]
    c = M.cells_for(pan, [pre[0], pre[1], post[0], post[1]], "mean4Q")
    Ps = [v["P"] for v in c.values()]
    si = float(np.sum([1.0 / p for p in Ps]))
    k = case["k"]
    phi_q = case["phi_quarterly"]
    se_q = k * float(np.sqrt(phi_q * si))
    ph_a, per = annual_phi(pan, pre, post)
    se_a = k * float(np.sqrt(ph_a * si))
    se_bs, dseries, sd_e = block_bootstrap_se(pan, pre, post, k,
                                              n_rep=case.get("n_rep", 2000))
    lo_a = float(np.exp(np.log(case["rho_stable"]) - 1.96 * se_a))
    hi_a = float(np.exp(np.log(case["rho_stable"]) + 1.96 * se_a))
    v = SURV
    if se_a <= 0.20 or se_bs <= 0.20:
        v = OVER
    elif se_a <= 0.40:
        v = WEAK
    return res(v, sum_inverse_P_8cells=M.rnd(si, 9), k=k,
               phi_quarterly=M.rnd(phi_q, 5), SE_quarterly=M.rnd(se_q, 6),
               phi_annual=M.rnd(ph_a, 5), phi_annual_per_book=per,
               SE_annual=M.rnd(se_a, 6),
               ratio_phi_quarterly_over_annual=M.rnd(phi_q / ph_a, 5),
               SE_block_bootstrap=M.rnd(se_bs, 6),
               block_bootstrap={"block_years": 3,
                                "replications": case.get("n_rep", 2000),
                                "seed": 0,
                                "residual_sd": M.rnd(sd_e, 6)},
               annual_log_intensity_difference=[M.rnd(x, 6)
                                                for x in dseries],
               ci95_annual=[M.rnd(lo_a), M.rnd(hi_a)],
               MDE80_annual=M.rnd(float(np.exp(2.802 * se_a)), 6))
