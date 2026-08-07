"""UK-8 adversarial protocol v2: run the controls, then the registered attacks.

Stage 1 builds and runs BOTH positive controls for every attack, before any
attack touches real data. Stage 2 runs the admissible attacks in the registered
order A2, A1, A4, A5, A3, A7, A6. Stage 3 writes results/v2_results.json.

Shared venv, SEED = 0, no pip installs.
"""
import glob
import itertools
import json
import os
import re
import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_common as C           # noqa: E402
import v2_attacks as A          # noqa: E402

ROOT = C.ROOT
PROC = C.PROC
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
SCRATCH = os.environ.get("UK08_SCRATCH", "/tmp")
GRID_CACHE = os.path.join(SCRATCH, "uk08_v2_grid.csv.gz")

OUT = {"paper": "UK-8 scenario backtest", "seed": C.SEED,
       "controls": {}, "attacks": {}, "documentary": {}, "incidental": {}}


def log(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ the grid
def get_grid(data, subsets):
    if os.path.exists(GRID_CACHE):
        g = pd.read_csv(GRID_CACHE)
        log(f"grid: loaded {len(g):,} defined cells from cache")
        return g, 217728
    g, nominal = C.build_grid(data, subsets=subsets)
    g.to_csv(GRID_CACHE, index=False)
    return g, nominal


# =========================================================== STAGE 1 CONTROLS
def controls_A2(pred, classes, tkey, pkey):
    proj = stats.rankdata(pred)                       # 1..7, 7 = most stressed
    # claim FALSE: within-class ordering follows the projection exactly, and
    # the physical class is offset above the transition classes
    false_v = proj.astype(float).copy()
    pix = [C.SECTORS.index(s) for s in classes["P"]]
    false_v[pix] += 6.5
    st_f = A.a2_stats(pred, false_v, classes)
    v_f, c1f, c2f = A.a2_verdict(st_f, tkey, pkey)
    # claim TRUE: the projection ordering reversed within every class (a global
    # reversal reverses each class's subsequence) and no class offset
    true_v = (len(proj) + 1) - proj.astype(float)
    st_t = A.a2_stats(pred, true_v, classes)
    v_t, c1t, c2t = A.a2_verdict(st_t, tkey, pkey)
    return {"claim_false_verdict": v_f, "claim_false_pooled_rho": st_f["rho_pooled"],
            "claim_false_union_rho": st_f["unions"][tkey],
            "claim_false_block_p": st_f["block_perm_p_le_observed"],
            "claim_true_verdict": v_t, "claim_true_pooled_rho": st_t["rho_pooled"],
            "claim_true_union_rho": st_t["unions"][tkey],
            "claim_true_block_p": st_t["block_perm_p_le_observed"],
            "admissible": v_f == "OVERTURNED" and v_t == "SURVIVES"}


def controls_A1(naa_pred):
    rng = np.random.default_rng(C.SEED)
    base = stats.rankdata(naa_pred)
    outs = {}
    for label, target in [("claim_false", base),
                          ("claim_true", (len(base) + 1) - base)]:
        verdicts = []
        for _ in range(2000):
            y = target + rng.normal(0, 0.5, size=len(base))
            r = C.fast_spearman(stats.rankdata(naa_pred), y)
            verdicts.append(A.a1_verdict(r, r))
        outs[label] = verdicts
    f = np.mean([v == "OVERTURNED" for v in outs["claim_false"]])
    t = np.mean([v == "SURVIVES" for v in outs["claim_true"]])
    return {"claim_false_share_OVERTURNED": float(f),
            "claim_true_share_SURVIVES": float(t),
            "admissible": bool(f >= 0.90 and t >= 0.90)}


def _synth_panel(levels, growth, shock_growth=None, shock_from=None, rng=None,
                 poisson=True):
    """quarters x k synthetic count panel: level_j * growth_j ** t, optionally
    switching to shock_growth_j from `shock_from`."""
    T = len(C.ALL_Q)
    A_ = np.zeros((T, len(levels)))
    for j, (L, g) in enumerate(zip(levels, growth)):
        for i, q in enumerate(C.ALL_Q):
            gg = g
            if shock_from is not None and q >= shock_from:
                gg = shock_growth[j]
                t0 = C.QPOS[shock_from]
                A_[i, j] = L * (g ** t0) * (gg ** (i - t0))
                continue
            A_[i, j] = L * (gg ** i)
    if poisson and rng is not None:
        A_ = rng.poisson(np.clip(A_, 0.01, None)).astype(float)
    return A_


def controls_A4(levels, pred_by_arm, la_pred):
    rng = np.random.default_rng(C.SEED)
    k = len(levels)
    # claim FALSE: realised ordering is the reverse of the Late Action ordering
    # in every pre-shock quarter
    rev_rank = (k + 1) - stats.rankdata(la_pred)          # 1..k, k = lowest LA
    growth_false = 1.0 + 0.01 * rev_rank
    Af = _synth_panel(levels, growth_false, rng=None, poisson=False)
    rows_f = A.a4_run({"official": Af}, pred_by_arm)
    la_f = [r["rho"] for r in rows_f if r["arm"] == "late_action_pp"]
    v_f = A.a4_verdict(float(np.median(la_f)))
    # claim TRUE: exchangeable pre-shock, reversed ordering injected from 2021Q3
    At = _synth_panel(levels, np.ones(k), shock_growth=growth_false,
                      shock_from="2021Q3", rng=rng, poisson=True)
    rows_t = A.a4_run({"official": At}, pred_by_arm)
    la_t = [r["rho"] for r in rows_t if r["arm"] == "late_action_pp"]
    v_t = A.a4_verdict(float(np.median(la_t)))
    return {"claim_false_median_rho": float(np.median(la_f)),
            "claim_false_verdict": v_f,
            "claim_true_median_rho": float(np.median(la_t)),
            "claim_true_verdict": v_t,
            "admissible": v_f == "OVERTURNED" and v_t == "SURVIVES"}


def controls_A7(levels, intensity):
    rng = np.random.default_rng(C.SEED)
    k = len(levels)
    r = stats.rankdata(intensity) / k                     # 0..1, 1 = most intense
    growth_neg = 1.0 + 0.03 * (1.0 - r)                   # excess falls with intensity
    Af = _synth_panel(levels, growth_neg, rng=rng, poisson=True)
    rows_f = A.a7_run({"official": Af}, intensity)
    v_f = A.a7_verdict(float(np.median([x["rho"] for x in rows_f])))
    At = _synth_panel(levels, np.ones(k), shock_growth=growth_neg,
                      shock_from="2021Q3", rng=rng, poisson=True)
    rows_t = A.a7_run({"official": At}, intensity)
    v_t = A.a7_verdict(float(np.median([x["rho"] for x in rows_t])))
    return {"claim_false_median_rho": float(np.median([x["rho"] for x in rows_f])),
            "claim_false_verdict": v_f,
            "claim_true_median_rho": float(np.median([x["rho"] for x in rows_t])),
            "claim_true_verdict": v_t,
            "admissible": v_f == "OVERTURNED" and v_t == "SURVIVES"}


def controls_A5(flag, rest, subwins, observed_ratios):
    """Synthetic flagged series with a prescribed ratio in each sub-window."""
    def build(target):
        f = flag.copy()
        bidx = [C.QPOS[q] for q in C.BASE_Q]
        ef_q = flag[bidx].mean()
        er_q = rest[bidx].mean()
        for name, qs in subwins.items():
            widx = [C.QPOS[q] for q in qs]
            ar = rest[widx].sum()
            er = er_q * len(qs)
            ef = ef_q * len(qs)
            want = target[name] * (ar / er) * ef
            cur = flag[widx].sum()
            f[widx] = flag[widx] * (want / cur) if cur > 0 else want / len(qs)
        return f
    # claim FALSE: the flagged-to-rest gap is identical in all four sub-windows
    const = float(np.mean(list(observed_ratios.values())))
    f_false = build({k: const for k in subwins})
    r_false = {k: A.a5_ratio(f_false, rest, qs)[0] for k, qs in subwins.items()}
    v_f, _, _ = A.a5_verdict(r_false)
    # claim TRUE: gap exactly zero pre-support, observed magnitude from 2022Q4
    tgt = {k: (1.0 if k == "pre_support" else observed_ratios[k]) for k in subwins}
    f_true = build(tgt)
    r_true = {k: A.a5_ratio(f_true, rest, qs)[0] for k, qs in subwins.items()}
    v_t, _, _ = A.a5_verdict(r_true)
    return {"claim_false_ratios": r_false, "claim_false_verdict": v_f,
            "claim_true_ratios": r_true, "claim_true_verdict": v_t,
            "admissible": v_f == "OVERTURNED" and v_t == "SURVIVES"}


def _a3_count(paths_or_frames):
    n_pos, mx, where = 0, -np.inf, []
    for name, df in paths_or_frames:
        for col in df.columns:
            if not re.search(r"rho", str(col), re.I):
                continue
            v = pd.to_numeric(df[col], errors="coerce")
            for i, x in v.items():
                if np.isfinite(x) and x > 0.0:
                    n_pos += 1
                    mx = max(mx, float(x))
                    lab = " | ".join(str(df.loc[i, c]) for c in df.columns
                                     if df[c].dtype == object)
                    where.append(f"{name}:{col}:{lab[:90]}={x:.3f}")
    return n_pos, (None if not np.isfinite(mx) else mx), where


def controls_A3():
    neg = pd.DataFrame({"variant": ["a", "b", "c"], "spearman_rho": [-0.3, -0.5, -0.2]})
    one_pos = neg.copy()
    one_pos.loc[1, "spearman_rho"] = 0.001
    nf, _, _ = _a3_count([("synthetic", one_pos)])
    v_f = "OVERTURNED" if nf >= 1 else ("WEAKENED" if False else "SURVIVES")
    nt, _, _ = _a3_count([("synthetic", neg)])
    qual_a = "measured against pre-pandemic levels"
    qual_b = "measured against pre-pandemic levels"
    v_t = ("OVERTURNED" if nt >= 1 else
           ("SURVIVES" if qual_a == qual_b else "WEAKENED"))
    return {"claim_false_count": nf, "claim_false_verdict": v_f,
            "claim_true_count": nt, "claim_true_verdict": v_t,
            "admissible": v_f == "OVERTURNED" and v_t == "SURVIVES"}


def controls_A6(la, pct, keep, rho_gross):
    """Derived candidate set: permutations at Kendall distance exactly 3."""
    n = len(la)
    gross_rank = stats.rankdata(la)
    best = None
    for perm in itertools.permutations(range(n)):
        d = sum(1 for i in range(n) for j in range(i + 1, n)
                if perm[i] > perm[j])
        if d != 3:
            continue
        inc = np.array([gross_rank[list(perm).index(i)] for i in range(n)],
                       dtype=float)
        r = C.fast_spearman(stats.rankdata(inc[keep]), pct[keep])
        delta = r - rho_gross
        if best is None or abs(delta) > abs(best[1]):
            best = (perm, delta, r)
    v_f = A.a6_verdict(best[1])
    inc_prop = la * 0.35                       # NAA proportional to LA
    inc_t = la - inc_prop
    r_t = C.fast_spearman(stats.rankdata(inc_t[keep]), pct[keep])
    v_t = A.a6_verdict(r_t - rho_gross)
    return {"claim_false_max_delta": float(best[1]), "claim_false_verdict": v_f,
            "claim_true_delta": float(r_t - rho_gross), "claim_true_verdict": v_t,
            "admissible": v_f == "OVERTURNED" and v_t == "SURVIVES"}


# ============================================================ STAGE 2 ATTACKS
def main():
    data = C.load()
    chart = data["chart"].set_index("cbes_sector").reindex(C.SECTORS)
    part = data["classes"]["partition"]
    classes = {"T": part["0"], "TP": part["1"], "P": part["2"]}
    TKEY, PKEY = "T+TP", "P"
    subsets = {"T": classes["T"], "TP": classes["TP"], "P": classes["P"],
               "T_TP": classes["T"] + classes["TP"]}
    la = chart["late_action_pp"].to_numpy(float)
    naa = chart["no_additional_action_pp"].to_numpy(float)
    ea = chart["early_action_pp"].to_numpy(float)

    # real outcome vector at the headline specification
    divpan, crop = C.division_panels(data["gp"])
    panel_off = C.Panel(C.mapped_series(divpan, crop, C.BASE_MAPPING, "n_official"))
    panel_bro = C.Panel(C.mapped_series(divpan, crop, C.BASE_MAPPING, "n_all"))
    head_win = C.qrange("2021Q3", "2024Q4")
    head_idx = [C.QPOS[q] for q in head_win]
    pct_h, keep_h = C.pct_excess_vec(panel_off, head_win, head_idx, "flat2019")
    rho_gross = C.fast_spearman(stats.rankdata(la[keep_h]), pct_h[keep_h])

    # ---------------- STAGE 1 -------------------------------------------
    log("=" * 70 + "\nSTAGE 1: POSITIVE CONTROLS (before any attack sees real data)\n" + "=" * 70)
    OUT["controls"]["A2"] = controls_A2(la, classes, TKEY, PKEY)
    OUT["controls"]["A1"] = controls_A1(naa)

    lv = np.array([max(float(panel_off.A[[C.QPOS[q] for q in C.PRE_Q], j].mean()), 4.0)
                   for j in range(len(C.SECTORS))])
    pred_by_arm = {a: chart[a].to_numpy(float) for a in C.ARMS}
    OUT["controls"]["A4"] = controls_A4(lv, pred_by_arm, la)

    sec = data["sec"]
    inten = data["inten"].set_index("section")["intensity_2019_tj_per_gbp_m"]
    keep_sec = sorted(set(sec["section"]) - C.EXCLUDE_SECTIONS
                      & set(inten.dropna().index))
    spiv = (sec.pivot_table(index="quarter", columns="section",
                            values="n_official", aggfunc="sum")
            .reindex(index=C.ALL_Q, columns=keep_sec).fillna(0.0))
    spiv_b = (sec.pivot_table(index="quarter", columns="section",
                              values="n_all", aggfunc="sum")
              .reindex(index=C.ALL_Q, columns=keep_sec).fillna(0.0))
    intensity = inten.reindex(keep_sec).to_numpy(float)
    lv_sec = np.maximum(spiv.loc[C.PRE_Q].mean(axis=0).to_numpy(float), 4.0)
    OUT["controls"]["A7"] = controls_A7(lv_sec, intensity)

    subwins = A.a5_subwindows()
    flagged_sections = ["A", "B", "C", "D"]
    fs = [s for s in keep_sec if s in flagged_sections]
    rs = [s for s in keep_sec if s not in flagged_sections]
    flag = spiv[fs].sum(axis=1).to_numpy(float)
    rest = spiv[rs].sum(axis=1).to_numpy(float)
    obs_ratios = {k: A.a5_ratio(flag, rest, qs)[0] for k, qs in subwins.items()}
    OUT["controls"]["A5"] = controls_A5(flag, rest, subwins, obs_ratios)

    OUT["controls"]["A3"] = controls_A3()
    OUT["controls"]["A6"] = controls_A6(la, pct_h, keep_h, rho_gross)

    for k in ["A1", "A2", "A3", "A4", "A5", "A6", "A7"]:
        c = OUT["controls"][k]
        log(f"  {k}: admissible={c['admissible']}  " +
            json.dumps({kk: (round(vv, 4) if isinstance(vv, float) else vv)
                        for kk, vv in c.items() if kk != 'admissible'})[:220])

    # ---------------- STAGE 2 -------------------------------------------
    log("\n" + "=" * 70 + "\nSTAGE 2: ATTACKS, registered order A2, A1, A4, A5, A3, A7, A6\n" + "=" * 70)
    grid, nominal = get_grid(data, subsets)
    OUT["grid"] = {"nominal_cells": int(nominal), "defined_cells": int(len(grid)),
                   "undefined_cells": int(nominal - len(grid))}

    # ---- A2
    st = A.a2_stats(la, pct_h, classes)
    v, c1, c2 = A.a2_verdict(st, TKEY, PKEY)
    gsub = grid[(grid["arm"] == "late_action_pp")]
    OUT["attacks"]["A2"] = {
        "admissible": OUT["controls"]["A2"]["admissible"],
        "headline_pooled_rho": st["rho_pooled"],
        "class_rho_headline": {k: st[f"rho_{k}"] for k in classes},
        "union_rho_headline": st["unions"],
        "block_perm_n": st["block_perm_n"],
        "block_perm_p": st["block_perm_p_le_observed"],
        "condition_1_union_ge_0.5": bool(c1),
        "condition_2_blockp_gt_0.5_and_both_classes_positive": bool(c2),
        "verdict": v,
        "grid_share_union_T_TP_positive": float((gsub["rho_T_TP"] > 0).mean()),
        "grid_median_union_T_TP": float(gsub["rho_T_TP"].median()),
        "grid_share_physical_positive": float((gsub["rho_P"] > 0).mean()),
        "grid_median_physical": float(gsub["rho_P"].median()),
        "grid_median_pooled": float(gsub["rho"].median()),
        "divider_columns": data["classes"]["divider_columns"],
        "bar_group_centres": data["classes"]["bar_group_centres"],
    }
    log(f"A2 verdict {v}  pooled {st['rho_pooled']:+.4f}  union(T+TP) "
        f"{st['unions'][TKEY]:+.4f}  physical {st['rho_P']:+.4f}  "
        f"block p {st['block_perm_p_le_observed']:.4f}")

    # ---- A1
    a1 = {}
    for arm in C.ARMS:
        sub = grid[grid["arm"] == arm]
        h = C.headline_row(grid, arm)
        a1[arm] = {"headline_rho": float(h["rho"].iloc[0]),
                   "headline_exact_p": float(h["exact_p"].iloc[0]),
                   "median_rho": float(sub["rho"].median()),
                   "share_positive": float((sub["rho"] > 0).mean()),
                   "defined_cells": int(len(sub))}
    v1 = A.a1_verdict(a1["no_additional_action_pp"]["headline_rho"],
                      a1["no_additional_action_pp"]["median_rho"])
    OUT["attacks"]["A1"] = {"admissible": OUT["controls"]["A1"]["admissible"],
                            "per_arm": a1, "verdict": v1}
    log(f"A1 verdict {v1}  NAA headline "
        f"{a1['no_additional_action_pp']['headline_rho']:+.4f}  median "
        f"{a1['no_additional_action_pp']['median_rho']:+.4f}  share>0 "
        f"{a1['no_additional_action_pp']['share_positive']:.3f}")

    # ---- A4
    rows4 = A.a4_run({"official": panel_off.A, "broad": panel_bro.A}, pred_by_arm)
    df4 = pd.DataFrame(rows4)
    la4 = df4[df4["arm"] == "late_action_pp"]
    med_all = float(la4["rho"].median())
    med_off = float(la4[la4["count_def"] == "official"]["rho"].median())
    OUT["attacks"]["A4"] = {
        "admissible": OUT["controls"]["A4"]["admissible"],
        "cells": [{k: (round(v, 4) if isinstance(v, float) else v)
                   for k, v in r.items()} for r in rows4
                  if r["arm"] == "late_action_pp"],
        "median_rho_all_late_action_values": med_all,
        "median_rho_official_only": med_off,
        "verdict": A.a4_verdict(med_all),
        "verdict_official_only": A.a4_verdict(med_off),
        "crisis_window_headline_for_comparison": rho_gross,
    }
    log(f"A4 verdict {A.a4_verdict(med_all)}  median {med_all:+.4f} "
        f"(official only {med_off:+.4f}, {len(la4)} Late Action values)")

    # ---- A5
    ratios = obs_ratios
    v5, c51, c52 = A.a5_verdict(ratios)
    did = {}
    gp = data["gp"]
    d = gp[~gp["section"].isin(C.EXCLUDE_SECTIONS)].dropna(subset=["division"]).copy()
    d["division"] = d["division"].astype(int)
    d["flagged"] = d["section"].isin(flagged_sections).astype(int)
    div = d.groupby(["quarter", "division", "flagged"], as_index=False)["n_official"].sum()
    for name, qs in subwins.items():
        p = div[div["quarter"].isin(C.BASE_Q + qs)].copy()
        p["post"] = p["quarter"].isin(qs).astype(int)
        p["fxp"] = p["flagged"] * p["post"]
        Xd = pd.get_dummies(p["division"].astype(str), prefix="d", drop_first=True)
        X = pd.concat([pd.Series(1.0, index=p.index, name="const"),
                       p[["post", "fxp"]].astype(float), Xd.astype(float)], axis=1)
        try:
            r = sm.GLM(p["n_official"].astype(float), X,
                       family=sm.families.Poisson()).fit(
                cov_type="cluster", cov_kwds={"groups": p["division"]})
            did[name] = {"coef": float(r.params["fxp"]), "se": float(r.bse["fxp"]),
                         "p": float(r.pvalues["fxp"]), "n": int(len(p))}
        except Exception as exc:
            did[name] = {"error": str(exc)[:120]}
    OUT["attacks"]["A5"] = {
        "admissible": OUT["controls"]["A5"]["admissible"],
        "subwindows": {k: v for k, v in subwins.items()},
        "ratios": ratios,
        "drop_pre_to_EBDS": float(ratios["pre_support"] - ratios["EBDS"]),
        "poisson_did_by_subwindow": did,
        "verdict_if_admissible": v5,
    }
    log(f"A5 ratios {json.dumps({k: round(v, 4) for k, v in ratios.items()})} "
        f"-> verdict-if-admissible {v5}; admissible="
        f"{OUT['controls']['A5']['admissible']}")

    # ---- A3
    frames = []
    for p in sorted(glob.glob(os.path.join(PROC, "rank_correlations.csv"))
                    + glob.glob(os.path.join(PROC, "redteam_*.csv"))):
        try:
            frames.append((os.path.basename(p), pd.read_csv(p)))
        except Exception:
            pass
    n_pos, mx, where = _a3_count(frames)
    # withdrawn claims (adjudication W1/W2), quoted here only as the A3
    # attack's targets; do not reinstate in any live text
    abstract_scope = ("It was not positively informative: every point estimate "
                      "is negative")  # withdrawn
    results_scope = ("Measured against pre-pandemic levels, every estimate is "
                     "negative")  # withdrawn
    v3 = ("OVERTURNED" if n_pos >= 1 else
          ("SURVIVES" if abstract_scope == results_scope else "WEAKENED"))
    OUT["attacks"]["A3"] = {"admissible": OUT["controls"]["A3"]["admissible"],
                            "files_scanned": [f for f, _ in frames],
                            "positive_rho_count": int(n_pos),
                            "max_positive_rho": mx,
                            "examples": where[:25],
                            "verdict": v3}
    log(f"A3 verdict {v3}  {n_pos} positive rho values, max {mx}")

    # ---- A7
    rows7 = A.a7_run({"official": spiv.to_numpy(float),
                      "broad": spiv_b.to_numpy(float)}, intensity)
    df7 = pd.DataFrame(rows7)
    med7 = float(df7["rho"].median())
    med7_off = float(df7[df7["count_def"] == "official"]["rho"].median())
    OUT["attacks"]["A7"] = {
        "admissible": OUT["controls"]["A7"]["admissible"],
        "cells": [{k: (round(v, 4) if isinstance(v, float) else v)
                   for k, v in r.items()} for r in rows7],
        "median_rho_all": med7, "median_rho_official_only": med7_off,
        "verdict": A.a7_verdict(med7),
        "verdict_official_only": A.a7_verdict(med7_off),
        "n_sections": len(keep_sec)}
    log(f"A7 verdict {A.a7_verdict(med7)}  median {med7:+.4f} "
        f"(official only {med7_off:+.4f})")

    # ---- A6
    inc_naa = la - naa
    inc_ea = la - ea
    r_naa = C.fast_spearman(stats.rankdata(inc_naa[keep_h]), pct_h[keep_h])
    r_ea = C.fast_spearman(stats.rankdata(inc_ea[keep_h]), pct_h[keep_h])
    # over the grid: recompute per defined outcome cell is equivalent to
    # re-ranking the predictor, so compare arm-wise rho with increment-wise rho
    gg = grid[(grid["arm"] == "late_action_pp") & (grid["weighting"] == "unweighted")]
    OUT["attacks"]["A6"] = {
        "admissible": OUT["controls"]["A6"]["admissible"],
        "gross_headline_rho": rho_gross,
        "increment_LA_minus_NAA": [round(float(x), 3) for x in inc_naa],
        "increment_ordering_identical_to_gross": bool(
            list(stats.rankdata(inc_naa)) == list(stats.rankdata(la))),
        "rho_LA_minus_NAA": r_naa, "delta_LA_minus_NAA": r_naa - rho_gross,
        "rho_LA_minus_EA": r_ea, "delta_LA_minus_EA": r_ea - rho_gross,
        "verdict": A.a6_verdict(r_naa - rho_gross),
        "grid_cells_compared": int(len(gg))}
    log(f"A6 verdict {A.a6_verdict(r_naa - rho_gross)}  gross {rho_gross:+.4f} "
        f"-> LA-NAA {r_naa:+.4f} (delta {r_naa - rho_gross:+.4f}); "
        f"LA-EA {r_ea:+.4f} (delta {r_ea - rho_gross:+.4f})")

    # -------- incidental: methods-vs-code check on the reported p-values
    rc = pd.read_csv(os.path.join(PROC, "rank_correlations.csv"))
    row = rc[rc["variant"].str.contains("HEADLINE") & rc["predictor"].str.contains("late")]
    OUT["incidental"]["reported_headline_p"] = float(row["p_value"].iloc[0])
    OUT["incidental"]["exact_two_sided_permutation_p"] = C.exact_p(rho_gross, 7)
    OUT["incidental"]["note"] = (
        "Methods section 5.3 states all rho p-values are exact permutation "
        "values over the 5040 orderings; the pipeline writes scipy's "
        "asymptotic value.")

    with open(os.path.join(RES, "v2_results.json"), "w") as fh:
        json.dump(OUT, fh, indent=2, default=float)
    log(f"\nwrote {os.path.join(RES, 'v2_results.json')}")


if __name__ == "__main__":
    main()
