"""A3 on C3: the derived cut grid for the US over IE attrition ratio.

Registered computation, ATTACK-REGISTER-V2.md Part 2 A3. The candidate set is
enumerated as the full cross product of the dimensions the pipeline varies,
with the footprint, technology and horizon levels discovered from the panel
builder and the data rather than written out by hand. Cells are retained on
US n >= 30 and Irish denominator 28. Each cell carries a ratio interval taken
as the minimum and maximum of the four Wilson endpoint quotients.

OVERTURNED if any stage-matched cell (US stage = from signed agreement) has an
interval lower bound strictly above 1.00. WEAKENED if none does but some cell
has a point ratio above 2.00. SURVIVES otherwise.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2_lib import (V2, jdump, load_ie, load_us_cohort, pipeline_constant,  # noqa: E402
                    r4, wilson)

SEED = 0
STRICT_EXIT = {"Removed", "Withdrawn", "Terminated"}
LOOSE_EXIT = {"Removed", "Withdrawn", "Terminated", "Lapsed"}
REG_HORIZONS = [2.0, 2.5, 3.0, 3.1, 3.5, 4.0]  # registered minimum set


def us_subsets(coh):
    """Precompute, per (footprint, stage, technology), the withdrawal ages and
    the capacity weights, so every horizon is a threshold read on the same
    arrays. Footprint and technology levels are derived, not listed."""
    iso = pipeline_constant("ISO_COMPLETE")
    regions = sorted(coh["region"].dropna().unique())
    footprints = {"iso_complete": coh["region"].isin(iso).to_numpy(),
                  "all_regions": np.ones(len(coh), bool)}
    for reg in regions:
        footprints["region:" + reg] = coh["region"].eq(reg).to_numpy()
    techs = ["pooled"] + sorted(k for k, v in coh["type_clean"].value_counts().items()
                                if v >= 30)
    stages = {"from_request": "q_date", "from_signed_agreement": "ia_date"}

    wd = coh["q_status"].eq("withdrawn").to_numpy()
    mw = coh["mw"].to_numpy(dtype=float)
    out = {}
    for sname, scol in stages.items():
        start = coh[scol]
        inpanel = start.notna().to_numpy()
        age = ((coh["wd_date"] - start).dt.days / 365.25).to_numpy(dtype=float)
        ev = wd & np.isfinite(age) & (age >= 0)
        for fname, fm in footprints.items():
            for tech in techs:
                tm = (np.ones(len(coh), bool) if tech == "pooled"
                      else coh["type_clean"].eq(tech).to_numpy())
                m = inpanel & fm & tm
                n = int(m.sum())
                if n < 30:
                    continue
                em = m & ev
                out[(fname, sname, tech)] = {
                    "n": n, "ages": age[em], "mw_ev": mw[em],
                    "mw_tot": float(np.nansum(mw[m]))}
    return out, footprints, techs, stages


def ie_cell(ie, exit_def, basis):
    ex = STRICT_EXIT if exit_def == "strict" else LOOSE_EXIT
    n = int(len(ie))
    sel = ie["status"].isin(ex)
    if basis == "project":
        k = int(sel.sum())
        return k, n, wilson(k, n)
    tot = float(ie["mec_mw"].sum())
    share = float(ie.loc[sel, "mec_mw"].sum() / tot)
    k = int(round(share * n))
    p, lo, hi = wilson(k, n)
    return k, n, (share, lo, hi)


def ratio_interval(us_p, us_lo, us_hi, ie_p, ie_lo, ie_hi):
    def q(a, b):
        return float("inf") if b == 0 else a / b
    ends = [q(us_lo, ie_hi), q(us_lo, ie_lo), q(us_hi, ie_hi), q(us_hi, ie_lo)]
    point = q(us_p, ie_p)
    return point, min(ends), max(ends)


def build_grid(subs, ie_cells, horizons, us_override=None):
    """us_override(cellkey, n) -> (k, share) substitutes a synthetic US cohort."""
    cells = []
    keys = sorted(subs.keys())
    for (fname, sname, tech) in keys:
        d = subs[(fname, sname, tech)]
        n = d["n"]
        for h in horizons:
            sel = d["ages"] <= h
            k = int(sel.sum())
            cap_share = (float(np.nansum(d["mw_ev"][sel]) / d["mw_tot"])
                         if d["mw_tot"] else float("nan"))
            for basis in ("project", "capacity"):
                if basis == "project":
                    us_k, us_share = k, k / n
                else:
                    us_share = cap_share
                    us_k = int(round(us_share * n)) if np.isfinite(us_share) else 0
                key = (fname, sname, tech, h, basis)
                if us_override is not None:
                    us_k, us_share = us_override(key, n)
                p, lo, hi = wilson(us_k, n)
                us_p = us_share
                for exit_def in ("strict", "loose"):
                    ie_k, ie_n, (ie_p, ie_lo, ie_hi) = ie_cells[(exit_def, basis)]
                    if ie_n != 28:
                        continue
                    pt, rlo, rhi = ratio_interval(us_p, lo, hi, ie_p, ie_lo, ie_hi)
                    cells.append({"footprint": fname, "stage": sname,
                                  "tech": tech, "h": h, "basis": basis,
                                  "ie_def": exit_def, "us_n": n, "us_k": us_k,
                                  "us_p": r4(us_p), "ie_p": r4(ie_p),
                                  "ratio": r4(pt), "lo": r4(rlo), "hi": r4(rhi)})
    return cells


def verdict_of(cells):
    sm = [c for c in cells if c["stage"] == "from_signed_agreement"]
    over = [c for c in sm if c["lo"] is not None and c["lo"] > 1.00]
    if over:
        v = "OVERTURNED"
    elif any(c["ratio"] is not None and c["ratio"] > 2.00 for c in cells):
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    best = max(sm, key=lambda c: (c["lo"] if c["lo"] is not None else -1)) if sm else None
    return v, best, len(sm), len(over)


def synth_ie(k_exit, ie):
    """Synthetic 28-project Irish cohort with k_exit exits, both definitions
    and both bases."""
    out = {}
    for exit_def in ("strict", "loose"):
        for basis in ("project", "capacity"):
            out[(exit_def, basis)] = (k_exit, 28, wilson(k_exit, 28))
    return out


if __name__ == "__main__":
    coh = load_us_cohort()
    assert len(coh) == 22279, f"cohort n={len(coh)} not 22279"
    ie = load_ie()
    print(f"A3 cohort n={len(coh)} confirmed; IE n={len(ie)}")

    horizons = sorted(set(pipeline_constant("HORIZONS")) | set(REG_HORIZONS))
    subs, footprints, techs, stages = us_subsets(coh)
    print(f"A3 grid dimensions: basis 2, footprints {len(footprints)}, "
          f"stages {len(stages)}, techs {len(techs)}, horizons {horizons}, "
          f"ie_def 2")

    ie_real = {(d, b): ie_cell(ie, d, b) for d in ("strict", "loose")
               for b in ("project", "capacity")}
    out = {"attack": "A3", "claim": "C3",
           "dimensions": {"basis": ["project", "capacity"],
                          "footprints": sorted(footprints), "stages": sorted(stages),
                          "techs": techs, "horizons": horizons,
                          "ie_def": ["strict", "loose"]},
           "ie_real": {f"{d}|{b}": {"k": v[0], "n": v[1],
                                    "p": r4(v[2][0]), "lo": r4(v[2][1]),
                                    "hi": r4(v[2][2])}
                       for (d, b), v in ie_real.items()}}

    print("-- controls first, before the real data --")
    cf_cells = build_grid(subs, synth_ie(0, ie), horizons)
    vf, bf, nsm, nov = verdict_of(cf_cells)
    print(f"A3 control claim-false (synthetic IE 0/28): cells={len(cf_cells)} "
          f"stage-matched={nsm} breaching={nov} -> {vf} (required OVERTURNED)")
    out["control_claim_false"] = {"verdict": vf, "n_cells": len(cf_cells),
                                  "n_stage_matched": nsm, "n_breaching": nov,
                                  "winning_cut": bf}

    gen = np.random.default_rng(SEED)
    drawn = {}

    def override(key, n):
        if key not in drawn:
            k = int(gen.binomial(n, 6.0 / 28.0))
            drawn[key] = (k, k / n)
        return drawn[key]

    ct_cells = build_grid(subs, synth_ie(6, ie), horizons, us_override=override)
    vt, bt, nsm2, nov2 = verdict_of(ct_cells)
    n_pt2 = sum(1 for c in ct_cells if c["ratio"] is not None and c["ratio"] > 2.0)
    print(f"A3 control claim-true (synthetic IE 6/28, US ~ Bin(n, 6/28)): "
          f"cells={len(ct_cells)} breaching lo>1: {nov2}; cells with point "
          f"ratio>2: {n_pt2} -> {vt} (required SURVIVES)")
    out["control_claim_true"] = {"verdict": vt, "n_cells": len(ct_cells),
                                 "n_breaching": nov2, "n_point_ratio_gt2": n_pt2,
                                 "winning_cut": bt}

    admissible = (vf == "OVERTURNED" and vt == "SURVIVES")
    out["admissible"] = bool(admissible)

    cells = build_grid(subs, ie_real, horizons)
    v, best, nsm3, nov3 = verdict_of(cells)
    out["real"] = {"verdict": v, "n_cells": len(cells), "n_stage_matched": nsm3,
                   "n_breaching_lo_gt_1": nov3, "winning_cut": best,
                   "top10_stage_matched": sorted(
                       [c for c in cells if c["stage"] == "from_signed_agreement"],
                       key=lambda c: -(c["lo"] if c["lo"] is not None else -1))[:10]}
    # supplementary, not verdict bearing: the project-basis subgrid carries no
    # capacity-Wilson deviation, so it shows whether the verdict depends on it.
    proj = [c for c in cells if c["stage"] == "from_signed_agreement"
            and c["basis"] == "project"]
    proj_over = [c for c in proj if c["lo"] is not None and c["lo"] > 1.00]
    out["real"]["project_basis_only"] = {
        "n_stage_matched": len(proj), "n_breaching": len(proj_over),
        "winning_cut": max(proj, key=lambda c: c["lo"]) if proj else None}
    adv = [c for c in proj if c["footprint"] == "iso_complete"
           and c["tech"] == "pooled" and c["h"] == 3.1 and c["ie_def"] == "strict"]
    out["real"]["adversary_expected_cell"] = adv[0] if adv else None
    print(f"A3 REAL: cells={len(cells)} stage-matched={nsm3} with lower bound "
          f"above 1.00: {nov3} -> {v}")
    print("A3 winning cut:", best)
    print("A3 project-basis only: breaching "
          f"{len(proj_over)}/{len(proj)}; winner "
          f"{out['real']['project_basis_only']['winning_cut']}")
    print("A3 adversary pre-run expected cell:", out["real"]["adversary_expected_cell"])
    out["reported_verdict"] = v if admissible else "INADMISSIBLE"
    jdump(out, V2 / "a3.json")
