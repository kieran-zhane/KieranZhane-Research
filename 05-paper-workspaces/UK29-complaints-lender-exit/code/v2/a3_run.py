"""A3: segment confound, segment derived by seeded k-means. Controls first."""

import json
import os
import sys

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2lib as V  # noqa: E402
import a1core as A  # noqa: E402

NREP = 200
OUT = os.path.join(V.RESULTS, "v2_a3.json")

cc = V.load_panel()
ev, exrows, post = V.build_events(cc)
ev_rows = [int(v["pre_indices"][-1]) for v in ev.values()]
ev4_rows = [int(v["pre_indices"][-5]) for v in ev.values()
            if len(v["pre_indices"]) >= 5]
z = cc["z"].to_numpy(float)
nk = cc["nk"].to_numpy()
per = cc["pidx"].to_numpy(int)
gcode, ng = V.gcodes_of(cc["nk"])

# ---------------------------------------------- firm features at the earliest
first = cc.sort_values("pidx").groupby("nk", as_index=False).head(1).copy()
first["fos_share"] = first["fos_bc_new"] / first["fos_total_new"]
med = first.groupby("period")["fos_share"].transform("median")
first["fos_share"] = first["fos_share"].fillna(med)
first["fos_share"] = first["fos_share"].fillna(first["fos_share"].median())
first["cr"] = first["closed"] / first["received"]
first["logrec"] = np.log1p(first["received"])
F = first[["fos_share", "upheld_rate", "cr", "logrec"]].copy()
for c in F.columns:
    F[c] = F[c].fillna(F[c].median())
X = ((F - F.mean()) / F.std(ddof=0)).to_numpy(float)
firm_ids = first["nk"].to_numpy()

labels = {}
for k in (2, 3, 4):
    km = KMeans(n_clusters=k, random_state=0, n_init=50).fit(X)
    labels[k] = dict(zip(firm_ids, km.labels_))

exiter_firms = sorted({nk[i] for i in ev_rows})


def cluster_col(k, mapping=None):
    m = mapping if mapping is not None else labels[k]
    return np.array([m.get(f, 0) for f in nk], int)


def fit_adj(case_idx, k, cl, riskset=True):
    """logit = alpha_cluster + beta z, firm-clustered CI on beta."""
    if riskset:
        drop = np.zeros(len(cc), bool)
        drop[post] = True
        m = ~drop
        y = np.zeros(len(cc))
        y[case_idx] = 1.0
        rows = np.where(m)[0]
    else:
        exf = {nk[i] for i in case_idx}
        m = np.array([f not in exf for f in nk])
        rows = np.concatenate([np.where(m)[0], np.asarray(case_idx)])
        y = np.zeros(len(cc))
        y[case_idx] = 1.0
    zz = z[rows]
    yy = y[rows]
    cl_r = cl[rows]
    D = [np.ones(len(rows)), zz]
    for j in range(1, k):
        D.append((cl_r == j).astype(float))
    Xd = np.column_stack(D)
    orr, lo, hi, beta, se, conv = V.fit_or(Xd, yy, gcode[rows], ng, col=1)
    return orr, lo, hi, conv


def unadj(case_idx, riskset=True):
    if riskset:
        m = np.ones(len(cc), bool)
        m[post] = False
        rows = np.where(m)[0]
    else:
        exf = {nk[i] for i in case_idx}
        m = np.array([f not in exf for f in nk])
        rows = np.concatenate([np.where(m)[0], np.asarray(case_idx)])
    y = np.zeros(len(cc))
    y[case_idx] = 1.0
    Xd = np.column_stack([np.ones(len(rows)), z[rows]])
    return V.fit_or(Xd, y[rows], gcode[rows], ng, col=1)[0]


def verdict_of(vals):
    """vals: {k: (or, lo, hi)} at h=0."""
    for k, (o, lo, hi) in vals.items():
        if o <= 2.25 or (lo is not None and hi is not None
                         and lo <= 1.0 <= hi):
            return "OVERTURNED"
    if all(o > 4.00 and not (lo <= 1.0 <= hi) for o, lo, hi in vals.values()):
        return "SURVIVES"
    return "WEAKENED"


def synth_events(rng, mode, cl2):
    """One event per real event period from the stated control DGP."""
    out, used = [], set()
    for r0 in ev_rows:
        t = per[r0]
        rows = [int(x) for x in np.where(per == t)[0] if nk[x] not in used]
        if not rows:
            continue
        if mode == "F":
            eta = -6.0 + 2.5 * (cl2[rows] == MODAL).astype(float)
        else:
            eta = -6.0 + np.log(6.5) * z[rows]
        w = 1.0 / (1.0 + np.exp(-np.clip(eta, -30, 30)))
        w = w / w.sum()
        pick = int(rng.choice(rows, p=w))
        used.add(nk[pick])
        out.append(pick)
    return out


cl_k = {k: cluster_col(k) for k in (2, 3, 4)}
modal_by_k = {k: int(pd.Series([labels[k][f] for f in exiter_firms]).mode()[0])
              for k in (2, 3, 4)}
MODAL = modal_by_k[2]

out = {"seed": 0, "nrep": NREP}

# ---------------------------------------------------------------- CONTROL-F
rng = np.random.default_rng(0)
nF = 0
for rep in range(NREP):
    e = synth_events(rng, "F", cl_k[2])
    vals = {k: fit_adj(e, k, cl_k[k])[:3] for k in (2, 3, 4)}
    if verdict_of(vals) == "OVERTURNED":
        nF += 1
print(f"CONTROL-F OVERTURNED {nF}/{NREP} (need >=190)")
out["control_F"] = {"overturned": nF, "need": 190, "passes": bool(nF >= 190)}

# ---------------------------------------------------------------- CONTROL-T
rng = np.random.default_rng(1)
nT = 0
nT_verdict = 0
nT_within15 = 0
vT = []
uT, aT = [], []
for rep in range(NREP):
    perm = {k: dict(zip(firm_ids, rng.permutation(
        [labels[k][f] for f in firm_ids]))) for k in (2, 3, 4)}
    clp = {k: cluster_col(k, perm[k]) for k in (2, 3, 4)}
    e = synth_events(rng, "T", clp[2])
    vals = {k: fit_adj(e, k, clp[k])[:3] for k in (2, 3, 4)}
    u = unadj(e)
    v = verdict_of(vals)
    uT.append(u)
    aT.append(vals[2][0])
    w15 = all(abs(x[0] - u) / u <= 0.15 for x in vals.values())
    nT_verdict += int(v == "SURVIVES")
    nT_within15 += int(w15)
    vT.append(v)
    nT += int(v == "SURVIVES" and w15)
from collections import Counter  # noqa: E402
print(f"CONTROL-T SURVIVES+within15pc {nT}/{NREP} (need >=190); "
      f"verdict SURVIVES {nT_verdict}, within-15pc {nT_within15}, "
      f"verdicts {dict(Counter(vT))}")
print(f"  median unadjusted OR in T panels {np.median(uT):.3f}; "
      f"median k=2 adjusted {np.median(aT):.3f}; "
      f"share unadjusted <= 4.00 {np.mean(np.array(uT) <= 4.0):.3f}")
out["control_T"] = {"survives": nT, "need": 190,
                    "verdict_survives_only": nT_verdict,
                    "within_15pc_only": nT_within15,
                    "verdict_counts": dict(Counter(vT)),
                    "median_unadjusted_or": float(np.median(uT)),
                    "median_adjusted_or_k2": float(np.median(aT)),
                    "share_unadjusted_le_4": float(np.mean(
                        np.array(uT) <= 4.0)),
                    "passes": bool(nT >= 190)}
out["admissible"] = bool(out["control_F"]["passes"]
                         and out["control_T"]["passes"])
print(f"ADMISSIBLE: {out['admissible']}")

# ------------------------------------------------------------------- the real
real = {"cluster_sizes": {}, "exiter_membership": {}, "modal_cluster": {},
        "h0": {}, "h4": {}, "cluster_only_or": {}}
for k in (2, 3, 4):
    sz = pd.Series(list(labels[k].values())).value_counts().sort_index()
    real["cluster_sizes"][k] = {int(i): int(v) for i, v in sz.items()}
    real["exiter_membership"][k] = {f: int(labels[k][f])
                                    for f in exiter_firms}
    real["modal_cluster"][k] = modal_by_k[k]
    o, lo, hi, _ = fit_adj(ev_rows, k, cl_k[k], riskset=True)
    real["h0"][k] = {"or": o, "ci": [lo, hi]}
    o4, lo4, hi4, _ = fit_adj(ev4_rows, k, cl_k[k], riskset=False)
    real["h4"][k] = {"or": o4, "ci": [lo4, hi4]}
    # cluster alone: OR for the exiters' modal cluster
    m = np.ones(len(cc), bool)
    m[post] = False
    rows = np.where(m)[0]
    y = np.zeros(len(cc))
    y[ev_rows] = 1.0
    Xd = np.column_stack([np.ones(len(rows)),
                          (cl_k[k][rows] == modal_by_k[k]).astype(float)])
    real["cluster_only_or"][k] = V.fit_or(Xd, y[rows], gcode[rows], ng,
                                          col=1)[0]
real["unadjusted_h0"] = unadj(ev_rows, riskset=True)
real["unadjusted_h4"] = unadj(ev4_rows, riskset=False)
real["verdict"] = verdict_of({k: (real["h0"][k]["or"],
                                  real["h0"][k]["ci"][0],
                                  real["h0"][k]["ci"][1]) for k in (2, 3, 4)})
print("real:", {k: round(real["h0"][k]["or"], 3) for k in (2, 3, 4)},
      "->", real["verdict"])
out["real"] = real
with open(OUT, "w") as fh:
    json.dump(out, fh, indent=2, default=str)
print("wrote", OUT)
