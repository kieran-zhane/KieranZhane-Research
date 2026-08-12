"""UK-20 measurement stage: the joint spatial-temporal refit the adjudication
asks for, run to establish whether the data support it.

Model: u_i = m_i * tau_i * g_j * h_i within parcel j, with m in the statutory
spatial ladder {1, 0.75, 0.5} (workbook sheet G-3) and tau in the statutory
temporal column (workbook sheet G-4, 33 values 0.965^k, k = 0..32).  The
composite lattice is the 99 products m * tau.  Consistency is the paper's own
printed-precision criterion: units to 2 dp, hectares to 4 dp.

Sample: the A1 identifying set, allocations citing exactly one area parcel
with positive units and hectares, restricted to parcels with two or more such
buyers (207 parcels, 839.60 credited units).  This is the set on which the
buyer-invariance assumption is testable and on which A1 falsified it.

For each parcel the density g is swept over every interval endpoint and
midpoint of the composite lattice.  The chosen g maximises covered credited
units (the reading most favourable to the paper, as in the A1 run), then
minimises the total temporal steps k (most favourable to a spatial reading),
then maximises the mean spatial rung.  At the chosen g the script records,
per covered allocation, the full set of feasible (m, tau) pairs, and from it:

  - whether the spatial rung m is point-identified (unique across the set);
  - interval bounds on the credited-unit-weighted mean spatial multiplier,
    taking the per-allocation minimum and maximum feasible m;
  - the fitted composite c = m * tau under the stated convention.

A structural fact reported alongside: the composite model has a within-parcel
scale indeterminacy, (g, {k_i}) and (g * 0.965, {k_i - 1}) fit identically
whenever every k_i >= 1, so only ratios of composites are identified within a
parcel and the k-normalisation is a convention, exactly as the spatial-only
model's level was a tie-break.  SEED = 0.  Writes code/v2/_joint_refit.json.
"""
import json
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402

SEED = 0
t0 = time.time()
U_HALF, H_HALF = 0.005, 0.00005
STAT = np.array([1.0, 0.75, 0.5])

# ---- the temporal column, read from the workbook, verified against 0.965^k -- #
import openpyxl  # noqa: E402
wb = openpyxl.load_workbook(L.RAW / "statutory_biodiversity_metric_1_0_4.xlsx",
                            data_only=True)
g4 = next(s for s in wb.sheetnames if s.startswith("G-4"))
ws = wb[g4]
col = [c[0].value for c in ws.iter_rows(min_col=3, max_col=3)]
TAU = sorted({round(float(v), 10) for v in col
              if isinstance(v, (int, float)) and 0 < float(v) <= 1.0},
             reverse=True)
dev = max(abs(t - 0.965 ** k) for k, t in enumerate(TAU))
print(f"workbook sheet {g4!r}: {len(TAU)} temporal multipliers in column C, "
      f"max |value - 0.965^k| = {dev:.2e}")
K_OF = {round(t, 10): k for k, t in enumerate(TAU)}

# composite lattice with its (m, k) decompositions
PAIRS = [(m, k, m * t) for m in STAT for k, t in enumerate(TAU)]
C = np.array([c for _, _, c in PAIRS])
PM = np.array([m for m, _, _ in PAIRS])
PK = np.array([k for _, k, _ in PAIRS])

# ---- the A1 identifying sample --------------------------------------------- #
full = L.load_real()
rows = []
for s in full:
    for a in s.get("allocations") or []:
        ar = (a.get("habitats") or {}).get("areas") or []
        if len(ar) == 1 and float(a.get("areaUnits") or 0) > 0 \
                and float(ar[0].get("size") or 0) > 0:
            rows.append({"parcel": ar[0]["habitatReference"],
                         "u": float(a["areaUnits"]), "h": float(ar[0]["size"])})
SP = pd.DataFrame(rows)
grp = [(p, sub) for p, sub in SP.groupby("parcel", sort=True) if len(sub) >= 2]
tot_units = float(sum(s.u.sum() for _, s in grp))
print(f"identifying sample: {len(grp)} multi-buyer parcels, "
      f"{tot_units:.2f} credited units")


def fit_joint(u, h):
    """Sweep g over the composite lattice's interval endpoints; return the
    chosen g and, per allocation, the boolean feasibility matrix over PAIRS."""
    n = len(u)
    lo = ((u - U_HALF) / (h + H_HALF))[:, None] / C[None, :]     # (n, 99)
    hi = ((u + U_HALF) / np.maximum(h - H_HALF, 1e-12))[:, None] / C[None, :]
    ev = np.unique(np.concatenate([lo.ravel(), hi.ravel()]))
    cand = np.unique(np.concatenate([ev, (ev[:-1] + ev[1:]) / 2])) \
        if len(ev) > 1 else ev
    best = None
    for a in range(0, len(cand), 2000):
        gs = cand[a:a + 2000]                                    # (G,)
        ok = (lo[None, :, :] <= gs[:, None, None]) & \
             (gs[:, None, None] <= hi[None, :, :])               # (G, n, 99)
        cov = ok.any(axis=2)                                     # (G, n)
        cu = (cov * u[None, :]).sum(axis=1)                      # covered units
        # minimal k per covered allocation, summed (favour spatial-only)
        kmin = np.where(ok, PK[None, None, :], 99).min(axis=2)   # (G, n)
        ksum = np.where(cov, kmin, 0).sum(axis=1)
        # highest feasible m per covered allocation, averaged
        mmax = np.where(ok, PM[None, None, :], -1.0).max(axis=2)
        msum = np.where(cov, mmax, 0.0).sum(axis=1)
        for j in range(len(gs)):
            key = (-cu[j], ksum[j], -msum[j], -gs[j])
            if best is None or key < best[0]:
                best = (key, float(gs[j]), ok[j])
    return best[1], best[2]


rec = []
n_infeas = 0
u_infeas = 0.0
for p, sub in grp:
    u = sub.u.to_numpy(float)
    h = sub.h.to_numpy(float)
    g, ok = fit_joint(u, h)
    cov = ok.any(axis=1)
    if not cov.all():
        n_infeas += 1
        u_infeas += float(u[~cov].sum())
    for i in range(len(u)):
        if not cov[i]:
            rec.append({"parcel": p, "u": u[i], "covered": False})
            continue
        ms = sorted(set(PM[ok[i]]))
        ks = PK[ok[i]]
        # fitted pair under the convention: minimal k, then highest m
        cand_idx = np.flatnonzero(ok[i])
        order = sorted(cand_idx, key=lambda j: (PK[j], -PM[j]))
        j0 = order[0]
        rec.append({"parcel": p, "u": u[i], "covered": True,
                    "n_pairs": int(ok[i].sum()),
                    "m_set": ms, "m_unique": len(ms) == 1,
                    "m_min": float(min(ms)), "m_max": float(max(ms)),
                    "k_min": int(ks.min()),
                    "m_fit": float(PM[j0]), "k_fit": int(PK[j0]),
                    "c_fit": float(C[j0])})
R = pd.DataFrame(rec)
cvd = R[R.covered.fillna(False)].copy()

print(f"\nJOINT FIT, m x tau over the workbook lattices")
print(f"  parcels with every buyer fit: {len(grp) - n_infeas} of {len(grp)} "
      f"({(len(grp)-n_infeas)/len(grp):.4f})")
print(f"  credited units not coverable at the best joint density: "
      f"{1 - cvd.u.sum()/tot_units:.4f} of the {tot_units:.2f} "
      f"(A1's spatial-only figure was 0.1243)")

# identification of the spatial rung
u_cov = float(cvd.u.sum())
sh_alloc = float(cvd.m_unique.mean())
sh_units = float(cvd.loc[cvd.m_unique, "u"].sum() / u_cov)
H_lo = float((cvd.u * cvd.m_min).sum() / u_cov)
H_hi = float((cvd.u * cvd.m_max).sum() / u_cov)
H_c = float((cvd.u * cvd.c_fit).sum() / u_cov)
H_fit = float((cvd.u * cvd.m_fit).sum() / u_cov)
print(f"\nIDENTIFICATION OF THE SPATIAL RUNG ON THE COVERED SAMPLE "
      f"({u_cov:.2f} units)")
print(f"  m point-identified: {sh_alloc:.4f} of allocations, "
      f"{sh_units:.4f} of credited units")
print(f"  bounds on credited-unit-weighted mean m: [{H_lo:.4f}, {H_hi:.4f}] "
      f"(width {H_hi-H_lo:.4f})")
print(f"  composite H_c (m tau, k-minimal convention): {H_c:.4f}; "
      f"m under that convention: {H_fit:.4f}")
print(f"  distribution of feasible-m-set sizes (units): "
      f"{cvd.groupby(cvd.m_set.apply(len)).u.sum().round(2).to_dict()}")

# the scale indeterminacy: parcels where every covered buyer has k_min >= 1
kshift = cvd.groupby("parcel").k_min.min()
n_shift = int((kshift >= 1).sum())
print(f"\n  parcels whose fit shifts wholesale under g -> g*0.965, k -> k-1: "
      f"{n_shift} of {cvd.parcel.nunique()} "
      f"(only composite ratios are identified within parcel; the k "
      f"normalisation is a convention)")

out = {"date": "2026-08-08", "seed": SEED,
       "workbook_g4_sheet": g4, "n_tau": len(TAU),
       "max_dev_from_0965_powers": dev,
       "n_parcels": len(grp), "multi_buyer_units": round(tot_units, 2),
       "parcels_all_buyers_fit": len(grp) - n_infeas,
       "share_parcels_infeasible": round(n_infeas / len(grp), 4),
       "share_units_infeasible_parcels": round(u_infeas / tot_units, 4),
       "share_units_dropped": round(1 - u_cov / tot_units, 4),
       "covered_units": round(u_cov, 2),
       "m_point_identified_share_allocations": round(sh_alloc, 4),
       "m_point_identified_share_units": round(sh_units, 4),
       "H_spatial_bounds_covered": [round(H_lo, 4), round(H_hi, 4)],
       "H_composite_kmin_convention": round(H_c, 4),
       "H_m_kmin_convention": round(H_fit, 4),
       "m_set_size_units": {str(k): round(float(v), 2) for k, v in
                            cvd.groupby(cvd.m_set.apply(len)).u.sum().items()},
       "parcels_with_wholesale_k_shift": n_shift,
       "runtime_s": round(time.time() - t0, 1)}
(L.V2 / "_joint_refit.json").write_text(json.dumps(out, indent=1, default=str))
print(f"\nwrote code/v2/_joint_refit.json  ({out['runtime_s']} s)")
