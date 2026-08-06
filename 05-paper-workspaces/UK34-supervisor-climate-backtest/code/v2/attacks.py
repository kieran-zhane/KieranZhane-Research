"""UK-34 v2: the seven registered attacks, implemented exactly as written in
attacks/ATTACK-REGISTER-V2.md, each with its two positive controls.

Every attack function returns a dict carrying the computed statistics, the
winning cell where an extremum is reported, and the verdict produced by the
REGISTERED decision rule applied mechanically. Controls run before the real
data in run_all.py. SEED = 0 throughout.
"""

import itertools
import json
import os
import re
import urllib.request

import numpy as np
import pandas as pd

import lib

SEED = 0
UK08 = os.path.join(lib.WS, "UK08-scenario-backtest", "data", "processed")
SECTIONS = list("ABCDEFGHL")
ECB_TO_EUROSTAT = {"B": "B-E", "C": "B-E", "D": "B-E", "E": "B-E",
                   "F": "F", "G": "G", "H": "H", "L": "K-N"}


# =========================================================== A1 (K1 census)
R_MIN = {"sector_or_finer": 1, "portfolio_or_finer": 2,
         "aggregate_or_finer": 3}


def a1(arm, label="real"):
    arm = arm[arm.anchor_confirmed_E2 & arm.exercise_id.isin(lib.FIVE)]
    cells = []
    for r_min, y_max, b in itertools.product(
            ["sector_or_finer", "portfolio_or_finer", "aggregate_or_finer"],
            [2024, 2025, 2026],
            ["require_level_anchored", "allow_counterfactual_relative"]):
        ok = arm[(arm.resolution_rank <= R_MIN[r_min]) &
                 (arm.earliest_numeric_node_year.notna()) &
                 (arm.earliest_numeric_node_year <= y_max)]
        if b == "require_level_anchored":
            ok = ok[ok.level_anchored]
        exs = sorted(ok.exercise_id.unique())
        cells.append({"r_min": r_min, "y_max": y_max, "b": b,
                      "count": len(exs), "exercises": exs,
                      "admitted_arms": sorted(ok.arm_id.tolist())})
    counts = [c["count"] for c in cells]
    mx, mn = max(counts), min(counts)
    win = max(cells, key=lambda c: c["count"])
    if mx >= 3:
        v = "OVERTURNED"
    elif mx == 2 and mn < 2:
        v = "WEAKENED"
    elif all(c == 2 for c in counts):
        v = "SURVIVES"
    else:
        v = "NO_REGISTERED_STATE"
    return {"label": label, "n_cells": len(cells), "max_count": mx,
            "min_count": mn, "winning_cell": win, "verdict": v,
            "counts": counts}


def a1_controls(arm):
    f = arm.copy()
    m = f.exercise_id == "BOC_OSFI"
    f.loc[m, "earliest_numeric_node_year"] = 2023.0
    cf = a1(f, "control_claim_false")
    t = arm.copy()
    m = t.exercise_id.isin(["FED", "BOC_OSFI", "APRA"])
    t.loc[m, "earliest_numeric_node_year"] = 2040.0
    t.loc[m, "level_anchored"] = False
    t.loc[m, "resolution_level"] = "aggregate"
    t.loc[m, "resolution_rank"] = 3
    ct = a1(t, "control_claim_true")
    return cf, ct


# ====================================================== A2 (K2 exclusivity)
def _prop_table(arm):
    import fitz
    rows = {}
    man = open(os.path.join(lib.RAW, "MANIFEST.md")).read()
    for ex, fn in lib.PDFS.items():
        if ex not in lib.FIVE:
            continue
        path = os.path.join(lib.RAW, fn)
        doc = fitz.open(path)
        full = " ".join(lib.extract_E1(path))
        low = full.lower()
        words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
                 "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
        cnt = {}
        for m in re.finditer(
                r"\b(\d{1,3}|one|two|three|four|five|six|seven|eight|nine|"
                r"ten)\s+(?:participating|participants|banks|firms|"
                r"institutions|bhcs|significant institutions)\b", low):
            t = m.group(1)
            k = words.get(t, int(t) if t.isdigit() else None)
            if k is not None:
                cnt[k] = cnt.get(k, 0) + 1
        npart = max(cnt.items(), key=lambda kv: (kv[1], kv[0]))[0] \
            if cnt else -1
        a = arm[(arm.exercise_id == ex) & arm.anchor_confirmed_E2]
        finest = int(a.resolution_rank.min()) if len(a) else 3
        af = a[a.resolution_rank == finest]
        mrow = re.search(r"\|\s*" + re.escape(fn) + r"\s*\|([^|]*)\|", man)
        url = mrow.group(1).strip() if mrow else ""
        mline = next((ln for ln in man.splitlines() if fn in ln), "")
        yrs = [int(y) for y in re.findall(r"\b(20[1-2]\d)\b", mline)
               if 2019 <= int(y) <= 2026]
        vint = re.search(r"ngfs[^.]{0,120}?(phase\s+[ivx]+|"
                         r"(?:june|november|september)\s+20\d\d)", low)
        rows[ex] = {
            "publication_year": max(yrs) if yrs else -1,
            "page_count": doc.page_count,
            "n_participating_institutions": npart,
            "bottom_up_submission_present": "bottom-up" in low,
            "finest_published_resolution": finest,
            "outputs_level_anchored": bool(af.level_anchored.any())
            if len(af) else False,
            "scenario_family_ngfs": vint.group(1) if vint else (
                "ngfs_unspecified" if "ngfs" in low else "own"),
            "jurisdiction_is_european": bool(
                re.search(r"europa\.eu|\.uk|\.fr|banque-france", url)),
            "file_size_bytes": os.path.getsize(path),
        }
        doc.close()
    return pd.DataFrame(rows).T


NUMERIC_PROPS = ["publication_year", "page_count",
                 "n_participating_institutions",
                 "finest_published_resolution", "file_size_bytes"]
TARGET = frozenset(["CBES", "ECB"])


def _splits_reproduce(vals, mode):
    """vals: dict exercise -> value. Does any admissible split give TARGET?"""
    ux = sorted(set(vals.values()), key=lambda z: (str(type(z)), z))
    if mode == "threshold":
        out = []
        for t in ux:
            for direction in ("<=", ">"):
                grp = frozenset(e for e, v in vals.items()
                                if (v <= t if direction == "<=" else v > t))
                if grp == TARGET:
                    out.append(f"{direction}{t}")
        return out
    out = []
    for k in range(1, len(ux) + 1):
        for sub in itertools.combinations(ux, k):
            grp = frozenset(e for e, v in vals.items() if v in sub)
            if grp == TARGET:
                out.append("in" + str(sub))
    return out


def a2(pt, mode, label="real"):
    rivals = {}
    for p in pt.columns:
        vals = {e: pt.loc[e, p] for e in pt.index}
        m = mode if (mode == "binary_split" or p in NUMERIC_PROPS) else \
            "binary_split"
        if mode == "threshold" and p not in NUMERIC_PROPS:
            m = "binary_split"
        hits = _splits_reproduce(vals, m)
        if hits:
            rivals[p] = hits
    n_rival = len(rivals)
    n_props = len(pt.columns)
    v = "OVERTURNED" if n_rival >= 1 else (
        "SURVIVES" if n_props >= 9 else "NO_REGISTERED_STATE")
    return {"label": label, "mode": mode, "n_properties_tested": n_props,
            "N_rival": n_rival, "rivals": rivals,
            "chance_rate_per_property": 0.1,
            "expected_chance_separators": round(0.1 * n_props, 3),
            "verdict": v}


def a2_controls(pt, mode):
    f = pt.copy()
    f["jurisdiction_is_uk_or_euro_area"] = [
        e in ("CBES", "ECB") for e in f.index]
    cf = a2(f, mode, "control_claim_false")
    rng = np.random.default_rng(SEED)
    t = None
    tries = 0
    for tries in range(1, 1001):
        cand = pt.copy()
        for p in cand.columns:
            cand[p] = cand[p].values[rng.permutation(len(cand))]
        if a2(cand, mode, "probe")["N_rival"] == 0:
            t = cand
            break
    if t is None:
        return cf, {"label": "control_claim_true", "mode": mode,
                    "verdict": "NOT_CONSTRUCTIBLE",
                    "draws_rejected": tries,
                    "note": ("no permutation of the property values avoids "
                             "reproducing the partition under this mode")}
    ct = a2(t, mode, "control_claim_true")
    ct["draws_rejected"] = tries - 1
    return cf, ct


# ================================================== A3 (K3 machine-readable)
STD_ANZSIC = ["agriculture", "mining", "manufacturing", "electricity",
              "construction", "wholesale trade", "retail trade",
              "accommodation", "transport", "information media",
              "financial and insurance", "rental", "professional",
              "administrative", "public administration", "education",
              "health care", "arts and recreation", "other services"]
FED_CLASSES = ["commercial real estate", "residential real estate",
               "corporate", "cre", "rre", "c&i"]
BOC_LABELS = ["livestock", "forestry", "crops", "coal", "oil and gas",
              "refined oil", "electricity", "energy-intensive",
              "commercial transportation"]


def _vocab():
    v = {}
    c14 = pd.read_csv(os.path.join(lib.PROC, "ecb_chart14_sectoral.csv"))
    v["ECB"] = [s.lower() for s in c14["sector"]]
    cb = pd.read_csv(os.path.join(UK08, "cbes_chart44_sectoral.csv"))
    v["CBES"] = [s.lower() for s in cb["cbes_sector"]]
    v["BOC_OSFI"] = BOC_LABELS
    ap = " ".join(lib.extract_E1(os.path.join(lib.RAW, lib.PDFS["APRA"]))
                  ).lower()
    v["APRA"] = [d for d in STD_ANZSIC if d in ap]
    fd = " ".join(lib.extract_E1(os.path.join(lib.RAW, lib.PDFS["FED"]))
                  ).lower()
    v["FED"] = [c for c in FED_CLASSES if c in fd]
    v["ACPR"] = v["ECB"]
    return v


def _qualifying_tables(path, vocab):
    """Deterministic table extraction, two routes, hits unioned:
    (a) PyMuPDF find_tables() over every page;
    (b) a line-based row scanner over extractor E2's geometrically
        reconstructed lines: a page qualifies if >= 3 of its lines each carry
        a sector label from the vocabulary AND a numeric token.
    Route (b) is the register's own row-level definition applied directly and
    does not depend on ruled table borders.
    """
    import fitz
    doc = fitz.open(path)
    e2lines = lib.extract_E2_lines(path)
    hits = []
    for pi, page in enumerate(doc):
        lines = [ln for ln in e2lines[pi] if ln.strip()]
        idx = [i for i, ln in enumerate(lines)
               if any(lab in ln.lower() for lab in vocab)
               and re.search(r"\d", ln)]
        # a TABLE is a contiguous block of such rows: successive qualifying
        # rows separated by at most one intervening line
        run, best = [], []
        for i in idx:
            if run and i - run[-1] > 2:
                best = max(best, run, key=len)
                run = []
            run.append(i)
        best = max(best, run, key=len) if (best or run) else []
        if len(best) >= 3:
            hits.append({"page": pi, "route": "line_scan_block",
                         "qualifying_rows": len(best),
                         "example": lines[best[0]][:90]})
        try:
            tabs = page.find_tables()
        except Exception:
            continue
        for t in tabs.tables:
            try:
                data = t.extract()
            except Exception:
                continue
            good = 0
            for row in data:
                cells = [str(c or "").lower() for c in row]
                joined = " ".join(cells)
                if any(lab in joined for lab in vocab) and \
                        any(re.search(r"\d", c) for c in cells):
                    good += 1
            if len(data) >= 3 and good >= 3:
                hits.append({"page": pi, "rows": len(data),
                             "qualifying_rows": good})
    doc.close()
    return hits


def a3_indoc(doclist, vocab, label="real"):
    per = {}
    for name, path, ex in doclist:
        per[name] = _qualifying_tables(path, vocab[ex])
    total = sum(len(v) for v in per.values())
    return per, total


def a3_landing():
    man = open(os.path.join(lib.RAW, "MANIFEST.md")).read()
    urls = re.findall(r"https?://[^\s|)]+\.pdf", man)
    out = []
    for u in sorted(set(urls)):
        parent = u.rsplit("/", 1)[0] + "/"
        rec = {"pdf": u, "parent": parent, "status": None, "links": []}
        try:
            req = urllib.request.Request(
                parent, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                rec["status"] = r.status
                html = r.read(4_000_000).decode("utf-8", "ignore")
            for m in re.finditer(r"""href=["']([^"']+)["']""", html):
                href = m.group(1).split("?")[0]
                if href.lower().endswith((".csv", ".xlsx", ".xls", ".zip",
                                          ".json")):
                    rec["links"].append(href)
        except Exception as e:
            rec["status"] = f"{type(e).__name__}"
        out.append(rec)
    return out


def a3(doclist, vocab, do_landing, label="real"):
    per, total = a3_indoc(doclist, vocab, label)
    land = a3_landing() if do_landing else []
    land_hits = sum(len(r["links"]) for r in land)
    v = "OVERTURNED" if (total >= 1 or land_hits >= 1) else "SURVIVES"
    routes = {"find_tables_only": 0, "line_scan_block": 0}
    for hs in per.values():
        for h in hs:
            routes["line_scan_block" if h.get("route") == "line_scan_block"
                   else "find_tables_only"] += 1
    return {"label": label, "in_document_qualifying_tables": total,
            "per_document": per, "landing_pages": land,
            "landing_machine_readable_hits": land_hits,
            "route_breakdown": routes,
            "extractor_row_build": "E1 fitz_blocks",
            "extractor_anchor_check": "E2 char_geom",
            "verdict": v}


def a3_controls(vocab):
    """Render the 22 ECB values twice: once with a real numeric text layer
    (claim false) and once image-only with labels but no numbers (claim true).
    """
    import fitz
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(lib.SCRATCH, exist_ok=True)
    c14 = pd.read_csv(os.path.join(lib.PROC, "ecb_chart14_sectoral.csv"))
    # claim FALSE: text-layer table
    p_false = os.path.join(lib.SCRATCH, "ctrl_a3_text_table.pdf")
    doc = fitz.open()
    pg = doc.new_page()
    y = 40
    pg.insert_text((40, y), "Annex table: sectoral losses (bp of REA)",
                   fontsize=10)
    for _, r in c14.iterrows():
        y += 16
        pg.insert_text((40, y), f"{r['sector']}", fontsize=8)
        pg.insert_text((330, y), f"{r['loss_bp_rea']:.1f}", fontsize=8)
    doc.save(p_false)
    doc.close()
    # claim TRUE: image-only bars, labels as text, no numbers anywhere
    p_true = os.path.join(lib.SCRATCH, "ctrl_a3_image_chart.pdf")
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.bar(range(22), c14["loss_bp_rea"].values, color="steelblue")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    png = os.path.join(lib.SCRATCH, "ctrl_a3_bars.png")
    fig.savefig(png, dpi=150, bbox_inches="tight")
    plt.close(fig)
    doc = fitz.open()
    pg = doc.new_page()
    pg.insert_image(fitz.Rect(30, 30, 560, 280), filename=png)
    y = 300
    for s in c14["sector"]:
        pg.insert_text((40, y), str(s), fontsize=8)
        y += 12
    doc.save(p_true)
    doc.close()
    cf = a3([("ctrl_text_table", p_false, "ECB")], vocab, False,
            "control_claim_false")
    ct = a3([("ctrl_image_chart", p_true, "ECB")], vocab, False,
            "control_claim_true")
    return cf, ct


# ==================================================== A4 (K4 chart precision)
def _chart14_geometry():
    import fitz
    doc = fitz.open(os.path.join(lib.RAW, lib.PDFS["ECB"]))
    page = doc[38]
    labs = []
    for w in page.get_text("words"):
        x0, y0, x1, y1, t = w[:5]
        t = t.strip().rstrip("%")
        if x1 <= 200.0 and 170.0 <= (y0 + y1) / 2 <= 265.0 and t.isdigit():
            labs.append((float(t), (y0 + y1) / 2))
    doc.close()
    labs.sort(key=lambda z: z[1])
    ys = np.array([y for _, y in labs])
    vs = np.array([v for v, _ in labs])
    b, a = np.polyfit(ys, vs, 1)
    resid = float(np.max(np.abs(vs - (a + b * ys))))
    g = float(np.min(np.abs(np.diff(np.sort(vs)))))
    return resid, g


def _stability(values, sec_codes, nsec, j, ndraw=20000, seed=SEED):
    rng = np.random.default_rng(seed)
    cnt = np.zeros(nsec)
    np.add.at(cnt, sec_codes, 1)
    base = np.zeros(nsec)
    np.add.at(base, sec_codes, values)
    base = base / cnt
    base_rank = tuple(lib._rank(base))
    stable = 0
    for _ in range(ndraw):
        v = values + rng.uniform(-j, j, size=values.shape)
        m = np.zeros(nsec)
        np.add.at(m, sec_codes, v)
        m = m / cnt
        if tuple(lib._rank(m)) == base_rank:
            stable += 1
    return stable / ndraw


def a4(values, sec_codes, nsec, resid, g, label="real"):
    grid = sorted([s * resid for s in (0.5, 1, 2, 4, 8, 16)] + [0.5 * g])
    stab = {}
    j_star = None
    for j in grid:
        s = _stability(np.asarray(values, dtype=float), sec_codes, nsec, j)
        stab[round(j, 6)] = s
        if j_star is None and s < 0.95:
            j_star = j
    sv = np.sort(np.asarray(values, dtype=float))
    gaps22 = np.diff(sv)
    cnt = np.zeros(nsec)
    np.add.at(cnt, sec_codes, 1)
    sm = np.zeros(nsec)
    np.add.at(sm, sec_codes, np.asarray(values, dtype=float))
    sm = np.sort(sm / cnt)
    gaps9 = np.diff(sm)
    if j_star is None:
        near22 = near9 = 0
        js = float("inf")
    else:
        near22 = int((gaps22 < j_star).sum())
        near9 = int((gaps9 < j_star).sum())
        js = j_star
    if js > 0.5 * g or near22 == 0:
        v = "OVERTURNED"
    elif 0.25 * g < js <= 0.5 * g:
        v = "WEAKENED"
    elif js <= 0.25 * g and near22 >= 1:
        v = "SURVIVES"
    else:
        v = "NO_REGISTERED_STATE"
    return {"label": label, "calibration_residual_bp": round(resid, 4),
            "g_smallest_printed_increment_bp": g,
            "grid_bp": [round(x, 6) for x in grid],
            "stability": stab,
            "j_star_bp": (None if js == float("inf") else round(js, 6)),
            "j_star_over_g": (None if js == float("inf")
                              else round(js / g, 6)),
            "near_ties_22_sector": near22, "near_ties_9_section": near9,
            "verdict": v}


def a4_controls(sec_codes, nsec, resid, g, real_values):
    lo, hi = float(np.min(real_values)), float(np.max(real_values))
    uni = np.linspace(lo, hi, 22)
    cf = a4(uni, sec_codes, nsec, resid, g, "control_claim_false")
    tv = np.linspace(lo, hi, 22).copy()
    for i in (0, 4, 10, 16):
        tv[i + 1] = tv[i] + 0.3
    ct = a4(tv, sec_codes, nsec, resid, g, "control_claim_true")
    return cf, ct


# ============================================================ A5 (K5 MDE)
def _cbes_cells():
    """UK-8's own parameter grids on disk -> (name, rho, n) cells."""
    out = []
    for fn, rcol, ncol in [
            ("redteam_baseline_family_rho.csv", "spearman_rho", "n"),
            ("redteam_mapping_grid.csv", "spearman_rho", "n"),
            ("redteam_window_grid.csv", "spearman_rho", None),
            ("redteam_leave_one_out.csv", "spearman_rho", None)]:
        p = os.path.join(UK08, fn)
        if not os.path.exists(p):
            continue
        df = pd.read_csv(p)
        for i, r in df.iterrows():
            n = int(r[ncol]) if ncol else (
                6 if "leave_one_out" in fn else 7)
            out.append((f"CBES:{fn}:{i}", float(r[rcol]), n))
    return out


def a5(real_override=None, label="real"):
    c14 = pd.read_csv(os.path.join(lib.PROC, "ecb_chart14_sectoral.csv"))
    eba = pd.read_csv(os.path.join(lib.PROC, "eba_section_realisation.csv")
                      ).set_index("section")
    bkrt = pd.read_csv(os.path.join(lib.PROC, "eurostat_bkrt_grouping.csv")
                       ).set_index("grouping")
    eba_secs = [s for s in eba.index if s in set(c14.nace_section)]
    grp_all = sorted(set(c14[c14.nace_section != "A"].nace_section
                         .map(ECB_TO_EUROSTAT)) & set(bkrt.index))
    aggs = {"mean": "mean", "median": "median"}
    cells = []

    def add(name, x, y, n):
        rhos, crit, ex = lib.spearman_null(n)
        r = lib.spearman_rho(x, y)
        cells.append({"cell": name, "n": n, "rho": round(r, 4),
                      "exact_p": round(lib.exact_p(r, rhos), 4),
                      "critical": round(crit, 4),
                      "ratio": round(abs(r) / crit, 4), "exact_null": ex})

    res_sets = [("EBA_sections_full", eba_secs)] + [
        (f"EBA_sections_drop_{s}", [z for z in eba_secs if z != s])
        for s in eba_secs]
    for aname in aggs:
        for var in ("d_npe_ratio_pp", "d_imp_ratio_pp"):
            for rname, secs in res_sets:
                proj = c14.groupby("nace_section")["loss_bp_rea"].agg(aname)
                x = proj[secs].values
                y = eba.loc[secs, var].values
                if real_override is not None and \
                        rname == "EBA_sections_full" and \
                        aname == "mean" and var == "d_npe_ratio_pp":
                    y = np.asarray(real_override, dtype=float)
                add(f"ECB|{aname}|{var}|EBA_202112_202412|{rname}",
                    x, y, len(secs))
    grp_sets = [("Eurostat_groupings_full", grp_all)] + [
        (f"Eurostat_groupings_drop_{s}", [z for z in grp_all if z != s])
        for s in grp_all]
    for aname in aggs:
        for rname, gs in grp_sets:
            sub = c14[c14.nace_section != "A"].assign(
                grouping=lambda d: d["nace_section"].map(ECB_TO_EUROSTAT))
            proj = sub.groupby("grouping")["loss_bp_rea"].agg(aname)
            add(f"ECB|{aname}|BKRT_pct_change|Eurostat_2022_24_vs_2021|"
                f"{rname}", proj[gs].values, bkrt.loc[gs, "pct_change"].values,
                len(gs))
    for name, rho, n in _cbes_cells():
        rhos, crit, ex = lib.spearman_null(n)
        cells.append({"cell": name, "n": n, "rho": round(float(rho), 4),
                      "exact_p": round(lib.exact_p(rho, rhos), 4),
                      "critical": round(crit, 4),
                      "ratio": round(abs(rho) / crit, 4), "exact_null": ex})
    mx = max(cells, key=lambda c: c["ratio"])
    if mx["ratio"] >= 1.000:
        v = "OVERTURNED"
    elif mx["ratio"] >= 0.850:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return {"label": label, "n_cells": len(cells),
            "max_ratio": mx["ratio"], "winning_cell": mx,
            "resolutions_discovered": {
                "EBA_sections": eba_secs,
                "Eurostat_groupings": grp_all,
                "UK08_SIC_sections": int(pd.read_csv(os.path.join(
                    UK08, "insolvency_section_quarter.csv"))
                    ["section"].nunique()) if os.path.exists(os.path.join(
                        UK08, "insolvency_section_quarter.csv")) else None},
            "verdict": v}


def a5_controls():
    eba = pd.read_csv(os.path.join(lib.PROC, "eba_section_realisation.csv")
                      ).set_index("section")
    c14 = pd.read_csv(os.path.join(lib.PROC, "ecb_chart14_sectoral.csv"))
    secs = [s for s in eba.index if s in set(c14.nace_section)]
    n = len(secs)
    proj = c14.groupby("nace_section")["loss_bp_rea"].mean()[secs].values
    pr = lib._rank(proj)
    # claim FALSE: sum of squared rank differences exactly 16 -> rho 0.8667
    target = pr.copy()
    order = np.argsort(pr)
    # swap two pairs two ranks apart: d^2 contributions 4+4+4+4 = 16
    i0, i1, i2, i3 = order[0], order[2], order[4], order[6]
    target[i0], target[i1] = pr[i1], pr[i0]
    target[i2], target[i3] = pr[i3], pr[i2]
    d2 = float(((target - pr) ** 2).sum())
    cf = a5(real_override=target, label="control_claim_false")
    cf["sum_squared_rank_diff"] = d2
    cf["rho_constructed"] = round(1 - 6 * d2 / (n * (n * n - 1)), 4)
    # claim TRUE: 200 seed-0 permutations of the realisation at the primary cut
    rng = np.random.default_rng(SEED)
    real = eba.loc[secs, "d_npe_ratio_pp"].values
    rhos, crit, _ = lib.spearman_null(n)
    surv = 0
    for _ in range(200):
        y = real[rng.permutation(n)]
        if abs(lib.spearman_rho(proj, y)) / crit < 0.850:
            surv += 1
    ct = {"label": "control_claim_true", "n_draws": 200,
          "survives_count": surv, "required": 190,
          "share": surv / 200.0,
          "verdict": "SURVIVES" if surv >= 190 else "FAILS_CALIBRATION"}
    return cf, ct


# =================================================== A6 (K6 CBES replication)
PRIMITIVES = ["cbes_chart44_sectoral.csv", "insolvency_cbes_sector_quarter.csv"]
BAD_PAT = re.compile(r"rho|confront|verdict|output|attack", re.I)


class _Audit:
    def __init__(self):
        self.reads = []

    def __enter__(self):
        import builtins
        self._open = builtins.open
        self._rcsv = pd.read_csv
        self._load = np.load
        au = self

        def op(file, *a, **k):
            try:
                au.reads.append(os.path.abspath(str(file)))
            except Exception:
                pass
            return au._open(file, *a, **k)

        def rc(file, *a, **k):
            au.reads.append(os.path.abspath(str(file)))
            return au._rcsv(file, *a, **k)

        def ld(file, *a, **k):
            au.reads.append(os.path.abspath(str(file)))
            return au._load(file, *a, **k)

        builtins.open = op
        pd.read_csv = rc
        np.load = ld
        return self

    def __exit__(self, *e):
        import builtins
        builtins.open = self._open
        pd.read_csv = self._rcsv
        np.load = self._load
        return False


def _recompute_cbes(from_stored=False):
    if from_stored:
        fam = pd.read_csv(os.path.join(UK08, "redteam_baseline_family_rho.csv"))
        return float(fam.loc[fam.baseline.str.contains("flat 2019"),
                             "spearman_rho"].iloc[0])
    cb = pd.read_csv(os.path.join(UK08, "cbes_chart44_sectoral.csv"))
    ins = pd.read_csv(os.path.join(UK08, "insolvency_cbes_sector_quarter.csv"))
    ins["year"] = ins["quarter"].str.slice(0, 4).astype(int)
    base = ins[ins.year == 2019].groupby("cbes_sector")["n_official"].mean()
    win = ins[(ins.quarter >= "2021Q3") & (ins.quarter <= "2024Q4")]
    nq = win["quarter"].nunique()
    act = win.groupby("cbes_sector")["n_official"].sum()
    exp = base * nq
    pct = 100.0 * (act - exp) / exp
    m = cb.set_index("cbes_sector").join(pct.rename("pct_excess"), how="inner")
    m = m[m.index != "Rest of economy"].dropna(subset=["pct_excess"])
    return lib.spearman_rho(m["late_action_pp"].values,
                            m["pct_excess"].values), len(m)


def a6(from_stored=False, label="real"):
    with _Audit() as au:
        r = _recompute_cbes(from_stored)
    rho = r if from_stored else r[0]
    n = None if from_stored else r[1]
    reads = sorted(set(au.reads))
    bad = [p for p in reads
           if ("UK08" in p and f"{os.sep}results{os.sep}" in p)
           or BAD_PAT.search(os.path.basename(p))]
    prim = [p for p in reads if os.path.basename(p) in PRIMITIVES]
    diff = abs(rho - (-0.321))
    if bad or diff > 0.005:
        v = "OVERTURNED"
    elif len(prim) == 2 and len(reads) == 2:
        v = "SURVIVES"
    else:
        v = "NO_REGISTERED_STATE"
    return {"label": label, "rho_recomputed": round(float(rho), 4),
            "n": n, "abs_diff_from_uk8_published": round(diff, 4),
            "read_set": [os.path.basename(p) for p in reads],
            "forbidden_reads": [os.path.basename(p) for p in bad],
            "verdict": v}


# ================================================== A7 (K7 forward register)
UNIT_VOCAB = ["bp", "basis point", "per cent", "percent", "%",
              "percentage point", "loss rate", " pd ",
              "probability of default", "cost of risk", "impairment"]
CITE_VOCAB = ["isbn", "doi", "published", "et al", "working paper"]
SEC_VOCAB = ["sector", "anzsic", "nace", "industry", "industries", "division",
             "sectoral", "sa4", "postcode", "region", "by bank",
             "per bank", "segment"]
YR_TOK = re.compile(r"\b(20[1-5]\d|2060)\b")


def _classify_nodes(pages, extra_text=None):
    hits = []
    for pi, p in enumerate(pages):
        txt = p if extra_text is None else (p + " " + extra_text
                                            if pi == len(pages) - 1 else p)
        for m in YR_TOK.finditer(txt):
            y = int(m.group(1))
            if not (2019 <= y <= 2060):
                continue
            w = txt[max(0, m.start() - 200):m.end() + 200].lower()
            if any(c in w for c in CITE_VOCAB):
                continue
            if not any(u in w for u in UNIT_VOCAB):
                continue
            if not re.search(r"\d", w.replace(m.group(1), "")):
                continue
            if not any(s in w for s in SEC_VOCAB):
                continue
            hits.append({"year": y, "page": pi,
                         "window": re.sub(r"\s+", " ", w)[:200]})
    return hits


def a7(arm, page_cache, extra=None, label="real"):
    out = {}
    for ex in ["FED", "BOC_OSFI", "APRA"]:
        pages = page_cache[ex]
        hits = _classify_nodes(pages, extra.get(ex) if extra else None)
        yrs = [h["year"] for h in hits]
        cmin = min(yrs) if yrs else None
        a = arm[(arm.exercise_id == ex) & arm.anchor_confirmed_E2 &
                (arm.resolution_rank <= 1) &
                arm.earliest_numeric_node_year.notna()]
        amin = int(a.earliest_numeric_node_year.min()) if len(a) else None
        ev = [h for h in hits if h["year"] == cmin][:2]
        out[ex] = {"classified_min": cmin, "arm_table_min": amin,
                   "n_classified_hits": len(hits), "evidence": ev}
    if any(v["classified_min"] is not None and v["classified_min"] <= 2026
           for v in out.values()):
        verdict = "OVERTURNED"
    elif any(v["classified_min"] is not None and v["arm_table_min"] is not None
             and 1 <= (v["arm_table_min"] - v["classified_min"]) <= 2
             for v in out.values()):
        verdict = "WEAKENED"
    elif all(v["classified_min"] == v["arm_table_min"] for v in out.values()):
        verdict = "SURVIVES"
    else:
        verdict = "NO_REGISTERED_STATE"
    return {"label": label, "per_exercise": out, "verdict": verdict}


def a7_controls(arm, page_cache):
    cf = a7(arm, page_cache, extra={"APRA": (
        "Figure 12a reports annualised loss rates by ANZSIC division for "
        "2024 of 0.42 per cent")}, label="control_claim_false")
    ct = a7(arm, page_cache, extra={"APRA": (
        "the 2024 review of the assessment methodology")},
        label="control_claim_true")
    return cf, ct
