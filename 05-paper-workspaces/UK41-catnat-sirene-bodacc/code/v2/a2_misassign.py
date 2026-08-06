"""A2 against C2 (misassignment share), exactly as registered.

Both positive controls run first. The attack function is identical code in all
three runs.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_v2 import (Panel, V2OUT, cohort_communes, control_communes)  # noqa: E402
from uk41_lib import PANEL, win_days, dept_of  # noqa: E402

SEED = 0


def collapse(codes):
    """Arrondissement codes -> parent commune, on any commune-code array."""
    out = codes.copy()
    s = out.astype("<U5")
    par = np.where(np.char.startswith(s, "751"), "75056",
                   np.where(np.char.startswith(s, "6938"), "69123",
                            np.where(np.char.startswith(s, "132"), "13055", s)))
    return par


def attack_a2(comm, sieg, ctl_set, size_set):
    """Registered A2 statistic. comm/sieg are commune-code string arrays."""
    n = len(comm)
    m_raw = float(np.mean(sieg != comm))
    in_ctl = np.isin(sieg, list(ctl_set))
    x_raw = float(np.mean(in_ctl))

    c2, s2 = collapse(comm), collapse(sieg)
    live = np.asarray(sorted(size_set))
    keep = np.isin(c2, live) & np.isin(s2, live)
    nk = int(keep.sum())
    m_corr = float(np.mean(s2[keep] != c2[keep])) if nk else float("nan")
    x_corr = float(np.mean(np.isin(s2[keep], list(ctl_set)))) if nk else float("nan")

    # component decomposition
    m_arr_only = float(np.mean(s2 != c2))
    keep_raw = np.isin(comm, live) & np.isin(sieg, live)
    m_stale_only = (float(np.mean(sieg[keep_raw] != comm[keep_raw]))
                    if keep_raw.sum() else float("nan"))
    x_stale_only = (float(np.mean(np.isin(sieg[keep_raw], list(ctl_set))))
                    if keep_raw.sum() else float("nan"))

    if (not np.isfinite(x_corr)) or (not np.isfinite(m_corr)):
        verdict = "NOT COMPUTABLE"
    elif x_corr < 0.030 or m_corr < 0.080:
        verdict = "OVERTURNED"
    elif x_corr < 0.040:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    return {"n": n, "m_raw": m_raw, "x_raw": x_raw, "n_kept": nk,
            "n_dropped_stale": n - nk, "m_corrected": m_corr, "x_corrected": x_corr,
            "m_after_arrondissement_collapse_only": m_arr_only,
            "m_after_stale_drop_only": m_stale_only,
            "x_after_stale_drop_only": x_stale_only, "verdict": verdict}


def main():
    out = {"attack": "A2", "claim": "C2"}
    ctl = control_communes()
    size_set = set(pq.read_table(PANEL / "commune_size.parquet")
                   .column("commune").to_pylist())
    p = Panel()
    voc = np.asarray(p.vocab + [""], dtype="<U5")
    exp = cohort_communes("flood2023", clean_only=True)
    e_lut = np.zeros(p.NV + 1, bool)
    for c in exp:
        if c in p.vidx:
            e_lut[p.vidx[c]] = True
    start, _ = win_days("post")
    alive = p.alive(start)
    mask = alive & e_lut[p.commune]
    comm = voc[p.commune[mask]]
    sieg = voc[p.siege[mask]]
    n = len(comm)
    rng = np.random.default_rng(SEED)

    # ---- control 1: claim FALSE (all misassignment is intra-city coding)
    exp_pool = np.asarray(sorted(c for c in exp if c in size_set))
    base = rng.choice(exp_pool, size=n)
    par_rows = rng.random(n) < 0.15
    arr_codes = np.asarray([f"751{i:02d}" for i in range(1, 21)])
    cf_comm = np.where(par_rows, "75056", base).astype("<U5")
    cf_sieg = np.where(par_rows, rng.choice(arr_codes, size=n), base).astype("<U5")
    out["control_claim_false"] = attack_a2(cf_comm, cf_sieg, ctl, size_set)
    out["control_claim_false"]["required"] = "OVERTURNED"

    # ---- control 2: claim TRUE (13 pc real cross-department displacement)
    ctl_arr = np.asarray(sorted(ctl))
    ctl_dept = np.asarray(dept_of(ctl_arr).tolist(), dtype="<U3")
    base2 = rng.choice(exp_pool, size=n)
    base2_dept = np.asarray(dept_of(base2).tolist(), dtype="<U3")
    send = rng.random(n) < 0.13
    dest = rng.choice(ctl_arr, size=n)
    for _ in range(6):  # redraw the few same-department draws
        bad = send & (np.asarray(dept_of(dest).tolist(), dtype="<U3") == base2_dept)
        if not bad.any():
            break
        dest = np.where(bad, rng.choice(ctl_arr, size=n), dest)
    ct_sieg = np.where(send, dest, base2).astype("<U5")
    out["control_claim_true"] = attack_a2(base2.astype("<U5"), ct_sieg, ctl, size_set)
    out["control_claim_true"]["required"] = "SURVIVES"

    admissible = (out["control_claim_false"]["verdict"] == "OVERTURNED"
                  and out["control_claim_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(admissible)

    # ---- real data
    out["real"] = attack_a2(comm, sieg, ctl, size_set)
    out["real"]["frozen_m"] = 0.12404372180205314
    out["real"]["frozen_x"] = 0.05226019485189948
    out["threshold"] = ("OVERTURNED if x_corrected < 0.030 or m_corrected < 0.080; "
                        "WEAKENED if x_corrected in [0.030,0.040); else SURVIVES")
    out["verdict"] = out["real"]["verdict"] if admissible else "INADMISSIBLE"
    print(json.dumps(out, indent=1))
    (V2OUT / "a2.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
