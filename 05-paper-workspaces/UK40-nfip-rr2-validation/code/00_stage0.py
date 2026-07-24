"""UK-40 Stage-0 gate: named identification checks on OpenFEMA NFIP Policies/Claims v2.

Checks (per WAVE3-CLIMATE-GLOBAL.md GC-3 and the gate brief):
  1. Policies v2 field semantics from the official data dictionary
     (OpenFemaDataSetFields): does a rateMethod code identify Risk Rating 2.0
     policies, and from what date (first-appearance month census).
  2. Claims v2 coverage through the 2024-25 loss years (Ian/Helene/Milton present).
  3. Join keys between policies and claims, at what granularity.
  4. Counts: RR2.0 vs legacy policies by effective year; claims by year of loss;
     phase-in overlap at scale.
  5. Seeded one-state sample panel (South Carolina, SEED=0) proving the
     premium-vs-realised-claims confrontation computes.

Public data only. Polite identified requests. All raw payloads cached under
data/raw/api_cache with sha256 recorded into data/raw/MANIFEST.md.
"""

import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

SEED = 0
WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
CACHE = RAW / "api_cache"
PROC = WS / "data" / "processed"
RESULTS = WS / "results"
for d in (CACHE, PROC, RESULTS):
    d.mkdir(parents=True, exist_ok=True)

BASE = "https://www.fema.gov/api/open"
UA = {"User-Agent": "UK40-stage0-academic-research/1.0 (PhD-by-publication programme; "
                    "contact: kieranzhane@gmail.com; polite non-bulk API use)"}
RETRIEVED = "2026-07-23"
manifest_rows = []
out = {"run_date": RETRIEVED, "seed": SEED, "checks": {}}


def fetch(url, tag, timeout=300, retries=7):
    """Cached polite GET with patient backoff (OpenFEMA intermittently 503s). Returns (bytes, cache_path)."""
    key = hashlib.sha1(url.encode()).hexdigest()[:16]
    path = CACHE / f"{tag}_{key}.json"
    if path.exists():
        return path.read_bytes(), path
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            path.write_bytes(data)
            manifest_rows.append((url, len(data), hashlib.sha256(data).hexdigest(), path.name))
            time.sleep(0.8)
            return data, path
        except Exception as e:  # noqa: BLE001
            last_err = e
            time.sleep(min(10 * (attempt + 1), 60))
    raise RuntimeError(f"FETCH FAILED after {retries} tries: {url}\n{last_err}")


def api(entity, version, params, tag, timeout=300):
    q = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    url = f"{BASE}/{version}/{entity}?{q}"
    data, _ = fetch(url, tag, timeout=timeout)
    return json.loads(data)


def count(entity, flt, tag):
    j = api(entity, "v2", {"$filter": flt, "$inlinecount": "allpages",
                           "$top": "1", "$select": "id"}, tag)
    return j["metadata"]["count"]


QBOUNDS = ["01-01", "04-01", "07-01", "10-01"]


def quarter_windows(y):
    ws = []
    for i, b in enumerate(QBOUNDS):
        b1 = f"{y + 1}-01-01" if i == 3 else f"{y}-{QBOUNDS[i + 1]}"
        ws.append((f"{y}-{b}", b1))
    return ws


def window_count(entity, datefield, a, b, extra, tag):
    flt = (f"{datefield} ge '{a}T00:00:00.000z' and "
           f"{datefield} lt '{b}T00:00:00.000z'")
    if extra:
        flt += f" and {extra}"
    return count(entity, flt, tag)


def count_year_quarterly(entity, datefield, y, extra, tag):
    """Sum four quarterly count queries; the annual+rateMethod conjunction 503s
    under load while sub-year windows serve in seconds. Falls back to monthly
    sums within any quarter that itself 503s."""
    tot = 0
    for i, (a, b) in enumerate(quarter_windows(y)):
        try:
            tot += window_count(entity, datefield, a, b, extra, f"{tag}_q{i + 1}")
        except RuntimeError:
            for m in range(3):
                mm = i * 3 + m + 1
                ma = f"{y}-{mm:02d}-01"
                mb = f"{y + 1}-01-01" if mm == 12 else f"{y}-{mm + 1:02d}-01"
                tot += window_count(entity, datefield, ma, mb, extra,
                                    f"{tag}_m{mm:02d}")
    return tot


def page_all(entity, flt, select, tag, page=10000, hard_cap=600000):
    """Page a filtered query to a DataFrame via $skip."""
    rows, skip, pg = [], 0, 0
    while True:
        j = api(entity, "v2", {"$filter": flt, "$select": select,
                               "$top": str(page), "$skip": str(skip),
                               "$format": "json"}, f"{tag}_p{pg:03d}")
        chunk = j[entity]
        rows.extend(chunk)
        pg += 1
        skip += len(chunk)
        eff_page = j.get("metadata", {}).get("top", page) or page
        if len(chunk) < min(page, eff_page) or skip >= hard_cap:
            break
    return pd.DataFrame(rows)


print("=" * 78)
print("UK-40 STAGE-0 GATE  -  OpenFEMA NFIP Risk Rating 2.0 validation checks")
print("=" * 78)

# ---------------------------------------------------------------- dataset metadata
meta = api("OpenFemaDataSets", "v1",
           {"$filter": "name eq 'FimaNfipPolicies' or name eq 'FimaNfipClaims'",
            "$select": "name,version,recordCount,lastRefresh,depApiMessage"},
           "datasets_meta")["OpenFemaDataSets"]
ds = {m["name"]: m for m in meta if m.get("version") == 2}
if not ds:  # fall back: keep highest version per name
    for m in meta:
        ds.setdefault(m["name"], m)
print("\n[META] dataset versions and sizes:")
for k, m in ds.items():
    print(f"  {k} v{m['version']}: recordCount={m['recordCount']:,} lastRefresh={m['lastRefresh']}")
    dep = m.get("depApiMessage")
    if dep:
        print(f"    DEPRECATION NOTICE: {dep}")
out["checks"]["meta"] = {k: {"version": m["version"], "recordCount": m["recordCount"],
                             "lastRefresh": m["lastRefresh"],
                             "deprecation_notice": m.get("depApiMessage")}
                         for k, m in ds.items()}

# ---------------------------------------------------------------- CHECK 1: dictionary
print("\n" + "-" * 78)
print("CHECK 1: Policies v2 field semantics (official OpenFemaDataSetFields dictionary)")
print("-" * 78)


def dictionary(dataset):
    j = api("OpenFemaDataSetFields", "v1",
            {"$filter": f"openFemaDataSet eq '{dataset}' and datasetVersion eq 2",
             "$select": "name,title,type,description", "$top": "1000"},
            f"dict_{dataset}")
    return {f["name"]: f for f in j["OpenFemaDataSetFields"]}

pol_dict = dictionary("FimaNfipPolicies")
clm_dict = dictionary("FimaNfipClaims")
print(f"  Policies v2 dictionary fields: {len(pol_dict)}")
print(f"  Claims v2 dictionary fields:   {len(clm_dict)}")

for fname in ["rateMethod", "totalInsurancePremiumOfThePolicy", "policyEffectiveDate",
              "policyTerminationDate", "censusTract", "propertyState", "countyCode",
              "latitude", "longitude", "buildingReplacementCost", "policyCount"]:
    f = pol_dict.get(fname)
    if f:
        print(f"\n  POLICIES.{fname} [{f['type']}]:")
        print("    " + f["description"][:600].replace("\n", " "))
    else:
        print(f"\n  POLICIES.{fname}: ABSENT from dictionary")

rm_desc = pol_dict.get("rateMethod", {}).get("description", "")
rr2_code_documented = "RatingEngine" in rm_desc and "Risk Rated" in rm_desc
print(f"\n  => rateMethod documents a Risk Rating 2.0 marker "
      f"('RatingEngine : Risk Rated policies where FEMA calculates the rates'): "
      f"{rr2_code_documented}")

for fname in ["rateMethod", "dateOfLoss", "yearOfLoss", "floodEvent", "censusTract",
              "amountPaidOnBuildingClaim", "amountPaidOnContentsClaim",
              "totalBuildingInsuranceCoverage", "state", "countyCode", "latitude",
              "longitude", "reportedZipCode", "eventDesignationNumber"]:
    f = clm_dict.get(fname)
    if f:
        print(f"\n  CLAIMS.{fname} [{f['type']}]:")
        print("    " + f["description"][:450].replace("\n", " "))
    else:
        print(f"\n  CLAIMS.{fname}: ABSENT from dictionary")

out["checks"]["check1_dictionary"] = {
    "policies_fields": len(pol_dict), "claims_fields": len(clm_dict),
    "rateMethod_documents_RatingEngine": rr2_code_documented,
    "rateMethod_description": rm_desc,
    "premium_description": pol_dict.get("totalInsurancePremiumOfThePolicy", {}).get("description"),
    "claims_has_rateMethod": "rateMethod" in clm_dict,
    "claims_has_floodEvent": "floodEvent" in clm_dict,
}

# rateMethod value census in the live rows (does 'RatingEngine' actually occur, from when)
print("\n  rateMethod first-appearance census (national counts, policies effective in month):")
months = ["2021-08", "2021-09", "2021-10", "2021-11", "2022-04", "2023-04"]
month_counts = {}
for m in months:
    y, mm = int(m[:4]), int(m[5:7])
    nxt = f"{y + (mm == 12):04d}-{(mm % 12) + 1:02d}-01"
    flt = (f"policyEffectiveDate ge '{m}-01T00:00:00.000z' and "
           f"policyEffectiveDate lt '{nxt}T00:00:00.000z' and rateMethod eq 'RatingEngine'")
    c = count("FimaNfipPolicies", flt, f"rr2_month_{m}")
    month_counts[m] = c
    print(f"    {m}: RatingEngine policies effective = {c:,}")
out["checks"]["check1_first_appearance"] = month_counts

# ---------------------------------------------------------------- CHECK 2: claims coverage
print("\n" + "-" * 78)
print("CHECK 2: Claims v2 loss-year coverage and named 2022-2025 events")
print("-" * 78)
claims_by_year = {}
for y in range(2020, 2027):
    c = count("FimaNfipClaims", f"yearOfLoss eq {y}", f"claims_y{y}")
    claims_by_year[y] = c
    print(f"  claims yearOfLoss {y}: {c:,}")

events = {}
for ev in ["Hurricane Ian", "Hurricane Idalia", "Hurricane Helene", "Hurricane Milton"]:
    try:
        c = count("FimaNfipClaims", f"floodEvent eq '{ev}'", f"ev_{ev.split()[-1]}")
    except Exception:  # noqa: BLE001
        try:
            c = count("FimaNfipClaims", f"contains(floodEvent,'{ev.split()[-1]}')",
                      f"evc_{ev.split()[-1]}")
        except Exception:  # noqa: BLE001
            c = None
    events[ev] = c
    print(f"  claims with floodEvent = '{ev}': {c if c is None else f'{c:,}'}")
out["checks"]["check2_claims"] = {"by_year": claims_by_year, "named_events": events}

# ---------------------------------------------------------------- CHECK 3: join keys
print("\n" + "-" * 78)
print("CHECK 3: join keys between Policies v2 and Claims v2")
print("-" * 78)
shared = sorted(set(pol_dict) & set(clm_dict))
geo_shared = [f for f in shared if f in
              ("censusTract", "countyCode", "latitude", "longitude", "reportedZipCode",
               "ratedFloodZone", "rateMethod", "occupancyType", "originalConstructionDate",
               "reportedCity")]
state_pair = ("propertyState" in pol_dict, "state" in clm_dict)
id_like = [f for f in shared if "id" == f or "Identifier" in f or "policyNumber" in f.lower()]
print(f"  shared field names: {len(shared)}")
print(f"  shared geography/rating fields usable as cell keys: {geo_shared}")
print(f"  state field: policies.propertyState={state_pair[0]}, claims.state={state_pair[1]}")
print(f"  property- or policy-level identifiers shared: {id_like or 'NONE (id is row GUID only)'}")
print("  => finest common join granularity: censusTract x rating/structure attributes"
      " x time (cell-level, as pre-specified); no stable property key.")
out["checks"]["check3_join"] = {"n_shared_fields": len(shared), "geo_shared": geo_shared,
                                "property_key": False}

# ---------------------------------------------------------------- CHECK 4: regime counts
print("\n" + "-" * 78)
print("CHECK 4: RR2.0 vs legacy policy counts by effective year; overlap at scale")
print("-" * 78)
regime_by_year = {}
for y in range(2020, 2026):
    f_year = (f"policyEffectiveDate ge '{y}-01-01T00:00:00.000z' and "
              f"policyEffectiveDate lt '{y + 1}-01-01T00:00:00.000z'")
    tot = count("FimaNfipPolicies", f_year, f"pol_total_{y}")
    if y <= 2021:  # annual conjunction serves fine pre-phase-in (and is cached)
        rr2 = count("FimaNfipPolicies", f_year + " and rateMethod eq 'RatingEngine'",
                    f"pol_rr2_{y}")
    else:  # annual+rateMethod conjunctions 503 persistently; chunk from the start
        rr2 = count_year_quarterly("FimaNfipPolicies", "policyEffectiveDate", y,
                                   "rateMethod eq 'RatingEngine'", f"pol_rr2_{y}")
    regime_by_year[y] = {"total": tot, "rr2": rr2, "legacy": tot - rr2,
                         "rr2_share": round(rr2 / tot, 4) if tot else None}
    print(f"  {y}: total={tot:>10,}  RR2.0={rr2:>10,}  legacy={tot - rr2:>10,}"
          f"  RR2.0 share={rr2 / tot:6.1%}")
ov = regime_by_year.get(2022, {})
overlap_ok = min(ov.get("rr2", 0), ov.get("legacy", 0)) > 1_000_000
print(f"\n  => phase-in overlap year 2022 has both regimes at scale "
      f"(each > 1m policies): {overlap_ok}")
out["checks"]["check4_regimes"] = {"by_year": regime_by_year,
                                   "overlap_2022_both_regimes_gt_1m": overlap_ok}

# ---------------------------------------------------------------- CHECK 5: SC sample panel
print("\n" + "-" * 78)
print("CHECK 5: seeded one-state sample panel (South Carolina, SEED=0):"
      " premium vs realised claims computes")
print("-" * 78)

ST = "SC"
f_sc22 = (f"propertyState eq '{ST}' and "
          "policyEffectiveDate ge '2022-01-01T00:00:00.000z' and "
          "policyEffectiveDate lt '2023-01-01T00:00:00.000z'")
try:
    n_sc22 = count("FimaNfipPolicies", f_sc22, "sc22_count")
except RuntimeError:
    n_sc22 = count_year_quarterly("FimaNfipPolicies", "policyEffectiveDate", 2022,
                                  f"propertyState eq '{ST}'", "sc22_count")
try:
    n_sc22_rr2 = count("FimaNfipPolicies", f_sc22 + " and rateMethod eq 'RatingEngine'",
                       "sc22_rr2_count")
except RuntimeError:
    n_sc22_rr2 = count_year_quarterly(
        "FimaNfipPolicies", "policyEffectiveDate", 2022,
        f"propertyState eq '{ST}' and rateMethod eq 'RatingEngine'", "sc22_rr2_count")
print(f"  SC policies effective 2022: {n_sc22:,} "
      f"(RR2.0 {n_sc22_rr2:,} / legacy {n_sc22 - n_sc22_rr2:,})")

pol_parq = PROC / "sc_policies_2022.parquet"
if pol_parq.exists():
    pol = pd.read_parquet(pol_parq)
else:
    sel = ("id,propertyState,countyCode,censusTract,rateMethod,"
           "totalInsurancePremiumOfThePolicy,policyEffectiveDate,policyTerminationDate,"
           "totalBuildingInsuranceCoverage,totalContentsInsuranceCoverage,"
           "ratedFloodZone,occupancyType,policyCount")
    parts = []
    for i, (a, b) in enumerate(quarter_windows(2022)):
        fq = (f"propertyState eq '{ST}' and "
              f"policyEffectiveDate ge '{a}T00:00:00.000z' and "
              f"policyEffectiveDate lt '{b}T00:00:00.000z'")
        parts.append(page_all("FimaNfipPolicies", fq, sel, f"sc22_pol_q{i + 1}",
                              page=5000))
    pol = pd.concat([p for p in parts if len(p)], ignore_index=True)
    pol.to_parquet(pol_parq, index=False)
print(f"  downloaded policy rows: {len(pol):,}")

clm_parq = PROC / "sc_claims_2022_2025.parquet"
if clm_parq.exists():
    clm = pd.read_parquet(clm_parq)
else:
    sel_c = ("id,state,countyCode,censusTract,rateMethod,dateOfLoss,yearOfLoss,"
             "amountPaidOnBuildingClaim,amountPaidOnContentsClaim,floodEvent,"
             "ratedFloodZone,occupancyType,totalBuildingInsuranceCoverage")
    cparts = []
    for y in range(2022, 2026):
        cparts.append(page_all("FimaNfipClaims",
                               f"state eq '{ST}' and yearOfLoss eq {y}",
                               sel_c, f"sc_clm_y{y}", page=5000))
    clm = pd.concat([p for p in cparts if len(p)], ignore_index=True)
    clm.to_parquet(clm_parq, index=False)
print(f"  downloaded claim rows (SC, loss years 2022-2025): {len(clm):,}")
print("  SC claims by loss year:")
print(clm["yearOfLoss"].value_counts().sort_index().to_string())
if "floodEvent" in clm.columns:
    print("  SC claims by floodEvent (top 8):")
    print(clm["floodEvent"].fillna("(none)").value_counts().head(8).to_string())

# --- regime assignment and premium rate
pol["rr2"] = (pol["rateMethod"] == "RatingEngine")
pol["premium"] = pd.to_numeric(pol["totalInsurancePremiumOfThePolicy"], errors="coerce")
pol["cov"] = (pd.to_numeric(pol["totalBuildingInsuranceCoverage"], errors="coerce").fillna(0)
              + pd.to_numeric(pol["totalContentsInsuranceCoverage"], errors="coerce").fillna(0))
pol = pol[(pol["premium"] > 0) & (pol["cov"] > 0)].copy()
pol["prem_rate"] = pol["premium"] / pol["cov"]  # premium per $ of coverage
pol["tract"] = pol["censusTract"].astype("string")
tract_nonnull_pol = pol["tract"].notna().mean()

# exposure days in calendar 2022 (day-count overlap of policy term with 2022)
eff = pd.to_datetime(pol["policyEffectiveDate"], errors="coerce", utc=True)
term = pd.to_datetime(pol["policyTerminationDate"], errors="coerce", utc=True)
w0 = pd.Timestamp("2022-01-01", tz="UTC")
w1 = pd.Timestamp("2023-01-01", tz="UTC")
expo = ((term.clip(upper=w1) - eff.clip(lower=w0)).dt.days.clip(lower=0)) / 365.25
pol["expo_2022"] = expo.fillna(0)

clm["tract"] = clm["censusTract"].astype("string")
clm["rr2"] = (clm["rateMethod"] == "RatingEngine") if "rateMethod" in clm.columns else None
clm["paid"] = (pd.to_numeric(clm["amountPaidOnBuildingClaim"], errors="coerce").fillna(0)
               + pd.to_numeric(clm["amountPaidOnContentsClaim"], errors="coerce").fillna(0))
clm22 = clm[clm["yearOfLoss"] == 2022].copy()
tract_nonnull_clm = clm22["tract"].notna().mean()
print(f"\n  censusTract non-null: policies {tract_nonnull_pol:.1%}, "
      f"claims (2022) {tract_nonnull_clm:.1%}")

# --- tract x regime cells
cell = (pol.groupby(["tract", "rr2"])
        .agg(n_pol=("id", "size"), expo=("expo_2022", "sum"),
             mean_prem_rate=("prem_rate", "mean"), med_prem=("premium", "median"))
        .reset_index())
ccell = (clm22.groupby(["tract", "rr2"]).agg(n_clm=("id", "size"), paid=("paid", "sum"))
         .reset_index()) if clm22["rr2"] is not None else None
panel = cell.merge(ccell, on=["tract", "rr2"], how="left")
panel["n_clm"] = panel["n_clm"].fillna(0)
panel["paid"] = panel["paid"].fillna(0)
panel["freq"] = panel["n_clm"] / panel["expo"].replace(0, np.nan)

MIN_POL = 20
p_use = panel[panel["n_pol"] >= MIN_POL].copy()
n_tracts_both = (p_use.groupby("tract")["rr2"].nunique() == 2).sum()
print(f"\n  tract x regime cells: {len(panel):,} "
      f"(cells with >= {MIN_POL} policies: {len(p_use):,})")
print(f"  tracts holding BOTH regimes at >= {MIN_POL} policies each: {n_tracts_both:,}")
print(f"  claim events attached to cells: RR2.0 "
      f"{int(panel.loc[panel.rr2, 'n_clm'].sum()):,}, "
      f"legacy {int(panel.loc[~panel.rr2, 'n_clm'].sum()):,}")


def cell_auc(df):
    """Probability a random claim sits in a higher-premium-rate cell than a random
    claim-free policy (cell-level score = mean premium rate; class-conditional)."""
    d = df.dropna(subset=["mean_prem_rate"]).copy()
    pos_w = d["n_clm"].to_numpy()
    neg_w = (d["n_pol"] - d["n_clm"]).clip(lower=0).to_numpy()
    s = d["mean_prem_rate"].to_numpy()
    order = np.argsort(s, kind="mergesort")
    s, pos_w, neg_w = s[order], pos_w[order], neg_w[order]
    cum_neg = np.cumsum(neg_w) - neg_w  # negatives strictly below (by sort order)
    # handle ties on score: group by score value
    dfg = pd.DataFrame({"s": s, "pos": pos_w, "neg": neg_w}).groupby("s", sort=True).sum()
    neg_below = dfg["neg"].cumsum().shift(1, fill_value=0.0)
    ties = dfg["neg"]
    auc_num = (dfg["pos"] * (neg_below + 0.5 * ties)).sum()
    denom = dfg["pos"].sum() * dfg["neg"].sum()
    return float(auc_num / denom) if denom > 0 else np.nan, int(dfg["pos"].sum())


res = {}
for regime, name in [(True, "RR2.0"), (False, "legacy")]:
    d = p_use[p_use["rr2"] == regime]
    dd = d.dropna(subset=["freq", "mean_prem_rate"])
    rho, pval = (stats.spearmanr(dd["mean_prem_rate"], dd["freq"])
                 if len(dd) > 10 else (np.nan, np.nan))
    auc, n_pos = cell_auc(d)
    res[name] = {"n_cells": int(len(d)), "n_claims": n_pos,
                 "spearman_premrate_vs_freq": None if np.isnan(rho) else round(float(rho), 4),
                 "spearman_p": None if isinstance(pval, float) and np.isnan(pval) else float(pval),
                 "cell_AUC_claim_class": None if np.isnan(auc) else round(auc, 4)}
    print(f"\n  [{name}] cells={len(d):,} claims-in-cells={n_pos:,}")
    print(f"    Spearman(mean premium rate, realised 2022 claim frequency) = "
          f"{rho if isinstance(rho, float) else float(rho):.4f}  (p={pval:.2e})"
          if not np.isnan(rho) else "    Spearman: insufficient cells")
    print(f"    cell-level AUC on claim class = {auc:.4f}" if not np.isnan(auc)
          else "    AUC: not computable")

# leave-Ian-out sensitivity (event concentration reality check)
ian_mask = clm22["floodEvent"].astype("string").str.contains("Ian", na=False) \
    if "floodEvent" in clm22.columns else pd.Series(False, index=clm22.index)
n_ian = int(ian_mask.sum())
print(f"\n  event concentration: {n_ian:,} of {len(clm22):,} SC 2022-loss claims are "
      f"Hurricane Ian ({n_ian / max(len(clm22), 1):.1%}) - leave-one-event-out is binding")

out["checks"]["check5_panel"] = {
    "state": ST, "sc_policies_2022": n_sc22, "sc_policies_2022_rr2": n_sc22_rr2,
    "policy_rows_downloaded": int(len(pol)), "claim_rows_downloaded": int(len(clm)),
    "sc_claims_by_year": {int(k): int(v) for k, v in
                          clm["yearOfLoss"].value_counts().sort_index().items()},
    "tract_nonnull_policies": round(float(tract_nonnull_pol), 4),
    "tract_nonnull_claims2022": round(float(tract_nonnull_clm), 4),
    "cells_min20": int(len(p_use)), "tracts_both_regimes_min20": int(n_tracts_both),
    "confrontation": res,
    "ian_share_of_2022_claims": round(n_ian / max(len(clm22), 1), 4),
}

panel.to_parquet(PROC / "sc_tract_regime_panel_2022.parquet", index=False)

# ---------------------------------------------------------------- manifest + json
api_bytes = sum(p.stat().st_size for p in CACHE.glob("*.json"))
with open(RAW / "MANIFEST.md", "w") as f:
    f.write("# UK-40 data/raw manifest (Stage-0)\n\n")
    f.write(f"Retrieval date: {RETRIEVED}. Source: OpenFEMA API v2 (api/open), "
            "datasets FimaNfipPolicies v2 and FimaNfipClaims v2 plus v1 metadata "
            "entities (OpenFemaDataSets, OpenFemaDataSetFields).\n"
            "Licence: OpenFEMA data are US Government works in the public domain, "
            "provided under the OpenFEMA Terms and Conditions; no registration "
            "required. English-language source; no translation mapping needed.\n"
            "Coverage: national count queries (policies 2020-2025, claims 2020-2026) "
            "plus full South Carolina extracts (policies effective 2022; claims with "
            f"loss years 2022-2025). Total cached API payload: {api_bytes:,} bytes "
            "(well under the 2 GB cap).\n\n")
    f.write("| file | bytes | sha256 | source URL |\n|---|---|---|---|\n")
    for p in sorted(CACHE.glob("*.json")):
        blob = p.read_bytes()
        try:
            u = json.loads(blob).get("metadata", {}).get("url", "(url in payload)")
            u = "https://www.fema.gov" + u if u.startswith("/api") else u
        except Exception:  # noqa: BLE001
            u = "(unparsed)"
        f.write(f"| api_cache/{p.name} | {len(blob):,} | "
                f"{hashlib.sha256(blob).hexdigest()[:16]}... | {u[:180]} |\n")
    f.write("\nProcessed derivatives (data/processed/): sc_policies_2022.parquet, "
            "sc_claims_2022_2025.parquet, sc_tract_regime_panel_2022.parquet.\n")

with open(RESULTS / "stage0.json", "w") as f:
    json.dump(out, f, indent=2)

print("\n" + "=" * 78)
print(f"DONE. cached API payload {api_bytes / 1e6:.1f} MB; "
      f"results/stage0.json written; data/raw/MANIFEST.md written")
print("=" * 78)
