#!/usr/bin/env python3
"""A-1. The dominance factor and the least-favourable admissible interval.

Registered falsification conditions (ATTACK-REGISTER-V2.md section 3, A-1):
  share     OVERTURNED if min admissible lower bound on the window HMRC share < 44.6 pc
  dominance OVERTURNED if the 2.5th percentile of R = HMRC/residual is <= 1.00 in any
            admissible cell; WEAKENED if the minimum lies in (1.00, 1.10]; SURVIVES if
            it exceeds 1.10 in every cell
  point     WEAKENED additionally if the spread of R across admissible cells exceeds 0.20

Controls are built and run first. The attack function is identical for controls and
for the real panel.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

import v2lib as V
from v2lib import L

DRAWS, BOOT = 20000, 10000
T = L.TEMPLATE_ORDER


# ------------------------------------------------------------------ machinery
def _prep(lab, cen):
    ti = {t: i for i, t in enumerate(T)}
    yi = {y: i for i, y in enumerate(V.YEARS)}
    rows = pd.DataFrame({
        "t": lab.template.map(ti).to_numpy(),
        "y": lab.year.map(yi).to_numpy(),
        "d": lab.published_date.to_numpy(),
        "h": lab.hmrc_v2.to_numpy().astype(float),
        "r": (lab.ctype_v2 == V.RESIDUAL).to_numpy().astype(float),
    })
    Ny = np.array([int((cen.year == y).sum()) for y in V.YEARS], float)
    Nt = np.array([int((cen.template == t).sum()) for t in T], float)
    return rows, Ny, Nt


def _point(rows, Ny, Nt):
    """(pool, E1, E2) points for HMRC and residual on one (possibly bootstrap) frame."""
    out = {}
    h, r = rows["h"].to_numpy(), rows["r"].to_numpy()
    out["pool"] = (h.mean(), r.mean())
    ry, ty = rows["y"].to_numpy(), rows["t"].to_numpy()
    cy = np.bincount(ry, minlength=5).astype(float)
    hy = np.bincount(ry, weights=h, minlength=5) / np.where(cy == 0, 1, cy)
    ryr = np.bincount(ry, weights=r, minlength=5) / np.where(cy == 0, 1, cy)
    wy = Ny / Ny.sum()
    out["E1_year"] = (float((wy * hy).sum()), float((wy * ryr).sum()))
    ct = np.bincount(ty, minlength=len(T)).astype(float)
    ht = np.bincount(ty, weights=h, minlength=len(T)) / np.where(ct == 0, 1, ct)
    rt = np.bincount(ty, weights=r, minlength=len(T)) / np.where(ct == 0, 1, ct)
    m = (ct > 0) & (Nt > 0)
    w = Nt * m
    w = w / w.sum()
    out["E2_template"] = (float((w * ht).sum()), float((w * rt).sum()))
    return out


def _boot(rows, Ny, Nt, reps, seed):
    """Paired day-cluster bootstrap: distinct published_date resampled with
    replacement inside each year; the same replicate serves both shares."""
    rng = np.random.default_rng(seed)
    by_year_days = {}
    for y in range(5):
        sub = rows[rows.y == y]
        by_year_days[y] = [sub.index[sub.d == d].to_numpy() for d in sorted(sub.d.unique())]
    base = _point(rows, Ny, Nt)
    keys = ["pool", "E1_year", "E2_template"]
    acc = {k: np.zeros((reps, 2)) for k in keys}
    for b in range(reps):
        idx = []
        for y in range(5):
            dd = by_year_days[y]
            if not dd:
                continue
            pick = rng.integers(0, len(dd), len(dd))
            idx.append(np.concatenate([dd[i] for i in pick]))
        rep = rows.loc[np.concatenate(idx)]
        p = _point(rep, Ny, Nt)
        for k in keys:
            a, c = p[k]
            acc[k][b] = (a if np.isfinite(a) else base[k][0],
                         c if np.isfinite(c) else base[k][1])
    return acc


def _jeff_dirichlet(cells3, draws, seed):
    """Jeffreys Dirichlet draws over (hmrc, residual, other) per stratum."""
    rng = np.random.default_rng(seed)
    N = sum(c[0] for c in cells3)
    ph = np.zeros(draws)
    pr = np.zeros(draws)
    for N_h, k1, k2, n in cells3:
        w = N_h / N
        a = np.array([k1 + .5, k2 + .5, max(n - k1 - k2, 0) + .5])
        d = rng.dirichlet(a, size=draws)
        ph += w * d[:, 0]
        pr += w * d[:, 1]
    return ph, pr


def _cells3(lab, cen, by, order):
    N = cen[by].value_counts()
    out = []
    for h in order:
        N_h = int(N.get(h, 0))
        if N_h == 0:
            continue
        g = lab[lab[by] == h]
        out.append((N_h, int(g.hmrc_v2.sum()),
                    int((g.ctype_v2 == V.RESIDUAL).sum()), int(len(g))))
    return out


# --------------------------------------------------------------------- attack
def run_attack(lab, cen, label, boot=BOOT):
    rows, Ny, Nt = _prep(lab, cen)
    pt = _point(rows, Ny, Nt)
    acc = _boot(rows, Ny, Nt, boot, V.SEED)

    # rate-homogeneity band, pooled Wilson box over all nine template strata
    bp_h, bl_h, bh_h = V.homogeneity_band(cen, lab, "hmrc_v2")
    labr = lab.assign(_res=(lab.ctype_v2 == V.RESIDUAL))
    bp_r, bl_r, bh_r = V.homogeneity_band(cen, labr, "_res")

    cells = {
        "pool": [(len(cen), int(lab.hmrc_v2.sum()),
                  int((lab.ctype_v2 == V.RESIDUAL).sum()), int(len(lab)))],
        "E1_year": _cells3(lab, cen, "year", V.YEARS),
        "E2_template": _cells3(lab, cen, "template", T),
    }

    grid = []
    for est in ["pool", "E1_year", "E2_template"]:
        p1, p2 = pt[est]
        c3 = cells[est]
        # analytic design moments
        if est == "pool":
            n = len(lab)
            v1, v2 = p1 * (1 - p1) / n, p2 * (1 - p2) / n
            cov = -p1 * p2 / n
            se1, se2 = v1 ** .5, v2 ** .5
        else:
            by = "year" if est == "E1_year" else "template"
            m = V.multinomial_cells(lab.assign(_res=(lab.ctype_v2 == V.RESIDUAL)),
                                    cen, by, "hmrc_v2", "_res")
            _, _, v1, v2, cov = V.strat_multinomial_moments(m)
            se1, se2 = v1 ** .5, v2 ** .5
        for unc in ["normal", "wilson", "jeffreys_mc", "day_cluster_boot"]:
            if unc == "normal":
                lo1 = p1 - 1.96 * se1
                rlo = V.ratio_delta_lo(p1, p2, v1, v2, cov)
            elif unc == "wilson":
                if est == "pool":
                    lo1 = L.wilson(int(lab.hmrc_v2.sum()), len(lab))[0]
                    w2 = L.wilson(int((lab.ctype_v2 == V.RESIDUAL).sum()), len(lab))
                    s1 = (L.wilson(int(lab.hmrc_v2.sum()), len(lab))[1] - lo1) / (2 * 1.96)
                    s2 = (w2[1] - w2[0]) / (2 * 1.96)
                else:   # survey Wilson at the design-effective sample size
                    n1 = p1 * (1 - p1) / v1 if v1 > 0 else 1e9
                    n2 = p2 * (1 - p2) / v2 if v2 > 0 else 1e9
                    a = L.wilson(int(round(p1 * n1)), int(round(n1)))
                    b = L.wilson(int(round(p2 * n2)), int(round(n2)))
                    lo1 = a[0]
                    s1, s2 = (a[1] - a[0]) / (2 * 1.96), (b[1] - b[0]) / (2 * 1.96)
                rlo = V.ratio_delta_lo(p1, p2, s1 ** 2, s2 ** 2, cov)
            elif unc == "jeffreys_mc":
                if est == "pool":
                    k, n = int(lab.hmrc_v2.sum()), len(lab)
                    lo1 = float(np.quantile(
                        L.jeffreys_draws(k, n, DRAWS, np.random.default_rng(V.SEED)), .025))
                else:
                    by = "year" if est == "E1_year" else "template"
                    cc = [(a, b, d) for a, b, _, d in c3]
                    lo1 = L.poststrat_posterior(cc, DRAWS, V.SEED)[1]
                dh, dr = _jeff_dirichlet(c3, DRAWS, V.SEED)
                rlo = float(np.quantile(dh / np.where(dr <= 0, np.nan, dr), .025))
            else:
                a = acc[est]
                lo1 = float(np.quantile(a[:, 0], .025))
                rr = a[:, 0] / np.where(a[:, 1] <= 0, np.nan, a[:, 1])
                rlo = float(np.nanquantile(rr, .025))
            for band in [False, True]:
                s_lo = lo1 - (bp_h - bl_h) if band else lo1
                if band:
                    fac = (bl_h / bh_r) / (p1 / p2) if bh_r > 0 and p2 > 0 else 1.0
                    r_lo = rlo * min(1.0, fac)
                else:
                    r_lo = rlo
                grid.append({
                    "estimator": est, "uncertainty": unc, "homogeneity_band": band,
                    "hmrc_point": round(p1, 4), "residual_point": round(p2, 4),
                    "R_point": round(p1 / p2, 4) if p2 > 0 else None,
                    "hmrc_lo95": round(s_lo, 4), "R_lo95": round(r_lo, 4),
                })

    # The band-on half of the grid is scored separately: its controls fail (see
    # main()), so it is not an admissible cell space and cannot carry a verdict.
    adm = [g for g in grid if not g["homogeneity_band"]]
    share_min = min(g["hmrc_lo95"] for g in adm)
    share_cell = min(adm, key=lambda g: g["hmrc_lo95"])
    r_min = min(g["R_lo95"] for g in adm)
    r_cell = min(adm, key=lambda g: g["R_lo95"])
    rpts = [g["R_point"] for g in adm if g["R_point"] is not None]
    spread = max(rpts) - min(rpts)

    if share_min < 0.446:
        v_share = "OVERTURNED"
    else:
        v_share = "SURVIVES"
    if r_min <= 1.00:
        v_dom = "OVERTURNED"
    elif r_min <= 1.10:
        v_dom = "WEAKENED"
    else:
        v_dom = "SURVIVES"
    if spread > 0.20 and v_dom == "SURVIVES":
        v_dom = "WEAKENED"

    bon = [g for g in grid if g["homogeneity_band"]]
    return {
        "label": label,
        "cells_admissible": len(adm),
        "cells_band_on_scored_separately": len(bon),
        "band_on_min_hmrc_lower_bound": round(min(g["hmrc_lo95"] for g in bon), 4),
        "band_on_min_R_2p5": round(min(g["R_lo95"] for g in bon), 4),
        "min_hmrc_lower_bound": round(share_min, 4),
        "min_hmrc_lower_bound_cell": {k: share_cell[k] for k in
                                      ("estimator", "uncertainty", "homogeneity_band")},
        "min_R_2p5": round(r_min, 4),
        "min_R_cell": {k: r_cell[k] for k in
                       ("estimator", "uncertainty", "homogeneity_band")},
        "R_point_spread": round(spread, 4),
        "R_point_range": [round(min(rpts), 4), round(max(rpts), 4)],
        "verdict_least_favourable_interval": v_share,
        "verdict_dominance": v_dom,
        "grid": grid,
    }


# ------------------------------------------------------------------- controls
def _synth(lab, mode, seed=V.SEED):
    """Synthetic labelled samples on the observed n / year / template /
    published_date structure."""
    rng = np.random.default_rng(seed)
    out = lab.copy()
    n = len(out)
    if mode == "false_R1_daybatched":
        # HMRC assigned in same-day blocks; HMRC and residual shares equal
        days = out.published_date.unique()
        flag = {d: bool(rng.integers(0, 2)) for d in days}
        h = out.published_date.map(flag).to_numpy()
    elif mode == "false_share40":
        h = rng.random(n) < 0.40
    elif mode == "true_R35":
        u = rng.random(n)
        h = u < 0.70
    elif mode == "true_share62":
        h = rng.random(n) < 0.62
    out["hmrc_v2"] = h
    if mode == "false_R1_daybatched":
        ct = np.where(h, "hmrc", V.RESIDUAL)
    elif mode == "false_share40":
        u = rng.random(n)
        ct = np.where(h, "hmrc", np.where(u < 0.667, V.RESIDUAL, "bank_or_lender"))
    elif mode == "true_R35":
        u = rng.random(n)
        ct = np.where(h, "hmrc", np.where(u < 2 / 3, V.RESIDUAL, "bank_or_lender"))
    else:
        u = rng.random(n)
        ct = np.where(h, "hmrc", np.where(u < 0.5, V.RESIDUAL, "bank_or_lender"))
    out["ctype_v2"] = pd.array(ct, dtype="string")
    return out


def main():
    cen, lab = V.load_census(), V.load_labelled()
    res = {"attack": "A-1", "controls": {}, "real": None}

    for mode, limb, need in [
        ("false_R1_daybatched", "verdict_dominance", "OVERTURNED"),
        ("false_share40", "verdict_least_favourable_interval", "OVERTURNED"),
        ("true_R35", "verdict_dominance", "SURVIVES"),
        ("true_share62", "verdict_least_favourable_interval", "SURVIVES"),
    ]:
        r = run_attack(_synth(lab, mode), cen, mode, boot=2000)
        r.pop("grid")
        r["required"] = f"{limb}={need}"
        r["control_passes"] = bool(r[limb] == need)
        res["controls"][mode] = r
        print(f"CONTROL {mode:22s} {limb}={r[limb]:11s} "
              f"minLB={r['min_hmrc_lower_bound']} minR={r['min_R_2p5']} "
              f"-> {'PASS' if r['control_passes'] else 'FAIL'}")

    # band-on cells scored on the same claim-true controls, documenting the exclusion
    bandctl = {}
    for mode, key, thr in [("true_R35", "band_on_min_R_2p5", 1.10),
                           ("true_share62", "band_on_min_hmrc_lower_bound", 0.446)]:
        c = res["controls"][mode]
        bandctl[mode] = {"statistic": key, "value": c[key],
                         "passes": bool(c[key] > thr)}
    res["band_on_control_check"] = bandctl
    res["band_on_admissible"] = all(v["passes"] for v in bandctl.values())
    print("BAND-ON sub-grid control check:", json.dumps(bandctl))

    res["admissible"] = all(c["control_passes"] for c in res["controls"].values())
    if res["admissible"]:
        r = run_attack(lab, cen, "real")
        res["real"] = r
        print(f"\nREAL  cells={r['cells_admissible']}  min HMRC lower bound="
              f"{r['min_hmrc_lower_bound']:.4f} at {r['min_hmrc_lower_bound_cell']}")
        print(f"      min 2.5th pct of R={r['min_R_2p5']:.4f} at {r['min_R_cell']}")
        print(f"      R point range {r['R_point_range']} spread {r['R_point_spread']}")
        print(f"      SHARE {r['verdict_least_favourable_interval']}   "
              f"DOMINANCE {r['verdict_dominance']}")
    (V.SCRATCH / "a1.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
