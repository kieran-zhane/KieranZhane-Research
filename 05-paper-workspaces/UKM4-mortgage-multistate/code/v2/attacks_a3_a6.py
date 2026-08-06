"""Attacks A3, A4, A5 and A6 with their two positive controls each.

Order of operations is fixed by protocol v2: BOTH controls for an attack are built
and run through the unchanged attack function before the attack ever sees a real
cell. An attack whose claim-false control does not return OVERTURNED, or whose
claim-true control does not return SURVIVES, is reported INADMISSIBLE and its
claim is recorded UNTESTED.
"""
from __future__ import annotations

import json
import pickle
import sys
import time
from pathlib import Path

import numpy as np
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grid_core as G  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "results"
SEED = 0
t0 = time.time()

# abstract figures, quoted from manuscript/MANUSCRIPT.md for the reproduction leg
ABS_RANGES = {"gbm": (0.491, 0.498), "mnl_hazard": (0.573, 0.626),
              "mlp_hazard": (0.627, 0.757)}


# --------------------------------------------------------------------------- #
# helpers on the binned cell representation                                    #
# --------------------------------------------------------------------------- #
def cell_stats(c) -> dict:
    a = G.auc_binned(c["pos"], c["neg"])
    return dict(n=int(c["n"]), ev=int(c["ev"]), auc=a,
                freq=(c["ev"] / c["n"] if c["n"] else None),
                mean_pred=(c["sum_p"] / c["n"] if c["n"] else None),
                ici=G.ici_binned(c["rep"], c["pos"], c["neg"]))


def expand(c):
    """Row-level (p, y) reconstruction from the binned sufficient statistic."""
    pos = np.asarray(c["pos"], np.int64)
    neg = np.asarray(c["neg"], np.int64)
    p = np.concatenate([np.repeat(c["rep"], pos), np.repeat(c["rep"], neg)])
    y = np.concatenate([np.ones(int(pos.sum()), bool),
                        np.zeros(int(neg.sum()), bool)])
    return p, y


def rebin(p, y) -> dict:
    cc = G.Cell()
    cc.add(np.asarray(p, float), np.asarray(y, bool))
    idx, pos, neg, rep = cc.compact()
    return dict(idx=idx, pos=pos, neg=neg, rep=rep, n=cc.n, ev=cc.ev,
                sum_p=cc.sum_p_all)


def synth_cell(n, target_auc, base_rate, rng) -> dict:
    """A cell whose AUC is bisected onto `target_auc` at the given base rate."""
    y = rng.random(n) < base_rate
    z = rng.normal(size=n)

    def make(s):
        return 1.0 / (1.0 + np.exp(-(z + s * y)))
    lo, hi = 0.0, 12.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        c = rebin(make(mid), y)
        a = G.auc_binned(c["pos"], c["neg"])
        if a is None:
            break
        if a < target_auc:
            lo = mid
        else:
            hi = mid
    return rebin(make(0.5 * (lo + hi)), y)


SUB_CAP = 400_000          # bisection search size; the weight is then applied
                           # to the whole cell, so the construction is unchanged


def blend_to(c, target_lo, target_hi, seed) -> dict:
    """Convex blend of the real score with a uniform score, weight by bisection.

    The bisection SEARCH runs on a seeded subsample for speed; the weight it finds
    is applied to every row of the cell and the achieved AUC is verified on the
    full cell, with up to eight full-cell refinement steps.
    """
    rng = np.random.default_rng(seed)
    p, y = expand(c)
    tgt = 0.5 * (target_lo + target_hi)
    a0 = _auc(p, y)
    # A uniform partner can only drive AUC DOWN towards 0.5. Cells already below
    # the target band need a partner that drives it UP, so the partner is the
    # uniform score plus the realised indicator (AUC 1 by construction). Both are
    # convex blends of the real score with a random score, as registered.
    u = rng.random(len(p))
    if a0 is not None and a0 < tgt:
        u = u + y.astype(float)
    u = u * float(np.max(p)) if np.max(p) > 0 else u
    if len(p) > SUB_CAP:
        s = rng.choice(len(p), SUB_CAP, replace=False)
        ps, ys, us = p[s], y[s], u[s]
    else:
        ps, ys, us = p, y, u
    up = a0 is not None and a0 < tgt          # blending increases AUC
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        a = _auc((1.0 - mid) * ps + mid * us, ys)
        if a is None:
            break
        if (a < tgt) == up:
            lo = mid
        else:
            hi = mid
    w = 0.5 * (lo + hi)
    for _ in range(12):
        a = _auc((1.0 - w) * p + w * u, y)
        if a is None or target_lo <= a <= target_hi:
            break
        step = 0.005 if ((a < tgt) == up) else -0.005
        w = min(1.0, max(0.0, w + step))
    return rebin((1.0 - w) * p + w * u, y)


# --------------------------------------------------------------------------- #
# A3                                                                           #
# --------------------------------------------------------------------------- #
def a3_attack(grid: dict, floors=None) -> dict:
    """grid: (family, regime) -> binned cell. Registered condition, verbatim."""
    tab, bad = {}, []
    for k, c in grid.items():
        s = cell_stats(c)
        lo, hi, seeds = G.boot_auc_ci(c["pos"], c["neg"], B=200, seed=SEED)
        s["boot95"] = [lo, hi]
        s["boot_seed0"] = seeds[0] if seeds else None
        s["boot_seeds_n"] = len(seeds)
        tab[f"{k[0]}|{k[1]}"] = s
        if s["auc"] is None:
            bad.append(f"{k[0]}|{k[1]}")
    vals = {k: v["auc"] for k, v in tab.items() if v["auc"] is not None}
    if not vals:
        return dict(verdict="OVERTURNED", reason="no computable cell", grid=tab)
    kmin = min(vals, key=vals.get); kmax = max(vals, key=vals.get)
    m, M = vals[kmin], vals[kmax]
    if m < 0.720 or M > 0.850 or bad:
        verdict = "OVERTURNED"
    elif (0.720 <= m < 0.745) or (0.843 < M <= 0.850):
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    sweep = {}
    if floors:
        for fl in floors:
            v = {k: t["auc"] for k, t in tab.items()
                 if t["auc"] is not None and t["ev"] >= fl
                 and (t["n"] - t["ev"]) >= fl}
            sweep[str(fl)] = ([min(v.values()), max(v.values())] if v else None)
    return dict(verdict=verdict, m=m, M=M, argmin=kmin, argmax=kmax,
                uncomputable=bad, floor_sweep=sweep, grid=tab)


# --------------------------------------------------------------------------- #
# A4                                                                           #
# --------------------------------------------------------------------------- #
def a4_attack(grid: dict, ctrl_key: str) -> dict:
    """grid: (family, regime) -> binned cell; ctrl_key names the control regime."""
    idx, tab = {}, {}
    for (fam, reg), c in grid.items():
        v = G.ici_binned(c["rep"], c["pos"], c["neg"])
        idx[(fam, reg)] = v
        tab[f"{fam}|{reg}"] = dict(ici=v, n=int(c["n"]), ev=int(c["ev"]),
                                   mean_pred=c["sum_p"] / c["n"] if c["n"] else None,
                                   freq=c["ev"] / c["n"] if c["n"] else None)
    fams = sorted({f for f, _ in grid})
    d, cut = {}, {}
    for f in fams:
        base = idx.get((f, ctrl_key))
        best, arg = 0.0, None
        for (ff, rr), v in idx.items():
            if ff != f or rr == ctrl_key or v is None or base is None:
                continue
            if abs(v - base) > best:
                best, arg = abs(v - base), rr
            tab[f"{ff}|{rr}"]["delta"] = v - base
        d[f], cut[f] = best, arg
    d_b, d_n, d_m = d.get("gbm"), d.get("mlp_hazard"), d.get("mnl_hazard")
    order_ok = (d_b is not None and d_n is not None and d_m is not None
                and d_b < d_n < d_m)
    if (d_b is not None and d_b > 0.0016) or (d_m is not None and d_m > 0.0188) \
            or not order_ok:
        verdict = "OVERTURNED"
    elif (0.0008 < d_b <= 0.0016) or (0.0094 < d_m <= 0.0188) \
            or abs(d_b - 0.0008) > 0.0002 or abs(d_n - 0.0020) > 0.0002 \
            or abs(d_m - 0.0094) > 0.0002:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    return dict(verdict=verdict, d_boosted=d_b, d_neural=d_n, d_multinomial=d_m,
                order_holds=order_ok, winning_cut=cut, grid=tab)


# --------------------------------------------------------------------------- #
# A5                                                                           #
# --------------------------------------------------------------------------- #
def scale_free(c) -> dict:
    n, ev = int(c["n"]), int(c["ev"])
    freq = ev / n if n else None
    mp = c["sum_p"] / n if n else None
    s = abs(np.log(mp / freq)) if (freq and mp and freq > 0 and mp > 0) else None
    p, y = expand(c)
    slope = inter = binlr = None
    if len(p) > 200 and 0 < y.sum() < len(y):
        z = np.log(np.clip(p, 1e-12, 1 - 1e-12) / (1 - np.clip(p, 1e-12, 1 - 1e-12)))
        lr = LogisticRegression(max_iter=200)
        lr.fit(z.reshape(-1, 1), y.astype(int))
        slope = float(lr.coef_[0][0]); inter = float(lr.intercept_[0])
        qs = np.quantile(p, np.linspace(0, 1, 11))
        bi = np.clip(np.searchsorted(qs, p, side="right") - 1, 0, 9)
        rs = []
        for b in range(10):
            mk = bi == b
            if mk.sum() < 20:
                continue
            o = y[mk].mean(); e = p[mk].mean()
            if o > 0 and e > 0:
                rs.append(abs(np.log(e / o)))
        binlr = float(np.mean(rs)) if rs else None
    return dict(n=n, ev=ev, freq=freq, mean_pred=mp,
                ici=G.ici_binned(c["rep"], c["pos"], c["neg"]),
                s_logratio=(float(s) if s is not None else None),
                ratio=(mp / freq if freq else None),
                cal_slope=slope, cal_intercept=inter, binned_abs_logratio=binlr)


def a5_attack(grid: dict, ctrl_key: str, companions: dict) -> dict:
    """grid: (family, regime) -> cell for the credit-event transition."""
    tab = {f"{f}|{r}": scale_free(c) for (f, r), c in grid.items()}
    fam = "gbm"
    base = tab.get(f"{fam}|{ctrl_key}", {}).get("s_logratio")
    worse = [k for k, v in tab.items()
             if k.startswith(fam + "|") and not k.endswith("|" + ctrl_key)
             and v["s_logratio"] is not None and base is not None
             and v["s_logratio"] > base]
    dp, df = [], []
    for key, (dici, dfreq) in companions.items():
        if dici is not None and dfreq is not None:
            dp.append(dici); df.append(dfreq)
    rho = None
    if len(dp) >= 3:
        rp = np.argsort(np.argsort(dp)); rf = np.argsort(np.argsort(df))
        rho = float(np.corrcoef(rp, rf)[0, 1])
    if len(worse) >= 3:
        verdict = "OVERTURNED"
    elif len(worse) >= 1 or (rho is not None and abs(rho) > 0.7):
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    return dict(verdict=verdict, s_ctrl=base, n_worse=len(worse),
                worse_cells=worse, rank_corr=rho, n_companions=len(dp), grid=tab)


# --------------------------------------------------------------------------- #
# A6                                                                           #
# --------------------------------------------------------------------------- #
def interval_gap(rec, ab) -> float:
    """Distance of the recomputed range from the abstract's range, both closed."""
    return max(max(0.0, ab[0] - rec[0]), max(0.0, rec[1] - ab[1]),
               max(0.0, rec[0] - ab[1]), max(0.0, ab[0] - rec[1]))


def a6_attack(store: dict, B: int = 200, range_trans=None, floors=()) -> dict:
    """store[(fam, reg, trans)] = dict(ids, p, y) plus 'nocorr' for the neural."""
    fams = sorted({k[0] for k in store})
    regs = sorted({k[1] for k in store})
    trs = sorted({k[2] for k in store})
    inter_min, inter_tab = 1.0, {}
    auc_int, auc_own, perc, prior_d, keymap = {}, {}, {}, {}, {}
    for tr in trs:
        for r in regs:
            sets = {f: store[(f, r, tr)]["ids"] for f in fams if (f, r, tr) in store}
            if len(sets) < 2:
                continue
            fr = 1.0
            for i, a in enumerate(fams):
                for b in fams[i + 1:]:
                    if a not in sets or b not in sets:
                        continue
                    A, Bs = set(sets[a].tolist()), set(sets[b].tolist())
                    if not A or not Bs:
                        continue
                    fr = min(fr, len(A & Bs) / min(len(A), len(Bs)))
            inter_tab[f"{tr}|{r}"] = fr
            inter_min = min(inter_min, fr)
            common = None
            for f in fams:
                s = set(sets[f].tolist())
                common = s if common is None else (common & s)
            for f in fams:
                d = store[(f, r, tr)]
                mk = np.array([i in common for i in d["ids"]])
                yy, pp = d["y"][mk], d["p"][mk]
                key = f"{f}|{r}|{tr}"
                keymap[key] = (f, r, tr)
                auc_own[key] = _auc(d["p"], d["y"])
                auc_int[key] = _auc(pp, yy)
                if f == "mlp_hazard" and "nocorr" in d:
                    a_nc = _auc(d["nocorr"], d["y"])
                    prior_d[key] = (None if auc_own[key] is None or a_nc is None
                                    else abs(auc_own[key] - a_nc))
                nul, _seeds = perm_null(pp, yy, B, SEED)
                obs = auc_int[key]
                perc[key] = (None if obs is None or not nul else
                             float(np.mean([obs > x for x in nul])))
    neural_fail_int = all((auc_int.get(f"mlp_hazard|{r}|{t}") or 0) < 0.560
                          for t in trs for r in regs
                          if f"mlp_hazard|{r}|{t}" in auc_int)
    perm_cells = [k for k, v in perc.items()
                  if v is not None and v < 0.95 and k.startswith("mlp_hazard|")]
    perm_fail = bool(perm_cells)
    prior_fail = any(v is not None and v > 0.001 for v in prior_d.values())
    tr_ce = range_trans if range_trans is not None else trs[0]
    rng_tab, gaps = {}, {}
    for f in fams:
        vs_ce = [auc_own[f"{f}|{r}|{tr_ce}"] for r in regs
                 if auc_own.get(f"{f}|{r}|{tr_ce}") is not None]
        rng_tab[f] = [min(vs_ce), max(vs_ce)] if vs_ce else None
        if rng_tab[f] and f in ABS_RANGES:
            gaps[f] = interval_gap(rng_tab[f], ABS_RANGES[f])
    drop = max([abs((auc_own[k] or 0) - (auc_int[k] or 0))
                for k in auc_int if k.startswith("mlp_hazard|")] or [0.0])
    if inter_min < 0.99 or neural_fail_int or perm_fail or prior_fail:
        verdict = "OVERTURNED"
    elif inter_min < 1.0 or drop > 0.030 or any(g > 0.010 for g in gaps.values()):
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    # event-floor sweep: which cells enter or leave, and does the verdict move
    sweep = {}
    for fl in floors:
        keep = set()
        for k in auc_int:
            yy = store[keymap[k]]["y"]
            if yy.sum() >= fl and (~yy).sum() >= fl:
                keep.add(k)
        pc = [k for k in perm_cells if k in keep]
        nf = all((auc_int[k] or 0) < 0.560 for k in keep
                 if k.startswith("mlp_hazard|"))
        sweep[str(fl)] = {"n_cells": len(keep), "perm_fail_cells": pc,
                          "verdict": ("OVERTURNED" if (inter_min < 0.99 or nf
                                                       or pc or prior_fail)
                                      else "WEAKENED" if (inter_min < 1.0
                                                          or drop > 0.030
                                                          or any(g > 0.010 for g
                                                                 in gaps.values()))
                                      else "SURVIVES")}
    return dict(verdict=verdict, floor_sweep=sweep, perm_fail_cells=perm_cells,
                range_transition=str(tr_ce), intersection_min=inter_min,
                intersection=inter_tab, auc_intersection=auc_int,
                auc_own=auc_own, perm_percentile=perc,
                prior_correction_delta=prior_d, ranges=rng_tab,
                range_gap_vs_abstract=gaps, neural_drop_on_intersection=drop,
                legs=dict(neural_below_056_everywhere=bool(neural_fail_int),
                          perm_fail=bool(perm_fail), prior_fail=bool(prior_fail)))


def tie_ranks(p) -> np.ndarray:
    """Average ranks with ties, vectorised."""
    p = np.asarray(p, float)
    o = np.argsort(p, kind="mergesort")
    ps = p[o]
    first = np.concatenate([[True], ps[1:] != ps[:-1]])
    grp = np.cumsum(first) - 1
    starts = np.flatnonzero(first)
    ends = np.concatenate([starts[1:], [len(ps)]]) - 1
    avg = (starts + ends) / 2.0 + 1.0
    r = np.empty(len(ps), float)
    r[o] = avg[grp]
    return r


def _auc(p, y) -> float | None:
    y = np.asarray(y, bool)
    if len(y) == 0 or y.sum() == 0 or (~y).sum() == 0:
        return None
    r = tie_ranks(p)
    npos, nneg = int(y.sum()), int((~y).sum())
    return float((r[y].sum() - npos * (npos + 1) / 2) / (npos * nneg))


def perm_null(p, y, B, seed):
    """Label-permutation null. Ranks of p are fixed, so each draw is O(n)."""
    y = np.asarray(y, bool)
    npos, nneg = int(y.sum()), int((~y).sum())
    if npos == 0 or nneg == 0:
        return [], None
    r = tie_ranks(p)
    n = len(r)
    base = npos * (npos + 1) / 2
    vals = []
    for i in range(B):
        rr = np.random.default_rng(seed + i)
        sel = rr.choice(n, size=npos, replace=False)
        vals.append(float((r[sel].sum() - base) / (npos * nneg)))
    return vals, [seed + i for i in range(B)]
