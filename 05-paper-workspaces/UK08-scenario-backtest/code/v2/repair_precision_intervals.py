"""UK-8 repair support: Early Action and No Additional Action rank statistics
as INTERVALS over the orderings admissible at the stated digitisation
precision (+/- 0.5 pp), for every variant printed in manuscript Table A3.

Why: the envelope check (attacks/ENVELOPE-CHECK.md section 1) proved that at
the paper's own stated precision only the Late Action ordering is determined
(min adjacent gap 2.01 pp); Early Action (0.77 pp) and No Additional Action
(0.23 pp) each admit four orderings, so no point value read off those arms is
carried by the published chart.  The repaired manuscript therefore prints
EA and NAA rank statistics as [min, max] over admissible readings.  This
script computes those intervals per variant, plus the minimum exact p across
readings, and the exact permutation p-values used for the (invariant) Late
Action rows.  Run on the shared venv from code/v2.  Deterministic.
"""
import itertools
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2_common as vc  # noqa: E402

E = 0.5  # stated precision, pp


def achievable_orderings(vals, e):
    """Strict ascending orderings achievable when each value may move by at
    most e (reversal of i over j needs v_i - v_j < 2e).  Same construction
    as envelope_check.py part 1."""
    n = len(vals)
    out = []
    for perm in itertools.permutations(range(n)):
        ok = True
        for a in range(n):
            for b in range(a + 1, n):
                i, j = perm[a], perm[b]
                if vals[i] - vals[j] >= 2 * e - 1e-12:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(perm)
    return out


def rho_set(pred_vals, outcome, e):
    """Set of Spearman rho values over admissible orderings, with n and the
    exact permutation p for each (two-sided, equality included)."""
    keep = np.isfinite(outcome)
    vals = np.asarray(pred_vals, float)[keep]
    y = np.asarray(outcome, float)[keep]
    n = int(keep.sum())
    outs = []
    for perm in achievable_orderings(vals, e):
        # ranks implied by the ordering: perm lists indices ascending
        r = np.empty(len(vals))
        for rank_pos, idx in enumerate(perm):
            r[idx] = rank_pos + 1
        rho = vc.spearman(r, y)
        outs.append(round(float(rho), 4))
    uniq = sorted(set(outs))
    ps = [exact_p_two_sided(v, n) for v in uniq]
    return {"n": n, "n_orderings": len(outs), "rho_set": uniq,
            "rho_min": uniq[0], "rho_max": uniq[-1],
            "exact_p_min": round(min(ps), 4), "exact_p_at_min_rho":
            round(exact_p_two_sided(uniq[0], n), 4),
            "exact_p_at_max_rho": round(exact_p_two_sided(uniq[-1], n), 4)}


_NULLS = {}


def exact_p_two_sided(rho, n):
    if n not in _NULLS:
        ranks = np.arange(1, n + 1)
        vals = []
        for p in itertools.permutations(ranks):
            d = ranks - np.array(p)
            vals.append(1 - 6 * (d * d).sum() / (n * (n * n - 1)))
        _NULLS[n] = np.array(vals)
    dist = _NULLS[n]
    return float((np.abs(dist) >= abs(rho) - 1e-9).mean())


def main():
    data = vc.load()
    chart = data["chart"].set_index("cbes_sector").reindex(vc.SECTORS)
    arms = {a: chart[a].to_numpy(float) for a in vc.ARMS}

    divpan, crop = vc.division_panels(data["gp"])
    outcomes = {}

    # margin=all outcome vectors, flat2019, per definition x window
    for cdef, col in [("official", "n_official"), ("broad", "n_all")]:
        panel = vc.Panel(vc.mapped_series(divpan, crop, vc.BASE_MAPPING, col))
        for ws, wlab in [("2021Q3", "full"), ("2022Q2", "postciga"),
                         ("2022Q3", "postpub")]:
            win = vc.qrange(ws, "2024Q4")
            widx = [vc.QPOS[q] for q in win]
            pct, keepv = vc.pct_excess_vec(panel, win, widx, "flat2019")
            assert keepv.all()
            outcomes[f"{cdef}_{wlab}"] = pct

    # margin vectors (official definition), from the pipeline's own CSV
    cs = pd.read_csv(os.path.join(vc.PROC, "excess_by_cbes_sector.csv"))
    cs = cs.set_index("cbes_sector").reindex(vc.SECTORS)
    outcomes["official_cvl_only"] = cs["pct_excess_cvl_only"].to_numpy(float)
    outcomes["official_comp_2023on"] = cs["pct_excess_comp_2023on"].to_numpy(float)
    outcomes["official_admin"] = cs["pct_excess_admin"].to_numpy(float)

    # rates outcome at the headline cell (flat2019), corrected machinery
    act_s = vc.active_by_sector(data["act"], vc.BASE_MAPPING).reindex(
        columns=vc.SECTORS)
    act19 = act_s.loc[2019].to_numpy(float)
    win = vc.qrange("2021Q3", "2024Q4")
    widx = [vc.QPOS[q] for q in win]
    panel_off = vc.Panel(vc.mapped_series(divpan, crop, vc.BASE_MAPPING,
                                          "n_official"))
    actw = np.array([act_s.loc[int(q[:4])].to_numpy(float)
                     for q in win]) / 4.0
    pct_r, keep_r = vc.pct_excess_vec(panel_off, win, widx, "flat2019",
                                      act19, actw)
    assert keep_r.all()
    outcomes["official_rates_full"] = pct_r

    res = {"stated_precision_pp": E, "variants": {}}
    for arm in ["early_action_pp", "no_additional_action_pp"]:
        res["variants"][arm] = {}
        for key, y in outcomes.items():
            res["variants"][arm][key] = rho_set(arms[arm], y, E)

    # Late Action point values with exact p, for the same variants
    res["late_action_points"] = {}
    la = arms["late_action_pp"]
    for key, y in outcomes.items():
        keep = np.isfinite(y)
        rho = vc.spearman(la[keep], np.asarray(y, float)[keep])
        n = int(keep.sum())
        res["late_action_points"][key] = {
            "rho": round(float(rho), 4), "n": n,
            "exact_p": round(exact_p_two_sided(float(rho), n), 4)}

    out = os.path.join(HERE, "_repair_precision_intervals.json")
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
