#!/usr/bin/env python3
"""A2. The specification range is hand assembled, not enumerated.

Full factorial D1 x D2 x D3 x D4:
  D1 denominator (3): households, n_uprn_distinct, n_cert_bus
  D2 numerator (4):   all detected; observed switchers; excluding known prior
                      heat pump; no prior certificate only
  D3 standardisation (1 + L): none, plus every admissible covariate set of A4
  D4 external rural reweighting (2): off, on (DESNZ table 1.5, 48.83% rural)

OVERTURNED if range_min < -0.034 or range_max > +0.125; WEAKENED if the escape
beyond [-0.024, +0.115] is between 0.000 and 0.010 at either end; SURVIVES if
the enumerated range is contained in [-0.024, +0.115].
Controls: WORLD-LODGE must OVERTURN; WORLD-NULL must SURVIVE.
"""
from __future__ import annotations

import json
import os
import time

import numpy as np
import pandas as pd

from v2common import (NUMERATOR_KEYS, PROC, RES, build_design,
                      concentration_index, covariate_lattice, covariate_pool,
                      load_frame, load_installs, make_world, numerator_masks,
                      per_lsoa, poisson_expected)

DESNZ_RURAL = 0.4883
STATED = (-0.024, 0.115)
ESCAPE = 0.010
# How the four numerator variants are represented inside a synthetic world.
# "global": one constant share per variant, so D2 carries no geography of its
#   own. This is what the register's WORLD-NULL requires ("the numerator
#   depends on nothing but household count").
# "per_lsoa": the real per-LSOA variant shares, which import the real
#   prior-certificate geography into a world built to have none.
SYNTH_SHARES = os.environ.get("UK15_SYNTH_SHARES", "global")
ONLY_TRUE_CONTROL = os.environ.get("UK15_ONLY_TRUE", "") == "1"


def denominators() -> list[str]:
    """Read at run time from the columns of lsoa_analysis.parquet."""
    import pyarrow.parquet as pq
    cols = set(pq.read_schema(PROC / "lsoa_analysis.parquet").names)
    return [c for c in ["households", "n_uprn_distinct", "n_cert_bus"]
            if c in cols]


def real_numerators(f: pd.DataFrame) -> dict:
    """Per-LSOA rural / urban counts for each of the four numerator variants,
    from the property-level rural flag the paper's own check uses."""
    m = load_installs()
    masks = numerator_masks(m)
    rf = (m["rural_flag"].fillna(0) > 0.5).to_numpy()
    out = {}
    for k, msk in masks.items():
        out[k] = {
            "rural": per_lsoa(f, m, msk & rf, "n"),
            "urban": per_lsoa(f, m, msk & (~rf), "n"),
        }
    return out


def synth_numerators(f: pd.DataFrame, shares: dict) -> dict:
    inst = f["installs"].to_numpy(float)
    rs = f["rural_share"].to_numpy(float)
    rs = np.where(np.isfinite(rs), rs, 0.0)
    out = {}
    for k in NUMERATOR_KEYS:
        n = inst * shares[k]
        out[k] = {"rural": n * rs, "urban": n * (1.0 - rs)}
    return out


def reweight(nr: np.ndarray, nu: np.ndarray, on: bool) -> np.ndarray:
    if not on:
        return nr + nu
    tot = nr.sum() + nu.sum()
    sr = nr.sum() / tot
    if sr <= 0 or sr >= 1:
        return nr + nu
    return nr * (DESNZ_RURAL / sr) + nu * ((1 - DESNZ_RURAL) / (1 - sr))


def run(f: pd.DataFrame, nums: dict, lattice: list, denoms: list) -> dict:
    rank = f["imd_rank"].to_numpy(float)
    cells = []
    specs = [None] + list(lattice)
    for covs in specs:
        if covs is None:
            mask = np.ones(len(f), dtype=bool)
            X = groups = None
        else:
            need = [c for c in covs if c != "lad19cd"]
            mask = (f[need].notna().all(axis=1).to_numpy().copy() if need
                    else np.ones(len(f), dtype=bool))
            if "lad19cd" in covs:
                mask &= f["lad19cd"].notna().to_numpy()
            d = f[mask]
            X, groups = build_design(d, covs)
        for dn in denoms:
            pop_full = f[dn].to_numpy(float)
            for nk in NUMERATOR_KEYS:
                for rw in (False, True):
                    y_full = reweight(nums[nk]["rural"], nums[nk]["urban"], rw)
                    ok = mask & np.isfinite(pop_full) & (pop_full > 0)
                    y, pop, rk = y_full[ok], pop_full[ok], rank[ok]
                    if y.sum() <= 0:
                        continue
                    if covs is None:
                        c = concentration_index(y, pop, rk)
                    else:
                        sub = ok[mask]
                        Xs = X[sub] if X is not None and X.shape[1] else None
                        gs = groups[sub] if groups is not None else None
                        if gs is not None:
                            gs = pd.factorize(gs)[0]
                        mu = poisson_expected(y, Xs, np.log(pop), gs)
                        c = concentration_index(y, mu, rk)
                    cells.append((float(c), dn, nk,
                                  "none" if covs is None else "+".join(covs),
                                  "reweighted" if rw else "raw"))
    cells.sort(key=lambda t: t[0])
    lo, hi = cells[0], cells[-1]
    rmin, rmax = round(lo[0], 4), round(hi[0], 4)
    v = "SURVIVES"
    if rmin < STATED[0] - ESCAPE or rmax > STATED[1] + ESCAPE:
        v = "OVERTURNED"
    elif rmin < STATED[0] or rmax > STATED[1]:
        v = "WEAKENED"
    return {"cells": len(cells), "range_min": rmin, "range_max": rmax,
            "argmin": {"denominator": lo[1], "numerator": lo[2],
                       "standardisation": lo[3], "rural": lo[4]},
            "argmax": {"denominator": hi[1], "numerator": hi[2],
                       "standardisation": hi[3], "rural": hi[4]},
            "verdict": v}


def main() -> dict:
    f = load_frame()
    pool = covariate_pool()
    lattice = covariate_lattice(pool)
    denoms = denominators()
    m = load_installs()
    masks = numerator_masks(m)
    n_all = per_lsoa(f, m, masks["all_detected"], "n")
    shares = {}
    for k in NUMERATOR_KEYS:
        nk = per_lsoa(f, m, masks[k], "n")
        gl = nk.sum() / n_all.sum()
        shares[k] = (np.full(len(f), gl) if SYNTH_SHARES == "global"
                     else np.where(n_all > 0, nk / np.maximum(n_all, 1e-9), gl))
    out = {"attack": "A2", "synth_shares": SYNTH_SHARES,
           "denominators": denoms,
           "numerators": NUMERATOR_KEYS,
           "standardisations": 1 + len(lattice), "rural_reweightings": 2,
           "factorial_cells": len(denoms) * len(NUMERATOR_KEYS)
           * (1 + len(lattice)) * 2,
           "stated_range": list(STATED)}
    print(f"  factorial: {len(denoms)} x {len(NUMERATOR_KEYS)} x "
          f"{1 + len(lattice)} x 2 = {out['factorial_cells']} cells")

    pairs = [("control_claim_false", "WORLD-LODGE", "OVERTURNED"),
             ("control_claim_true", "WORLD-NULL", "SURVIVES")]
    if ONLY_TRUE_CONTROL:
        pairs = pairs[1:]
    for tag, world, want in pairs:
        t0 = time.time()
        w = make_world(world, f)
        r = run(w["frame"], synth_numerators(w["frame"], shares), lattice,
                denoms)
        out[tag] = {"world": world, "want": want,
                    "pop_C_IMD": w["pop_C_IMD"], **r}
        print(f"  CONTROL {world:12s} pop_C_IMD={w['pop_C_IMD']:+.4f} "
              f"range=[{r['range_min']:+.4f},{r['range_max']:+.4f}] "
              f"-> {r['verdict']}  ({time.time() - t0:.0f}s)")
        print(f"      argmin {r['argmin']}")
        print(f"      argmax {r['argmax']}")

    ok = (out["control_claim_false"]["verdict"] == "OVERTURNED"
          and out["control_claim_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(ok)
    if not ok:
        out["result"] = "INADMISSIBLE: claim recorded UNTESTED"
        print("  A2 INADMISSIBLE")
        return out
    t0 = time.time()
    r = run(f, real_numerators(f), lattice, denoms)
    out["real"] = r
    print(f"  REAL range=[{r['range_min']:+.4f},{r['range_max']:+.4f}] "
          f"-> {r['verdict']}  ({time.time() - t0:.0f}s)")
    print(f"      argmin {r['argmin']}")
    print(f"      argmax {r['argmax']}")
    return out


if __name__ == "__main__":
    o = main()
    (RES / "v2_a2.json").write_text(json.dumps(o, indent=2))
