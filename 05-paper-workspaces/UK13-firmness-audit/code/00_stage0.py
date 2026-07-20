"""UK-13 (candidate E1) Stage-0 identification checks.

Named checks from NEXT-WAVE-ENERGY.md, E1:
  (i)   CMU component register BMU identifiers populate at usable coverage for
        pre-2020 delivery years (join-key match rate against the Elexon BMU registry).
  (ii)  CMN archive depth confirmed, or commit to the LoLP/de-rated-margin
        definition of stress hours (LOLPDRM archive depth + tight-day retrievability).
  (iii) B1610 backfill reaches 2017 (probed floor; MELS mitigation depth).

All numbers printed are computed from real downloaded data or live open API calls
(BMRS Open Data Licence; NESO Open Data Licence). No registrations, no walls.
Outputs: results/stage0.json and STAGE0.md.
"""

import csv
import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
SAMPLES = RAW / "elexon_samples"
RESULTS = WS / "results"
SAMPLES.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(parents=True, exist_ok=True)

API = "https://data.elexon.co.uk/bmrs/api/v1"
RETRIEVED = "2026-07-20"


def get_json(url, save_as=None, retries=3, timeout=90):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "UK13-stage0/0.1"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
            if save_as is not None:
                save_as.write_bytes(raw)
            return json.loads(raw)
        except Exception as e:  # noqa: BLE001
            if attempt == retries - 1:
                return {"_error": str(e), "_url": url}
            time.sleep(3 * (attempt + 1))


def rows_of(payload):
    if isinstance(payload, dict):
        return payload.get("data", [])
    if isinstance(payload, list):
        return payload
    return []


out = {"paper": "UK-13 firmness audit (candidate E1)", "run_date": RETRIEVED,
       "seed": SEED, "checks": {}}

# ----------------------------------------------------------------------------
# Check (i): register existence + BMU identifier coverage, pre-2020 focus
# ----------------------------------------------------------------------------
print("=" * 78)
print("CHECK (i): CM register -> Elexon BMU crosswalk coverage")
print("=" * 78)

comp_path = RAW / "component_20260715.csv"
cmu_path = RAW / "cmu_20260715.csv"
drf_path = RAW / "capacity-market-de-rating-factors.csv"

comp = pd.read_csv(
    comp_path,
    usecols=["Auction Name", "CMU ID", "Delivery Year", "Component ID",
             "Generating Technology Class", "De-Rated Capacity"],
    dtype=str,
)
comp["De-Rated Capacity"] = pd.to_numeric(comp["De-Rated Capacity"], errors="coerce")
n_comp_rows = len(comp)
n_auctions = comp["Auction Name"].nunique()
print(f"component register rows: {n_comp_rows:,}; distinct auctions: {n_auctions}")

# one row per component x delivery year (register repeats per auction/vintage)
comp_dd = (comp.sort_values("De-Rated Capacity", ascending=False)
               .drop_duplicates(subset=["Delivery Year", "CMU ID", "Component ID"]))
print(f"deduplicated component x delivery-year rows: {len(comp_dd):,}")

# awarded-agreement CMUs per delivery year, from the CMU register.
# NOTE (measured on the real file): the component register's capacity columns are
# blank for pre-2023 delivery years, so the obligation unit is the CMU, weighted
# by Auction Acquired Capacity Obligation from the CMU register (populated for
# every delivery year). A CMU counts as BMU-matched if ANY of its components'
# Component IDs match the Elexon BMU registry (Elexon or NG id, exact).
cmu = pd.read_csv(cmu_path, dtype=str, low_memory=False)
oblig_col = "Auction Acquired Capacity Obligation"
cmu["_oblig"] = pd.to_numeric(cmu.get(oblig_col), errors="coerce")
cmu_aw = (cmu.loc[cmu["_oblig"].fillna(0) > 0, ["Delivery Year", "CMU ID", "_oblig"]]
             .groupby(["Delivery Year", "CMU ID"], as_index=False)["_oblig"].max())
print(f"CMU register rows: {len(cmu):,}; awarded CMU x delivery-year pairs "
      f"(obligation > 0): {len(cmu_aw):,}")

# Elexon BMU registry
bmu_reg = json.loads((RAW / "elexon_bmunits_all.json").read_text())
elexon_ids = {str(b.get("elexonBmUnit", "")).strip().upper() for b in bmu_reg}
ng_ids = {str(b.get("nationalGridBmUnit", "")).strip().upper() for b in bmu_reg}
elexon_ids.discard(""); ng_ids.discard("")
print(f"Elexon BMU registry: {len(bmu_reg):,} BMUs "
      f"({len(elexon_ids):,} Elexon ids, {len(ng_ids):,} NG ids)")

cid = comp_dd["Component ID"].astype(str).str.strip().str.upper()
comp_dd = comp_dd.assign(
    _cid=cid,
    _bmu_match=cid.isin(elexon_ids) | cid.isin(ng_ids),
)
cmu_has_bmu = (comp_dd.groupby(["Delivery Year", "CMU ID"])["_bmu_match"]
                      .any().rename("_cmu_matched").reset_index())
cmu_aw = cmu_aw.merge(cmu_has_bmu, on=["Delivery Year", "CMU ID"], how="left")
cmu_aw["_cmu_matched"] = cmu_aw["_cmu_matched"].fillna(False)

cov = {}
for dy, g in cmu_aw.groupby("Delivery Year"):
    mw = g["_oblig"].sum()
    mw_m = g.loc[g["_cmu_matched"], "_oblig"].sum()
    cov[dy] = {
        "n_cmus_awarded": int(len(g)),
        "n_cmus_bmu_matched": int(g["_cmu_matched"].sum()),
        "obligation_mw": round(float(mw), 1),
        "obligation_mw_bmu_matched": round(float(mw_m), 1),
        "match_rate_capacity_weighted": round(float(mw_m / mw), 4) if mw > 0 else None,
        "match_rate_unweighted": round(float(g["_cmu_matched"].mean()), 4),
    }
print(f"{'DY':>6} {'n_CMU':>6} {'n_match':>8} {'oblig MW':>10} {'MW_match':>10} {'wt%':>7}")
for dy in sorted(cov):
    c = cov[dy]
    print(f"{dy:>6} {c['n_cmus_awarded']:>6} {c['n_cmus_bmu_matched']:>8} "
          f"{c['obligation_mw']:>10.0f} {c['obligation_mw_bmu_matched']:>10.0f} "
          f"{100 * (c['match_rate_capacity_weighted'] or 0):>6.1f}%")

pre2020 = [c for dy, c in cov.items() if dy in {"2016", "2017", "2018", "2019"}]
pre2020_mw = sum(c["obligation_mw"] for c in pre2020)
pre2020_mw_m = sum(c["obligation_mw_bmu_matched"] for c in pre2020)
pre2020_wt = pre2020_mw_m / pre2020_mw if pre2020_mw else 0.0
print(f"\npre-2020 delivery years pooled: {pre2020_mw:,.0f} MW obligation, "
      f"{pre2020_mw_m:,.0f} MW in BMU-matched CMUs -> {100 * pre2020_wt:.1f}% "
      f"capacity-weighted")

check1_pass = pre2020_wt >= 0.50
out["checks"]["i_register_bmu_coverage"] = {
    "component_rows": n_comp_rows,
    "auctions": int(n_auctions),
    "dedup_component_rows": int(len(comp_dd)),
    "awarded_cmu_delivery_year_pairs": int(len(cmu_aw)),
    "elexon_bmu_registry_size": len(bmu_reg),
    "unit_note": "obligation unit is the CMU (component capacity columns are blank "
                 "pre-2023 in the register CSV); weights are Auction Acquired "
                 "Capacity Obligation MW; CMU matched if any component id is an "
                 "Elexon or NG BMU id (exact match)",
    "coverage_by_delivery_year": cov,
    "pre2020_capacity_weighted_match": round(float(pre2020_wt), 4),
    "threshold": 0.50,
    "pass": bool(check1_pass),
}

# de-rating factor vector (RQ2 comparator) existence
drf = pd.read_csv(drf_path, dtype=str)
drf["De-Rating Factor"] = pd.to_numeric(drf["De-Rating Factor"], errors="coerce")
storage_rows = drf["Generating Technology Class"].astype(str).str.contains(
    "Storage", case=False).sum()
intercon_rows = drf["Generating Technology Class"].astype(str).str.contains(
    "Interconnector|DC Converter", case=False, regex=True).sum()
print(f"\nde-rating factor vector: {len(drf)} auction x class rows across "
      f"{drf['Auction Name'].nunique()} auctions; storage-class rows: {storage_rows}; "
      f"interconnector rows: {intercon_rows}")
out["checks"]["derating_vector"] = {
    "rows": int(len(drf)), "auctions": int(drf["Auction Name"].nunique()),
    "storage_class_rows": int(storage_rows),
    "interconnector_rows": int(intercon_rows),
    "pass": bool(len(drf) > 100 and storage_rows > 0),
}

# ----------------------------------------------------------------------------
# Check (ii): stress-hour observability (LOLPDRM depth + CMN census/fallback)
# ----------------------------------------------------------------------------
print("\n" + "=" * 78)
print("CHECK (ii): stress-hour definition (LOLPDRM archive + CMN census)")
print("=" * 78)

def lolpdrm_window(day, h0="10:00", h1="21:59", save=None):
    url = (f"{API}/datasets/LOLPDRM?publishDateTimeFrom={day}T{h0}Z"
           f"&publishDateTimeTo={day}T{h1}Z")
    return rows_of(get_json(url, save_as=save))

floor_probes = {"2016-03-15": None, "2016-09-15": None, "2017-01-15": None}
for d in floor_probes:
    floor_probes[d] = len(lolpdrm_window(d))
    print(f"LOLPDRM publish-day {d}: {floor_probes[d]} rows")

tight_days = ["2017-01-26", "2018-02-28", "2019-01-24", "2020-11-04",
              "2021-01-06", "2022-12-12", "2025-01-08"]
tight = {}
for d in tight_days:
    rows = lolpdrm_window(d, save=SAMPLES / f"lolpdrm_{d}.json")
    drm = [r["deratedMargin"] for r in rows if r.get("deratedMargin") is not None]
    tight[d] = {
        "rows": len(rows),
        "min_derated_margin_mw": round(min(drm), 1) if drm else None,
        "n_records_below_500mw": int(sum(1 for x in drm if x < 500)),
        "n_records_below_1000mw": int(sum(1 for x in drm if x < 1000)),
    }
    print(f"LOLPDRM {d}: {tight[d]['rows']:>4} rows, min DRM "
          f"{tight[d]['min_derated_margin_mw']} MW, "
          f"<500MW records: {tight[d]['n_records_below_500mw']}")

# CMN census via SYSWARN (367-day window cap -> loop per year)
cmn_by_year, emn_by_year = {}, {}
for yr in range(2016, 2027):
    t0, t1 = f"{yr}-01-01T00:00Z", (f"{yr}-12-31T23:59Z" if yr < 2026
                                    else "2026-07-20T00:00Z")
    q = urllib.parse.urlencode({"warningType": "CAPACITY MARKET NOTICE",
                                "publishDateTimeFrom": t0, "publishDateTimeTo": t1})
    rows = rows_of(get_json(f"{API}/system/warnings?{q}"))
    cmn_by_year[yr] = len(rows)
    q2 = urllib.parse.urlencode({"warningType": "ELECTRICITY MARGIN NOTICE",
                                 "publishDateTimeFrom": t0, "publishDateTimeTo": t1})
    emn_by_year[yr] = len(rows_of(get_json(f"{API}/system/warnings?{q2}")))
print("SYSWARN census (publications, incl. cancellations/updates):")
print("  year : CMN  EMN")
for yr in cmn_by_year:
    print(f"  {yr} : {cmn_by_year[yr]:>3}  {emn_by_year[yr]:>3}")
total_cmn = sum(cmn_by_year.values())
total_emn = sum(emn_by_year.values())

lolpdrm_ok = floor_probes["2016-09-15"] > 0 and floor_probes["2017-01-15"] > 0
tight_ok = any(v["min_derated_margin_mw"] is not None
               and v["min_derated_margin_mw"] < 1000 for v in tight.values())
cmn_ok = total_cmn > 0
check2_pass = lolpdrm_ok and tight_ok
out["checks"]["ii_stress_hour_observability"] = {
    "lolpdrm_floor_probes_rows": floor_probes,
    "lolpdrm_archive_floor": "between 2016-03-15 (empty) and 2016-09-15 (populated); "
                             "covers all CM delivery years (first delivery Oct 2017)",
    "tight_day_sample": tight,
    "syswarn_cmn_publications_by_year": cmn_by_year,
    "syswarn_emn_publications_by_year": emn_by_year,
    "cmn_archive_found": bool(cmn_ok),
    "cmn_archive_depth_note":
        "SYSWARN carries CAPACITY MARKET NOTICE publications only from 2024 "
        "onwards; pre-2024 CMNs are absent from this endpoint, so CMN archive "
        "depth is NOT confirmed for the full window",
    "stress_hour_definition_committed":
        "primary: de-rated margin percentile from the LOLPDRM archive (fully "
        "archival to 2016); secondary: CMN-equivalent trigger reconstructed as "
        "4h-ahead DRM < 500 MW from LOLPDRM, cross-checked against SYSWARN "
        "CMN/EMN publications where those exist",
    "pass": bool(check2_pass),
}

# ----------------------------------------------------------------------------
# Check (iii): B1610 backfill depth + MELS mitigation + stress-hour join test
# ----------------------------------------------------------------------------
print("\n" + "=" * 78)
print("CHECK (iii): B1610 backfill to 2017; MELS mitigation; join on a tight SP")
print("=" * 78)

def b1610(day, sp, save=None):
    return rows_of(get_json(
        f"{API}/datasets/B1610?settlementDate={day}&settlementPeriod={sp}",
        save_as=save))

b1610_probes = {}
for d in ["2017-01-18", "2019-01-31", "2019-02-01", "2020-01-15"]:
    b1610_probes[d] = len(b1610(d, 36))
    print(f"B1610 {d} SP36: {b1610_probes[d]} BMU records")

def mels(day, t0, t1, save=None):
    return rows_of(get_json(
        f"{API}/datasets/MELS?from={day}T{t0}Z&to={day}T{t1}Z", save_as=save))

mels_probes = {}
for d, t0, t1 in [("2016-06-15", "17:00", "17:30"), ("2016-10-15", "17:00", "17:30"),
                  ("2017-01-18", "17:00", "17:30")]:
    mels_probes[d] = len(mels(d, t0, t1))
    print(f"MELS {d} {t0}-{t1}: {mels_probes[d]} records")

# join test on a real tight settlement period: 2025-01-08 evening peak (SP 35)
b_rows = b1610("2025-01-08", 35, save=SAMPLES / "b1610_2025-01-08_sp35.json")
m_rows = mels("2025-01-08", "17:00", "17:30",
              save=SAMPLES / "mels_2025-01-08_1700.json")
b_ids = {str(r.get("bmUnit", "")).strip().upper() for r in b_rows}
m_ids = ({str(r.get("bmUnit", "")).strip().upper() for r in m_rows}
         | {str(r.get("nationalGridBmUnit", "")).strip().upper() for r in m_rows})
b_ids.discard(""); m_ids.discard("")
print(f"tight SP 2025-01-08 SP35: B1610 {len(b_rows)} records "
      f"({len(b_ids)} BMUs); MELS {len(m_rows)} records ({len(m_ids)} ids)")

# delivery year 2024 runs Oct 2024 - Sep 2025, so 2025-01-08 falls in DY 2024
comp24 = comp_dd[comp_dd["Delivery Year"] == "2024"]
cmu_in_mels = set(comp24.loc[comp24["_cid"].isin(m_ids), "CMU ID"])
cmu_in_b1610 = set(comp24.loc[comp24["_cid"].isin(b_ids), "CMU ID"])
dy24 = cmu_aw[cmu_aw["Delivery Year"] == "2024"]
dy24_mw = dy24["_oblig"].sum()
mels_share = float(dy24.loc[dy24["CMU ID"].isin(cmu_in_mels), "_oblig"].sum() / dy24_mw)
b1610_share = float(dy24.loc[dy24["CMU ID"].isin(cmu_in_b1610), "_oblig"].sum() / dy24_mw)
print(f"DY2024 awarded CMUs: {len(dy24)} ({dy24_mw:,.0f} MW obligation); "
      f"observed in MELS that SP: {100 * mels_share:.1f}% of MW; "
      f"in B1610: {100 * b1610_share:.1f}% of MW")

b1610_reaches_2017 = b1610_probes["2017-01-18"] > 0
check3_literal = b1610_reaches_2017
check3_mitigated = (mels_probes["2016-10-15"] > 0 and mels_probes["2017-01-18"] > 0
                    and b1610_probes["2019-02-01"] > 0 and mels_share >= 0.30)
out["checks"]["iii_b1610_backfill"] = {
    "b1610_probe_record_counts": b1610_probes,
    "b1610_archive_floor": "2019-02-01 (2019-01-31 empty, 2019-02-01 populated)",
    "reaches_2017": bool(b1610_reaches_2017),
    "mels_probe_record_counts": mels_probes,
    "mels_archive_floor": "between 2016-06-15 (empty) and 2016-10-15 (populated)",
    "tight_sp_join_test": {
        "settlement": "2025-01-08 SP35",
        "b1610_bmus": len(b_ids), "mels_ids": len(m_ids),
        "dy2024_awarded_cmus": int(len(dy24)),
        "dy2024_obligation_mw": round(float(dy24_mw), 1),
        "share_mw_observed_in_mels": round(mels_share, 4),
        "share_mw_observed_in_b1610": round(b1610_share, 4),
    },
    "literal_pass": bool(check3_literal),
    "mitigated_pass": bool(check3_mitigated),
    "consequence": "metered-capability leg (B1610) only from 2019-02-01: delivery "
                   "years 2019 onward fully covered; 2017 and 2018 delivery years "
                   "measurable on declared MEL only, unless S0142/P114 settlement "
                   "metered volumes are obtained (Elexon Portal scripting key, "
                   "registration-walled, user-side)",
}

# ----------------------------------------------------------------------------
# Verdict
# ----------------------------------------------------------------------------
if check1_pass and check2_pass and check3_literal:
    verdict = "PASS"
elif check1_pass and check2_pass and check3_mitigated:
    verdict = "MARGINAL"
elif check1_pass and check2_pass:
    verdict = "BLOCKED"
else:
    verdict = "FAIL"
out["verdict"] = verdict
out["verdict_reason"] = (
    "register-to-BMU crosswalk exists at usable capacity-weighted coverage "
    "incl. pre-2020; stress hours definable from the LOLPDRM archive (floor 2016) "
    "with the CMN/SYSWARN census as stated; B1610 metered backfill stops at "
    "2019-02-01 so the first two delivery years carry a declared-MEL-only "
    "availability measure (thin leg), hence not a full PASS"
    if verdict == "MARGINAL" else verdict)

RESULTS.joinpath("stage0.json").write_text(json.dumps(out, indent=2))
print("\n" + "=" * 78)
print(f"STAGE-0 VERDICT: {verdict}")
print("=" * 78)
print("wrote", RESULTS / "stage0.json")
