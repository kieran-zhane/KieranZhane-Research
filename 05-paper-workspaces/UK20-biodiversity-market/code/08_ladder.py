"""UK20 / SUS-1  G2 REDESIGN, step 1: recover the statutory spatial risk
multiplier from the register's own arithmetic, and name the headline.

WHY THIS EXISTS
The first G2 headline (the deprivation shift between permitting authority and
compensation district) was overturned by its own attack: deprivation in England
is urban, habitat land is rural, so any off-site market moves units to less
deprived districts mechanically.  That question is retired.  This script asks a
different one of the same open data, one with no such mechanical confound.

THE MECHANISM
The Statutory Biodiversity Metric applies a spatial risk multiplier to off-site
units (workbook sheet "G-3 Multipliers", cells S3:T6, read directly here rather
than quoted from memory):

    compensation inside the LPA boundary or NCA of the impact site       1.00
    outside the LPA or NCA of the impact site, but in a neighbouring one  0.75
    outside the LPA or NCA of the impact site and its neighbours          0.50

The Biodiversity Gain Sites Register does NOT publish this multiplier.  It does
publish, for every allocation, the biodiversity units credited to the
development and the hectares of each named gain-site habitat parcel conveyed to
it.  A parcel is a fixed piece of land with a fixed habitat type, condition,
strategic significance, difficulty and time-to-target: its undiscounted unit
density (units per hectare) is a property of the land, identical for every buyer.
The ONLY buyer-specific term in the statutory off-site calculation is the spatial
risk multiplier.  So for two developments buying from the same parcel, the ratio
of credited units per conveyed hectare IS the ratio of their spatial multipliers.

That makes the multiplier recoverable parcel by parcel, and with it the position
of the realised market on the statutory spatial hierarchy.  Nobody has done this;
the register has only ever been read as a list of sites.

THE NAMED HEADLINE STATISTIC, fixed here before any robustness or attack work:

    H = the credited-unit-weighted mean statutory spatial risk multiplier of the
        realised off-site biodiversity market, recovered from the register.

    reported with its economic form, the spatial risk premium
    P = (total gain-site biodiversity value conveyed) / (total units credited)
      = sum(u_i / m_i) / sum(u_i)

    and the wedge W = sum(u_i / m_i) - sum(u_i), the biodiversity value that is
    conveyed to developments and then discarded by the statutory discount.

H = 1 would mean a market that compensates inside the ecological area of the
loss.  H < 1 means the statute is classifying part of the market's delivery as
spatially risky and writing it down.

ESTIMATOR (deterministic, no randomness in the recovery itself)
Stage A, parcels: for every allocation citing exactly one area parcel, the
register's reported units (2 dp) and hectares (4 dp) bound the product
g*m within a closed interval.  For each parcel sweep the candidate gross density
g over all interval endpoints and pick the g that covers the most allocations
with some m in {1, 0.75, 0.5}; ties broken towards the HIGHEST mean multiplier,
which is conservative because it shrinks the estimated discount.
Stage A2, residual parcels: a parcel never sold on its own is still identified
from any allocation in which every OTHER cited parcel already has a density; the
same estimator runs on the residual units.  Iterated to a fixed point.
Stage B, allocations: any allocation whose cited area parcels all have a density
gets m = areaUnits / sum_j(ha_j * g_j), accepted only if the interval implied by
the register's own printed precision, propagated through the interval-identified
densities, contains a rung of the statutory ladder.

Parcels seen by only one buyer carry no within-parcel information and are
assigned m = 1.00 by the conservative tie-break.  That is a deliberate floor on
the discount, and it is the first thing 09_ladder_attack.py goes after.

SEED = 0, 4000-draw cluster bootstrap resampling whole gain sites.
Writes data/processed/ladder.parquet and results/ladder.json.
"""
import json
import time
import warnings
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

SEED = 0
NBOOT = 4000
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RES = ROOT / "results"
t0 = time.time()
out = {}

# --------------------------------------------------------------------------- #
# 0.  The statutory ladder, read from the statutory workbook, not from memory
# --------------------------------------------------------------------------- #
wb = openpyxl.load_workbook(RAW / "statutory_biodiversity_metric_1_0_4.xlsx",
                            data_only=True)
ws = wb["G-3 Multipliers"]
LADDER_ROWS = []
for r in range(4, 7):
    LADDER_ROWS.append((str(ws.cell(r, 19).value).strip(), float(ws.cell(r, 20).value)))
GRID = np.array(sorted({v for _, v in LADDER_ROWS}, reverse=True))
print("[0] statutory spatial risk ladder, from sheet G-3 of the metric workbook:")
for lab, v in LADDER_ROWS:
    print(f"      {v:.2f}   {lab}")
out["statutory_ladder"] = {lab: v for lab, v in LADDER_ROWS}
out["grid"] = [float(x) for x in GRID]
assert list(GRID) == [1.0, 0.75, 0.5], GRID

# --------------------------------------------------------------------------- #
# 1.  Allocation x area-parcel table straight from the register
# --------------------------------------------------------------------------- #
full = json.load(open(RAW / "bng_sites_full.json"))
allocs = pd.read_parquet(PROC / "allocations.parquet")

parcel_rows, alloc_rows = [], []
for s in full:
    for h in (s.get("improvements") or {}).get("areas", []) or []:
        parcel_rows.append({"parcel": h["habitatReference"], "ref": s["referenceNumber"],
                            "p_type": h.get("type"), "p_cond": h.get("condition"),
                            "p_itv": h.get("interventionType"),
                            "p_ha": float(h.get("size") or 0.0)})
    for a in s.get("allocations") or []:
        ar = (a.get("habitats") or {}).get("areas") or []
        alloc_rows.append({
            "ref": s["referenceNumber"], "dev_ref": a.get("developerReference"),
            "area_units": float(a.get("areaUnits") or 0.0),
            "n_area_parcels": len(ar),
            "alloc_ha": float(sum(float(x.get("size") or 0.0) for x in ar)),
            "parcels": [x["habitatReference"] for x in ar],
            "parcel_ha": [float(x.get("size") or 0.0) for x in ar],
        })
P = pd.DataFrame(parcel_rows)
A = pd.DataFrame(alloc_rows)
print(f"\n[1] register: {len(full)} sites, {len(A)} allocations, "
      f"{len(P)} improvement area parcels")
out["sites"] = len(full)
out["allocations_total"] = len(A)
out["improvement_area_parcels"] = len(P)
out["allocations_with_area_units"] = int((A.area_units > 0).sum())
out["allocations_citing_area_parcels"] = int((A.n_area_parcels > 0).sum())
out["register_total_area_units"] = round(float(A.area_units.sum()), 4)

# --------------------------------------------------------------------------- #
# 2.  Stage A: recover a gross unit density per parcel
# --------------------------------------------------------------------------- #
U_HALF = 0.005      # areaUnits published to 2 dp
H_HALF = 0.00005    # allocated hectares published to 4 dp

single = A[(A.n_area_parcels == 1) & (A.area_units > 0)].copy()
single["parcel"] = single.parcels.str[0]
single["ha"] = single.parcel_ha.str[0]
single = single[single.ha > 0].copy()
print(f"[2] Stage A: {len(single)} allocations cite exactly one area parcel with "
      f"positive units and hectares, over {single.parcel.nunique()} parcels")


def fit_parcel(gm_lo, gm_hi):
    """Given interval bounds on the product (g * m) for each allocation of one
    parcel, sweep g and return (g, glo, ghi, m array, covered mask).  Covered
    means the register's published numbers are EXACTLY reproducible, to their own
    printed precision, by this g and some rung of the statutory ladder.
    [glo, ghi] is the exact feasible set of g under the chosen assignment, and is
    carried forward so that no allocation is ever judged off-ladder on a point
    estimate of a quantity that is only interval-identified."""
    n = len(gm_lo)
    lo = np.empty((n, len(GRID)))
    hi = np.empty((n, len(GRID)))
    for k, m in enumerate(GRID):
        lo[:, k] = gm_lo / m
        hi[:, k] = gm_hi / m
    ev = np.unique(np.concatenate([lo.ravel(), hi.ravel()]))
    cand = np.unique(np.concatenate([ev, (ev[:-1] + ev[1:]) / 2.0])) if len(ev) > 1 else ev
    best = None
    for g in cand:
        ok = (lo <= g) & (g <= hi)                       # (n, 3) feasibility
        cov = ok.any(axis=1)
        if not cov.any():
            continue
        ki = np.argmax(ok, axis=1)                       # GRID descends: first True = highest m
        mm = np.where(cov, GRID[ki], np.nan)
        key = (-int(cov.sum()), -float(np.nanmean(mm)), -float(g))
        if best is None or key < best[0]:
            gl = float(np.max(lo[np.arange(n), ki][cov]))
            gh = float(np.min(hi[np.arange(n), ki][cov]))
            best = (key, float(g), gl, gh, mm, cov)
    if best is None:
        return (np.nan, np.nan, np.nan,
                np.full(n, np.nan), np.zeros(n, bool))
    return best[1], best[2], best[3], best[4], best[5]


g_of, glo_of, ghi_of, srows = {}, {}, {}, []
for p, sub in single.groupby("parcel", sort=True):
    u = sub.area_units.to_numpy(float)
    h = sub.ha.to_numpy(float)
    g, gl, gh, m, cov = fit_parcel((u - U_HALF) / (h + H_HALF),
                                   (u + U_HALF) / np.maximum(h - H_HALF, 1e-12))
    if np.isfinite(g):
        g_of[p], glo_of[p], ghi_of[p] = g, gl, gh
    srows.append(sub.assign(g=g, g_lo=gl, g_hi=gh, m_stageA=m, covered=cov,
                            n_buyers=len(sub)))
S = pd.concat(srows, ignore_index=True)

# Stage A2: parcels never sold alone can still be identified from allocations in
# which every OTHER cited parcel already has a density.  Same estimator, applied
# to the residual units.  Iterated to a fixed point; deterministic, no randomness.
A["parcel_set"] = A.parcels.apply(tuple)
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
        sub_hi = float(sum(ghi_of[q] * (ha + H_HALF) for q, ha in known))
        sub_lo = float(sum(glo_of[q] * max(ha - H_HALF, 0.0) for q, ha in known))
        rl = (r.area_units - U_HALF) - sub_hi
        rh = (r.area_units + U_HALF) - sub_lo
        if rh <= 0:
            continue
        cand_rows.setdefault(p, []).append((max(rl, 0.0) / (ha_p + H_HALF),
                                            rh / max(ha_p - H_HALF, 1e-12)))
    added = 0
    for p in sorted(cand_rows):
        iv = np.array(cand_rows[p], float)
        g, gl, gh, m, cov = fit_parcel(iv[:, 0], iv[:, 1])
        if np.isfinite(g) and cov.all():
            g_of[p], glo_of[p], ghi_of[p] = g, gl, gh
            added += 1
    added_total += added
    print(f"    pass {passes}: identified {added} further parcel densities from residuals")
    if added == 0 or passes >= 5:
        break
print(f"    parcels with a recovered gross density: {len(g_of)} "
      f"({single.parcel.nunique()} from Stage A, {added_total} from residuals)")
print(f"    single-parcel allocations exactly reproduced by (g, ladder): "
      f"{int(S.covered.sum())} of {len(S)} = {S.covered.mean():.3f}")
out["stageA_single_parcel_allocations"] = len(S)
out["stageA_parcels"] = int(single.parcel.nunique())
out["stageA_parcels_with_g"] = len(g_of)
out["stageA2_extra_parcels"] = int(added_total)
out["stageA2_passes"] = int(passes)
out["stageA_exact_reproduction_rate"] = round(float(S.covered.mean()), 4)
out["stageA_parcels_with_2plus_buyers"] = int((S.groupby("parcel").size() >= 2).sum())

# --------------------------------------------------------------------------- #
# 3.  Stage B: an implied multiplier for every allocation whose parcels are known
# --------------------------------------------------------------------------- #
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
    d_hi = float(sum(ghi_of[p] * (ha + H_HALF) for p, ha in zip(r.parcels, r.parcel_ha)))
    d_lo = float(sum(glo_of[p] * max(ha - H_HALF, 0.0) for p, ha in zip(r.parcels, r.parcel_ha)))
    if d_lo <= 0 or d_mid <= 0:
        mrows.append((np.nan, np.nan, np.nan, np.nan, "zero denominator"))
        continue
    raw = r.area_units / d_mid
    m_lo = (r.area_units - U_HALF) / d_hi
    m_hi = (r.area_units + U_HALF) / d_lo
    feas = [float(x) for x in GRID if m_lo <= x <= m_hi]
    if not feas:
        mrows.append((raw, np.nan, m_lo, m_hi, "off ladder"))
    else:
        mrows.append((raw, max(feas), m_lo, m_hi,
                      "ok" if len(feas) == 1 else "ambiguous, took highest rung"))
A["m_raw"] = [x[0] for x in mrows]
A["m"] = [x[1] for x in mrows]
A["m_lo"] = [x[2] for x in mrows]
A["m_hi"] = [x[3] for x in mrows]
A["m_status"] = [x[4] for x in mrows]
A["n_buyers"] = [min([S.parcel.value_counts().get(p, 0) for p in r] or [0])
                 for r in A.parcels]
A["informative"] = A.n_buyers >= 2

res = A[A.m.notna()].copy()
print(f"[3] Stage B: multiplier resolved for {len(res)} of {len(A)} allocations "
      f"({100*len(res)/len(A):.1f} per cent), "
      f"{res.area_units.sum():.2f} of {A.area_units.sum():.2f} credited area units "
      f"({100*res.area_units.sum()/A.area_units.sum():.1f} per cent)")
print("    unresolved reasons:", A.loc[A.m.isna(), "m_status"].value_counts().to_dict())
out["resolved_allocations"] = len(res)
out["resolved_share_allocations"] = round(len(res) / len(A), 4)
out["resolved_area_units"] = round(float(res.area_units.sum()), 4)
out["resolved_share_area_units"] = round(float(res.area_units.sum() / A.area_units.sum()), 4)
out["unresolved_reasons"] = A.loc[A.m.isna(), "m_status"].value_counts().to_dict()
out["resolved_status"] = res.m_status.value_counts().to_dict()
out["resolved_ambiguous"] = int((res.m_status != "ok").sum())
out["unresolved_area_units"] = round(float(A.loc[A.m.isna(), "area_units"].sum()), 4)
print(f"    of the resolved, {out['resolved_ambiguous']} had more than one feasible rung "
      f"and were given the highest (conservative)")

# --------------------------------------------------------------------------- #
# 4.  THE HEADLINE
# --------------------------------------------------------------------------- #
res = res.merge(allocs[["ref", "dev_ref", "orig_lad24cd", "site_lad24cd", "cross_lad",
                        "dist_km", "orig_nm", "dest_nm", "body", "orig_ruc", "dest_ruc"]]
                .drop_duplicates(["ref", "dev_ref"]), on=["ref", "dev_ref"], how="left")


def headline(df):
    w = df.area_units.to_numpy(float)
    m = df.m.to_numpy(float)
    H = float(np.sum(w * m) / np.sum(w))
    gross = float(np.sum(w / m))
    return H, gross / float(np.sum(w)), gross - float(np.sum(w)), float(np.sum(w))


H, Pm, W, tot = headline(res)
# WITHDRAWN claim quoted as the claim under test or as a superseded label; not asserted.
print(f"\n[4] HEADLINE H = credited-unit-weighted mean spatial risk multiplier = {H:.4f}")
print(f"    spatial risk premium P = {Pm:.4f}  (gain-site value conveyed per unit credited)")
print(f"    wedge W = {W:.2f} biodiversity units conveyed and discarded, on "
      f"{tot:.2f} credited units")
out["headline_H"] = round(H, 6)
out["headline_premium"] = round(Pm, 6)
out["headline_wedge_units"] = round(W, 4)
out["headline_credited_units"] = round(tot, 4)

sh = res.groupby("m").area_units.sum() / res.area_units.sum()
cn = res.m.value_counts(normalize=True)
print("    tier shares (credited units / allocations):")
for m in GRID:
    print(f"      m={m:.2f}: {100*sh.get(m,0):5.1f}% of units, {100*cn.get(m,0):5.1f}% of allocations")
out["tier_share_units"] = {str(k): round(float(v), 4) for k, v in sh.items()}
out["tier_share_allocations"] = {str(k): round(float(v), 4) for k, v in cn.items()}

# cluster bootstrap on gain sites: sampling uncertainty in WHICH sites are on the
# register, holding the recovered multipliers fixed (measurement error in m is
# the business of 09_ladder_attack.py, not of this interval)
rng = np.random.default_rng(SEED)
sites_u = res.ref.unique()
idx = {r: res.index[res.ref == r].to_numpy() for r in sites_u}
draws = np.empty(NBOOT)
for b in range(NBOOT):
    pick = rng.choice(len(sites_u), len(sites_u), replace=True)
    rows = np.concatenate([idx[sites_u[j]] for j in pick])
    d = res.loc[rows]
    draws[b] = float(np.sum(d.area_units * d.m) / np.sum(d.area_units))
ci = (float(np.percentile(draws, 2.5)), float(np.percentile(draws, 97.5)))
se = float(draws.std(ddof=1))
print(f"    95% cluster bootstrap CI (resampling {len(sites_u)} gain sites): "
      f"[{ci[0]:.4f}, {ci[1]:.4f}], se {se:.4f}")
out["headline_ci95"] = [round(ci[0], 6), round(ci[1], 6)]
out["headline_se"] = round(se, 6)
out["headline_clusters_sites"] = int(len(sites_u))
out["headline_nboot"] = NBOOT

# the conservative floor: singleton parcels are forced to m = 1
inf = res[res.informative]
Hi, Pi, Wi, ti = headline(inf)
print(f"    on informative parcels only (>=2 buyers, {len(inf)} allocations, "
      f"{ti:.2f} units): H = {Hi:.4f}, premium {Pi:.4f}")
out["informative_allocations"] = len(inf)
out["informative_units"] = round(ti, 4)
out["informative_H"] = round(Hi, 6)
out["informative_premium"] = round(Pi, 6)

res.drop(columns=["parcels", "parcel_ha"]).to_parquet(PROC / "ladder.parquet", index=False)
A.drop(columns=["parcels", "parcel_ha"]).to_parquet(PROC / "ladder_all.parquet", index=False)
S.drop(columns=["parcels", "parcel_ha"]).to_parquet(PROC / "ladder_stageA.parquet", index=False)
pd.Series(g_of, name="g").rename_axis("parcel").to_frame().to_parquet(PROC / "parcel_g.parquet")
out["runtime_s"] = round(time.time() - t0, 1)
(RES / "ladder.json").write_text(json.dumps(out, indent=1, default=str))
print(f"\nwrote results/ladder.json, data/processed/ladder*.parquet  ({out['runtime_s']} s)")
