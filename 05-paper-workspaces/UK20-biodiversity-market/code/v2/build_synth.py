"""UK-20 v2: synthetic control registers.

Built from the real parcel, hectare and buyer structure of
data/raw/bng_sites_full.json.  Credited units are recomputed from assigned true
multipliers and rounded to two decimal places, hectares are already printed to
four, so the printed precision of a synthetic register matches the real one
exactly.  SEED = 0.

Nothing here is a result.  These registers exist only to show, before the real
data are touched, that each registered attack returns OVERTURNED on a case built
so its claim is false and SURVIVES on a case built so its claim is true.
"""
import copy
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402

SEED = 0
# lognormal fitted to the observed spread of u/h on the 1,457 single-parcel
# allocations of the real register
LOGN_MU, LOGN_SIGMA = 1.5592, 0.4470


def alloc_index(full):
    """Enumeration order of (site, allocation), the order register_tables uses."""
    rows = []
    for si, s in enumerate(full):
        for ai, a in enumerate(s.get("allocations") or []):
            ar = (a.get("habitats") or {}).get("areas") or []
            rows.append({"si": si, "ai": ai, "ref": s["referenceNumber"],
                         "dev_ref": a.get("developerReference"),
                         "real_units": float(a.get("areaUnits") or 0.0),
                         "parcels": [x["habitatReference"] for x in ar],
                         "ha": [float(x.get("size") or 0.0) for x in ar]})
    return pd.DataFrame(rows)


def draw_g(parcels, seed=SEED):
    rng = np.random.default_rng(seed)
    return {p: float(np.exp(rng.normal(LOGN_MU, LOGN_SIGMA)))
            for p in sorted(parcels)}


def synth_register(full, idx, m_true, tau=None, g_of=None, keep_subset=None,
                   seed=SEED):
    """Rewrite areaUnits as round(m * tau * sum_j g_j h_ij, 2).

    m_true and tau are arrays aligned with `idx`.  keep_subset, if given, is a
    boolean array over idx: allocations outside it are dropped from the
    synthetic register entirely.
    """
    allp = sorted({p for ps in idx.parcels for p in ps})
    if g_of is None:
        g_of = draw_g(allp, seed)
    tau = np.ones(len(idx)) if tau is None else np.asarray(tau, float)
    m_true = np.asarray(m_true, float)
    keep = np.ones(len(idx), bool) if keep_subset is None else np.asarray(keep_subset, bool)

    units = np.zeros(len(idx))
    for k, r in enumerate(idx.itertuples()):
        if r.real_units <= 0 or not r.parcels:
            continue
        base = sum(g_of[p] * round(h, 4) for p, h in zip(r.parcels, r.ha))
        units[k] = round(m_true[k] * tau[k] * base, 2)

    by_site = {}
    for k, r in enumerate(idx.itertuples()):
        by_site.setdefault(r.si, {})[r.ai] = (units[k], keep[k])
    new = []
    for si, s in enumerate(full):
        s2 = copy.copy(s)
        al = []
        for ai, a in enumerate(s.get("allocations") or []):
            u, kp = by_site.get(si, {}).get(ai, (0.0, False))
            if not kp:
                continue
            a2 = copy.copy(a)
            a2["areaUnits"] = float(u)
            al.append(a2)
        s2["allocations"] = al
        new.append(s2)
    return new, g_of, units


# --------------------------------------------------------------------------- #
# rung assignment helpers
# --------------------------------------------------------------------------- #
def components(idx):
    """Connected components of the parcel-allocation bipartite graph."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for k, r in enumerate(idx.itertuples()):
        union(("a", k), ("a", k))
        for p in r.parcels:
            union(("a", k), ("p", p))
    roots = [find(("a", k)) for k in range(len(idx))]
    ids = {r: i for i, r in enumerate(sorted(set(roots), key=repr))}
    return np.array([ids[r] for r in roots], dtype=int)


def assign_to_target(weights, target, groups=None, seed=SEED,
                     rungs=(1.0, 0.75, 0.5)):
    """Assign rungs to units (or to groups of units) so that the
    weight-weighted mean rung is as close to `target` as possible."""
    rng = np.random.default_rng(seed)
    w = np.asarray(weights, float)
    if groups is None:
        groups = np.arange(len(w))
    gu, ginv = np.unique(groups, return_inverse=True)
    gw = np.bincount(ginv, weights=w, minlength=len(gu))
    order = rng.permutation(len(gu))
    out = np.full(len(gu), rungs[0])
    cur = float(np.sum(gw * out) / np.sum(gw))
    lo = rungs[-1]
    for j in order:
        if cur <= target:
            break
        step = gw[j] * (out[j] - lo) / np.sum(gw)
        if cur - step >= target - 1e-9:
            out[j] = lo
            cur -= step
        else:
            need = (cur - target) * np.sum(gw) / gw[j]
            cand = [r for r in rungs if out[j] - r >= need - 1e-9]
            if cand:
                out[j] = max(cand)
                cur = float(np.sum(gw * out) / np.sum(gw))
    return out[ginv]


def two_rungs_per_parcel(idx, seed=SEED, rungs=(1.0, 0.75, 0.5)):
    """Assign a rung per allocation so that every parcel with two or more buyers
    carries at least two distinct rungs among its buyers."""
    rng = np.random.default_rng(seed)
    m = np.full(len(idx), np.nan)
    byp = {}
    for k, r in enumerate(idx.itertuples()):
        if len(r.parcels) == 1:
            byp.setdefault(r.parcels[0], []).append(k)
    for p in sorted(byp):
        ks = byp[p]
        if len(ks) == 1:
            m[ks[0]] = rungs[0]
            continue
        pick = rng.permutation(len(ks))
        for j, kk in enumerate(pick):
            m[ks[kk]] = rungs[j % 2]          # alternate top and second rung
    m[np.isnan(m)] = rungs[0]
    return m
