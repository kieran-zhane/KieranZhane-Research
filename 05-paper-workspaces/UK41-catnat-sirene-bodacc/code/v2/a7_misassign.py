"""A7 against K1 (misassignment band), register amendment round 2, Part 2R.

Programmatic 2 x 2 x 3 factorial: no-seat handling {A counted as differing,
B excluded} x code handling {C collapse then drop absent parents, D collapse then
treat absent parents as equal and retain} x cohort {flood2023, flood2022,
drought2022}. Both positive controls run first on the identical attack code.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_r2 import V2OUT  # noqa: E402
from lib_v2 import Panel, cohort_communes, control_communes  # noqa: E402
from uk41_lib import PANEL, win_days, dept_of  # noqa: E402

SEED = 0
COHORTS = ["flood2023", "flood2022", "drought2022"]
ARR_PARIS = [f"751{i:02d}" for i in range(1, 21)]
ARR_LYON = [f"6938{i}" for i in range(1, 10)]
ARR_MARS = [f"132{i:02d}" for i in range(1, 17)]
ARR_ALL = np.asarray(ARR_PARIS + ARR_LYON + ARR_MARS, dtype="<U5")
CITY_OF = {c: ("P" if c.startswith("751") else "L" if c.startswith("6938") else "M")
           for c in ARR_ALL.tolist()}


def collapse(codes):
    s = codes.astype("<U5")
    return np.where(np.char.startswith(s, "751"), "75056",
                    np.where(np.char.startswith(s, "6938"), "69123",
                             np.where(np.char.startswith(s, "132"), "13055", s)))


def cell_stats(comm, sieg, noseat, ctl_arr, size_arr, noseat_mode, code_mode):
    """One factorial cell. comm/sieg are <U5 code arrays; noseat a boolean mask."""
    if noseat_mode == "B":
        k0 = ~noseat
    else:
        k0 = np.ones(len(comm), bool)
    c, s, ns = comm[k0], sieg[k0], noseat[k0]
    c2, s2 = collapse(c), collapse(s)
    in_c = np.isin(c2, size_arr)
    in_s = np.isin(s2, size_arr) | ns   # a no-seat row has no seat code to test
    if code_mode == "C":
        keep = in_c & in_s
        c2, s2, ns = c2[keep], s2[keep], ns[keep]
        diff = (s2 != c2) & ~ns
        inctl = np.isin(s2, ctl_arr) & ~ns
        ndrop = int((~keep).sum())
    else:
        absent = ~(in_c & in_s)
        diff = (s2 != c2) & ~absent & ~ns
        inctl = np.isin(s2, ctl_arr) & ~absent & ~ns
        ndrop = 0
    if noseat_mode == "A":
        diff = diff | ns
    n = int(len(diff))
    if n == 0:
        return {"n": 0, "m": float("nan"), "x": float("nan"), "n_dropped": ndrop}
    return {"n": n, "m": float(np.mean(diff)), "x": float(np.mean(inctl)),
            "n_dropped": ndrop, "n_noseat": int(ns.sum())}


def factorial(sets, ctl_arr, size_arr):
    """sets: cohort -> (comm, sieg, noseat). Returns the 12 cells and the verdict."""
    cells = {}
    for coh in COHORTS:
        comm, sieg, noseat = sets[coh]
        for nm in ("A", "B"):
            for cm in ("C", "D"):
                cells[f"{coh}|{nm}|{cm}"] = cell_stats(comm, sieg, noseat, ctl_arr,
                                                       size_arr, nm, cm)
    ms = {k: v["m"] for k, v in cells.items()}
    xs = {k: v["x"] for k, v in cells.items()}
    m_min_k = min(ms, key=lambda k: ms[k])
    m_max_k = max(ms, key=lambda k: ms[k])
    x_min_k = min(xs, key=lambda k: xs[k])
    x_max_k = max(xs, key=lambda k: xs[k])
    m_min, x_min = ms[m_min_k], xs[x_min_k]
    if not (np.isfinite(m_min) and np.isfinite(x_min)):
        v = "NOT COMPUTABLE"
    elif x_min < 0.030 or m_min < 0.080:
        v = "OVERTURNED"
    elif x_min < 0.040:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return {"cells": cells, "m_min": m_min, "m_min_cell": m_min_k,
            "m_max": ms[m_max_k], "m_max_cell": m_max_k, "x_min": x_min,
            "x_min_cell": x_min_k, "x_max": xs[x_max_k], "x_max_cell": x_max_k,
            "verdict": v}


def synth_false(n, exp_pool, rng):
    """Claim FALSE: seat equals commune except intra-city arrondissement siblings
    plus 4 per cent no-seat rows. True cross-commune displacement is zero."""
    is_arr = rng.random(n) < 0.30
    base = np.where(is_arr, rng.choice(ARR_ALL, size=n),
                    rng.choice(exp_pool, size=n)).astype("<U5")
    sieg = base.copy()
    sib = is_arr & (rng.random(n) < 0.20)
    city = np.asarray([CITY_OF.get(b, "") for b in base], dtype="<U1")
    for tag, pool in (("P", np.asarray(ARR_PARIS, "<U5")),
                      ("L", np.asarray(ARR_LYON, "<U5")),
                      ("M", np.asarray(ARR_MARS, "<U5"))):
        sel = sib & (city == tag)
        k = int(sel.sum())
        if k == 0:
            continue
        d = rng.choice(pool, size=k)
        b = base[sel]
        for _ in range(8):
            bad = d == b
            if not bad.any():
                break
            d = np.where(bad, rng.choice(pool, size=k), d)
        sieg[sel] = d
    noseat = rng.random(n) < 0.04
    sieg = np.where(noseat, "", sieg).astype("<U5")
    return base, sieg, noseat, {"share_arrondissement": float(is_arr.mean()),
                                "share_sibling_seat": float(sib.mean()),
                                "share_noseat": float(noseat.mean())}


def synth_true(n, exp_pool, ctl_arr, rng):
    """Claim TRUE: 13 per cent of seats sent to an out-of-department control
    commune, every code live, no no-seat rows."""
    base = rng.choice(exp_pool, size=n).astype("<U5")
    bdep = np.asarray(dept_of(base).tolist(), dtype="<U3")
    send = rng.random(n) < 0.13
    dest = rng.choice(ctl_arr, size=n)
    for _ in range(8):
        bad = send & (np.asarray(dept_of(dest).tolist(), dtype="<U3") == bdep)
        if not bad.any():
            break
        dest = np.where(bad, rng.choice(ctl_arr, size=n), dest)
    sieg = np.where(send, dest, base).astype("<U5")
    return base, sieg, np.zeros(n, bool), {"share_sent": float(send.mean())}


def main():
    out = {"attack": "A7", "claim": "K1", "seed": SEED,
           "threshold": ("OVERTURNED if x_min < 0.030 or m_min < 0.080; WEAKENED if "
                         "x_min in [0.030,0.040); SURVIVES if x_min >= 0.040 and "
                         "m_min >= 0.080"),
           "window_note": ("alive at the post-window start 2023-01-01 for all three "
                           "cohorts, as in the round-1 wedge attack")}
    ctl = control_communes()
    ctl_arr = np.asarray(sorted(ctl), dtype="<U5")
    size_arr = np.asarray(sorted(set(pq.read_table(PANEL / "commune_size.parquet")
                                     .column("commune").to_pylist())), dtype="<U5")
    p = Panel()
    voc = np.asarray(p.vocab + [""], dtype="<U5")
    start, _ = win_days("post")
    alive = p.alive(start)

    real, sizes, pools = {}, {}, {}
    for coh in COHORTS:
        exp = cohort_communes(coh, clean_only=True)
        lut = np.zeros(p.NV + 1, bool)
        for c in exp:
            if c in p.vidx:
                lut[p.vidx[c]] = True
        m = alive & lut[p.commune]
        comm = voc[p.commune[m]]
        sieg = voc[p.siege[m]]
        noseat = p.siege[m] == p.NV
        real[coh] = (comm, sieg, noseat)
        sizes[coh] = int(m.sum())
        pools[coh] = np.asarray(sorted(c for c in exp if c in set(size_arr.tolist())),
                                dtype="<U5")
    out["rows_per_cohort"] = sizes
    out["noseat_share_per_cohort"] = {c: float(real[c][2].mean()) for c in COHORTS}

    # ---- positive control 1: claim FALSE
    rng = np.random.default_rng(SEED)
    cf_sets, cf_meta = {}, {}
    for coh in COHORTS:
        b, s, ns, meta = synth_false(sizes[coh], pools[coh], rng)
        cf_sets[coh], cf_meta[coh] = (b, s, ns), meta
    cf = factorial(cf_sets, ctl_arr, size_arr)
    cf["required"], cf["construction"] = "OVERTURNED", cf_meta
    out["control_claim_false"] = cf
    print("A7 CF:", cf["verdict"], "x_min", round(cf["x_min"], 5),
          "m_min", round(cf["m_min"], 5))

    # ---- positive control 2: claim TRUE
    rng = np.random.default_rng(SEED)
    ct_sets, ct_meta = {}, {}
    for coh in COHORTS:
        b, s, ns, meta = synth_true(sizes[coh], pools[coh], ctl_arr, rng)
        ct_sets[coh], ct_meta[coh] = (b, s, ns), meta
    ct = factorial(ct_sets, ctl_arr, size_arr)
    ct["required"], ct["construction"] = "SURVIVES", ct_meta
    out["control_claim_true"] = ct
    print("A7 CT:", ct["verdict"], "x_min", round(ct["x_min"], 5),
          "m_min", round(ct["m_min"], 5))

    admissible = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    out["admissible"] = bool(admissible)

    # ---- real data
    rl = factorial(real, ctl_arr, size_arr)
    out["real"] = rl
    out["verdict"] = rl["verdict"] if admissible else "INADMISSIBLE"
    print("A7 REAL:", out["verdict"], "m band %.5f-%.5f  x band %.5f-%.5f"
          % (rl["m_min"], rl["m_max"], rl["x_min"], rl["x_max"]))
    print("  m_min cell", rl["m_min_cell"], " x_min cell", rl["x_min_cell"])
    (V2OUT / "a7.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
