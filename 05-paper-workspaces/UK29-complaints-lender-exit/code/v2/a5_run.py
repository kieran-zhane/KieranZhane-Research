"""A5: the uphold divergence as mechanical and unmatched. Controls first."""

import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2lib as V  # noqa: E402

NREP = 200
NBOOT = 2000
OUT = os.path.join(V.RESULTS, "v2_a5.json")

cc = V.load_panel()
fos = V.load_fos()
ev, exrows, post = V.build_events(cc)
exiter_firms = {cc.at[i, "nk"] for i in exrows}


def ols_period_fe(y, x, per, gcode, ng):
    """y ~ x + period dummies; slope with firm-clustered SE."""
    cats = np.unique(per)
    D = [x] + [(per == c).astype(float) for c in cats]
    X = np.column_stack(D)
    XtX = X.T @ X
    b = np.linalg.solve(XtX, X.T @ y)
    r = y - X @ b
    Xi = np.linalg.inv(XtX)
    u = X * r[:, None]
    Ug = np.zeros((ng, X.shape[1]))
    np.add.at(Ug, gcode, u)
    B = Ug.T @ Ug
    n, k = X.shape
    corr = (n - 1.0) / (n - k) * ng / (ng - 1.0)
    Vm = Xi @ B @ Xi * corr
    return float(b[0]), float(np.sqrt(Vm[0, 0])), r, X, b


def limb1(df):
    """Slope + exiters' mean residual (pp) with a firm-clustered CI."""
    g, ng = V.gcodes_of(df["nk"])
    y = df["fos_bc_upheld"].to_numpy(float)
    x = df["upheld_rate"].to_numpy(float)
    per = df["pidx"].to_numpy(int)
    slope, sse, r, X, b = ols_period_fe(y, x, per, g, ng)
    isex = df["nk"].isin(exiter_firms).to_numpy()
    if isex.sum() == 0:
        return slope, sse, np.nan, (np.nan, np.nan), 0
    res = r[isex]
    gg = g[isex]
    # firm-clustered interval on the exiters' mean residual
    uq = np.unique(gg)
    means = np.array([res[gg == u].mean() for u in uq])
    m = float(res.mean())
    se = float(means.std(ddof=1) / np.sqrt(len(uq))) if len(uq) > 1 else np.nan
    lo, hi = m - 1.959963985 * se, m + 1.959963985 * se
    return slope, sse, m * 100, (lo * 100, hi * 100), int(len(uq))


def decile_bin(vals, n_active):
    nb = 10 if n_active >= 50 else 5
    qs = np.quantile(vals, np.linspace(0, 1, nb + 1))
    qs[0], qs[-1] = -np.inf, np.inf
    e = np.unique(qs)
    return np.clip(np.searchsorted(e, vals, "right") - 1, 0, len(e) - 2)


def firm_side_gap(matched=True, exclude_count_form=False, seed=0):
    """Exiters' last three pre-exit rows against same-period comparators,
    optionally restricted to the exiter row's own intensity decile."""
    ex_idx = []
    for v in ev.values():
        ex_idx.extend(list(v["pre_indices"])[-3:])
    ex = cc.loc[ex_idx].copy()
    if exclude_count_form:
        ex = ex[ex["upheld_src"] != "from_counts"]
    ex = ex[ex["upheld_rate"].notna()]
    pool = cc[~cc["nk"].isin(exiter_firms)].copy()
    if exclude_count_form:
        pool = pool[pool["upheld_src"] != "from_counts"]
    pool = pool[pool["upheld_rate"].notna()]
    comp = []
    for t, g in ex.groupby("pidx"):
        pt = pool[pool["pidx"] == t]
        if not len(pt):
            continue
        if matched:
            allrows = cc[cc["pidx"] == t]
            bins = decile_bin(allrows["pctl"].to_numpy(float), len(allrows))
            bmap = dict(zip(allrows.index, bins))
            want = {bmap[i] for i in g.index}
            comp.append(pt[[bmap[i] in want for i in pt.index]])
        else:
            comp.append(pt)
    comp = pd.concat(comp) if comp else pool.iloc[:0]
    gap = float(comp["upheld_rate"].median() - ex["upheld_rate"].median())
    rng = np.random.default_rng(seed)
    exf = ex["nk"].unique()
    cf = comp["nk"].unique()
    bs = np.empty(NBOOT)
    exg = {f: ex.loc[ex["nk"] == f, "upheld_rate"].to_numpy() for f in exf}
    cg = {f: comp.loc[comp["nk"] == f, "upheld_rate"].to_numpy() for f in cf}
    for d in range(NBOOT):
        a = np.concatenate([exg[f] for f in rng.choice(exf, len(exf))])
        b = np.concatenate([cg[f] for f in rng.choice(cf, len(cf))])
        bs[d] = np.median(b) - np.median(a)
    return gap * 100, (float(np.percentile(bs, 2.5) * 100),
                       float(np.percentile(bs, 97.5) * 100)), \
        int(len(ex)), int(len(comp))


def fos_side_gap(seed=0):
    f = fos.copy()
    f["share"] = f["bankcredit_new"] / f["total_new"]
    f = f[(f["share"] >= 0.9) & f["bankcredit_upheld"].notna()]
    ex_keys = set()
    for key, (lab, yr, al) in __import__("uk29lib").FAILED_LENDERS.items():
        m = __import__("uk29lib").alias_mask(f["business"].str.lower(), al)
        sub = f[m]
        sub = sub[sub["pidx"] < __import__("uk29lib").pidx(f"{yr}_h1")]
        ex_keys |= set(sub.index)
    ex = f.loc[sorted(ex_keys)]
    pool = f.drop(index=sorted(ex_keys))
    comp = []
    for t, g in ex.groupby("pidx"):
        pt = pool[pool["pidx"] == t]
        if not len(pt):
            continue
        allr = f[f["pidx"] == t]
        bins = decile_bin(allr["total_new"].to_numpy(float), len(allr))
        bmap = dict(zip(allr.index, bins))
        want = {bmap[i] for i in g.index}
        comp.append(pt[[bmap[i] in want for i in pt.index]])
    comp = pd.concat(comp) if comp else pool.iloc[:0]
    return (float(ex["bankcredit_upheld"].median()
                  - comp["bankcredit_upheld"].median()) * 100,
            int(len(ex)), int(len(comp)))


def verdict(resid, resid_ci, gap, gap_ci):
    if resid < 5.0 or (resid_ci[0] <= 0 <= resid_ci[1]) \
            or gap < 5.0 or (gap_ci[0] <= 0 <= gap_ci[1]):
        return "OVERTURNED"
    if 5.0 <= resid < 10.0 or 5.0 <= gap < 10.0:
        return "WEAKENED"
    return "SURVIVES"


# --------------------------------------------------------------- controls
def synth_frame(rng, add_exiter_fos=0.0):
    df = cc[cc["upheld_rate"].notna() & cc["fos_bc_upheld"].notna()].copy()
    isex = df["nk"].isin(exiter_firms).to_numpy()
    base = rng.normal(0.42, 0.18, len(df)).clip(0.01, 0.99)
    base[isex] = np.clip(base[isex] - 0.16, 0.01, 0.99)
    fosr = 0.75 - 0.6 * base + rng.normal(0, 0.08, len(df))
    fosr[isex] += add_exiter_fos
    df["upheld_rate"] = base
    df["fos_bc_upheld"] = np.clip(fosr, 0.0, 1.0)
    return df


out = {"seed": 0, "nrep": NREP, "nboot": NBOOT}
rng = np.random.default_rng(0)
nF = 0
for rep in range(NREP):
    d = synth_frame(rng, 0.0)
    sl, se, m, ci, nc = limb1(d)
    if m < 5.0 or (ci[0] <= 0 <= ci[1]):
        nF += 1
print(f"CONTROL-F OVERTURNED {nF}/{NREP} (need >=190)")
out["control_F"] = {"overturned": nF, "need": 190, "passes": bool(nF >= 190)}

rng = np.random.default_rng(1)
nT = 0
for rep in range(NREP):
    d = synth_frame(rng, 0.20)
    sl, se, m, ci, nc = limb1(d)
    if m >= 15.0 and not (ci[0] <= 0 <= ci[1]):
        nT += 1
print(f"CONTROL-T SURVIVES(resid>=15pp) {nT}/{NREP} (need >=190)")
out["control_T"] = {"survives": nT, "need": 190, "passes": bool(nT >= 190)}
out["admissible"] = bool(out["control_F"]["passes"]
                         and out["control_T"]["passes"])
print("ADMISSIBLE:", out["admissible"])

# ------------------------------------------------------------------- real
d = cc[cc["upheld_rate"].notna() & cc["fos_bc_upheld"].notna()].copy()
sl, sse, m, ci, nclu = limb1(d)
gap_m, gap_ci, nex, ncomp = firm_side_gap(matched=True)
gap_u, gap_uci, _, _ = firm_side_gap(matched=False)
fg, nfe, nfc = fos_side_gap()
out["real"] = {
    "rows_both": int(len(d)),
    "slope_fos_on_firm": sl, "slope_cluster_se": sse,
    "slope_ci": [sl - 1.96 * sse, sl + 1.96 * sse],
    "exiter_mean_residual_pp": m, "residual_ci_pp": list(ci),
    "residual_clusters": nclu,
    "firm_side_gap_matched_pp": gap_m, "firm_side_gap_matched_ci": list(gap_ci),
    "firm_side_gap_unmatched_pp": gap_u,
    "matched_exiter_rows": nex, "matched_comparator_rows": ncomp,
    "fos_side_gap_matched_pp": fg, "fos_matched_exiter_rows": nfe,
    "fos_matched_comparator_rows": nfc,
    "verdict": verdict(m, ci, gap_m, gap_ci),
}
print("real:", {k: (round(v, 3) if isinstance(v, float) else v)
                for k, v in out["real"].items()})
with open(OUT, "w") as fh:
    json.dump(out, fh, indent=2, default=str)
print("wrote", OUT)
