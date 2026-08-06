"""UK-41 v2 preflight: pin the date epoch and reproduce the registered S3 estimand.

Register Part 2, common notes 1 and 2. Must run before any attack number.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_v2 import (Panel, V2OUT, lut_of, estimand, cohort_communes,  # noqa: E402
                    control_communes, boot, N_AGE)
from uk41_lib import PANEL, win_days, point_estimate  # noqa: E402


def main():
    out = {}
    # ---- 1. epoch pin
    acts = pq.read_table(PANEL / "catnat_acts.parquet", columns=["deb_days"])
    deb = acts.column("deb_days").to_numpy()
    ep = pd.Timestamp("1970-01-01")
    lo = str((ep + pd.Timedelta(int(deb.min()), "D")).date())
    hi = str((ep + pd.Timedelta(int(deb.max()), "D")).date())
    out["epoch_pin"] = {"epoch": "1970-01-01", "deb_days_min_date": lo,
                        "deb_days_max_date": hi,
                        "expected": ["1982-08-15", "2026-05-09"],
                        "ok": bool(lo == "1982-08-15" and hi == "2026-05-09")}
    print("epoch pin:", out["epoch_pin"])

    # ---- 2. S3 cell definition and headline reproduction
    p = Panel()
    start, end = win_days("post")
    alive = p.alive(start)
    y = p.y_open(start, end)
    age = p.age(start)
    exp = cohort_communes("flood2023", clean_only=True)
    ctl = control_communes()
    e_lut, ne = lut_of(p.vidx, exp, p.NV)
    c_lut, nc = lut_of(p.vidx, ctl, p.NV)
    a1, a0 = estimand(p, p.commune, e_lut, ne, c_lut, nc, alive, y, age)
    pe = point_estimate(a1, a0)
    a1s, a0s = estimand(p, p.siege, e_lut, ne, c_lut, nc, alive, y, age)
    pes = point_estimate(a1s, a0s)
    out["s3_definition"] = ("cell = NAF section (22 levels, X = unclassified) x age band "
                            "at window start (0-5y, 5-15y, 15-30y, 30y+) x commune size "
                            "band of the EXPOSURE commune (alive establishments at "
                            "2023-07-01: <100, 100-499, 500-4999, 5000+); direct "
                            "standardisation of the control rate to the exposed cell "
                            "distribution")
    out["reproduction"] = {
        "n_exposed": pe["n_exposed"], "cells_used": pe["cells_used"],
        "excess_etab_per_1000": pe["excess_per_1000"],
        "excess_siege_per_1000": pes["excess_per_1000"],
        "wedge_per_1000": pe["excess_per_1000"] - pes["excess_per_1000"],
        "frozen": {"n_exposed": 367048, "cells_used": 310,
                   "excess_etab_per_1000": -0.04034103162404469,
                   "excess_siege_per_1000": -0.36089974458346047,
                   "wedge_per_1000": 0.3205587129594158},
    }
    ok = (pe["cells_used"] == 310 and pe["n_exposed"] == 367048
          and abs(pe["excess_per_1000"] + 0.04034103162404469) < 1e-9
          and abs(pes["excess_per_1000"] + 0.36089974458346047) < 1e-9)
    out["reproduction"]["ok"] = bool(ok)
    print("reproduction ok:", ok, out["reproduction"])

    # ---- 3. bootstrap reproduction on the frozen headline
    lo_b, hi_b, se, arr = boot([(a1, a0)], ne, nc, stat=lambda v: [v[0][0] * 1000])
    out["bootstrap_check"] = {"ci95": [float(lo_b[0]), float(hi_b[0])],
                              "frozen_ci95": [-0.7034588236880305, 0.5760987762870063]}
    print("boot CI", out["bootstrap_check"])
    (V2OUT / "preflight.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
