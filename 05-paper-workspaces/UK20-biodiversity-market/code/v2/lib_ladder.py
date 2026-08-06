"""UK-20 v2 adversarial run: shared estimator library.

Re-implements the paper's own recovery estimator (code/08_ladder.py, stages A,
A2 and B) as a callable so that it can be run unchanged on synthetic control
registers as well as on the real one.  Verified byte-for-byte against
results/ladder.json by code/v2/00_reproduce.py before any attack is run.

Nothing here changes the paper's estimator.  The only additions are keyword
switches that the attack register calls for (tie-break direction, candidate
ladder, unit currency, printed-precision restriction); every default reproduces
the paper exactly.

SEED = 0 throughout.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RES = ROOT / "results"
V2 = ROOT / "code" / "v2"

U_HALF = 0.005      # areaUnits published to 2 dp
H_HALF = 0.00005    # allocated hectares published to 4 dp
STATUTORY = np.array([1.0, 0.75, 0.5])

MODULE_UNIT_FIELD = {"areas": "areaUnits",
                     "hedgerows": "hedgerowUnits",
                     "watercourses": "watercoursesUnits"}


# --------------------------------------------------------------------------- #
# register -> allocation table
# --------------------------------------------------------------------------- #
def register_tables(full, modules=("areas",)):
    """Allocation table in the shape 08_ladder.py builds it.

    modules=("areas",) reproduces the paper.  Adding hedgerows and watercourses
    pools the three currencies into one recovery, which is the A2 grid's
    'unit currency' dimension.
    """
    alloc_rows = []
    for s in full:
        for a in s.get("allocations") or []:
            hb = a.get("habitats") or {}
            parcels, parcel_ha, units, nfields = [], [], 0.0, 0
            for mod in modules:
                lst = hb.get(mod) or []
                u = float(a.get(MODULE_UNIT_FIELD[mod]) or 0.0)
                units += u
                if u > 0:
                    nfields += 1
                for x in lst:
                    parcels.append(x["habitatReference"])
                    parcel_ha.append(float(x.get("size") or 0.0))
            alloc_rows.append({
                "ref": s["referenceNumber"], "dev_ref": a.get("developerReference"),
                "area_units": units,
                "n_area_parcels": len(parcels),
                "alloc_ha": float(sum(parcel_ha)),
                "parcels": parcels, "parcel_ha": parcel_ha,
                "u_half": U_HALF * max(nfields, 1),
            })
    return pd.DataFrame(alloc_rows)


# --------------------------------------------------------------------------- #
# the paper's per-parcel density fit
# --------------------------------------------------------------------------- #
def fit_parcel(gm_lo, gm_hi, grid=STATUTORY, tiebreak="highest"):
    """08_ladder.py fit_parcel, with the tie-break direction exposed.

    tiebreak 'highest' is the paper: coverage first, then the highest mean
    multiplier, then the largest density.  'lowest' and 'mid' pick the lowest
    and the median feasible rung per allocation instead.
    """
    grid = np.asarray(sorted(np.asarray(grid, float), reverse=True), float)
    n = len(gm_lo)
    lo = np.empty((n, len(grid)))
    hi = np.empty((n, len(grid)))
    for k, m in enumerate(grid):
        lo[:, k] = gm_lo / m
        hi[:, k] = gm_hi / m
    ev = np.unique(np.concatenate([lo.ravel(), hi.ravel()]))
    cand = np.unique(np.concatenate([ev, (ev[:-1] + ev[1:]) / 2.0])) if len(ev) > 1 else ev
    best = None
    for g in cand:
        ok = (lo <= g) & (g <= hi)
        cov = ok.any(axis=1)
        if not cov.any():
            continue
        if tiebreak == "highest":
            ki = np.argmax(ok, axis=1)                 # grid descends: first True
            sgn = -1.0
        elif tiebreak == "lowest":
            ki = len(grid) - 1 - np.argmax(ok[:, ::-1], axis=1)
            sgn = +1.0
        elif tiebreak == "mid":
            ki = np.array([int(np.median(np.flatnonzero(r))) if r.any() else 0
                           for r in ok])
            sgn = -1.0
        else:
            raise ValueError(tiebreak)
        mm = np.where(cov, grid[ki], np.nan)
        key = (-int(cov.sum()), sgn * float(np.nanmean(mm)), -float(g))
        if best is None or key < best[0]:
            gl = float(np.max(lo[np.arange(n), ki][cov]))
            gh = float(np.min(hi[np.arange(n), ki][cov]))
            best = (key, float(g), gl, gh, mm, cov)
    if best is None:
        return (np.nan, np.nan, np.nan, np.full(n, np.nan), np.zeros(n, bool))
    return best[1], best[2], best[3], best[4], best[5]


def _pick_rung(feas, tiebreak):
    if tiebreak == "highest":
        return max(feas)
    if tiebreak == "lowest":
        return min(feas)
    return float(np.median(sorted(feas)))


# --------------------------------------------------------------------------- #
# the paper's estimator, stages A / A2 / B
# --------------------------------------------------------------------------- #
def estimate(A, grid=STATUTORY, tiebreak="highest", h_half=H_HALF, relprec=None):
    """Return (A with m columns, S stage-A table, g_of dict).

    A must carry ref, dev_ref, area_units, n_area_parcels, parcels, parcel_ha,
    u_half.  relprec, if given, restricts the Stage A identifying sample to
    allocations whose printed precision leaves less than that relative
    uncertainty (the pipeline's own 1c restriction).
    """
    A = A.copy()
    grid = np.asarray(sorted(np.asarray(grid, float), reverse=True), float)
    uh = A.u_half.to_numpy(float)

    single = A[(A.n_area_parcels == 1) & (A.area_units > 0)].copy()
    single["parcel"] = single.parcels.str[0]
    single["ha"] = single.parcel_ha.str[0]
    single = single[single.ha > 0].copy()
    if relprec is not None:
        keep = (single.u_half / single.area_units + h_half / single.ha) < relprec
        single = single[keep].copy()

    g_of, glo_of, ghi_of, srows = {}, {}, {}, []
    for p, sub in single.groupby("parcel", sort=True):
        u = sub.area_units.to_numpy(float)
        h = sub.ha.to_numpy(float)
        uhs = sub.u_half.to_numpy(float)
        g, gl, gh, m, cov = fit_parcel((u - uhs) / (h + h_half),
                                       (u + uhs) / np.maximum(h - h_half, 1e-12),
                                       grid, tiebreak)
        if np.isfinite(g):
            g_of[p], glo_of[p], ghi_of[p] = g, gl, gh
        srows.append(sub.assign(g=g, g_lo=gl, g_hi=gh, m_stageA=m, covered=cov,
                                n_buyers=len(sub)))
    S = pd.concat(srows, ignore_index=True) if srows else single.assign(covered=False)

    # Stage A2
    passes, added_total = 0, 0
    while True:
        passes += 1
        cand_rows = {}
        for r in A.itertuples():
            if r.area_units <= 0 or r.n_area_parcels == 0:
                continue
            unk = [p for p in r.parcels if p not in g_of]
            if len(unk) != 1:
                continue
            p = unk[0]
            ha_p = float(sum(ha for q, ha in zip(r.parcels, r.parcel_ha) if q == p))
            if ha_p <= 0:
                continue
            known = [(q, ha) for q, ha in zip(r.parcels, r.parcel_ha) if q != p]
            sub_hi = float(sum(ghi_of[q] * (ha + h_half) for q, ha in known))
            sub_lo = float(sum(glo_of[q] * max(ha - h_half, 0.0) for q, ha in known))
            rl = (r.area_units - r.u_half) - sub_hi
            rh = (r.area_units + r.u_half) - sub_lo
            if rh <= 0:
                continue
            cand_rows.setdefault(p, []).append((max(rl, 0.0) / (ha_p + h_half),
                                                rh / max(ha_p - h_half, 1e-12)))
        added = 0
        for p in sorted(cand_rows):
            iv = np.array(cand_rows[p], float)
            g, gl, gh, m, cov = fit_parcel(iv[:, 0], iv[:, 1], grid, tiebreak)
            if np.isfinite(g) and cov.all():
                g_of[p], glo_of[p], ghi_of[p] = g, gl, gh
                added += 1
        added_total += added
        if added == 0 or passes >= 5:
            break

    # Stage B
    mrows = []
    for r in A.itertuples():
        if r.area_units <= 0 or r.n_area_parcels == 0:
            mrows.append((np.nan, np.nan, np.nan, np.nan,
                          "no area units" if r.area_units <= 0 else "no parcel"))
            continue
        gs = [g_of.get(p) for p in r.parcels]
        if any(x is None for x in gs):
            mrows.append((np.nan, np.nan, np.nan, np.nan, "parcel density not identified"))
            continue
        d_mid = float(sum(g_of[p] * ha for p, ha in zip(r.parcels, r.parcel_ha)))
        d_hi = float(sum(ghi_of[p] * (ha + h_half) for p, ha in zip(r.parcels, r.parcel_ha)))
        d_lo = float(sum(glo_of[p] * max(ha - h_half, 0.0) for p, ha in zip(r.parcels, r.parcel_ha)))
        if d_lo <= 0 or d_mid <= 0:
            mrows.append((np.nan, np.nan, np.nan, np.nan, "zero denominator"))
            continue
        raw = r.area_units / d_mid
        m_lo = (r.area_units - r.u_half) / d_hi
        m_hi = (r.area_units + r.u_half) / d_lo
        feas = [float(x) for x in grid if m_lo <= x <= m_hi]
        if not feas:
            mrows.append((raw, np.nan, m_lo, m_hi, "off ladder"))
        else:
            mrows.append((raw, _pick_rung(feas, tiebreak), m_lo, m_hi,
                          "ok" if len(feas) == 1 else "ambiguous, took highest rung"))
    A["m_raw"] = [x[0] for x in mrows]
    A["m"] = [x[1] for x in mrows]
    A["m_lo"] = [x[2] for x in mrows]
    A["m_hi"] = [x[3] for x in mrows]
    A["m_status"] = [x[4] for x in mrows]
    vc = S.parcel.value_counts() if "parcel" in S else pd.Series(dtype=int)
    A["n_buyers"] = [min([vc.get(p, 0) for p in r] or [0]) for r in A.parcels]
    A["informative"] = A.n_buyers >= 2
    A.attrs["stageA_S"] = S
    A.attrs["g_of"] = g_of
    A.attrs["passes"] = passes
    A.attrs["a2_added"] = added_total
    return A, S, g_of


# --------------------------------------------------------------------------- #
# reproduction rate on a candidate ladder (09_ladder_attack.py fit_rate)
# --------------------------------------------------------------------------- #
def fit_rate(sp, grid, u_half=U_HALF, h_half=H_HALF):
    grid = np.asarray(sorted(np.asarray(grid, float), reverse=True), float)
    cov_n = tot = 0
    for _, sub in sp.groupby("parcel", sort=True):
        u = sub.u.to_numpy(float)
        h = sub.h.to_numpy(float)
        lo = ((u - u_half) / (h + h_half))[:, None] / grid[None, :]
        hi = ((u + u_half) / np.maximum(h - h_half, 1e-12))[:, None] / grid[None, :]
        ev = np.unique(np.concatenate([lo.ravel(), hi.ravel()]))
        cand = np.unique(np.concatenate([ev, (ev[:-1] + ev[1:]) / 2])) if len(ev) > 1 else ev
        best = 0
        for g in cand:
            c = int((((lo <= g) & (g <= hi)).any(axis=1)).sum())
            if c > best:
                best = c
        cov_n += best
        tot += len(sub)
    return cov_n / tot, tot


def single_parcel_table(full):
    """The 09_ladder_attack.py identifying sample (SP)."""
    rows = []
    for s in full:
        for a in s.get("allocations") or []:
            ar = (a.get("habitats") or {}).get("areas") or []
            if len(ar) == 1 and float(a.get("areaUnits") or 0) > 0 \
                    and float(ar[0].get("size") or 0) > 0:
                rows.append({"ref": s["referenceNumber"],
                             "dev_ref": a.get("developerReference"),
                             "parcel": ar[0]["habitatReference"],
                             "u": float(a["areaUnits"]), "h": float(ar[0]["size"])})
    return pd.DataFrame(rows)


def H_of(df, wcol="area_units", mcol="m"):
    w = df[wcol].to_numpy(float)
    m = df[mcol].to_numpy(float)
    return float(np.sum(w * m) / np.sum(w))


def P_of(df, wcol="area_units", mcol="m"):
    w = df[wcol].to_numpy(float)
    m = df[mcol].to_numpy(float)
    return float(np.sum(w / m) / np.sum(w))


def load_real():
    return json.load(open(RAW / "bng_sites_full.json"))
