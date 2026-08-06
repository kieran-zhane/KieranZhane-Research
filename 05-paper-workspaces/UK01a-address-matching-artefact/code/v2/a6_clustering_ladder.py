#!/usr/bin/env python3
"""A6 (C4, C5): the clustering that killed M4 was never applied where M1 could fail.

Arm (i) clustering ladder. Every address coarsening the pipeline's own parsed
columns support, finest to coarsest, with M1's covariance refitted at each:
premises key, registered-address key, normalised address string, postcode plus
primary street number, full postcode, postcode sector, postcode district,
postcode area, local authority. Band A and band F odds ratios, clustered p,
cluster count and maximum cluster size at every level.

Arm (ii) refilter. Concentration recomputed on the full register at postcode
plus primary street number, the primary sample reselected at the same threshold
of 5, M1 refitted.

Falsification: OVERTURNED if band F clustered p > 0.05 at any level with at
least 50 clusters, or if the refiltered band F point estimate < 1.380.
WEAKENED if band F clustered p > 0.01 at any such level, or if the refiltered
sample loses more than 20 per cent of its firms and band F moves outside
1.380-2.999. SURVIVES if band F holds p < 0.01 at every level with at least 50
clusters and the refiltered band F stays inside its reported interval.

Controls. FALSE: replica with band assigned at building level and a building
random effect whose variance gives a measured building-level design effect of
at least 3, no true band effect; the procedure must find band F significant
under premises clustering and not significant under building clustering.
TRUE: replica with a real band effect and no building random effect; band F
must be significant at every ladder level.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _v2common import PROC, RESULTS, dump, load_sample, primary, rng  # noqa: E402
from _v2design import build_design, fit  # noqa: E402
from common import primary_number  # noqa: E402  (the paper's own parser)

# The registered control FALSE asks for a building random effect whose design
# effect at building level is at least 3. In the primary sample the registered
# building level, postcode plus primary street number, holds 150,018 firms in
# 101,023 clusters, a mean of 1.485, so its design effect is bounded above by
# 1.485 and the registered value is arithmetically unreachable there. The
# control is therefore run at the finest ladder level whose mean cluster size
# can carry a design effect of 3, chosen by the printed rule below. This is a
# recorded deviation.
BUILDING = "lvl_sector"
MIN_MEAN_CLUSTER = 3.5


def add_levels(d: pd.DataFrame) -> pd.DataFrame:
    """Enumerate the address coarsenings the parsed columns support."""
    d = d.copy()
    key = d["reg_addr_key"].astype("string")
    pc = key.str.split("|", n=1).str[0]
    an = key.str.split("|", n=1).str[1]
    pn = pd.Series([primary_number(a) if isinstance(a, str) else None for a in an],
                   index=d.index, dtype="string")
    own = d["company_number"].astype("string")   # unkeyed firms cluster alone
    d["lvl_premises"] = d["premises_key"].astype("string").fillna(own)
    d["lvl_reg_addr"] = key.fillna(own)
    d["lvl_addr_norm"] = an.fillna(own)
    d["lvl_postcode_number"] = pd.Series(
        np.where(pn.notna(), pc.fillna("") + "|#" + pn.fillna(""),
                 pc.fillna("") + "|@" + an.fillna("")),
        index=d.index, dtype="string").where(pc.notna(), own)
    d["lvl_postcode"] = pc.fillna(own)
    d["lvl_sector"] = pc.str.slice(0, -2).fillna(own)
    d["lvl_district"] = pc.str.split(" ", n=1).str[0].fillna(own)
    d["lvl_area"] = d["postcode_area"].astype("string").fillna(own)
    d["lvl_local_authority"] = d["local_authority_label"].astype("string").fillna(own)
    return d


LADDER = ["lvl_premises", "lvl_reg_addr", "lvl_addr_norm", "lvl_postcode_number",
          "lvl_postcode", "lvl_sector", "lvl_district", "lvl_area",
          "lvl_local_authority"]


def ladder_run(d: pd.DataFrame, y: str, label: str, band_col: str = "band") -> dict:
    X, yv, dd = build_design(d, y, band_col=band_col)
    res = fit(X, yv)
    out = {"label": label, "n": int(len(dd)), "events": int(yv.sum()), "levels": {}}
    out["iid"] = {b: {"or": round(float(np.exp(res.params[f"band_{b}"])), 5),
                      "p": float(f"{res.pvalues[f'band_{b}']:.4e}"),
                      "se": round(float(res.bse[f"band_{b}"]), 5)}
                  for b in ("A", "F") if f"band_{b}" in X.columns}
    for lv in LADDER:
        if lv not in dd.columns:
            continue
        g = dd[lv].astype("category").cat.codes.to_numpy()
        sizes = np.bincount(g[g >= 0])
        try:
            rc = fit(X, yv, groups=g, start=res.params)
        except Exception as e:                                  # noqa: BLE001
            out["levels"][lv] = {"status": f"failed: {e}"}
            continue
        ci = rc.conf_int()
        row = {"n_clusters": int(len(sizes)), "max_cluster": int(sizes.max()),
               "mean_cluster": round(float(sizes.mean()), 3)}
        for b in ("A", "F"):
            nm = f"band_{b}"
            if nm in X.columns:
                row[b] = {"or": round(float(np.exp(rc.params[nm])), 5),
                          "p": float(f"{rc.pvalues[nm]:.4e}"),
                          "ci_low": round(float(np.exp(ci.loc[nm, 0])), 5),
                          "ci_high": round(float(np.exp(ci.loc[nm, 1])), 5),
                          "se": round(float(rc.bse[nm]), 5)}
        out["levels"][lv] = row
        print(f"    {lv:<22} k={row['n_clusters']:>7,} max={row['max_cluster']:>6,} "
              f"F_OR={row.get('F', {}).get('or')} p={row.get('F', {}).get('p')}",
              flush=True)
    return out


def verdict_ladder(o: dict) -> str:
    bad_over, bad_weak = [], []
    for lv, r in o["levels"].items():
        if "F" not in r or r["n_clusters"] < 50:
            continue
        if r["F"]["p"] > 0.05:
            bad_over.append(lv)
        elif r["F"]["p"] > 0.01:
            bad_weak.append(lv)
    if bad_over:
        return "OVERTURNED"
    return "WEAKENED" if bad_weak else "SURVIVES"


def refilter(df: pd.DataFrame) -> dict:
    """Concentration recomputed on the full register at postcode + street number."""
    ch = pd.read_parquet(PROC / "ch_addresses.parquet",
                         columns=["company_number", "postcode", "addr_norm",
                                  "primary_number", "reg_addr_key"])
    ch = ch[ch["reg_addr_key"].notna()]
    pn = ch["primary_number"].astype("string")
    key = np.where(pn.notna(),
                   ch["postcode"].astype(str) + "|#" + pn.fillna("").astype(str),
                   ch["postcode"].astype(str) + "|@" + ch["addr_norm"].fillna("").astype(str))
    ch["pn_key"] = key
    cnt = ch.groupby("pn_key", observed=True)["company_number"].size()
    m = df.merge(ch[["company_number", "pn_key"]], on="company_number", how="left")
    m["n_at_pn"] = m["pn_key"].map(cnt).fillna(1).astype(int)
    sub = m[m["n_at_pn"] <= 5].copy()
    sub = add_levels(sub)
    out = {"register_pn_keys": int(len(cnt)),
           "primary_paper_n": int((df["n_companies_at_address"] <= 5).sum()),
           "refiltered_n_rows": int(len(sub))}
    r = ladder_run(sub, "open_insolvency", "refiltered_primary")
    out["fit"] = r
    out["firms_lost_pct"] = round(
        100 * (1 - r["n"] / max(1, (df["n_companies_at_address"] <= 5).sum())), 3)
    return out


def sim_replica(prim: pd.DataFrame, sigma: float, band_at_building: bool,
                band_effect: bool, seed_off: int) -> pd.DataFrame:
    """Replica with covariates fixed and a synthetic outcome."""
    d = add_levels(prim)
    X, yv, dd = build_design(d, "open_insolvency")
    cols = list(X.columns)
    m1 = fit(X, yv)
    beta = np.array([float(m1.params[c]) for c in cols])
    r = rng(seed_off)
    if band_at_building:
        bl = dd[BUILDING].astype("category")
        codes = bl.cat.codes.to_numpy()
        marg = dd["band"].astype("object").value_counts(normalize=True)
        lv = list(marg.index)
        pick = r.choice(len(lv), size=int(codes.max()) + 1, p=marg.to_numpy())
        newband = np.array(lv, dtype=object)[pick][codes]
        dd = dd.copy()
        dd["band"] = pd.Categorical(newband,
                                    categories=list(prim["band"].cat.categories),
                                    ordered=True)
        X, yv, dd = build_design(dd, "open_insolvency")
        cols = list(X.columns)
        beta = np.array([float(m1.params[c]) if c in m1.params.index else 0.0
                         for c in cols])
    if not band_effect:
        for j, c in enumerate(cols):
            if c.startswith("band_"):
                beta[j] = 0.0
    eta = X.to_numpy(float) @ beta
    if sigma > 0:
        codes = dd[BUILDING].astype("category").cat.codes.to_numpy()
        u = r.normal(0, sigma, size=int(codes.max()) + 1)
        eta = eta + u[codes]
    rate = float(prim["open_insolvency"].mean())
    lo, hi = -40.0, 40.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if float(np.mean(1 / (1 + np.exp(-(eta + mid))))) > rate:
            hi = mid
        else:
            lo = mid
    eta = eta + (lo + hi) / 2
    dd = dd.copy()
    dd["y_sim"] = (r.random(len(eta)) < 1 / (1 + np.exp(-eta))).astype(int)
    return dd


def deff_at_building(dd: pd.DataFrame) -> tuple[float, dict]:
    X, yv, d2 = build_design(dd, "y_sim")
    res = fit(X, yv)
    gp = d2["lvl_premises"].astype("category").cat.codes.to_numpy()
    gb = d2[BUILDING].astype("category").cat.codes.to_numpy()
    rp = fit(X, yv, groups=gp, start=res.params)
    rb = fit(X, yv, groups=gb, start=res.params)
    nm = "band_F"
    d = float(rb.bse[nm] / rp.bse[nm]) ** 2
    info = {"premises_p": float(f"{rp.pvalues[nm]:.4e}"),
            "building_p": float(f"{rb.pvalues[nm]:.4e}"),
            "premises_se": round(float(rp.bse[nm]), 5),
            "building_se": round(float(rb.bse[nm]), 5),
            "deff": round(d, 3), "events": int(yv.sum())}
    return d, info


def main() -> None:
    global BUILDING
    df = load_sample()
    prim = primary(df)
    out = {"attack": "A6", "claim": "C4, C5"}

    pl = add_levels(prim)
    caps = {lv: {"clusters": int(pl[lv].nunique()),
                 "mean_cluster": round(len(pl) / pl[lv].nunique(), 4),
                 "max_deff_attainable": round(len(pl) / pl[lv].nunique(), 4)}
            for lv in LADDER}
    for lv in LADDER:
        if caps[lv]["mean_cluster"] >= MIN_MEAN_CLUSTER:
            BUILDING = lv
            break
    out["building_level_selection"] = {
        "levels": caps, "rule": f"finest ladder level with mean cluster size "
                                f">= {MIN_MEAN_CLUSTER}", "chosen": BUILDING,
        "deviation": ("the registered building level, postcode plus primary street "
                      "number, holds 1.485 firms per cluster in the primary sample, "
                      "so a design effect of 3 is arithmetically unreachable there")}
    print(f"building level for CONTROL FALSE: {BUILDING} "
          f"(mean cluster {caps[BUILDING]['mean_cluster']})", flush=True)

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: building-level band, building random effect, no band effect",
          flush=True)
    grid = []
    chosen = None
    for sigma in [0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0]:
        dd = sim_replica(prim, sigma, band_at_building=True, band_effect=False,
                         seed_off=100)
        d, info = deff_at_building(dd)
        info["sigma"] = sigma
        grid.append(info)
        print(f"    sigma={sigma} deff={info['deff']} prem_p={info['premises_p']} "
              f"bldg_p={info['building_p']}", flush=True)
        if d >= 3.0 and chosen is None:
            chosen = info
    out["control_false"] = {
        "sigma_grid": grid, "chosen": chosen,
        "rule": "smallest sigma on the grid with measured building-level deff >= 3",
        "required": "band F significant (p<0.05) under premises clustering and "
                    "not significant under building clustering",
        "passes": bool(chosen is not None and chosen["premises_p"] < 0.05
                       and chosen["building_p"] >= 0.05),
    }
    print(f"CONTROL FALSE pass={out['control_false']['passes']}", flush=True)

    # ---------------------------------------------------------- CONTROL TRUE
    print("CONTROL TRUE: real band effect, no building random effect", flush=True)
    dd = sim_replica(prim, 0.0, band_at_building=False, band_effect=True,
                     seed_off=101)
    ct = ladder_run(dd, "y_sim", "control_true")
    sig = {lv: (r.get("F", {}).get("p", 1.0) < 0.05)
           for lv, r in ct["levels"].items() if r.get("n_clusters", 0) >= 50}
    out["control_true"] = {"result": ct, "significant_by_level": sig,
                           "required": "band F significant at every ladder level",
                           "passes": bool(all(sig.values()))}
    print(f"CONTROL TRUE pass={out['control_true']['passes']}", flush=True)

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])

    # ---------------------------------------------------------- REAL
    if out["admissible"]:
        print("REAL RUN: ladder", flush=True)
        real = {"ladder": ladder_run(add_levels(prim), "open_insolvency", "M1 ladder")}
        print("REAL RUN: refilter", flush=True)
        real["refilter"] = refilter(df)
        v = verdict_ladder(real["ladder"])
        rf = real["refilter"]["fit"]["levels"].get("lvl_premises", {}).get("F", {})
        real["refiltered_band_F"] = rf
        if rf and rf.get("or", 0) < 1.380:
            v = "OVERTURNED"
        elif (real["refilter"]["firms_lost_pct"] > 20
              and rf and not (1.380 <= rf.get("or", 0) <= 2.999)):
            v = "WEAKENED" if v == "SURVIVES" else v
        real["verdict"] = v
        out["real"] = real
        print("VERDICT:", v, flush=True)
    else:
        out["real"] = {"skipped": "attack inadmissible; claims C4/C5 UNTESTED by A6"}
    dump(out, RESULTS / "v2_a6.json")


if __name__ == "__main__":
    main()
