#!/usr/bin/env python3
"""A3 for K3. The England and Wales trend is drift in the composition of the pair
population. Direct standardisation then Newey-West HAC lag 12.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import PROC, SEED, admissible, dump, nw_ols

EPOCH = pd.Timestamp("1970-01-01")
GOLIVE_EW = ["2014-12-08", "2017-11-19", "2025-06-15"]
GOLIVE_FR = ["2024-07-01"]
MIN_COVER = 0.80


def gapband(g):
    return np.where(g <= 90, 0, np.where(g <= 365, 1, 2))


def standardise(month, cell, dis):
    """Direct standardisation of the monthly rate to the pooled cell mix."""
    cells, cinv = np.unique(cell, return_inverse=True)
    w = np.bincount(cinv, minlength=len(cells)).astype(float)
    w = w / w.sum()
    months, minv = np.unique(month, return_inverse=True)
    rows = []
    for j, m in enumerate(months):
        s = minv == j
        ci = cinv[s]; d = dis[s]
        n_c = np.bincount(ci, minlength=len(cells)).astype(float)
        k_c = np.bincount(ci[d], minlength=len(cells)).astype(float)
        present = n_c > 0
        cover = float(w[present].sum())
        if cover <= 0:
            continue
        r = float((w[present] * (k_c[present] / n_c[present])).sum() / cover)
        rows.append({"month": str(m), "n": int(s.sum()),
                     "crude_rate_pp": round(float(d.mean()) * 100, 4),
                     "std_rate_pp": round(r * 100, 4),
                     "covered_mass": round(cover, 4),
                     "cells_present": int(present.sum())})
    kept = [r for r in rows if r["covered_mass"] >= MIN_COVER]
    return rows, kept, int(len(cells))


def fit(kept, key="std_rate_pp"):
    """OLS on the CALENDAR month index, so dropped months leave a real gap."""
    if len(kept) < 6:
        return None
    y = np.array([r[key] for r in kept], float)
    pr = [pd.Period(r["month"], freq="M") for r in kept]
    x = np.array([(p - pr[0]).n for p in pr], float)
    o = nw_ols(y, x, lag=12)
    o["excludes_zero"] = bool(o["lo"] > 0 or o["hi"] < 0)
    return o


def near_golive(month_str, dates, months=6):
    m = pd.Period(month_str, freq="M").to_timestamp()
    return any(abs((m - pd.Timestamp(d)).days) <= months * 31 for d in dates)


def analyse(panel, golive, label):
    rows, kept, ncell = standardise(panel["month"], panel["cell"],
                                    panel["disagree"])
    f_all = fit(kept)
    kept_ex = [r for r in kept if not near_golive(r["month"], golive)]
    f_ex = fit(kept_ex)
    f_crude = fit(kept, key="crude_rate_pp")
    return {"register": label, "pairs": int(len(panel["disagree"])),
            "cells_pooled": ncell,
            "months_all": len(rows), "months_kept": len(kept),
            "months_dropped_low_cover": len(rows) - len(kept),
            "months_kept_excl_golive": len(kept_ex),
            "median_covered_mass": round(
                float(np.median([r["covered_mass"] for r in rows])), 4),
            "slope_standardised": f_all,
            "slope_crude": f_crude,
            "slope_standardised_excl_golive": f_ex,
            "first_month": kept[0]["month"] if kept else None,
            "last_month": kept[-1]["month"] if kept else None,
            "monthly": kept}


def verdict(prim, ctrl):
    fp = prim["slope_standardised"]
    fc = ctrl["slope_standardised"]
    if fp is None:
        return "OVERTURNED"
    if not fp["excludes_zero"]:
        return "OVERTURNED"
    if fp["slope"] < 0.05:
        return "OVERTURNED"
    if fc is not None and fc["excludes_zero"] and \
            np.sign(fc["slope"]) == np.sign(fp["slope"]) and \
            abs(fc["slope"]) >= abs(fp["slope"]):
        return "OVERTURNED"
    if fp["slope"] < 0.10:
        return "WEAKENED"
    ctrl_null = (fc is None) or (not fc["excludes_zero"])
    return "SURVIVES" if ctrl_null else "WEAKENED"


def load_ew():
    ew = pd.read_parquet(PROC / "ew_pairs.parquet",
                         columns=["gap", "band0", "band1", "same_era",
                                  "same_rt", "fabric_strict", "day1", "pt0",
                                  "txn1"])
    g = ew["gap"].to_numpy()
    m = ((g >= 1) & (g <= 730) & ew["same_era"].to_numpy()
         & ew["same_rt"].to_numpy() & ew["fabric_strict"].to_numpy())
    d = ew[m]
    mo = pd.PeriodIndex(pd.to_datetime(d["day1"].to_numpy()
                                       .astype("datetime64[D]")),
                        freq="M").astype(str).to_numpy()
    cell = np.array([f"{b}|{p}|{q}|{t}" for b, p, q, t in zip(
        d["band0"].to_numpy(), d["pt0"].to_numpy(),
        gapband(d["gap"].to_numpy()), d["txn1"].to_numpy())])
    return {"month": mo, "cell": cell,
            "disagree": (d["band0"].to_numpy() != d["band1"].to_numpy())}


def load_fr():
    fr = pd.read_parquet(PROC / "fr_pairs.parquet")
    g = fr["gap"].to_numpy()
    s0, s1 = fr["surf0"].to_numpy(), fr["surf1"].to_numpy()
    s_ok = ~np.isnan(s0) & ~np.isnan(s1)
    chr_ok = np.ones(len(fr), bool)
    for c in ("per", "hen"):
        c0, c1 = fr[f"{c}0"].to_numpy(), fr[f"{c}1"].to_numpy()
        chr_ok &= (c0 == c1) & (c0 != 0)
    hg0, hg1 = fr["hgen0"].to_numpy(), fr["hgen1"].to_numpy()
    hgen_soft = (hg0 == hg1) | (hg0 == 0) | (hg1 == 0)
    full_strict = (s_ok & (s0 == s1)) & chr_ok & hgen_soft
    m = ((g >= 1) & (g <= 730) & full_strict & ~fr["key_conflict"].to_numpy()
         & (fr["era0"].to_numpy() == fr["era1"].to_numpy()))
    d = fr[m]
    mo = pd.PeriodIndex(pd.to_datetime(d["day1"].to_numpy()
                                       .astype("datetime64[D]")),
                        freq="M").astype(str).to_numpy()
    cell = np.array([f"{b}|{k}|{q}" for b, k, q in zip(
        d["band0"].to_numpy(), d["kind"].to_numpy(),
        gapband(d["gap"].to_numpy()))])
    return {"month": mo, "cell": cell,
            "disagree": (d["band0"].to_numpy() != d["band1"].to_numpy())}


def permute_months(p, seed):
    rng = np.random.default_rng(seed)
    o = dict(p)
    o["month"] = p["month"][rng.permutation(len(p["month"]))]
    return o


def inject_trend(p, pp_per_month, seed):
    """Redraw each pair's outcome at a month-dependent probability."""
    rng = np.random.default_rng(seed)
    months = np.array(sorted(set(p["month"].tolist())))
    idx = {m: i for i, m in enumerate(months)}
    t = np.array([idx[m] for m in p["month"]], float)
    base = float(p["disagree"].mean())
    q = np.clip(base + (pp_per_month / 100.0) * (t - t.mean()), 0.001, 0.999)
    o = dict(p)
    o["disagree"] = rng.random(len(t)) < q
    return o


def main():
    ew, fr = load_ew(), load_fr()
    out = {"attack": "A3", "claim": "K3", "seed": SEED,
           "deviation": "French standardisation cells are first band x "
                        "type_batiment x gap band; the French open register "
                        "publishes no transaction type",
           "min_covered_mass": MIN_COVER, "hac_lag": 12}

    # CONTROL-FALSE: month index permuted in both arms
    cf_p = analyse(permute_months(ew, SEED), GOLIVE_EW, "england_wales")
    cf_c = analyse(permute_months(fr, SEED), GOLIVE_FR, "france")
    cf_v = verdict(cf_p, cf_c)
    # CONTROL-TRUE: French panel with an injected +0.15 pp/month trend as the
    # primary arm, the untrended French panel as the control arm
    ct_p = analyse(inject_trend(fr, 0.15, SEED), GOLIVE_FR, "france_trended")
    ct_c = analyse(fr, GOLIVE_FR, "france")
    ct_v = verdict(ct_p, ct_c)

    out["control_false"] = {"construction": "month index permuted across pairs",
                            "primary": {k: v for k, v in cf_p.items()
                                        if k != "monthly"},
                            "control_arm": {k: v for k, v in cf_c.items()
                                            if k != "monthly"},
                            "verdict": cf_v}
    out["control_true"] = {"construction": "French panel redrawn at +0.15 pp "
                                           "per month; untrended France as the "
                                           "null arm",
                           "primary": {k: v for k, v in ct_p.items()
                                       if k != "monthly"},
                           "control_arm": {k: v for k, v in ct_c.items()
                                           if k != "monthly"},
                           "verdict": ct_v}
    out["control_false_verdict"] = cf_v
    out["control_true_verdict"] = ct_v
    out["attack_admissible"] = admissible(cf_v, ct_v)

    r_p = analyse(ew, GOLIVE_EW, "england_wales")
    r_c = analyse(fr, GOLIVE_FR, "france")
    rv = verdict(r_p, r_c)
    out["real"] = {"england_wales": r_p, "france": r_c, "verdict": rv}
    out["verdict"] = rv if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a03_trend", out))
    print("CF", cf_v, "CT", ct_v, "ADM", out["attack_admissible"], "REAL",
          out["verdict"])
    print(" EW std slope", r_p["slope_standardised"], "months",
          r_p["months_kept"], "/", r_p["months_all"])
    print(" FR std slope", r_c["slope_standardised"], "months",
          r_c["months_kept"], "/", r_c["months_all"])


if __name__ == "__main__":
    main()
