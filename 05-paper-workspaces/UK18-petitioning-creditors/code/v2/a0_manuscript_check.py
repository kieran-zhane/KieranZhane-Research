#!/usr/bin/env python3
"""Register section 2 item 3: recompute the five year intervals under both
treatments and print them beside the pooled window interval. Any exact
reproduction of the pooled interval is a defect, not a coincidence."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

import v2lib as V
from v2lib import L

DRAWS, BREP = 20000, 2000


def e2_cells(cen, lab, year=None):
    sub = cen if year is None else cen[cen.year == year]
    N = sub.template.value_counts()
    cells = []
    for t in L.TEMPLATE_ORDER:
        N_t = int(N.get(t, 0))
        if N_t == 0:
            continue
        g = lab[lab.template == t]
        cells.append((N_t, int(g.hmrc_v2.sum()), int(len(g))))
    return cells


def main():
    cen, lab = V.load_census(), V.load_labelled()
    out = {}

    # Jeffreys MC, pooled and by year, identical call to 11_headline.py
    _, plo, phi, _ = L.poststrat_posterior(e2_cells(cen, lab), DRAWS, V.SEED)
    pooled_j = [round(plo, 4), round(phi, 4)]

    # day-clustered bootstrap, identical construction to 12_attack.py B6
    rng = np.random.default_rng(V.SEED)
    days = {y: sorted(lab[lab.year == y].published_date.unique()) for y in V.YEARS}
    grp = {y: {d: lab[(lab.year == y) & (lab.published_date == d)] for d in days[y]}
           for y in V.YEARS}
    base = {t: float(lab[lab.template == t].hmrc_v2.mean())
            for t in L.TEMPLATE_ORDER if len(lab[lab.template == t])}
    cby = {y: cen[cen.year == y] for y in V.YEARS}
    byy = {y: [] for y in V.YEARS}
    allb = []
    for _ in range(BREP):
        frames = []
        for y in V.YEARS:
            pick = rng.choice(len(days[y]), size=len(days[y]), replace=True)
            frames.append(pd.concat([grp[y][days[y][i]] for i in pick]))
        rep = pd.concat(frames)
        r = {}
        for t in L.TEMPLATE_ORDER:
            g = rep[rep.template == t]
            r[t] = float(g.hmrc_v2.mean()) if len(g) else base.get(t, np.nan)
        tot = 0.0
        for y in V.YEARS:
            v = float(cby[y].template.map(r).mean())
            byy[y].append(v)
            tot += v * len(cby[y])
        allb.append(tot / len(cen))
    allb = np.array(allb)
    pooled_c = [round(float(np.quantile(allb, .025)), 4),
                round(float(np.quantile(allb, .975)), 4)]

    rows = {}
    for y in V.YEARS:
        _, lo, hi, _ = L.poststrat_posterior(e2_cells(cen, lab, y), DRAWS, V.SEED)
        b = np.array(byy[y])
        rows[y] = {
            "jeffreys95": [round(lo, 4), round(hi, 4)],
            "day_clustered95": [round(float(np.quantile(b, .025)), 4),
                                round(float(np.quantile(b, .975)), 4)],
        }
        rows[y]["jeffreys_equals_pooled"] = rows[y]["jeffreys95"] == pooled_j
        rows[y]["cluster_equals_pooled"] = rows[y]["day_clustered95"] == pooled_c

    out["pooled_window"] = {"jeffreys95": pooled_j, "day_clustered95": pooled_c}
    out["by_year"] = rows
    out["manuscript_table2_2023_jeffreys_as_printed"] = [0.496, 0.534]
    out["results_table2_2023_cluster_as_printed"] = [0.494, 0.525]
    out["exact_reproductions_found"] = sorted(
        [y for y in V.YEARS if rows[y]["jeffreys_equals_pooled"]
         or rows[y]["cluster_equals_pooled"]])
    print(json.dumps(out, indent=1))
    (V.SCRATCH / "a0.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
