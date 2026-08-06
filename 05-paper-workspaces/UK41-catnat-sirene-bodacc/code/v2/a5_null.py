"""A5 against C5 (the precise null), exactly as registered.

Three cuts: (a) event-duration split at 7 days, with date_fin re-read from the raw
GASPAR member file inside gaspar.zip; (b) control purge of communes certified
2016 to 2020; (c) departmental spillover purge with the pre-declared NOT
COMPUTABLE escape below 2,000 surviving controls. Both positive controls first.
"""

import io
import json
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_v2 import (Panel, V2OUT, REPS, N_AGE, arm, boot, cohort_communes,  # noqa: E402
                    control_communes, lut_of)
from uk41_lib import RAW, PANEL, d2i, win_days, point_estimate, dept_of  # noqa: E402

SEED = 0
THRESH = 0.58


def durations():
    """Max flood-2023 act duration per commune, from the raw GASPAR member file."""
    zf = zipfile.ZipFile(RAW / "gaspar.zip")
    nm = [n for n in zf.namelist() if "catnat" in n.lower()][0]
    raw = zf.read(nm)
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            txt = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    df = pd.read_csv(io.StringIO(txt), sep=";", dtype=str)
    df["commune"] = df["code_commune"].map(lambda s: ("0" + str(s).strip().upper())
                                           if len(str(s).strip()) == 4
                                           else str(s).strip().upper())
    df["deb_days"] = d2i(df["date_debut"])
    df["fin_days"] = d2i(df["date_fin"])
    df["peril"] = df["lib_risque_jo"]
    acts = pq.read_table(PANEL / "catnat_acts.parquet").to_pandas()
    acts["commune"] = acts["commune"].astype(str)
    m = acts.merge(df[["commune", "peril", "deb_days", "fin_days"]].drop_duplicates(),
                   on=["commune", "peril", "deb_days"], how="left")
    from uk41_lib import date_i as _di
    lo, hi = _di("2023-01-01"), _di("2023-12-31")   # the cohort-defining calendar year
    fl = m[m["peril"].str.contains("nondation", na=False)
           & (m["deb_days"] >= lo) & (m["deb_days"] <= hi)].copy()
    fl["duration"] = fl["fin_days"] - fl["deb_days"] + 1
    fl = fl[fl["duration"].notna() & (fl["duration"] > 0) & (fl["duration"] < 400)]
    mx = fl.groupby("commune")["duration"].max()
    return mx, {"raw_acts": int(len(df)), "flood2023_acts_joined": int(len(fl)),
                "acts_missing_date_fin": int(m["fin_days"].isna().sum()),
                "duration_median": float(fl["duration"].median()),
                "duration_p90": float(fl["duration"].quantile(0.90))}


def cut_estimate(p, exp_lut, ne, ctl_lut, nc, alive, y, age, reps=REPS):
    a1 = arm(p, p.commune, exp_lut, ne, alive, y, age, N_AGE)
    a0 = arm(p, p.commune, ctl_lut, nc, alive, y, age, N_AGE)
    pe = point_estimate(a1, a0)
    lo, hi, se, _ = boot([(a1, a0)], ne, nc, stat=lambda v: [v[0][0] * 1000], reps=reps)
    return {"delta": pe["excess_per_1000"], "ci95": [float(lo[0]), float(hi[0])],
            "n_exposed": pe["n_exposed"], "events": pe["events_exposed_covered"]}


def fires(c):
    return (c is not None) and c.get("computable", True) and c["delta"] > THRESH


def verdict_a5(cuts):
    over = [k for k, c in cuts.items() if fires(c) and not (c["ci95"][0] <= 0 <= c["ci95"][1])]
    weak = [k for k, c in cuts.items() if fires(c) and (c["ci95"][0] <= 0 <= c["ci95"][1])]
    if over:
        return "OVERTURNED", over
    if weak:
        return "WEAKENED", weak
    return "SURVIVES", []


def run(p, y, long_set, short_set, sets, alive, age):
    ctl_lut, nc = sets["ctl"]
    cuts = {}
    # (a) duration split, paired on one exposed index space (the 845 clean communes)
    lut_l, lut_s = sets["long_lut"](long_set), sets["long_lut"](short_set)
    n845 = sets["n845"]
    pairs = []
    for lut in (lut_l, lut_s):
        pairs.append((arm(p, p.commune, lut, n845, alive, y, age, N_AGE),
                      arm(p, p.commune, ctl_lut, nc, alive, y, age, N_AGE)))
    lo, hi, se, arr = boot(pairs, n845, nc,
                           stat=lambda v: [v[0][0] * 1000, v[1][0] * 1000,
                                           (v[0][0] - v[1][0]) * 1000])
    pl = point_estimate(*pairs[0])
    ps_ = point_estimate(*pairs[1])
    cuts["a_long"] = {"delta": pl["excess_per_1000"], "ci95": [float(lo[0]), float(hi[0])],
                      "n_communes": len(long_set), "n_exposed": pl["n_exposed"],
                      "events": pl["events_exposed_covered"]}
    cuts["a_short"] = {"delta": ps_["excess_per_1000"], "ci95": [float(lo[1]), float(hi[1])],
                       "n_communes": len(short_set), "n_exposed": ps_["n_exposed"],
                       "events": ps_["events_exposed_covered"]}
    paired_diff = {"delta": pl["excess_per_1000"] - ps_["excess_per_1000"],
                   "ci95": [float(lo[2]), float(hi[2])]}
    # (b) and (c)
    for key in ("b", "c"):
        lut, n, ok = sets[key]
        if not ok:
            cuts[key] = {"computable": False, "n_control_communes": n,
                         "note": "pre-declared escape: fewer than 2,000 controls survive"}
            continue
        r = cut_estimate(p, sets["exp845"][0], sets["exp845"][1], lut, n, alive, y, age)
        r["computable"] = True
        r["n_control_communes"] = n
        cuts[key] = r
    v, which = verdict_a5(cuts)
    return {"cuts": cuts, "paired_long_minus_short": paired_diff, "verdict": v,
            "cuts_firing": which}


def main():
    out = {"attack": "A5", "claim": "C5", "seed": SEED, "reps": REPS,
           "threshold": ("OVERTURNED if any computable cut yields Delta > +0.58 with an "
                         "interval excluding zero; WEAKENED if Delta > +0.58 with an "
                         "interval including zero; else SURVIVES")}
    p = Panel()
    start, end = win_days("post")
    alive = p.alive(start)
    y = p.y_open(start, end)
    age = p.age(start)
    exp = sorted(cohort_communes("flood2023", clean_only=True))
    ctl = control_communes()
    e_lut, ne = lut_of(p.vidx, exp, p.NV)
    ctl_lut, nc = lut_of(p.vidx, ctl, p.NV)
    idx845 = {c: i for i, c in enumerate(exp)}

    def sub_lut(cs):
        lut = np.full(p.NV + 1, -1, np.int32)
        for c in cs:
            if c in p.vidx:
                lut[p.vidx[c]] = idx845[c]
        return lut

    mx, dstat = durations()
    out["duration_source"] = dstat
    dur = np.array([mx.get(c, np.nan) for c in exp], float)
    out["communes_without_duration"] = int(np.isnan(dur).sum())
    long_set = [c for c, d in zip(exp, dur) if d >= 7]
    short_set = [c for c in exp if c not in set(long_set)]
    out["n_long"], out["n_short"] = len(long_set), len(short_set)

    # control sets for cuts (b) and (c)
    acts = pq.read_table(PANEL / "catnat_acts.parquet", columns=["commune", "deb_days"])
    ac = np.asarray(acts.column("commune").to_pylist())
    ad = acts.column("deb_days").to_numpy()
    from uk41_lib import date_i
    m1620 = (ad >= date_i("2016-01-01")) & (ad <= date_i("2020-12-31"))
    hit1620 = set(ac[m1620].tolist())
    ctl_b = sorted(set(ctl) - hit1620)
    cert23 = cohort_communes("flood2023", clean_only=False)
    dep_hit = set(dept_of(pd.Series(sorted(cert23))).tolist())
    ctl_c = sorted(c for c in ctl if dept_of(pd.Series([c]))[0] not in dep_hit)
    lut_b, nb = lut_of(p.vidx, ctl_b, p.NV)
    lut_c, ncc = lut_of(p.vidx, ctl_c, p.NV)
    out["n_control_2016_2020_purge"] = nb
    out["n_control_dept_purge"] = ncc
    out["n_departments_with_flood2023"] = len(dep_hit)

    sets = {"ctl": (ctl_lut, nc), "exp845": (e_lut, ne), "n845": ne,
            "long_lut": sub_lut, "b": (lut_b, nb, True),
            "c": (lut_c, ncc, ncc >= 2000)}

    # ---- positive control 1: claim FALSE (planted +3.0 per 1,000 in long communes)
    rng = np.random.default_rng(SEED)
    lut_l = sub_lut(long_set)
    cand = np.nonzero(alive & (lut_l[p.commune] >= 0) & ~y)[0]
    pick = rng.choice(cand, size=int(round(0.003 * len(cand))), replace=False)
    y_cf = y.copy()
    y_cf[pick] = True
    cf = run(p, y_cf, long_set, short_set, sets, alive, age)
    cf["required"], cf["n_planted"] = "OVERTURNED", int(len(pick))
    out["control_claim_false"] = cf
    print("A5 CF:", cf["verdict"], cf["cuts_firing"])

    # ---- positive control 2: claim TRUE (duration label permuted, nothing planted)
    rng = np.random.default_rng(SEED)
    perm = rng.permutation(len(exp))
    is_long = np.zeros(len(exp), bool)
    is_long[[i for i, c in enumerate(exp) if c in set(long_set)]] = True
    lab = is_long[perm]
    long_p = [c for c, f in zip(exp, lab) if f]
    short_p = [c for c, f in zip(exp, lab) if not f]
    ct = run(p, y, long_p, short_p, sets, alive, age)
    ct["required"] = "SURVIVES"
    out["control_claim_true"] = ct
    print("A5 CT:", ct["verdict"], ct["cuts_firing"])
    admissible = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    out["admissible"] = bool(admissible)

    # ---- real
    real = run(p, y, long_set, short_set, sets, alive, age)
    out["real"] = real
    out["verdict"] = real["verdict"] if admissible else "INADMISSIBLE"
    print("A5 REAL:", real["verdict"], real["cuts_firing"])
    print(json.dumps(real, indent=1))
    (V2OUT / "a5.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
