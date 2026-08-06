"""A1, attacking C1: monthly claims-share minus exposure-share gap.

Register: attacks/ATTACK-REGISTER-V2.md section 3, A1. Both controls run FIRST
and the real data is only touched if both pass.

G = sum_m w(m) |g(m)| / sum_m w(m), w(m) = the month's claim count,
g(m) = RR2.0 share of that month's regime-attributed claims minus the RR2.0
share of in-force exposure in that month. Variants: V0 published, V1 ex-Ian and
ex-September/October, V2 within state, V3 contracts-in-force-at-month-start
denominator with unattributed claims forced to legacy.
OVERTURNED if G_min < 0.10 or any variant has g(m) < 0 in 3+ of 12 months.
WEAKENED if 0.10 <= G_min < 0.20. Otherwise SURVIVES.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p2lib as L  # noqa: E402

SEED = 0
MONTHS = pd.date_range("2022-01-01", "2023-01-01", freq="MS")
MB = np.array([(m - pd.Timestamp("1970-01-01")).days for m in MONTHS])
NM = 12


def _summarise(g, w, keep=None):
    k = np.isfinite(g) & (w > 0)
    if keep is not None:
        k = k & keep
    if not k.any():
        return np.nan, 0
    G = float((w[k] * np.abs(g[k])).sum() / w[k].sum())
    return G, int((g[k] < 0).sum())


def compute(eff_d, end_d, reg, st, clm_m, clm_reg, clm_st, clm_ian):
    """reg / clm_reg: 1 = RR2.0, 0 = legacy, 2 = unattributed."""
    su, si = np.unique(st, return_inverse=True)
    ns = len(su)
    csi = np.searchsorted(su, clm_st)
    ex = np.zeros((NM, ns, 2))
    nc = np.zeros((NM, 2))
    grp = si * 2 + reg
    for i in range(NM):
        a, b = MB[i], MB[i + 1]
        d = np.clip(np.minimum(end_d, b) - np.maximum(eff_d, a), 0, None)
        v = np.bincount(grp, weights=d.astype(float), minlength=ns * 2)
        ex[i] = v.reshape(ns, 2)[:, ::-1]      # column 0 RR2, 1 legacy
        inf = (eff_d <= a) & (end_d > a)
        u = np.bincount(grp[inf], minlength=ns * 2).reshape(ns, 2)[:, ::-1]
        nc[i] = u.sum(axis=0)
    cc = np.zeros((NM, ns, 3))
    cc_ni = np.zeros((NM, ns, 3))
    for j in range(3):
        m = clm_reg == j
        np.add.at(cc, (clm_m[m], csi[m], j), 1.0)
        m2 = m & (~clm_ian)
        np.add.at(cc_ni, (clm_m[m2], csi[m2], j), 1.0)
    cc = cc[:, :, [1, 0, 2]]                   # 0 RR2, 1 legacy, 2 unattributed
    cc_ni = cc_ni[:, :, [1, 0, 2]]

    def gap(cr, cl, er, el):
        cs = np.where(cr + cl > 0, cr / np.maximum(cr + cl, 1e-12), np.nan)
        es = np.where(er + el > 0, er / np.maximum(er + el, 1e-12), np.nan)
        return cs - es, cr + cl

    out = {}
    exp_p = ex.sum(axis=1)
    cc_p, ccni_p = cc.sum(axis=1), cc_ni.sum(axis=1)
    g0, w0 = gap(cc_p[:, 0], cc_p[:, 1], exp_p[:, 0], exp_p[:, 1])
    out["V0"] = _summarise(g0, w0) + (g0,)
    keep1 = np.ones(NM, bool)
    keep1[8] = keep1[9] = False
    g1, w1 = gap(ccni_p[:, 0], ccni_p[:, 1], exp_p[:, 0], exp_p[:, 1])
    out["V1"] = _summarise(g1, w1, keep1) + (g1,)
    Gs, ws, gm = [], [], []
    for s in range(ns):
        g, w = gap(cc[:, s, 0], cc[:, s, 1], ex[:, s, 0], ex[:, s, 1])
        G, _ = _summarise(g, w)
        if np.isfinite(G):
            Gs.append(G)
            ws.append(float(ex[:, s, :].sum()))
            gm.append(g)
    Gs, ws, gm = np.asarray(Gs), np.asarray(ws), np.asarray(gm)
    G2 = float((Gs * ws).sum() / ws.sum()) if len(Gs) else np.nan
    wcol = ws[:, None]
    den = np.nansum(np.where(np.isfinite(gm), wcol, 0.0), axis=0)
    g2 = np.nansum(np.where(np.isfinite(gm), gm * wcol, 0.0), axis=0) / np.where(
        den > 0, den, np.nan)
    out["V2"] = (G2, int(np.nansum(g2 < 0)), g2)
    g3, w3 = gap(cc_p[:, 0], cc_p[:, 1] + cc_p[:, 2], nc[:, 0], nc[:, 1])
    out["V3"] = _summarise(g3, w3) + (g3,)
    vs = ("V0", "V1", "V2", "V3")
    G_min = float(np.nanmin([out[v][0] for v in vs]))
    neg_max = max(out[v][1] for v in vs)
    out["G_min"], out["neg_max"] = G_min, neg_max
    out["verdict"] = ("OVERTURNED" if (G_min < 0.10 or neg_max >= 3)
                      else ("WEAKENED" if G_min < 0.20 else "SURVIVES"))
    return out


def arrays_real():
    pol, clm = L.load()
    ep = pd.Timestamp("1970-01-01")
    eff = ((pol["eff"] - ep).dt.days).to_numpy()
    end = ((pol["end"] - ep).dt.days).to_numpy()
    reg = np.where(pol["regime"].to_numpy() == "RR2", 1, 0)
    st = pol["state"].to_numpy().astype(str)
    tr = pol["tract"].to_numpy().astype(str)
    c = clm[(clm["dol"] >= MONTHS[0]) & (clm["dol"] < MONTHS[-1])]
    cm = ((c["dol"].dt.year - 2022) * 12 + c["dol"].dt.month - 1).to_numpy()
    cr = c["regime"].to_numpy()
    creg = np.where(cr == "RR2", 1, np.where(cr == "legacy", 0, 2))
    return dict(eff=eff, end=end, reg=reg, st=st, tr=tr, cm=cm, creg=creg,
                cst=c["state"].to_numpy().astype(str),
                cian=c["is_ian"].to_numpy(bool),
                ctr=c["tract"].to_numpy().astype(str))


def control_false(A):
    """Permute rateMethod labels across contracts within tract by month; each
    claim then takes the permuted label of a random in-force contract in its own
    tract-month, so regime carries no risk information within a tract-month."""
    rng = np.random.default_rng(SEED)
    tr_u, tr_i = np.unique(A["tr"], return_inverse=True)
    p = np.searchsorted(tr_u, A["ctr"])
    p = np.clip(p, 0, len(tr_u) - 1)
    ctr_i = np.where(tr_u[p] == A["ctr"], p, -1)
    reg_new = A["reg"].copy()
    creg_new = A["creg"].copy()
    for i in range(NM):
        a, b = MB[i], MB[i + 1]
        idx = np.flatnonzero((np.minimum(A["end"], b)
                              - np.maximum(A["eff"], a)) > 0)
        ti = tr_i[idx]
        o_rand = idx[np.lexsort((rng.random(len(idx)), ti))]
        o_base = idx[np.argsort(ti, kind="stable")]
        perm = A["reg"].copy()
        perm[o_base] = A["reg"][o_rand]
        reg_new[idx] = perm[idx]
        cnt = np.bincount(ti, minlength=len(tr_u)).astype(float)
        cr2 = np.bincount(ti, weights=(perm[idx] == 1).astype(float),
                          minlength=len(tr_u))
        p_t = np.where(cnt > 0, cr2 / np.maximum(cnt, 1.0), np.nan)
        p_m = float((perm[idx] == 1).mean()) if len(idx) else 0.5
        sel = np.flatnonzero((A["cm"] == i) & (A["creg"] != 2))
        pv = np.where((ctr_i[sel] >= 0)
                      & np.isfinite(p_t[np.clip(ctr_i[sel], 0, None)]),
                      p_t[np.clip(ctr_i[sel], 0, None)], p_m)
        creg_new[sel] = (rng.random(len(sel)) < pv).astype(int)
    return compute(A["eff"], A["end"], reg_new, A["st"], A["cm"], creg_new,
                   A["cst"], A["cian"])


IAN_SHARE = 0.9297      # real Ian share of RR2.0 W1 claims, RESULTS.md
BASE = 0.004
UNATTR = 0.043          # the register's stated unattributed share


def control_true(A):
    """Synthetic book on the real tract frame: highest-hazard 20 per cent of
    tracts renew in Q1, the rest uniformly over the year; claim hazard 10x in
    high-hazard tracts; one September catastrophe scaled to carry the same
    claim share Hurricane Ian carries in the real window."""
    rng = np.random.default_rng(SEED)
    tr_u, first = np.unique(A["tr"], return_index=True)
    tr_i = np.searchsorted(tr_u, A["tr"])
    n_t = np.bincount(tr_i, minlength=len(tr_u)).astype(float)
    st_t = A["st"][first]
    p = np.clip(np.searchsorted(tr_u, A["ctr"]), 0, len(tr_u) - 1)
    okc = tr_u[p] == A["ctr"]
    c_t = np.bincount(p[okc], minlength=len(tr_u)).astype(float)
    k = np.flatnonzero(n_t >= 20)
    n_k, st_k = n_t[k], st_t[k]
    rate = c_t[k] / n_k
    # "the highest-hazard 20 per cent of tracts": a rank selection, because
    # 82 per cent of tracts carry no 2022 claim so the 80th percentile is 0
    order = np.lexsort((-c_t[k], -rate))
    hi = np.zeros(len(k), bool)
    hi[order[:int(round(0.20 * len(k)))]] = True
    nk = n_k.astype(int)
    starts = np.concatenate(([0], np.cumsum(nk)))[:-1]
    rep = np.repeat(np.arange(len(k)), nk)
    rmonth = np.where(hi[rep], rng.integers(0, 3, len(rep)),
                      rng.integers(0, 12, len(rep)))
    haz = np.where(hi, 10.0, 1.0) * n_k
    cat = IAN_SHARE / (1.0 - IAN_SHARE) * (NM - 1)
    cm, cr, cs, ci = [], [], [], []
    for i in range(NM):
        lam = BASE * haz * (cat if i == 8 else 1.0)
        cnt = rng.poisson(lam)
        t = np.repeat(np.arange(len(k)), cnt)
        if not len(t):
            continue
        pick = (rng.random(len(t)) * n_k[t]).astype(int)
        con = starts[t] + np.minimum(pick, nk[t] - 1)
        cr.append((i >= rmonth[con]).astype(int))
        cm.append(np.full(len(t), i))
        cs.append(st_k[t])
        ci.append(np.full(len(t), i == 8))
    cm = np.concatenate(cm)
    cr = np.concatenate(cr)
    cs = np.concatenate(cs)
    ci = np.concatenate(ci)
    cr = np.where(rng.random(len(cr)) < UNATTR, 2, cr)
    eff2 = np.concatenate([np.full(len(rep), MB[0]), MB[rmonth]])
    end2 = np.concatenate([MB[rmonth], np.full(len(rep), MB[NM])])
    reg2 = np.concatenate([np.zeros(len(rep), int), np.ones(len(rep), int)])
    st2 = np.concatenate([st_k[rep], st_k[rep]])
    m = end2 > eff2
    return compute(eff2[m], end2[m], reg2[m], st2[m], cm, cr, cs, ci)


def main():
    print("=" * 74)
    print("A1 on C1  -  controls first")
    print("=" * 74)
    A = arrays_real()
    res = {"attack": "A1", "claim": "C1"}
    cf = control_false(A)
    print(f"  CLAIM-FALSE control: G_min={cf['G_min']:.4f} "
          f"neg_max={cf['neg_max']} -> {cf['verdict']}  "
          + " ".join(f"{v}={cf[v][0]:.3f}" for v in ("V0", "V1", "V2", "V3")))
    ct = control_true(A)
    print(f"  CLAIM-TRUE  control: G_min={ct['G_min']:.4f} "
          f"neg_max={ct['neg_max']} -> {ct['verdict']}  "
          + " ".join(f"{v}={ct[v][0]:.3f}" for v in ("V0", "V1", "V2", "V3")))
    for nm, r in (("control_false", cf), ("control_true", ct)):
        res[nm] = {"G_min": r["G_min"], "neg_max": r["neg_max"],
                   "verdict": r["verdict"],
                   "variants": {v: [r[v][0], r[v][1]] for v in
                                ("V0", "V1", "V2", "V3")}}
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    res["admissible"] = bool(ok)
    if not ok:
        res["verdict"] = "INADMISSIBLE"
        print("\n  ADMISSIBILITY FAILED - real data not touched.")
    else:
        r = compute(A["eff"], A["end"], A["reg"], A["st"], A["cm"], A["creg"],
                    A["cst"], A["cian"])
        res["real"] = {"G_min": r["G_min"], "neg_max": r["neg_max"],
                       "verdict": r["verdict"],
                       "variants": {v: [r[v][0], r[v][1]] for v in
                                    ("V0", "V1", "V2", "V3")},
                       "monthly_gap_V0": [None if not np.isfinite(x)
                                          else round(float(x), 4)
                                          for x in r["V0"][2]]}
        res["verdict"] = r["verdict"]
        print("\n  REAL: " + " ".join(f"{v}={r[v][0]:.4f}(neg {r[v][1]})"
                                      for v in ("V0", "V1", "V2", "V3")))
        print(f"  G_min={r['G_min']:.4f} -> {r['verdict']}")
    (L.RESULTS / "v2p2_att1.json").write_text(
        json.dumps(res, indent=2, default=float))
    return res


if __name__ == "__main__":
    main()
