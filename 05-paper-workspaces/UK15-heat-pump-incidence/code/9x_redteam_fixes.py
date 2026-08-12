#!/usr/bin/env python3
# WITHDRAWN CLAIM QUOTED AS THE CLAIM UNDER TEST. The string below is the claim this code tests and refutes. It is not asserted here. See attacks/WITHDRAWN.txt.
"""
9x_redteam_fixes.py - UK-15, recomputation behind the verified red-team
corrections. Nothing here is estimated or carried forward; every number the
corrected manuscript quotes that is not already in headline.json, attack.json
or supporting.json is computed here.

Blocks:

  R1  the "order of magnitude" claim in Section 5.4 / RESULTS Finding 4:
      the actual ratios of |C_ECO| to every comparator index in the paper.
  R2  the two C_value intervals: what the 9 extra LSOAs in the attack frame
      do, and what actually drives the interval difference.
  R3  heat-pump subtype counts on the G2 artefact, and why they differ from
      the superseded Stage-0 substring counters.
  R4  the switcher denominators (31,165 against 31,047) and the two
      corresponding mains-gas shares.
  R5  the rural share of the detected population at property level (the
      like-for-like comparator for BUS table 1.5), and the external
      reweighting redone on the property-level flag.
  R6  the 82,691 / 83,378 lodgement reconciliation and the two ratios
      against the official redemption count.
  R7  the covariate sets actually used in each standardisation.
  R8  a full bootstrap of the indirectly standardised indices, refitting the
      Poisson GLM inside every replicate, against the conditional bootstrap
      the pipeline reported.
  R9  mains_gas_flag missingness on each of the three populations the
      manuscript's paired sentence conflates.

Writes results/redteam_fixes.json.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

from common import BUS_END, BUS_START, SEED, ci_bootstrap, concentration_index

np.random.seed(SEED)
WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"


def r(x, k: int = 4):
    return None if x is None or (isinstance(x, float) and not np.isfinite(x)) \
        else round(float(x), k)


# ------------------------------------------------------------------ R1
def block_r1(head: dict, atk: dict) -> dict:
    eco = head["benchmarks"]["eco_assessments_bus_window"]["ci"]
    comps = {
        "all_lodgements_bus_window":
            head["benchmarks"]["all_lodgements_bus_window"]["ci"],
        "bus_window_retrofit_hp_aggregate": head["headline_C_IMD"]["ci"],
        "rhi_era_retrofit_hp": head["benchmarks"]["rhi_era_hp"]["ci"],
        "pre_rhi_retrofit_hp": head["benchmarks"]["pre_rhi_hp"]["ci"],
        "bus_window_new_dwelling_hp":
            head["benchmarks"]["new_dwelling_hp_bus_window"]["ci"],
        "owner_occupied_hp_C_IMD":
            atk["attack_A_observability"]["numerator_by_tenure"]
            ["owner_occupied"]["C_IMD"]["ci"],
        "social_rented_hp_C_IMD":
            atk["attack_A_observability"]["numerator_by_tenure"]
            ["social_rented"]["C_IMD"]["ci"],
        "rural_within_hp_C_IMD": next(
            s["C"] for s in atk["attack_B_gas_rurality"]["imd_by_rural_urban"]
            ["strata"] if s["group"] == "rural"),
        "no_prior_certificate_only_hp_C_IMD":
            atk["attack_A_observability"]["numerator_variants"]
            ["no_prior_certificate_only"]["ci"],
    }
    ratios = {k: r(abs(eco) / abs(v), 3) for k, v in comps.items()}
    hp_only = {k: v for k, v in ratios.items() if k != "all_lodgements_bus_window"
               and k != "bus_window_retrofit_hp_aggregate"}
    largest_key = min(hp_only, key=lambda k: hp_only[k])
    return {
        "C_eco_assessments": eco,
        "comparator_indices": comps,
        "ratio_eco_over_comparator": ratios,
        "largest_heat_pump_related_index": {
            "name": largest_key,
            "C": comps[largest_key],
            "ratio": hp_only[largest_key],
        },
        "smallest_ratio_over_any_heat_pump_index": min(hp_only.values()),
        "largest_ratio_over_any_heat_pump_index": max(hp_only.values()),
        "ratio_over_aggregate_bus_window_index":
            ratios["bus_window_retrofit_hp_aggregate"],
# WITHDRAWN claim quoted as the claim under test; refuted here, not asserted. See attacks/WITHDRAWN.txt.
        "verdict": ("'an order of magnitude larger' is false against every "
                    "heat-pump index in the paper except the BUS-window "
                    "aggregate itself; the correct statement is a factor of "
                    f"{min(hp_only.values()):.2f} to {max(hp_only.values()):.2f} "
                    "against the individual heat-pump populations, and "
                    f"{ratios['bus_window_retrofit_hp_aggregate']:.1f} against "
                    "the aggregate BUS-window index"),
    }


# ------------------------------------------------------------------ R2
def block_r2(f: pd.DataFrame) -> dict:
    a = f["median_price"].notna()
    b = a & (f["n_price_txn"] >= 5)
    extra = f[a & ~b]
    n_ins = float(extra["installs"].sum())

    def pt(sel):
        d = f[sel]
        return concentration_index(d["installs"].to_numpy(),
                                   d["households"].to_numpy(),
                                   d["median_price"].to_numpy())

    p_head, p_atk = pt(b), pt(a)

    # Monte Carlo characterisation: 20 seeds on each frame, B = 1,000
    seeds = list(range(20))
    out_seed: dict[str, list] = {"headline_frame_32834": [],
                                 "attack_frame_32843": []}
    for tag, sel in [("headline_frame_32834", b), ("attack_frame_32843", a)]:
        d = f[sel]
        for s in seeds:
            bb = ci_bootstrap(d["installs"].to_numpy(),
                              d["households"].to_numpy(),
                              d["median_price"].to_numpy(), reps=1000, seed=s)
            out_seed[tag].append({"seed": s, "se": bb["se"],
                                  "lo95": bb["lo95"], "hi95": bb["hi95"]})

    def summ(rows):
        se = np.array([x["se"] for x in rows])
        lo = np.array([x["lo95"] for x in rows])
        hi = np.array([x["hi95"] for x in rows])
        return {"se_mean": r(se.mean()), "se_min": r(se.min()),
                "se_max": r(se.max()),
                "lo95_mean": r(lo.mean()), "lo95_min": r(lo.min()),
                "lo95_max": r(lo.max()),
                "hi95_mean": r(hi.mean()), "hi95_min": r(hi.min()),
                "hi95_max": r(hi.max()),
                "width_mean": r((hi - lo).mean()),
                "width_min": r((hi - lo).min()),
                "width_max": r((hi - lo).max())}

    s_head = summ(out_seed["headline_frame_32834"])
    s_atk = summ(out_seed["attack_frame_32843"])

    # a large-B reference on each frame
    big = {}
    for tag, sel in [("headline_frame_32834", b), ("attack_frame_32843", a)]:
        d = f[sel]
        bb = ci_bootstrap(d["installs"].to_numpy(), d["households"].to_numpy(),
                          d["median_price"].to_numpy(), reps=20000, seed=SEED)
        big[tag] = {"ci": bb["ci"], "lo95": bb["lo95"], "hi95": bb["hi95"],
                    "se": bb["se"], "reps": 20000}

    return {
        "extra_lsoas_in_attack_frame": int((a & ~b).sum()),
        "installs_in_those_lsoas": int(n_ins),
        "households_in_those_lsoas": r(float(extra["households"].sum()), 1),
        "share_of_households_in_those_lsoas":
            r(float(extra["households"].sum() / f.loc[a, "households"].sum()), 6),
        "point_estimate_headline_frame": r(p_head, 6),
        "point_estimate_attack_frame": r(p_atk, 6),
        "point_estimate_difference": r(p_atk - p_head, 6),
        "reported_headline_interval": [0.1408, 0.1782],
        "reported_attack_interval": [0.1377, 0.1781],
        "seed_sweep_B1000": {"headline_frame_32834": s_head,
                             "attack_frame_32843": s_atk,
                             "n_seeds": len(seeds)},
        "seed_sweep_rows": out_seed,
        "large_B_reference": big,
        "diagnosis": (
            "the 9 extra LSOAs carry zero adoptions and 0.01 per cent of "
            "households, and move the point estimate by less than 1e-5, so "
            "they cannot be the cause. The bootstrap draws "
            "rng.integers(0, m, m), so changing the number of areas m changes "
            "the random stream: the two runs are independent Monte Carlo "
            "draws at B = 1,000, and the observed gap sits inside the "
            "seed-to-seed spread of either frame."),
    }


# ------------------------------------------------------------------ R3
EPC_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)
HP_RE = r"heat pump|pwmp gwres"


def _subtype_overlaps() -> dict:
    """Second pass over mainheat_description only, to reconcile the Stage-0
    substring counters against the mutually exclusive G2 assignment."""
    keys = ["air", "ground", "water", "community", "welsh",
            "air_and_ground", "air_also_water_or_community",
            "ground_also_air_water_or_community", "none_of_the_four", "total"]
    acc = {k: 0 for k in keys}
    t0 = time.time()
    for y in range(2012, 2027):
        f = EPC_DIR / f"certificates-{y}.csv"
        if not f.exists():
            continue
        for ch in pd.read_csv(f, usecols=["mainheat_description"], dtype=str,
                              chunksize=400_000, encoding="utf-8",
                              on_bad_lines="skip", low_memory=False):
            md = ch["mainheat_description"].fillna("").str.lower()
            md = md[md.str.contains(HP_RE, regex=True)]
            if not len(md):
                continue
            air = md.str.contains("air source|air-source|awyr")
            gnd = md.str.contains("ground source|ground-source|ddaear")
            wat = md.str.contains("water source|water-source")
            com = md.str.contains("community")
            wel = md.str.contains("pwmp gwres")
            acc["total"] += int(len(md))
            acc["air"] += int(air.sum())
            acc["ground"] += int(gnd.sum())
            acc["water"] += int(wat.sum())
            acc["community"] += int(com.sum())
            acc["welsh"] += int(wel.sum())
            acc["air_and_ground"] += int((air & gnd).sum())
            acc["air_also_water_or_community"] += int((air & (wat | com)).sum())
            acc["ground_also_air_water_or_community"] += int(
                (gnd & (air | wat | com)).sum())
            acc["none_of_the_four"] += int((~(air | gnd | wat | com)).sum())
        print(f"    subtype pass {f.name}: cum {acc['total']:,} "
              f"({time.time() - t0:.0f}s)", flush=True)
    return acc


def block_r3(hp: pd.DataFrame, stage0: dict) -> dict:
    vc = hp["hp_subtype"].value_counts().to_dict()
    out = {
        "g2_hp_subtype_counts": {k: int(v) for k, v in vc.items()},
        "g2_total": int(sum(vc.values())),
        "stage0_substring_counters": stage0["ew"]["subtype"],
        "note": ("the Stage-0 counters are independent substring counts over "
                 "the same 378,981 certificates and can fire on the same row "
                 "more than once; hp_subtype is a mutually exclusive "
                 "assignment with priority community > water > air > ground, "
                 "so the two are not the same partition and only hp_subtype "
                 "sums to the certificate total"),
    }
    ov = _subtype_overlaps()
    out["substring_overlaps"] = ov
    out["stage0_reproduced"] = {
        "air": ov["air"], "ground": ov["ground"],
        "community": ov["community"], "welsh_language": ov["welsh"],
        "matches_stage0": (ov["air"] == stage0["ew"]["subtype"]["air"]
                           and ov["ground"] == stage0["ew"]["subtype"]["ground"]
                           and ov["community"]
                           == stage0["ew"]["subtype"]["community"]
                           and ov["welsh"]
                           == stage0["ew"]["subtype"]["welsh_language"]),
    }
    out["reconciliation"] = {
        "stage0_air_minus_g2_air": ov["air"] - int(vc.get("air_source", 0)),
        "air_rows_reassigned_to_water_or_community":
            ov["air_also_water_or_community"],
        "stage0_ground_minus_g2_ground":
            ov["ground"] - int(vc.get("ground_source", 0)),
        "ground_rows_reassigned_upward":
            ov["ground_also_air_water_or_community"],
        "rows_matching_none_of_the_four_substrings": ov["none_of_the_four"],
        "g2_other_hp": int(vc.get("other_hp", 0)),
    }
    return out


# ------------------------------------------------------------------ R4
def block_r4(f: pd.DataFrame, inst: pd.DataFrame, prior: pd.DataFrame) -> dict:
    p = prior.rename(columns={"uprn_i": "uprn_key"})
    inst = inst.copy()
    inst["uprn_key"] = pd.to_numeric(inst["uprn"], errors="coerce")
    m = inst.merge(p[["uprn_key", "prior_date", "prior_is_hp",
                      "prior_main_fuel", "prior_band"]],
                   on="uprn_key", how="left")
    eng = set(f["lsoa11cd"])
    me = m[m["lsoa11cd"].isin(eng)].copy()
    me["prior_is_hp_b"] = me["prior_is_hp"].astype("object")
    sw = me[me["prior_is_hp_b"] == False].copy()                  # noqa: E712
    fuel = sw["prior_main_fuel"].fillna("").str.lower()
    readable = fuel != ""
    on_gas = fuel.str.contains("mains gas")
    n_all, n_read = int(len(sw)), int(readable.sum())
    n_gas = int(on_gas.sum())
    n_gas_read = int((on_gas & readable).sum())

    sw2 = sw.merge(f[["lsoa11cd", "imd_decile"]], on="lsoa11cd", how="left")
    fuel2 = sw2["prior_main_fuel"].fillna("").str.lower()
    sw2["readable"] = fuel2 != ""
    sw2["on_gas"] = fuel2.str.contains("mains gas")
    tab = (sw2.groupby("imd_decile")
           .agg(switchers=("on_gas", "size"),
                readable=("readable", "sum"),
                on_gas=("on_gas", "sum")).reset_index())
    tab["share_all_switchers"] = (tab["on_gas"] / tab["switchers"]).round(4)
    tab["share_readable_only"] = (tab["on_gas"] / tab["readable"]).round(4)

    return {
        "england_switchers_all": n_all,
        "england_switchers_with_readable_prior_fuel": n_read,
        "england_switchers_without_readable_prior_fuel": n_all - n_read,
        "previously_on_mains_gas": n_gas,
        "share_over_all_switchers": r(n_gas / n_all),
        "share_over_readable_only": r(n_gas_read / n_read),
        "check_on_gas_all_equals_readable": n_gas == n_gas_read,
        "by_imd_decile": tab.to_dict("records"),
        "table_a2_column_sums": {
            "switchers": int(tab["switchers"].sum()),
            "readable": int(tab["readable"].sum()),
            "on_gas": int(tab["on_gas"].sum()),
        },
    }


# ------------------------------------------------------------------ R5
def block_r5(f: pd.DataFrame, inst: pd.DataFrame, sup: dict) -> dict:
    eng = set(f["lsoa11cd"])
    ie = inst[inst["lsoa11cd"].isin(eng)].copy()
    ie = ie.merge(f[["lsoa11cd", "rural", "households", "imd_rank",
                     "median_price"]].rename(columns={"rural": "lsoa_rural"}),
                  on="lsoa11cd", how="left")
    prop_known = ie["rural_flag"].notna()
    prop_rural = float(ie.loc[prop_known, "rural_flag"].mean())
    lsoa_rural = float((ie["lsoa_rural"] == "rural").mean())

    # England and Wales, for the Section 5.5 composition sentence
    all_known = inst["rural_flag"].notna()
    prop_rural_ew = float(inst.loc[all_known, "rural_flag"].mean())

    agree = pd.crosstab(ie.loc[prop_known, "rural_flag"],
                        ie.loc[prop_known, "lsoa_rural"])

    tgt = sup["bus_official"]["table_1_5_rural_urban_to_may2026"]["Rural"]["share"]
    w_r = tgt / prop_rural
    w_u = (1 - tgt) / (1 - prop_rural)
    ie["w"] = np.where(ie["rural_flag"] == 1.0, w_r,
                       np.where(ie["rural_flag"] == 0.0, w_u, 1.0))
    cnt = ie.groupby("lsoa11cd")["w"].sum().rename("n_w").reset_index()
    g = f.merge(cnt, on="lsoa11cd", how="left")
    g["n_w"] = g["n_w"].fillna(0)
    rw_imd = ci_bootstrap(g["n_w"].to_numpy(), g["households"].to_numpy(),
                          g["imd_rank"].to_numpy(), seed=SEED)
    gv = g[g["median_price"].notna()]
    rw_val = ci_bootstrap(gv["n_w"].to_numpy(), gv["households"].to_numpy(),
                          gv["median_price"].to_numpy(), seed=SEED)
    raw_val = ci_bootstrap(gv["installs"].to_numpy(), gv["households"].to_numpy(),
                           gv["median_price"].to_numpy(), seed=SEED)

    return {
        "england_frame_properties": int(len(ie)),
        "properties_with_readable_rural_flag": int(prop_known.sum()),
        "property_level_rural_share_england": r(prop_rural),
        "lsoa_majority_rural_share_england": r(lsoa_rural),
        "property_level_rural_share_england_and_wales": r(prop_rural_ew),
        "bus_official_rural_share": tgt,
        "agreement_property_vs_lsoa": {
            "urban_flag_urban_lsoa": int(agree.loc[0.0, "urban"]),
            "urban_flag_rural_lsoa": int(agree.loc[0.0, "rural"]),
            "rural_flag_urban_lsoa": int(agree.loc[1.0, "urban"]),
            "rural_flag_rural_lsoa": int(agree.loc[1.0, "rural"]),
        },
        "reweight_property_level": {
            "weight_rural": r(w_r), "weight_urban": r(w_u),
            "C_IMD_reweighted": rw_imd, "C_value_reweighted": rw_val,
            "C_value_unweighted_same_frame": raw_val,
            "value_index_fall_pct": r(
                100 * (1 - rw_val["ci"] / raw_val["ci"]), 1),
        },
        "reweight_lsoa_level_reported":
            sup["attack_B_external_reweight"],
    }


# ------------------------------------------------------------------ R6
def block_r6(hp: pd.DataFrame, stage0: dict, head: dict, sup: dict) -> dict:
    h = hp.copy()
    h["tt"] = h["transaction_type"].fillna("").str.lower()
    h["retrofit"] = ~h["tt"].str.contains("new dwelling")
    ld = h["lodgement_date"].fillna("")
    h["month"] = ld.str.slice(0, 7)
    ret = h[h["retrofit"]]
    ret_ld = ret["lodgement_date"].fillna("")

    exact = ret[(ret_ld >= BUS_START) & (ret_ld <= BUS_END)]
    month_grain = ret[(ret["month"] >= BUS_START[:7])
                      & (ret["month"] <= BUS_END[:7])]
    early_may = month_grain[month_grain["lodgement_date"] < BUS_START]
    la_missing = month_grain[month_grain["local_authority"].isna()]
    stage0_repro = month_grain[month_grain["local_authority"].notna()]

    red = sup["bus_official"]["redemptions_paid_hp_to_mar2026_ew"]
    props = head["counts"]["bus_window_properties_deduped"]
    lodg = head["counts"]["bus_window_retrofit_hp_lodgements"]

    return {
        "stage0_reported_lodgements": stage0["detector"]
            ["ew_epc_hp_lodgements_bus_era"],
        "stage0_reported_ratio": stage0["detector"]["epc_over_bus_national"],
        "recomputed_month_grain_with_la": int(len(stage0_repro)),
        "recomputed_month_grain_all": int(len(month_grain)),
        "lodgements_1_to_22_may_2022": int(len(early_may)),
        "month_grain_rows_without_local_authority": int(len(la_missing)),
        "g2_exact_window_lodgements": int(len(exact)),
        "g2_reported_lodgements": lodg,
        "reconciliation": {
            "stage0_month_grain_with_la": int(len(stage0_repro)),
            "less_lodgements_before_23_may_2022_with_la":
                int(len(early_may[early_may["local_authority"].notna()])),
            "plus_window_lodgements_without_la":
                int(len(exact[exact["local_authority"].isna()])),
            "equals_g2_exact_window": int(len(exact)),
            "check": int(len(stage0_repro))
                     - int(len(early_may[early_may["local_authority"].notna()]))
                     + int(len(exact[exact["local_authority"].isna()]))
                     == int(len(exact)),
        },
        "dedup_lodgements_to_properties": {
            "lodgements": lodg, "properties": props,
            "duplicate_lodgements_removed": lodg - props,
        },
        "ratios_against_official_redemptions": {
            "official_redemptions_hp_to_mar2026_ew": red,
            "stage0_lodgement_ratio": r(
                stage0["detector"]["ew_epc_hp_lodgements_bus_era"] / red, 4),
            "g2_exact_window_lodgement_ratio": r(len(exact) / red, 4),
            "g2_property_ratio": r(props / red, 4),
        },
        "note": ("1.046 and 0.946 are not the same ratio: the first is "
                 "month-grain retrofit heat-pump LODGEMENTS with a local "
                 "authority code over redemptions, the second is "
                 "date-exact lodgements deduplicated to PROPERTIES over the "
                 "same redemption count"),
    }


# ------------------------------------------------------------------ R7
def block_r7(atk: dict) -> dict:
    std = atk["attack_B_gas_rurality"]["indirect_standardisation"]
    return {k: {"covariates": v["covariates"],
                "n_covariates": len(v["covariates"]),
                "deviance_explained": v["deviance_explained"],
                "C": v["C_standardised"]["ci"],
                "lo95": v["C_standardised"]["lo95"],
                "hi95": v["C_standardised"]["hi95"],
                "lsoas": v["lsoas"]}
            for k, v in std.items()}


# ------------------------------------------------------------------ R8
def _glm_expected(y: np.ndarray, X: np.ndarray, off: np.ndarray) -> np.ndarray:
    """Poisson IRLS with a log offset. Returns fitted expected counts."""
    beta = np.zeros(X.shape[1])
    beta[0] = np.log(max(y.sum(), 1.0) / max(np.exp(off).sum(), 1e-12))
    for _ in range(60):
        eta = X @ beta + off
        eta = np.clip(eta, -50, 50)
        mu = np.exp(eta)
        w = mu
        z = (X @ beta) + (y - mu) / np.maximum(mu, 1e-12)
        XtW = X.T * w
        A = XtW @ X
        b = XtW @ z
        try:
            new = np.linalg.solve(A, b)
        except np.linalg.LinAlgError:
            new = np.linalg.lstsq(A, b, rcond=None)[0]
        if np.max(np.abs(new - beta)) < 1e-10:
            beta = new
            break
        beta = new
    return np.exp(np.clip(X @ beta + off, -50, 50))


def std_full_bootstrap(f: pd.DataFrame, ncol: str, popcol: str, rankcol: str,
                       covars: list[str], reps: int = 1000,
                       seed: int = SEED) -> dict:
    d = f.dropna(subset=covars + [ncol, popcol, rankcol]).copy()
    d = d[d[popcol] > 0]
    y = d[ncol].to_numpy(dtype=float)
    X = np.column_stack([np.ones(len(d))]
                        + [d[c].to_numpy(dtype=float) for c in covars])
    off = np.log(d[popcol].to_numpy(dtype=float))
    rank = d[rankcol].to_numpy(dtype=float)
    exp_full = _glm_expected(y, X, off)
    point = concentration_index(y, exp_full, rank)

    rng = np.random.default_rng(seed)
    m = len(d)
    draws = np.empty(reps)
    for b in range(reps):
        idx = rng.integers(0, m, m)
        yb, Xb, ob, rb = y[idx], X[idx], off[idx], rank[idx]
        eb = _glm_expected(yb, Xb, ob)
        draws[b] = concentration_index(yb, eb, rb)
    lo, hi = np.nanpercentile(draws, [2.5, 97.5])
    se = float(np.nanstd(draws, ddof=1))
    return {"ci": r(point), "lo95": r(lo), "hi95": r(hi), "se": r(se),
            "n_areas": m, "mde_80pct": r(2.802 * se)}


def block_r8(f: pd.DataFrame, fv: pd.DataFrame, atk: dict) -> dict:
    std = atk["attack_B_gas_rurality"]["indirect_standardisation"]
    specs = [
        ("imd_gas_rural", f, "imd_rank", ["gas_share", "rural_share"]),
        ("imd_gas_rural_flex", f, "imd_rank",
         ["gas_share", "gas_share2", "rural_share"]),
        ("imd_gas_rural_stock", f, "imd_rank",
         ["gas_share", "gas_share2", "rural_share", "flat_share",
          "mean_floor_area"]),
        ("imd_gasflag_rural", f, "imd_rank", ["gasflag_share", "rural_share"]),
        ("value_gas_rural", fv, "median_price", ["gas_share", "rural_share"]),
        ("value_gasflag_rural", fv, "median_price",
         ["gasflag_share", "rural_share"]),
        ("value_gas_rural_stock", fv, "median_price",
         ["gas_share", "gas_share2", "rural_share", "flat_share",
          "mean_floor_area"]),
    ]
    out = {}
    for tag, frame, rankcol, covars in specs:
        t0 = time.time()
        full = std_full_bootstrap(frame, "installs", "households", rankcol,
                                  covars, reps=1000, seed=SEED)
        cond = std[tag]["C_standardised"]
        wc = full["hi95"] - full["lo95"]
        wo = cond["hi95"] - cond["lo95"]
        out[tag] = {
            "covariates": covars,
            "conditional_bootstrap_reported": cond,
            "full_bootstrap_glm_refitted": full,
            "point_estimate_agrees": abs(full["ci"] - cond["ci"]) < 5e-4,
            "width_conditional": r(wo), "width_full": r(wc),
            "width_ratio_full_over_conditional": r(wc / wo, 3),
            "se_ratio_full_over_conditional": r(full["se"] / cond["se"], 3),
            "sign_of_conclusion_changes":
                (cond["lo95"] > 0) != (full["lo95"] > 0)
                or (cond["hi95"] < 0) != (full["hi95"] < 0),
            "runtime_s": round(time.time() - t0, 1),
        }
        print(f"  {tag:24s} conditional [{cond['lo95']:+.4f}, "
              f"{cond['hi95']:+.4f}]  full [{full['lo95']:+.4f}, "
              f"{full['hi95']:+.4f}]  width x{wc / wo:.2f} "
              f"({out[tag]['runtime_s']:.0f}s)", flush=True)
    return out


# ------------------------------------------------------------------ R9
def block_r9(hp: pd.DataFrame) -> dict:
    h = hp.copy()
    h["tt"] = h["transaction_type"].fillna("").str.lower()
    h["retrofit"] = ~h["tt"].str.contains("new dwelling")
    ld = h["lodgement_date"].fillna("")
    h["in_window"] = (ld >= BUS_START) & (ld <= BUS_END)
    gf = h["mains_gas_flag"].fillna("").str.upper()
    h["readable"] = gf.isin(["Y", "N"])

    def miss(sel, label):
        d = h[sel]
        return {"population": label, "certificates": int(len(d)),
                "readable": int(d["readable"].sum()),
                "missing_share": r(1 - d["readable"].mean())}

    return {
        "all_hp_certificates_2012_2026": miss(
            pd.Series(True, index=h.index), "all heat-pump certificates, "
                                            "2012 to 2026"),
        "bus_window_all_hp": miss(h["in_window"],
                                  "all heat-pump certificates in the BUS "
                                  "window"),
        "bus_window_retrofit_hp": miss(h["in_window"] & h["retrofit"],
                                       "retrofit heat-pump certificates in "
                                       "the BUS window"),
        "bus_window_new_dwelling_hp": miss(h["in_window"] & ~h["retrofit"],
                                           "new-dwelling heat-pump "
                                           "certificates in the BUS window"),
        "note": ("the manuscript's paired sentence quoted 57.2 per cent over "
                 "all heat-pump certificates 2012-2026 against 7.9 per cent "
                 "over BUS-window retrofit heat-pump certificates only, which "
                 "are different populations; both halves are restated on the "
                 "same pair of populations"),
    }


# ------------------------------------------------------------------ main
def main() -> None:
    t_start = time.time()
    RES.mkdir(parents=True, exist_ok=True)
    head = json.load(open(RES / "headline.json"))
    atk = json.load(open(RES / "attack.json"))
    sup = json.load(open(RES / "supporting.json"))
    stage0 = json.load(open(RES / "stage0.json"))

    hp = pd.read_parquet(PROC / "hp_lodgements.parquet")
    inst = pd.read_parquet(PROC / "bus_installs.parquet")
    prior = pd.read_parquet(PROC / "prior_cert.parquet")
    f_head = pd.read_parquet(PROC / "lsoa_analysis.parquet")
    f_plus = pd.read_parquet(PROC / "lsoa_analysis_plus.parquet")
    f_plus = f_plus.copy()
    f_plus["gas_share2"] = f_plus["gas_share"] ** 2
    fv = f_plus[f_plus["median_price"].notna()].copy()

    out: dict = {"seed": SEED, "bus_window": [BUS_START, BUS_END]}

    print("R1 order-of-magnitude ratios")
    out["R1_order_of_magnitude"] = block_r1(head, atk)
    print("   ", out["R1_order_of_magnitude"]["verdict"])

    print("R2 the two C_value intervals")
    out["R2_value_interval_forensics"] = block_r2(f_head)
    print("    extra LSOAs carry",
          out["R2_value_interval_forensics"]["installs_in_those_lsoas"],
          "adoptions; point estimates differ by",
          out["R2_value_interval_forensics"]["point_estimate_difference"])
    print("    seed sweep, headline frame:",
          out["R2_value_interval_forensics"]["seed_sweep_B1000"]
          ["headline_frame_32834"])
    print("    seed sweep, attack frame:  ",
          out["R2_value_interval_forensics"]["seed_sweep_B1000"]
          ["attack_frame_32843"])

    print("R3 heat-pump subtype counts")
    out["R3_subtype_counts"] = block_r3(hp, stage0)
    print("   ", out["R3_subtype_counts"]["g2_hp_subtype_counts"])

    print("R4 switcher denominators")
    out["R4_switcher_denominators"] = block_r4(f_plus, inst, prior)
    print("   ", {k: v for k, v in out["R4_switcher_denominators"].items()
                  if not isinstance(v, (list, dict))})

    print("R5 property-level rural share")
    out["R5_rural_like_for_like"] = block_r5(f_plus, inst, sup)
    print("    property-level",
          out["R5_rural_like_for_like"]["property_level_rural_share_england"],
          "against LSOA majority",
          out["R5_rural_like_for_like"]["lsoa_majority_rural_share_england"])

    print("R6 lodgement reconciliation")
    out["R6_lodgement_reconciliation"] = block_r6(hp, stage0, head, sup)
    print("   ", out["R6_lodgement_reconciliation"]["reconciliation"])

    print("R7 standardisation covariate sets")
    out["R7_covariate_sets"] = block_r7(atk)

    print("R8 full bootstrap of the standardised indices")
    out["R8_standardisation_bootstrap"] = block_r8(f_plus, fv, atk)

    print("R9 mains_gas_flag missingness")
    out["R9_gasflag_missingness"] = block_r9(hp)
    for k, v in out["R9_gasflag_missingness"].items():
        if isinstance(v, dict):
            print(f"    {v['population']}: {v['missing_share']}")

    out["runtime_s"] = round(time.time() - t_start, 1)
    with open(RES / "redteam_fixes.json", "w") as fh:
        json.dump(out, fh, indent=2, default=float)
    print(f"\nwrote {RES / 'redteam_fixes.json'} in {out['runtime_s']:.0f}s")


if __name__ == "__main__":
    main()
