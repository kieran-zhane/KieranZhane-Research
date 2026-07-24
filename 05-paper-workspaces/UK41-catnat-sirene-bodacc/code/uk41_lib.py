"""UK-41 shared helpers for the G1 panel freeze and the G2 estimator.

Imported by the numbered scripts 02..07. Everything deterministic, SEED=0.
"""

import hashlib
import json
import time
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
PANEL = PROC / "panel"
RES = WS / "results"
for d in (RAW, PROC, PANEL, RES):
    d.mkdir(parents=True, exist_ok=True)

UA = "UK41-g1g2-research/1.0 (academic research, public open data; kieranzhane@gmail.com)"
RETRIEVAL_DATE = "2026-07-24"

DAY = np.int32
NA_I32 = np.int32(-2147480000)
FAR_FUTURE = np.int32(2147480000)


def d2i(s):
    """Datetime series -> int32 days since 1970-01-01, NA -> NA_I32."""
    arr = pd.to_datetime(s, errors="coerce").to_numpy(dtype="datetime64[ns]")
    mask = np.isnat(arr)
    days = arr.astype("datetime64[D]").astype("int64")
    days[mask] = int(NA_I32)
    return days.astype(np.int32)


def date_i(txt):
    return np.int32(pd.Timestamp(txt).value // 86_400_000_000_000)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def http_download(url, dest, timeout=3600):
    if dest.exists() and dest.stat().st_size > 0:
        print(f"[cache] {dest.name} ({dest.stat().st_size:,} bytes)")
        return dest.stat().st_size
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    n = 0
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as r, open(dest, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
            n += len(chunk)
    print(f"[download] {dest.name}: {n:,} bytes in {time.time()-t0:,.0f}s")
    return n


# ---------------------------------------------------------------- NAF section

# NAF rev 2 division -> section letter (official INSEE structure).
NAF2_SECTIONS = {}
for div, sec in [((1, 3), "A"), ((5, 9), "B"), ((10, 33), "C"), ((35, 35), "D"),
                 ((36, 39), "E"), ((41, 43), "F"), ((45, 47), "G"), ((49, 53), "H"),
                 ((55, 56), "I"), ((58, 63), "J"), ((64, 66), "K"), ((68, 68), "L"),
                 ((69, 75), "M"), ((77, 82), "N"), ((84, 84), "O"), ((85, 85), "P"),
                 ((86, 88), "Q"), ((90, 93), "R"), ((94, 96), "S"), ((97, 98), "T"),
                 ((99, 99), "U")]:
    for d in range(div[0], div[1] + 1):
        NAF2_SECTIONS[d] = sec

SECTION_ORDER = list("ABCDEFGHIJKLMNOPQRSTU") + ["X"]
SECTION_CODE = {s: i for i, s in enumerate(SECTION_ORDER)}


def naf_section_codes(naf, nomenclature):
    """Vector NAF code + nomenclature -> int8 section code; non rev-2 or unparsable -> X."""
    div = pd.Series(naf, dtype="string").str.slice(0, 2)
    div = pd.to_numeric(div, errors="coerce")
    sec = div.map(NAF2_SECTIONS)
    is2 = pd.Series(nomenclature, dtype="string") == "NAFRev2"
    sec = sec.where(is2, other=pd.NA)
    codes = sec.map(SECTION_CODE).fillna(SECTION_CODE["X"]).astype(np.int8)
    return codes.to_numpy()


def dept_of(commune):
    """Commune code series -> department string ('01'..'95','2A','2B','971'..)."""
    c = pd.Series(commune, dtype="string")
    return c.str.slice(0, 3).where(c.str.startswith("97") | c.str.startswith("98"),
                                   c.str.slice(0, 2))


AGE_EDGES = np.array([0, 5 * 365, 15 * 365, 30 * 365, 10**9])  # days


def age_band(creation_days, t0_days):
    age = t0_days.astype(np.int64) - creation_days.astype(np.int64)
    return np.searchsorted(AGE_EDGES[1:-1], age, side="right").astype(np.int8)


SIZE_EDGES = np.array([100, 500, 5000])  # establishments alive at 2023-07-01


def size_band(counts):
    return np.searchsorted(SIZE_EDGES, counts, side="right").astype(np.int8)


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (float(centre - half), float(centre + half))


# ------------------------------------------------------------- the estimator


def first_events_by_siren(events, classes):
    """events: DataFrame siren,event_days,eclass. Returns sorted arrays for window queries."""
    ev = events[events["eclass"].isin(classes)][["siren", "event_days"]].dropna()
    ev = ev.sort_values(["siren", "event_days"])
    return ev["siren"].to_numpy(np.int64), ev["event_days"].to_numpy(np.int64)


def count_events_in_window(u_siren, t_start, t_end, ev_siren, ev_days):
    """For each row i: any event of u_siren[i] with t_start[i] < day <= t_end[i]."""
    order = np.argsort(u_siren, kind="stable")
    us = u_siren[order]
    lo = np.searchsorted(ev_siren, us, side="left")
    hi = np.searchsorted(ev_siren, us, side="right")
    out = np.zeros(len(u_siren), dtype=bool)
    ts = t_start[order]
    te = t_end[order]
    has = hi > lo
    idx = np.nonzero(has)[0]
    for i in idx:  # events are sparse: hi-lo small; loop only over rows with any event
        d = ev_days[lo[i]:hi[i]]
        if np.any((d > ts[i]) & (d <= te[i])):
            out[i] = True
    res = np.zeros(len(u_siren), dtype=bool)
    res[order] = out
    return res


def aggregate_cells(commune_idx, cell_id, y, n_cells, n_communes):
    """Per (commune, cell) counts and events, as compact arrays."""
    key = commune_idx.astype(np.int64) * n_cells + cell_id.astype(np.int64)
    uniq, inv = np.unique(key, return_inverse=True)
    n = np.bincount(inv, minlength=len(uniq))
    e = np.bincount(inv, weights=y.astype(np.float64), minlength=len(uniq))
    return {
        "commune_idx": (uniq // n_cells).astype(np.int32),
        "cell_id": (uniq % n_cells).astype(np.int32),
        "n": n.astype(np.int64),
        "e": e.astype(np.int64),
        "n_cells": int(n_cells),
        "n_communes": int(n_communes),
    }


def point_estimate(agg1, agg0):
    """Matched-cell excess and ratio from exposed (agg1) and control (agg0) aggregates."""
    C = agg1["n_cells"]
    n1 = np.bincount(agg1["cell_id"], weights=agg1["n"], minlength=C)
    e1 = np.bincount(agg1["cell_id"], weights=agg1["e"], minlength=C)
    n0 = np.bincount(agg0["cell_id"], weights=agg0["n"], minlength=C)
    e0 = np.bincount(agg0["cell_id"], weights=agg0["e"], minlength=C)
    cov = (n1 > 0) & (n0 > 0)
    N1 = n1[cov].sum()
    p1 = e1[cov].sum() / N1
    p0 = float(np.sum((n1[cov] / N1) * (e0[cov] / n0[cov])))
    return {
        "n_exposed": int(n1.sum()),
        "n_exposed_covered": int(N1),
        "events_exposed_covered": int(e1[cov].sum()),
        "n_control_matchedcells": int(n0[cov].sum()),
        "events_control_matchedcells": int(e0[cov].sum()),
        "cells_used": int(cov.sum()),
        "cells_exposed_total": int((n1 > 0).sum()),
        "coverage_share": float(N1 / n1.sum()) if n1.sum() else float("nan"),
        "p1": float(p1),
        "p0_matched": p0,
        "excess_per_1000": float((p1 - p0) * 1000),
        "rate_ratio": float(p1 / p0) if p0 > 0 else float("nan"),
        "p1_wilson95": wilson(int(e1[cov].sum()), int(N1)),
    }


def bootstrap_stats(agg_pairs, n_exp_communes, n_ctl_communes, reps=300, seed=SEED,
                    stat=None):
    """Commune-cluster bootstrap. agg_pairs: list of (agg1, agg0) sharing commune index
    spaces. stat: function(list of (excess, ratio) per pair) -> vector of statistics.
    Returns percentile intervals per statistic."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(reps):
        w1 = rng.multinomial(n_exp_communes, np.full(n_exp_communes, 1 / n_exp_communes)).astype(np.float64)
        w0 = rng.multinomial(n_ctl_communes, np.full(n_ctl_communes, 1 / n_ctl_communes)).astype(np.float64)
        vals = []
        for agg1, agg0 in agg_pairs:
            C = agg1["n_cells"]
            f1 = w1[agg1["commune_idx"]]
            f0 = w0[agg0["commune_idx"]]
            n1 = np.bincount(agg1["cell_id"], weights=agg1["n"] * f1, minlength=C)
            e1 = np.bincount(agg1["cell_id"], weights=agg1["e"] * f1, minlength=C)
            n0 = np.bincount(agg0["cell_id"], weights=agg0["n"] * f0, minlength=C)
            e0 = np.bincount(agg0["cell_id"], weights=agg0["e"] * f0, minlength=C)
            cov = (n1 > 0) & (n0 > 0)
            N1 = n1[cov].sum()
            if N1 == 0:
                vals.append((np.nan, np.nan))
                continue
            p1 = e1[cov].sum() / N1
            p0 = float(np.sum((n1[cov] / N1) * (e0[cov] / n0[cov])))
            vals.append((p1 - p0, p1 / p0 if p0 > 0 else np.nan))
        out.append(stat(vals) if stat else [v for pair in vals for v in pair])
    arr = np.array(out, dtype=float)
    lo = np.nanpercentile(arr, 2.5, axis=0)
    hi = np.nanpercentile(arr, 97.5, axis=0)
    se = np.nanstd(arr, axis=0, ddof=1)
    return lo, hi, se, arr


def save_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2, ensure_ascii=False, default=str))
    print(f"written {path}")


# ---------------------------------------------------- G2 estimand assembly
#
# Descriptive, cell-matched, calendar-anchored estimand at establishment level.
# Exposed  = establishment whose EXPOSURE commune (etab or siege) is in the cohort
#            certification-commune set, alive at the window start.
# Control  = establishment whose EXPOSURE commune is in the control set (no CatNat
#            act of any peril 2021-2025), alive at the window start.
# Outcome  = the parent SIREN has a BODACC opening judgment (liquidation,
#            redressement, sauvegarde, other opening) dated inside the window.
# Matching = direct standardisation of the control rate to the exposed joint
#            distribution over cells (sector x age x commune-size), point_estimate.

WIN = {  # inclusive [start, end] calendar windows
    "pre":      ("2021-01-01", "2022-12-31"),
    "post":     ("2023-01-01", "2024-12-31"),
    "post_ext": ("2023-01-01", "2025-12-31"),
    "post_1yr": ("2023-01-01", "2023-12-31"),
    "pre_1yr":  ("2022-01-01", "2022-12-31"),
}
OP_COLS = ["op1", "op2", "op3", "op4"]
DIM_N = {"sector": 22, "age": 4, "size": 4}
DIM_ALL = ["sector", "age", "size"]


def win_days(name):
    a, b = WIN[name]
    return int(date_i(a)), int(date_i(b))


def opened_in(u, start, end, cols=OP_COLS):
    """Boolean per row: any attached opening judgment in [start, end] (int days)."""
    y = np.zeros(len(u), dtype=bool)
    for c in cols:
        o = u[c].to_numpy()
        y |= (o >= start) & (o <= end)
    return y


def make_cells(section, age, size, dims):
    """Mixed-radix cell id over the requested matching dimensions."""
    code = np.zeros(len(section), dtype=np.int64)
    n = 1
    parts = {"sector": section, "age": age, "size": size}
    for d in DIM_ALL:
        if d in dims:
            code = code * DIM_N[d] + parts[d].astype(np.int64)
            n *= DIM_N[d]
    return code.astype(np.int32), int(n)


def _size_by_row(u, exposure_col, size_map):
    cats = u[exposure_col].cat.categories
    lut = np.array([size_map.get(str(c), 0) for c in cats], dtype=np.int8)
    codes = u[exposure_col].cat.codes.to_numpy()
    safe = np.where(codes >= 0, codes, 0)
    return lut[safe].astype(np.int8)


def group_rows(u, exposure_col, win_name, exp_index, ctl_index, size_map,
               y=None, size_row=None):
    """Split the universe into exposed / control row bundles for one window.

    Returns two dicts with row-aligned arrays (commune_idx into the fixed
    exp/ctl index, section, age, size, y) and the fixed commune counts. y and
    size_row may be precomputed and passed in to avoid recomputation."""
    start, _ = win_days(win_name)
    end = win_days(win_name)[1]
    creation = u["creation_days"].to_numpy()
    closure = u["closure_days"].to_numpy()
    alive = (creation <= start) & (closure > start)
    if y is None:
        y = opened_in(u, start, end)
    if size_row is None:
        size_row = _size_by_row(u, exposure_col, size_map)
    section = u["section_code"].to_numpy()
    age = age_band(creation, np.int64(start))
    expc = u[exposure_col]

    def bundle(mask, index_map):
        sub_codes = expc[mask].map(index_map)
        ci = sub_codes.to_numpy().astype(np.int32)
        m = mask.to_numpy() if hasattr(mask, "to_numpy") else mask
        return {
            "commune_idx": ci,
            "section": section[m],
            "age": age[m],
            "size": size_row[m],
            "y": y[m].astype(np.float64),
        }

    alive_s = pd.Series(alive, index=u.index)
    exp_mask = alive_s & expc.isin(list(exp_index))
    ctl_mask = alive_s & expc.isin(list(ctl_index))
    return (bundle(exp_mask, exp_index), bundle(ctl_mask, ctl_index),
            len(exp_index), len(ctl_index))


def aggregate(rows, dims, n_communes):
    cell, ncell = make_cells(rows["section"], rows["age"], rows["size"], dims)
    return aggregate_cells(rows["commune_idx"], cell, rows["y"], ncell, n_communes)


def mde_rate(p0, n_exposed, coverage, alpha=0.05, power=0.80):
    """Minimum detectable excess (per 1000) on the exposed covered arm, two-sided,
    control rate treated as known (conservative: exposed variance only)."""
    from math import sqrt
    za = 1.959963984540054  # z_{0.975}
    zb = 0.8416212335729143  # z_{0.80}
    n = n_exposed * coverage
    if n <= 0:
        return float("nan")
    se = sqrt(max(p0 * (1 - p0), 1e-12) / n)
    return float((za + zb) * se * 1000)
