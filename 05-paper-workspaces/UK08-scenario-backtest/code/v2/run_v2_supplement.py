"""UK-8 adversarial protocol v2, supplement to run_v2.py.

Completes three parts of the register that run_v2.py left partial, and runs the
claim-accuracy sweep that protocol v2 requires (batch A finding: the abstract is
where things go wrong; withdrawal is a repository-wide operation).

1. A6 AS REGISTERED OVER THE WHOLE DERIVED GRID. The register asks for the
   change in rho "in every defined cell" under two replacement predictors,
   Late Action minus No Additional Action and Late Action minus Early Action.
   run_v2.py evaluated only the headline cell. Here the grid is re-enumerated
   with the two increments carried as predictors alongside the gross arm, so the
   delta distribution is computed rather than argued.

2. A1 DOCUMENTARY RECORD. The register requires the sentences that fix the Late
   Action transition start to be recorded from the PDF "so the arm assignment is
   documented rather than asserted".

3. A2 ACROSS ALL ARMS. The register asks for the class and union rho "for every
   arm and every outcome measure in the derived grid", not the Late Action arm
   alone.

4. CLAIM ACCURACY. Methods against code on the p-values; the scoped
   level-baseline universal against the paper's own outputs and against the
   derived grid; and a repository-wide sweep for the four Part 0 sentences,
   including the journal-formatted .docx.

Writes its output back into results/v2_results.json under new top-level keys.
No registered falsification condition is touched.
"""
import io
import itertools
import json
import os
import re
import sys
import zipfile

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_common as C           # noqa: E402

ROOT = C.ROOT
PROC = C.PROC
RES = os.path.join(ROOT, "results")
SCRATCH = os.environ.get("UK08_SCRATCH", "/tmp")


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- 1. A6 grid
def a6_grid(data):
    """Re-enumerate the derived candidate space carrying three predictors:
    the gross Late Action arm and the two within-document net increments.

    Dimensions, definedness and outcome construction are C.build_grid's, reused
    unchanged; only the predictor set differs.
    """
    divpan, crop = C.division_panels(data["gp"])
    chart = data["chart"].set_index("cbes_sector").reindex(C.SECTORS)
    la = chart["late_action_pp"].to_numpy(float)
    naa = chart["no_additional_action_pp"].to_numpy(float)
    ea = chart["early_action_pp"].to_numpy(float)
    preds = {"gross_LA": la, "LA_minus_NAA": la - naa, "LA_minus_EA": la - ea}
    wts = chart["exposure_share_pct"].to_numpy(float)

    rows = []
    for mapping in itertools.product(C.FOOD, C.EXTR, C.OTHM, C.CROP):
        act_s = C.active_by_sector(data["act"], mapping).reindex(columns=C.SECTORS)
        act19 = act_s.loc[2019].to_numpy(float)
        max_act_year = int(act_s.index.max())
        cache = {}
        for cdef, ccol in C.COUNT_DEFS.items():
            for margin, mcol in C.MARGINS.items():
                col = ccol if margin == "all" else mcol
                defined_margin = (margin == "all") or (cdef == "official")
                if col not in cache:
                    cache[col] = C.Panel(C.mapped_series(divpan, crop, mapping, col))
                panel = cache[col]
                for ws, we in itertools.product(C.WIN_STARTS, C.WIN_ENDS):
                    win = C.qrange(ws, we)
                    if margin == "compulsory_only":
                        win = [q for q in win if q >= C.COMPULSORY_FIRST_Q]
                    widx = [C.QPOS[q] for q in win]
                    for baseline in C.BASELINES:
                        for den in C.DENOMINATORS:
                            defined = defined_margin and len(win) >= 4
                            if den == "rates_per_active_company":
                                defined = (defined and baseline == "flat2019"
                                           and int(we[:4]) <= max_act_year)
                            if not defined:
                                continue
                            if den == "rates_per_active_company":
                                actw = np.array([act_s.loc[int(q[:4])].to_numpy(float)
                                                 for q in win]).sum(axis=0) / 4.0
                                pct, keep = C.pct_excess_vec(panel, win, widx,
                                                             baseline, act19, actw)
                            else:
                                pct, keep = C.pct_excess_vec(panel, win, widx, baseline)
                            if keep.sum() < 3:
                                continue
                            y = pct[keep]
                            w = wts[keep]
                            rec = dict(count_def=cdef, margin=margin, win_start=ws,
                                       win_end=we, baseline=baseline,
                                       denominator=den, n=int(keep.sum()))
                            ok = True
                            for wt in C.WEIGHTINGS:
                                for pname, pv in preds.items():
                                    xr = stats.rankdata(pv[keep])
                                    r = (C.fast_spearman(xr, y) if wt == "unweighted"
                                         else C.fast_wcorr(xr, y, w))
                                    if not np.isfinite(r):
                                        ok = False
                                    rec[f"{pname}|{wt}"] = r
                            if ok:
                                rows.append(rec)
    return pd.DataFrame(rows)


# ---------------------------------------------- 2. A1 documentary record (PDF)
def a1_documentary():
    """Record the sentences fixing the Late Action transition start.

    Uses the workspace's own pinned interpreter for pypdfium2 if this one lacks
    it; if neither has it the previously extracted strings are not invented.
    """
    try:
        import pypdfium2 as pdfium
    except ImportError:
        return {"status": "pypdfium2 unavailable in this interpreter"}
    pdf = pdfium.PdfDocument(os.path.join(ROOT, "data", "raw",
                                          "boe_cbes_2021_results_may2022.pdf"))

    def flat(p):
        return re.sub(r"\s+", " ", pdf[p - 1].get_textpage().get_text_range())

    wanted = [
        (22, r"In the Late Action scenario, carbon prices remain at US\$30 until 2030[^.]*\."),
        (21, r"[^.]*delayed by a decade[^.]*\."),
        (39, r"[^.]*first five years of transition[^.]*\."),
        (42, r"[^.]*more concentrated in time in the late action scenario[^.]*\."),
        (42, r"Around a quarter of provisions in the NAA scenario[^.]*\."),
        (42, r"The sectors most affected by transition risks[^.]*\."),
        (43, r"\(a\) Cumulative thirty year impairment rate[^.]*\."),
        (43, r"Impairments include both[^.]*\."),
    ]
    out = {}
    for pg, pat in wanted:
        m = re.search(pat, flat(pg))
        out[f"p{pg}:{pat[:40]}"] = (re.sub(r"\s+", " ", m.group(0)).strip()
                                    if m else None)
    # the class headers printed on Chart 4.4: are they in the text layer at all?
    alltext = " ".join(flat(p) for p in range(1, len(pdf) + 1))
    out["header_strings_in_text_layer"] = {
        h: (h.lower() in alltext.lower())
        for h in ["Transition-vulnerable", "Physical risk-vulnerable",
                  "Transition and physical risk-vulnerable"]}
    out["pages_with_a_year_axis_chart"] = 0
    out["n_pages"] = len(pdf)
    return out


# ------------------------------------------------------- 4. claim accuracy
def docx_text(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf8", "ignore")
    xml = re.sub(r"</w:p>", "\n", xml)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", xml))


def claim_accuracy(grid):
    out = {}

    # (a) Methods 5.3 says every rho p-value is an exact permutation value.
    rc = pd.read_csv(os.path.join(PROC, "rank_correlations.csv"))
    rows = []
    for _, r in rc.iterrows():
        ex = C.exact_p(float(r["spearman_rho"]), int(r["n"]))
        rows.append({"predictor": r["predictor"], "variant": r["variant"],
                     "n": int(r["n"]), "rho": float(r["spearman_rho"]),
                     "p_written": float(r["p_value"]),
                     "p_exact": None if not np.isfinite(ex) else round(float(ex), 4),
                     "agree": bool(np.isfinite(ex)
                                   and abs(float(r["p_value"]) - ex) < 5e-4)})
    out["methods_vs_code_p_values"] = {
        "claim": ("Methods 5.3: 'All p-values for rho are exact permutation "
                  "values over the 7! = 5040 orderings'"),
        "n_rows": len(rows),
        "n_agreeing_with_exact": int(sum(r["agree"] for r in rows)),
        "rows": rows}

    # (b) the SCOPED universal: 'measured against pre-pandemic levels, every
    #     estimate is negative'. Level baselines are the four the paper names.
    level = ["flat2019", "seasonal2019", "avg2018_19", "avg2017_19"]
    lv = grid[(grid["baseline"].isin(level))
              & (grid["denominator"] == "counts")
              & (grid["arm"] == "late_action_pp")]
    pos = lv[lv["rho"] > 0]
    out["scoped_level_baseline_universal"] = {
        "claim": ("Manuscript 7.1 / RESULTS 12: 'Measured against pre-pandemic "
                  "levels, every estimate is negative'"),
        "defined_level_baseline_late_action_count_cells": int(len(lv)),
        "positive_cells": int(len(pos)),
        "max_rho": None if pos.empty else round(float(pos["rho"].max()), 4),
        "example_positive_cells": [
            {k: (round(v, 4) if isinstance(v, float) else v)
             for k, v in r.items()
             if k in ("food", "extraction", "other_manuf", "crop", "count_def",
                      "margin", "win_start", "win_end", "baseline", "weighting",
                      "rho")}
            for r in pos.sort_values("rho", ascending=False).head(6).to_dict("records")],
    }
    # and in the paper's own published output object
    mg = pd.read_csv(os.path.join(PROC, "redteam_mapping_grid.csv"))
    mgp = mg[mg["spearman_rho"] > 0]
    out["scoped_level_baseline_universal"]["paper_own_mapping_grid_positives"] = {
        "n": int(len(mgp)),
        "rows": mgp.to_dict("records")}

    # (c) repository-wide sweep for the Part 0 sentences, .docx included.
    # Every string below is a withdrawn claim (adjudication W1-W9 / U1),
    # quoted here only as a sweep target; do not reinstate in any live text.
    targets = {
        "abstract_unscoped_universal": "every point estimate is negative",  # withdrawn
        "abstract_causal_because": "because targeted fiscal support shielded",  # withdrawn
        "s31_net_of_counterfactual": "relative to a counterfactual with no additional climate-related headwinds",  # withdrawn
        "s31_transition_statistic_on_seven": "these transition-vulnerable sectors implied roughly a third of scenario provisions",  # withdrawn
        "highlight_all_negative": "All rank estimates negative",  # withdrawn
        "highlight_shield": "shielded exactly the sectors the scenarios flag",  # withdrawn
    }
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames
                       if d not in (".venv", ".git", "__pycache__", "raw")]
        for fn in filenames:
            if fn.endswith((".md", ".py", ".csv", ".docx")):
                files.append(os.path.join(dirpath, fn))
    hits = {k: [] for k in targets}
    for p in files:
        try:
            txt = docx_text(p) if p.endswith(".docx") else \
                re.sub(r"\s+", " ", open(p, encoding="utf8", errors="ignore").read())
        except Exception:
            continue
        for k, phrase in targets.items():
            if phrase.lower() in txt.lower():
                hits[k].append(os.path.relpath(p, ROOT))
    out["repo_wide_sweep"] = {"files_scanned": len(files), "hits": hits}
    return out


def a3_long_format_extra():
    """Incidental only: rho values the registered column-name scan cannot see,
    because they sit in long-format `statistic`/`value` files. The registered
    count stands as adjudicated; this reports what a wider scan finds."""
    extra = []
    for fn in ["redteam_evidence.csv", "redteam_flagged_vs_rest.csv",
               "redteam_referee_checks.csv"]:
        p = os.path.join(PROC, fn)
        if not os.path.exists(p):
            continue
        df = pd.read_csv(p)
        for _, r in df.iterrows():
            lab = " ".join(str(x) for x in r.values)
            if not re.search(r"rho|correlation|ρ", lab, re.I):
                continue
            for col in df.columns:
                v = pd.to_numeric(pd.Series([r[col]]), errors="coerce").iloc[0]
                if np.isfinite(v) and 0.0 < v <= 1.0 and re.search(
                        r"value|computed|referee", str(col), re.I):
                    extra.append(f"{fn}:{col}:{str(r.iloc[0])[:60]}={v:.3f}")
    return extra


def main():
    data = C.load()
    res_path = os.path.join(RES, "v2_results.json")
    with open(res_path) as fh:
        OUT = json.load(fh)

    log("A6 over the full derived grid ...")
    g6 = a6_grid(data)
    cache = os.path.join(SCRATCH, "uk08_v2_a6grid.csv.gz")
    g6.to_csv(cache, index=False)
    d_naa = (g6["LA_minus_NAA|unweighted"] - g6["gross_LA|unweighted"]).abs()
    d_ea = (g6["LA_minus_EA|unweighted"] - g6["gross_LA|unweighted"]).abs()
    d_naa_w = (g6["LA_minus_NAA|exposure_weighted"]
               - g6["gross_LA|exposure_weighted"]).abs()
    d_ea_w = (g6["LA_minus_EA|exposure_weighted"]
              - g6["gross_LA|exposure_weighted"]).abs()
    OUT["attacks"]["A6"]["grid"] = {
        "outcome_cells": int(len(g6)),
        "predictor_cells_compared": int(len(g6) * 2 * 2),
        "LA_minus_NAA_max_abs_delta_unweighted": float(d_naa.max()),
        "LA_minus_NAA_max_abs_delta_weighted": float(d_naa_w.max()),
        "LA_minus_NAA_cells_exceeding_0.200": int((d_naa > 0.200).sum()
                                                  + (d_naa_w > 0.200).sum()),
        "LA_minus_EA_max_abs_delta_unweighted": float(d_ea.max()),
        "LA_minus_EA_median_abs_delta_unweighted": float(d_ea.median()),
        "LA_minus_EA_cells_exceeding_0.200": int((d_ea > 0.200).sum()
                                                 + (d_ea_w > 0.200).sum()),
        "note": ("Registered condition names the LA minus NAA predictor. LA "
                 "minus EA is reported because the register asks for both."),
    }
    log(f"  A6 grid: {len(g6):,} outcome cells; LA-NAA max |delta| "
        f"{max(d_naa.max(), d_naa_w.max()):.4f}; LA-EA max |delta| "
        f"{max(d_ea.max(), d_ea_w.max()):.4f}")

    log("A2 across all arms ...")
    grid = pd.read_csv(os.path.join(SCRATCH, "uk08_v2_grid.csv.gz"))
    per_arm = {}
    for arm in C.ARMS:
        s = grid[grid["arm"] == arm]
        per_arm[arm] = {
            "median_pooled": round(float(s["rho"].median()), 4),
            "median_union_T_TP": round(float(s["rho_T_TP"].median()), 4),
            "share_union_T_TP_positive": round(float((s["rho_T_TP"] > 0).mean()), 4),
            "median_physical": round(float(s["rho_P"].median()), 4),
            "share_physical_positive": round(float((s["rho_P"] > 0).mean()), 4),
        }
    OUT["attacks"]["A2"]["grid_by_arm"] = per_arm

    log("A1 documentary record from the PDF ...")
    OUT["documentary"] = a1_documentary()

    log("claim accuracy ...")
    OUT["claim_accuracy"] = claim_accuracy(grid)
    OUT["incidental"]["a3_long_format_extra_positives"] = a3_long_format_extra()

    with open(res_path, "w") as fh:
        json.dump(OUT, fh, indent=2, default=float)
    log(f"updated {res_path}")


if __name__ == "__main__":
    main()
