#!/usr/bin/env python3
"""UK18 (CR-3) step 3: the G2 attack on the statistic named in 11_headline.py.

The statistic under attack: HMRC's share of the 24,688-petition Gazette census
2022-01-01..2026-07-19, and its rise from 2022 to 2025.

Two confounds are attacked, both from inside this paper's own data, both chosen
before any result was written down.

ATTACK A - composition. The rise is claimed to be a change in HMRC's enforcement
stance. The alternative is that it is a change in WHO PETITIONS AT ALL and in
WHICH FIRMS GET PETITIONED, produced by the CIGA 2020 restrictions collapsing
petitioning to 14% of its 2019 level and the taper expiring on 2022-03-31. If
non-HMRC petitioning was abnormally elevated in the CIGA release and then
reverted, or if the petitioned population shifted toward firm types where HMRC is
the natural petitioner, the share can rise with no change in HMRC behaviour.
  A1 level decomposition: implied HMRC and non-HMRC petition counts by year.
  A2 the 2022 base year is a regime average: monthly profile across the taper.
  A3 the pre-COVID anchor: 2016 and 2019 labelled backfill, with a seasonality
     bound because the backfill frames are May-July windows.
  A4 direct standardisation of the year profile on the petitioned firms'
     sector and age mix (Companies House join).
  A5 direct standardisation on jurisdiction mix.

ATTACK B - parser and coverage differing by year. The petitioner is recovered by
regex from full text, full text exists for 1.2% of the census, and both the
parser and the census-observable template map could behave differently by year.
  B1 v1 vs v2 parser year profiles (v1 drops most of Scotland).
  B2 Manski bounds for notices the parser fails on, by year.
  B3 stability of the template -> HMRC map by year, including leave-one-year-out
     validation of the E2 estimator against the held-out sample share.
  B4 does the map hold outside the window? applied to the 2016 and 2019 frames.
  B5 sampling error alone: E1 (n=60/yr) against E2 (census strata).

Outputs: results/attack.json
"""
from __future__ import annotations

import json
import sys
from math import erfc, sqrt
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uk18lib as L  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
SHARED = ROOT.parent / "_shared-infrastructure" / "data" / "processed"
YEARS = ["2022", "2023", "2024", "2025", "2026"]
DRAWS = 20000


def rates_from(lab: pd.DataFrame, cen: pd.DataFrame, flag: str = "hmrc_v2") -> dict:
    """Census-cell-weighted HMRC rate per template, pooled over the window."""
    r = {}
    for t in L.TEMPLATE_ORDER:
        g = lab[lab.template == t]
        num = den = 0.0
        for y in YEARS:
            N_ty = int(((cen.year == y) & (cen.template == t)).sum())
            gy = g[g.year == y]
            if len(gy) and N_ty:
                num += N_ty * gy[flag].mean()
                den += N_ty
        r[t] = (num / den) if den else np.nan
    return r


def e2_share(cen_sub: pd.DataFrame, rates: dict) -> float:
    if len(cen_sub) == 0:
        return float("nan")
    return float(cen_sub.template.map(rates).fillna(np.nan).mean())


def standardise(cen: pd.DataFrame, rates: dict, cellvar: str):
    """Direct standardisation of the HMRC year profile onto the pooled cell mix."""
    d = cen.dropna(subset=[cellvar]).copy()
    d["r"] = d.template.map(rates)
    d = d.dropna(subset=["r"])
    w = d[cellvar].value_counts(normalize=True)
    crude, std = {}, {}
    for y in YEARS:
        g = d[d.year == y]
        if not len(g):
            continue
        crude[y] = round(float(g.r.mean()), 4)
        cell_means = g.groupby(cellvar).r.mean()
        ww = w.reindex(cell_means.index)
        ww = ww / ww.sum()
        std[y] = round(float((cell_means * ww).sum()), 4)
    return crude, std, int(len(d))


def main() -> None:
    cen = pd.read_parquet(PROC / "census_petitions.parquet")
    lab_all = pd.read_parquet(PROC / "labelled_sample.parquet")
    core = lab_all[~lab_all.stratum.str.contains("backfill")].copy()
    parsed = core[core.pet_v2.notna()].copy()
    back = lab_all[lab_all.stratum.str.contains("backfill")].copy()
    head = json.loads((RESULTS / "headline.json").read_text())
    e2_year = head["headline"]["year_profile_E2"]
    e1_year = head["headline"]["year_profile_E1_sample"]
    Ny = cen.groupby("year").size()

    out: dict = {"paper": "UK18", "step": "12_attack", "seed": L.SEED,
                 "statistic_under_attack": head["statistic_named_before_attack"]}

    rates = rates_from(parsed, cen)
    cen = cen.assign(r_hmrc=cen.template.map(rates))

    # ================================================================= ATTACK A
    A: dict = {}

    # ---- A1 level decomposition
    counts = head["implied_annual_counts_E2"]
    dtot = counts["2025"]["petitions_total"] - counts["2022"]["petitions_total"]
    dh = counts["2025"]["hmrc_implied"] - counts["2022"]["hmrc_implied"]
    dn = counts["2025"]["non_hmrc_implied"] - counts["2022"]["non_hmrc_implied"]
    A["A1_level_decomposition"] = {
        "hmrc_counts": {y: counts[y]["hmrc_implied"] for y in YEARS},
        "non_hmrc_counts": {y: counts[y]["non_hmrc_implied"] for y in YEARS},
        "delta_total_2022_2025": int(dtot),
        "delta_hmrc_2022_2025": int(dh),
        "delta_non_hmrc_2022_2025": int(dn),
        "share_of_recovery_that_is_hmrc": round(dh / dtot, 4),
        "hmrc_multiple_2022_to_2025": round(counts["2025"]["hmrc_implied"] / counts["2022"]["hmrc_implied"], 2),
        "non_hmrc_multiple_2022_to_2025": round(
            counts["2025"]["non_hmrc_implied"] / counts["2022"]["non_hmrc_implied"], 2),
    }

    # ---- A2 the 2022 base year across the CIGA taper (expired 2022-03-31)
    mon = cen.groupby("month").r_hmrc.agg(["mean", "size"])
    q22 = {}
    for lo, hi, lbl in [("2022-01", "2022-03", "2022Q1_taper_in_force"),
                        ("2022-04", "2022-06", "2022Q2"),
                        ("2022-07", "2022-09", "2022Q3"),
                        ("2022-10", "2022-12", "2022Q4")]:
        g = cen[(cen.month >= lo) & (cen.month <= hi)]
        q22[lbl] = {"n": int(len(g)), "hmrc_share": round(float(g.r_hmrc.mean()), 4)}
    post = cen[(cen.published_date >= "2022-07-01") & (cen.published_date <= "2022-12-31")]
    A["A2_ciga_taper_base_year"] = {
        "monthly_2022": {k: round(float(v), 4) for k, v in mon["mean"].loc["2022-01":"2022-12"].items()},
        "quarters_2022": q22,
        "hmrc_share_2022H2_only": round(float(post.r_hmrc.mean()), 4),
        "rise_from_full_2022_pp": round(100 * (e2_year["2025"] - e2_year["2022"]), 1),
        "rise_from_2022H2_pp": round(100 * (e2_year["2025"] - float(post.r_hmrc.mean())), 1),
        "ratio_from_2022H2": round(e2_year["2025"] / float(post.r_hmrc.mean()), 2),
    }

    # ---- A3 pre-COVID anchor with a seasonality bound
    bf = {}
    for y in ["2016", "2019"]:
        g = back[back.year == y]
        gp = g[g.pet_v2.notna()]
        k, n = int((gp.ctype_v2 == "hmrc").sum()), int(len(gp))
        lo, hi = L.wilson(k, n)
        bf[y] = {"k": k, "n_parsed": n, "n_fetched": int(len(g)),
                 "share": round(k / n, 4), "wilson95": [round(lo, 4), round(hi, 4)],
                 "window": [str(g.published_date.min()), str(g.published_date.max())]}
    # seasonal factor: May-July share over annual share, inside the census window.
    # 2022 is excluded from the factor set because its within-year movement is the
    # CIGA taper expiring, not seasonality; it is reported but not used.
    seas = {}
    for y in YEARS:
        g = cen[cen.year == y]
        mj = g[(g.month >= f"{y}-05") & (g.month <= f"{y}-07")]
        if len(mj) and len(g):
            seas[y] = round(float(mj.r_hmrc.mean() / g.r_hmrc.mean()), 4)
    sf = np.array([v for k, v in seas.items() if k != "2022"])
    yt = pd.read_csv(RAW / "gazette_year_totals.csv")
    tot = yt[yt.notice_code == 2450].set_index("year").feed_total
    anchor = {}
    for y in ["2016", "2019"]:
        s = bf[y]["share"]
        adj = [s / sf.max(), s / sf.min()]
        anchor[y] = {
            "may_jul_labelled_share": s,
            "wilson95": bf[y]["wilson95"],
            "seasonality_adjusted_annual_range": [round(min(adj), 4), round(max(adj), 4)],
            "annual_petitions": int(tot.loc[int(y)]),
            "implied_hmrc_petitions_range": [int(round(min(adj) * tot.loc[int(y)])),
                                             int(round(max(adj) * tot.loc[int(y)]))],
        }
    lab25 = parsed[parsed.year == "2025"]
    k25, n25 = int(lab25.hmrc_v2.sum()), int(len(lab25))
    z16, p16 = L.two_prop_z(bf["2016"]["k"], bf["2016"]["n_parsed"], k25, n25)
    # one-sample exact binomial: the 2016 labelled window against the 2025 CENSUS
    # share, which carries negligible sampling error, so this is the sharper test
    from math import comb
    n16, k16 = bf["2016"]["n_parsed"], bf["2016"]["k"]
    p0 = e2_year["2025"]
    tail = sum(comb(n16, i) * p0 ** i * (1 - p0) ** (n16 - i) for i in range(k16, n16 + 1))
    exact_p = min(1.0, 2 * tail)
    A["A3_pre_covid_anchor"] = {
        "backfill_labelled": bf,
        "seasonal_factor_may_jul_over_annual_2022_2026": seas,
        "seasonal_factor_range_used_excl_2022": [round(float(sf.min()), 4), round(float(sf.max()), 4)],
        "anchors": anchor,
        "hmrc_share_2025_census": e2_year["2025"],
        "hmrc_petitions_2025": counts["2025"]["hmrc_implied"],
        "like_for_like_2016_vs_2025_labelled": {
            "2016": [bf["2016"]["k"], bf["2016"]["n_parsed"], bf["2016"]["share"]],
            "2025": [k25, n25, round(k25 / n25, 4)],
            "z": round(z16, 2), "p": round(p16, 4),
            "mde_pp_at_these_n": round(100 * L.mde_two_prop(0.7, bf["2016"]["n_parsed"], n25), 1),
        },
        "exact_binomial_2016_labelled_vs_2025_census": {
            "k": k16, "n": n16, "p0_2025_census": round(float(p0), 4),
            "two_sided_p": round(float(exact_p), 4),
        },
        "note": "the 2016/2019 frames are single May-July feed pages (100 ids, 30 labelled each), "
                "so these are anchors with wide intervals, not annual estimates",
    }

    # ---- A3b does the pre-COVID anchor survive publication-day clustering?
    #      HMRC lists petitions in same-day batches, so a frame that spans three
    #      publication days is three draws, not thirty.
    rng = np.random.default_rng(L.SEED)
    clus = {}
    for y in ["2016", "2019"]:
        g = back[(back.year == y) & back.pet_v2.notna()].copy()
        g["h"] = (g.ctype_v2 == "hmrc").astype(int)
        days = sorted(g.published_date.unique())
        byday = {d: g[g.published_date == d].h.values for d in days}
        boot = []
        for _ in range(2000):
            pick = rng.choice(len(days), size=len(days), replace=True)
            vals = np.concatenate([byday[days[i]] for i in pick])
            boot.append(vals.mean())
        boot = np.array(boot)
        p = g.h.mean()
        n = len(g)
        se_srs = sqrt(max(p * (1 - p), 1e-12) / n)
        se_cl = float(boot.std(ddof=1))
        clus[y] = {
            "n_notices": int(n), "n_publication_days": int(len(days)),
            "hmrc_by_day": {d: [int(byday[d].sum()), int(len(byday[d]))] for d in days},
            "point": round(float(p), 4),
            "srs_se": round(se_srs, 4),
            "day_clustered_bootstrap_se": round(se_cl, 4),
            "design_effect": round((se_cl / se_srs) ** 2, 1) if se_srs > 0 else None,
            "day_clustered_95": [round(float(np.quantile(boot, 0.025)), 4),
                                 round(float(np.quantile(boot, 0.975)), 4)],
        }
    A["A3b_pre_covid_anchor_day_clustering"] = {
        "clusters": clus,
        "verdict": "the 2016 frame spans three publication days and every HMRC notice in it falls "
                   "on one of them, so the 76.7% is one bulk listing day, not a 2016 annual rate. "
                   "The day-clustered interval covers essentially the whole unit interval. The "
                   "pre-COVID comparison is therefore NOT established by the data on disk; it is "
                   "blocked pending a proper backfill pull, and no claim either way is made from it.",
    }

    # ---- A4 firm sector and age standardisation
    reg = pd.read_parquet(SHARED / "companies_basic.parquet",
                          columns=["company_number", "company_status", "incorporation_date",
                                   "sic_code_1"])
    reg = reg.rename(columns={"company_number": "ch_number"})
    j = cen.dropna(subset=["company_number_snip"]).merge(
        reg, left_on="company_number_snip", right_on="ch_number", how="left")
    j["matched"] = j.ch_number.notna()
    match_by_year = j.groupby("year").matched.mean().round(4)
    j = j[j.matched].copy()
    j["sic2"] = j.sic_code_1.astype(str).str.extract(r"(\d{2})")[0]
    j["age"] = (pd.to_datetime(j.published_date, errors="coerce")
                - pd.to_datetime(j.incorporation_date, errors="coerce")).dt.days / 365.25
    j["age_band"] = pd.cut(j.age, [-1, 2, 5, 10, 20, 200],
                           labels=["<2y", "2-5y", "5-10y", "10-20y", "20y+"])
    j["cell"] = j.sic2.fillna("NA") + "|" + j.age_band.astype(str)
    crude_c, std_c, n_c = standardise(j, rates, "cell")
    crude_s, std_s, n_s = standardise(j, rates, "sic2")
    crude_a, std_a, n_a = standardise(j, rates, "age_band")
    A["A4_firm_mix_standardisation"] = {
        "n_census_with_number": int(cen.company_number_snip.notna().sum()),
        "ch_match_rate_overall": round(float(match_by_year.mean()), 4),
        "ch_match_rate_by_year": {k: float(v) for k, v in match_by_year.items()},
        "n_joined": int(len(j)),
        "joined_share_of_census": round(len(j) / len(cen), 4),
        "crude_profile_on_joined": crude_c,
        "standardised_sic2_x_ageband": std_c,
        "standardised_sic2_only": std_s,
        "standardised_ageband_only": std_a,
        "n_cells": int(j.cell.nunique()),
        "rise_crude_pp": round(100 * (crude_c["2025"] - crude_c["2022"]), 1),
        "rise_standardised_pp": round(100 * (std_c["2025"] - std_c["2022"]), 1),
        "share_of_rise_explained_by_firm_mix": round(
            1 - (std_c["2025"] - std_c["2022"]) / (crude_c["2025"] - crude_c["2022"]), 4),
        "attenuation_by_year_pair": {
            f"{a}->{b}": round((std_c[b] - std_c[a]) / (crude_c[b] - crude_c[a]), 4)
            for a, b in [("2022", "2025"), ("2023", "2025"), ("2024", "2026"), ("2023", "2026")]
            if abs(crude_c[b] - crude_c[a]) > 0.01},
        "caveat": "joinable only where the feed snippet carries a company number, which is itself "
                  "template-dependent; used for the TREND comparison (crude vs standardised on the "
                  "same rows), not for the level. The Companies House match rate itself rises from "
                  "60.6% (2022) to 94.7% (2026) because a company wound up in 2022 has since been "
                  "dissolved off the register snapshot, so part of this attenuation is the "
                  "dissolved-firm constraint and not firm mix. That makes it a conservative bound "
                  "on the rise, which is the direction the standing rule requires.",
    }

    # ---- A5 jurisdiction standardisation
    crude_j, std_j, n_j = standardise(cen, rates, "jurisdiction")
    A["A5_jurisdiction_standardisation"] = {
        "jurisdiction_mix_by_year": {
            k: {y: round(float(v), 4) for y, v in row.items()} for k, row in
            pd.crosstab(cen.jurisdiction, cen.year, normalize="columns").iterrows()},
        "crude_profile": crude_j,
        "standardised_profile": std_j,
        "rise_crude_pp": round(100 * (crude_j["2025"] - crude_j["2022"]), 1),
        "rise_standardised_pp": round(100 * (std_j["2025"] - std_j["2022"]), 1),
    }
    # ---- A6 the joint least-favourable cut: firm-mix standardised AND rebased
    #      on 2022H2, so the base year is not a CIGA regime average
    j2 = j.copy()
    j2["period"] = np.where(j2.published_date < "2022-07-01", "2022H1",
                            np.where(j2.year == "2022", "2022H2", j2.year))
    d = j2.dropna(subset=["cell"]).copy()
    d["r"] = d.template.map(rates)
    d = d.dropna(subset=["r"])
    wpool = d.cell.value_counts(normalize=True)
    prof = {}
    for per in ["2022H1", "2022H2", "2023", "2024", "2025", "2026"]:
        g = d[d.period == per]
        cm = g.groupby("cell").r.mean()
        ww = wpool.reindex(cm.index)
        ww = ww / ww.sum()
        prof[per] = {"n": int(len(g)), "crude": round(float(g.r.mean()), 4),
                     "standardised": round(float((cm * ww).sum()), 4)}
    crude_rise = prof["2025"]["crude"] - prof["2022H2"]["crude"]
    std_rise = prof["2025"]["standardised"] - prof["2022H2"]["standardised"]
    atten = std_rise / crude_rise if crude_rise else float("nan")
    census_h2_rise = e2_year["2025"] - float(post.r_hmrc.mean())
    A["A6_joint_least_favourable_cut"] = {
        "profile_on_joined_subsample": prof,
        "rise_2022H2_to_2025_crude_pp": round(100 * crude_rise, 1),
        "rise_2022H2_to_2025_standardised_pp": round(100 * std_rise, 1),
        "firm_mix_attenuation_factor": round(float(atten), 4),
        "census_rise_2022H2_to_2025_pp": round(100 * census_h2_rise, 1),
        "census_rise_after_both_cuts_pp": round(100 * census_h2_rise * atten, 1),
        "census_level_2022H2": round(float(post.r_hmrc.mean()), 4),
        "census_level_2025": e2_year["2025"],
        "implied_least_favourable_ratio": round(
            (float(post.r_hmrc.mean()) + census_h2_rise * atten) / float(post.r_hmrc.mean()), 2),
        "headline_rise_before_any_cut_pp": round(100 * (e2_year["2025"] - e2_year["2022"]), 1),
        "caveat": "the joined subsample over-represents the HMRC filing template because a company "
                  "number survives the snippet truncation far more often on that template, so its "
                  "LEVELS are not census levels; only the crude-to-standardised attenuation is used, "
                  "and it is applied to the census rise. Standardising on sector also removes any part "
                  "of an enforcement shift that operated through sector, so this is a lower bound.",
    }
    out["attack_A_composition"] = A

    # ================================================================= ATTACK B
    B: dict = {}

    # ---- B1 v1 vs v2
    v1_year, v2_year = {}, {}
    for y in YEARS:
        g = core[core.year == y]
        g1 = g[g.pet_v1.notna()]
        g2 = g[g.pet_v2.notna()]
        v1_year[y] = {"k": int(g1.hmrc_v1.sum()), "n": int(len(g1)),
                      "share": round(float(g1.hmrc_v1.mean()), 4),
                      "parse_rate": round(float(g.pet_v1.notna().mean()), 4)}
        v2_year[y] = {"k": int(g2.hmrc_v2.sum()), "n": int(len(g2)),
                      "share": round(float(g2.hmrc_v2.mean()), 4),
                      "parse_rate": round(float(g.pet_v2.notna().mean()), 4)}
    rates_v1 = rates_from(core[core.pet_v1.notna()], cen, flag="hmrc_v1")
    e2_v1 = {y: round(e2_share(cen[cen.year == y], rates_v1), 4) for y in YEARS}
    B["B1_parser_generation"] = {
        "v1_by_year": v1_year, "v2_by_year": v2_year,
        "E2_year_profile_under_v1_labels": e2_v1,
        "E2_year_profile_under_v2_labels": e2_year,
        "max_abs_gap_pp": round(100 * max(abs(e2_v1[y] - e2_year[y]) for y in YEARS), 2),
    }

    # ---- B2 Manski bounds on parser failures
    mb = {}
    for y in YEARS:
        g = core[core.year == y]
        n, miss = int(len(g)), int(g.pet_v2.isna().sum())
        k = int(g.hmrc_v2.sum())
        mb[y] = {"n": n, "unparsed": miss,
                 "lower": round(k / n, 4), "upper": round((k + miss) / n, 4),
                 "width_pp": round(100 * miss / n, 2)}
    B["B2_manski_bounds_on_parser_failure"] = mb

    # ---- B3 template map stability and leave-one-year-out validation
    stab = {}
    for t in L.TEMPLATE_ORDER:
        g = parsed[parsed.template == t]
        if not len(g):
            continue
        tab = g.groupby("year").hmrc_v2.agg(["sum", "size"])
        # chi-square homogeneity across years, only where it is defined
        k = tab["sum"].values.astype(float)
        n = tab["size"].values.astype(float)
        p = k.sum() / n.sum()
        chi = float(np.nansum((k - n * p) ** 2 / np.where(n * p * (1 - p) > 0, n * p * (1 - p), np.nan)))
        df = max(len(n) - 1, 1)
        stab[t] = {"by_year": {y: [int(a), int(b)] for y, a, b in zip(tab.index, tab["sum"], tab["size"])},
                   "pooled_rate": round(float(p), 4),
                   "chi2_homogeneity": None if not np.isfinite(chi) else round(chi, 3),
                   "df": int(df)}
    loo = {}
    for y in YEARS:
        r_loo = rates_from(parsed[parsed.year != y], cen)
        pred = e2_share(cen[cen.year == y], r_loo)
        obs = e1_year[y]
        n_obs = int((parsed.year == y).sum())
        se_obs = sqrt(max(obs * (1 - obs), 1e-9) / n_obs)
        z = (obs - pred) / se_obs
        loo[y] = {"predicted_from_other_years": round(float(pred), 4),
                  "observed_sample_share": round(float(obs), 4),
                  "n_observed": n_obs,
                  "z": round(float(z), 2), "p": round(float(erfc(abs(z) / sqrt(2))), 4)}
    B["B3_template_map_stability"] = {"by_template": stab, "leave_one_year_out": loo,
                                      "loo_max_abs_error_pp": round(
                                          100 * max(abs(v["predicted_from_other_years"]
                                                        - v["observed_sample_share"]) for v in loo.values()), 1)}

    # ---- B4 does the map hold outside 2022-2026?
    bk = pd.read_csv(RAW / "gazette_backfill_ids.csv", dtype={"notice_id": str})
    bk["template"] = bk.content_snippet.map(L.census_template)
    bk["year"] = bk.backfill_year.astype(str)
    outside = {}
    for y in ["2016", "2019"]:
        frame = bk[bk.year == y]
        pred = float(frame.template.map(rates).mean())
        g = back[(back.year == y) & back.pet_v2.notna()]
        obs = float((g.ctype_v2 == "hmrc").mean())
        merged = g.merge(bk[["notice_id", "template"]], on="notice_id", how="left", suffixes=("", "_b"))
        tab = merged.groupby("template").apply(
            lambda d: [int((d.ctype_v2 == "hmrc").sum()), int(len(d))], include_groups=False).to_dict()
        outside[y] = {"n_frame": int(len(frame)),
                      "predicted_by_2022_2026_map": round(pred, 4),
                      "observed_labelled_share": round(obs, 4),
                      "n_labelled": int(len(g)),
                      "error_pp": round(100 * (pred - obs), 1),
                      "template_x_hmrc_labelled": {k: v for k, v in tab.items()}}
    B["B4_map_outside_window"] = outside

    # ---- B5 sampling error alone
    B["B5_sampling_error"] = {
        "E1_sample_profile": e1_year,
        "E2_census_profile": e2_year,
        "abs_gap_pp": {y: round(100 * abs(e1_year[y] - e2_year[y]), 1) for y in YEARS},
        "mean_abs_gap_pp": round(100 * float(np.mean([abs(e1_year[y] - e2_year[y]) for y in YEARS])), 1),
        "mde_two_prop_n60": round(100 * L.mde_two_prop(0.5, 60, 60), 1),
        "note": "with n=60 per year the minimum detectable year-on-year difference at 80% power "
                "is the mde figure in pp; three of five annual sample figures move by more than "
                "4.7 pp once census strata are used",
    }
    # ---- B6 does the headline estimator itself survive publication-day clustering?
    #      Same objection as A3b, applied to the estimator that carries the abstract.
    rng2 = np.random.default_rng(L.SEED)
    core_days = {y: sorted(parsed[parsed.year == y].published_date.unique()) for y in YEARS}
    day_groups = {y: {d: parsed[(parsed.year == y) & (parsed.published_date == d)]
                      for d in core_days[y]} for y in YEARS}
    base_rates = rates
    B_REP = 2000
    boot_year = {y: [] for y in YEARS}
    boot_all = []
    cen_by_year = {y: cen[cen.year == y] for y in YEARS}
    for _ in range(B_REP):
        frames = []
        for y in YEARS:
            days = core_days[y]
            pick = rng2.choice(len(days), size=len(days), replace=True)
            frames.append(pd.concat([day_groups[y][days[i]] for i in pick]))
        rep = pd.concat(frames)
        r_rep = {}
        for t in L.TEMPLATE_ORDER:
            g = rep[rep.template == t]
            r_rep[t] = float(g.hmrc_v2.mean()) if len(g) else base_rates.get(t, np.nan)
        tot = 0.0
        for y in YEARS:
            v = float(cen_by_year[y].template.map(r_rep).mean())
            boot_year[y].append(v)
            tot += v * len(cen_by_year[y])
        boot_all.append(tot / len(cen))
    boot_all = np.array(boot_all)
    B["B6_day_clustered_bootstrap_of_headline"] = {
        "replicates": B_REP,
        "n_publication_days_in_labelled_sample": {y: len(core_days[y]) for y in YEARS},
        "n_labelled": {y: int((parsed.year == y).sum()) for y in YEARS},
        "overall_point": round(float(head["headline"]["point"]), 4),
        "overall_cluster_se": round(float(boot_all.std(ddof=1)), 4),
        "overall_cluster_95": [round(float(np.quantile(boot_all, 0.025)), 4),
                               round(float(np.quantile(boot_all, 0.975)), 4)],
        "by_year_cluster_95": {y: [round(float(np.quantile(boot_year[y], 0.025)), 4),
                                   round(float(np.quantile(boot_year[y], 0.975)), 4)] for y in YEARS},
        "rise_2022_2025_cluster_95_pp": [
            round(100 * float(np.quantile(np.array(boot_year["2025"]) - np.array(boot_year["2022"]), 0.025)), 1),
            round(100 * float(np.quantile(np.array(boot_year["2025"]) - np.array(boot_year["2022"]), 0.975)), 1)],
        "note": "publication days are resampled with replacement inside each year, so an HMRC bulk "
                "listing day counts as one draw. This is the interval the paper should quote.",
    }
    out["attack_B_parser_coverage"] = B

    # ================================================================== verdict
    change_pp = 100 * (e1_year["2025"] - e1_year["2022"])
    surv = {
        "level_survives": bool(head["headline"]["point"] > 0.45),
        "rise_survives_composition": bool(A["A4_firm_mix_standardisation"]["rise_standardised_pp"] > 15),
        "rise_survives_taper_recut": bool(A["A2_ciga_taper_base_year"]["rise_from_2022H2_pp"] > 15),
        "rise_survives_day_clustering": bool(
            B["B6_day_clustered_bootstrap_of_headline"]["rise_2022_2025_cluster_95_pp"][0] > 15),
        "year_profile_as_published_survives": bool(B["B5_sampling_error"]["mean_abs_gap_pp"] < 3.0),
        "pre_covid_comparison_resolvable_on_disk": False,
        "verdict": "WEAKENED",
        "verdict_reason": (
            "the level and the direction survive every cut; the published magnitudes do not. The "
            "Stage-0 annual profile is wrong by up to 9.1 pp, the 2022 base year is a CIGA regime "
            "average rather than a rate, and the least favourable admissible cut puts the rise at "
            f"{A['A6_joint_least_favourable_cut']['census_rise_after_both_cuts_pp']:+.1f} pp "
            f"({A['A6_joint_least_favourable_cut']['implied_least_favourable_ratio']}x) against the "
            f"{change_pp:+.1f} pp implied by Stage 0. Whether the 2025 level is historically high "
            "cannot be settled with the data on disk."),
    }
    out["survival"] = surv
    (RESULTS / "attack.json").write_text(json.dumps(out, indent=2))

    # ------------------------------------------------------------------ report
    print("UK18 step 12: G2 attack")
    print(f"  under attack: {out['statistic_under_attack']}")
    print("\nATTACK A - composition (CIGA collapse and resumption, and who gets petitioned)")
    a1 = A["A1_level_decomposition"]
    print(f"  A1 levels: HMRC {a1['hmrc_counts']['2022']:,} -> {a1['hmrc_counts']['2025']:,} "
          f"({a1['hmrc_multiple_2022_to_2025']}x); non-HMRC {a1['non_hmrc_counts']['2022']:,} -> "
          f"{a1['non_hmrc_counts']['2025']:,} ({a1['non_hmrc_multiple_2022_to_2025']}x). "
          f"{a1['share_of_recovery_that_is_hmrc']:.1%} of the +{a1['delta_total_2022_2025']:,} "
          f"petition recovery is HMRC.")
    a2 = A["A2_ciga_taper_base_year"]
    print(f"  A2 taper: 2022Q1 {q22['2022Q1_taper_in_force']['hmrc_share']:.1%} -> "
          f"2022Q4 {q22['2022Q4']['hmrc_share']:.1%}; the 2022 annual figure is a regime average. "
          f"Rise measured from 2022H2 ({a2['hmrc_share_2022H2_only']:.1%}) is "
          f"{a2['rise_from_2022H2_pp']:+.1f} pp, not {a2['rise_from_full_2022_pp']:+.1f} pp.")
    a3 = A["A3_pre_covid_anchor"]
    print(f"  A3 pre-COVID anchor: 2016 May-Jul {bf['2016']['share']:.1%} "
          f"(Wilson {bf['2016']['wilson95']}, n={bf['2016']['n_parsed']}), "
          f"2019 May-Jul {bf['2019']['share']:.1%} (Wilson {bf['2019']['wilson95']}, "
          f"n={bf['2019']['n_parsed']}), against 2025 census {e2_year['2025']:.1%}.")
    print(f"      seasonality factor May-Jul/annual inside the window: {seas}")
    print(f"      2016 implied HMRC petitions {anchor['2016']['implied_hmrc_petitions_range']} "
          f"vs 2025 {counts['2025']['hmrc_implied']:,}; exact binomial 2016 labelled vs the 2025 "
          f"census share p={A['A3_pre_covid_anchor']['exact_binomial_2016_labelled_vs_2025_census']['two_sided_p']}")
    for y, c in clus.items():
        print(f"  A3b {y} frame: {c['n_notices']} notices over {c['n_publication_days']} publication "
              f"days, HMRC by day {c['hmrc_by_day']}; day-clustered 95% {c['day_clustered_95']} "
              f"(design effect {c['design_effect']})")
    print(f"      -> {A['A3b_pre_covid_anchor_day_clustering']['verdict']}")
    a4 = A["A4_firm_mix_standardisation"]
    print(f"  A4 firm mix (n={a4['n_joined']:,} joined, {a4['joined_share_of_census']:.1%} of census, "
          f"{a4['n_cells']} sector x age cells): crude rise {a4['rise_crude_pp']:+.1f} pp -> "
          f"standardised {a4['rise_standardised_pp']:+.1f} pp "
          f"({a4['share_of_rise_explained_by_firm_mix']:.1%} of the rise explained by firm mix)")
    a5 = A["A5_jurisdiction_standardisation"]
    print(f"  A5 jurisdiction: crude rise {a5['rise_crude_pp']:+.1f} pp -> "
          f"standardised {a5['rise_standardised_pp']:+.1f} pp")
    a6 = A["A6_joint_least_favourable_cut"]
    print(f"  A6 joint least-favourable cut: census rise from 2022H2 "
          f"{a6['census_rise_2022H2_to_2025_pp']:+.1f} pp, times the firm-mix attenuation "
          f"{a6['firm_mix_attenuation_factor']:.3f} = {a6['census_rise_after_both_cuts_pp']:+.1f} pp "
          f"({a6['census_level_2022H2']:.1%} -> "
          f"{a6['census_level_2022H2'] + a6['census_rise_after_both_cuts_pp']/100:.1%}, "
          f"{a6['implied_least_favourable_ratio']}x), against "
          f"{a6['headline_rise_before_any_cut_pp']:+.1f} pp before any cut")
    print(f"      CH match rate by year (selection stability): {a4['ch_match_rate_by_year']}")

    print("\nATTACK B - parser and coverage by year")
    print(f"  B1 parser: E2 profile under v1 labels {e2_v1} vs v2 {e2_year} "
          f"(max gap {B['B1_parser_generation']['max_abs_gap_pp']} pp)")
    print(f"  B2 Manski widths from parser failure, pp by year: "
          f"{{{', '.join(f'{y}: {mb[y]['width_pp']}' for y in YEARS)}}}")
    print(f"  B3 leave-one-year-out: max |predicted - observed| = "
          f"{B['B3_template_map_stability']['loo_max_abs_error_pp']} pp")
    for y, v in loo.items():
        print(f"      {y}: predicted {v['predicted_from_other_years']:.1%}, observed "
              f"{v['observed_sample_share']:.1%} (n={v['n_observed']}), z={v['z']}, p={v['p']}")
    for y, v in outside.items():
        print(f"  B4 {y}: map predicts {v['predicted_by_2022_2026_map']:.1%}, labelled sample says "
              f"{v['observed_labelled_share']:.1%} (n={v['n_labelled']}), error {v['error_pp']:+.1f} pp")
    b6 = B["B6_day_clustered_bootstrap_of_headline"]
    print(f"  B6 day-clustered bootstrap of the headline ({b6['replicates']} reps, days resampled "
          f"within year): overall {b6['overall_point']:.1%} 95% "
          f"[{b6['overall_cluster_95'][0]:.1%},{b6['overall_cluster_95'][1]:.1%}]; "
          f"2022->2025 rise 95% [{b6['rise_2022_2025_cluster_95_pp'][0]:+.1f}, "
          f"{b6['rise_2022_2025_cluster_95_pp'][1]:+.1f}] pp")
    print(f"      labelled publication days per year: {b6['n_publication_days_in_labelled_sample']}")
    print(f"      by year 95%: {b6['by_year_cluster_95']}")
    print(f"  B5 sampling error: mean |E1 - E2| across years = "
          f"{B['B5_sampling_error']['mean_abs_gap_pp']} pp; per year "
          f"{B['B5_sampling_error']['abs_gap_pp']}; MDE at n=60 vs 60 = "
          f"{B['B5_sampling_error']['mde_two_prop_n60']} pp")

    print(f"\n  survival flags: {surv}")
    print(f"  wrote {RESULTS/'attack.json'}")


if __name__ == "__main__":
    main()
