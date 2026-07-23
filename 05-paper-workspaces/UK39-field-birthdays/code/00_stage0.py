"""
00_stage0.py — UK39 Stage-0 gate: the named identification checks, on real data.

UK39 (wave 3, W3R-2): Structural Breaks with Birthdays. The design exists if the
field-level population history of each register can be derived from open data and
shows the documented instrument events as population discontinuities.

Named checks, one per register:
  (1) US GSE (Freddie SFLLD, on disk)  — re-derive the field population-history
      table by calendar year from one long-history vintage (2006Q3): the anchor.
  (2) US HMDA                          — 2017 (pre) vs 2018 (post) DC samples:
      the 2018 reporting-expansion field-birth discontinuity.
  (3) France DPE (ADEME)              — the July 2021 re-versioning: record counts
      by year and month across the two register generations, field census.
  (4) Netherlands EP-Online           — the NTA 8800 switch (Jan 2021): probe the
      public API without a key; document the wall honestly (no accounts made).
  (5) UK EPC (E&W domestic, on disk)  — locate at least one field with a
      mid-window birth from populated-share-by-lodgement-year samples.

Deliverables: results/stage0.json, data/processed/table1_field_birthdays.csv
(the cross-register field-birthday table = the paper's Table 1 prototype).

Programme rules: public data only, no accounts, real printed numbers only.
Run with the shared venv:
  .../_shared-credit-data/.venv/bin/python 00_stage0.py [freddie|epc|hmda|dpe|nl|all]
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import sys
import time
import urllib.request
import urllib.error
import urllib.parse
import zipfile
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent                      # UK39 .../code
WORKSPACE = HERE.parent
RESEARCH_ROOT = WORKSPACE.parent.parent
SHARED_CODE = RESEARCH_ROOT / "05-paper-workspaces" / "_shared-credit-data" / "code"
FREDDIE_ROOT = RESEARCH_ROOT / "02-datasets" / "Freddie Data"
EPC_DIR = RESEARCH_ROOT / "02-datasets" / "data" / "raw" / "epc"
RAW = WORKSPACE / "data" / "raw"
PROCESSED = WORKSPACE / "data" / "processed"
RESULTS = WORKSPACE / "results"
JSON_OUT = RESULTS / "stage0.json"
TABLE1_OUT = PROCESSED / "table1_field_birthdays.csv"

sys.path.insert(0, str(SHARED_CODE))
from gse_freddie import (  # noqa: E402
    DELIMITER,
    PERFORMANCE_COLUMNS,
    _open_text,
    discover_files,
)

RETRIEVED = "2026-07-23"


# --------------------------------------------------------------------------- #
# (1) FREDDIE — field population history by calendar year (the UK-M4 anchor)  #
# --------------------------------------------------------------------------- #
FREDDIE_VINTAGE = "2006Q3"
FREDDIE_FIELDS = [
    "modification_flag",
    "payment_deferral_flag",
    "borrower_assistance_status_code",
    "estimated_loan_to_value",
    "delinquency_due_to_disaster",
    "delinquent_accrued_interest",
    "interest_rate_step_indicator",
    "current_non_interest_bearing_upb",
]
FREDDIE_USECOLS = ["monthly_reporting_period"] + FREDDIE_FIELDS
FREDDIE_CHUNK = 2_000_000


def check_freddie() -> dict:
    t0 = time.time()
    year_dir = FREDDIE_ROOT / f"historical_data_{FREDDIE_VINTAGE[:4]}"
    pairs = {q.key: q for q in discover_files(year_dir)}
    q = pairs[FREDDIE_VINTAGE]
    print(f"\n[freddie] streaming {q.describe()}", flush=True)

    with _open_text(q.performance) as fh:
        first = fh.readline()
    n_fields = first.count(DELIMITER) + 1
    assert n_fields == len(PERFORMANCE_COLUMNS), (
        f"layout mismatch: {n_fields} fields vs {len(PERFORMANCE_COLUMNS)}")

    totals: dict[int, int] = {}
    pop: dict[str, dict[int, int]] = {f: {} for f in FREDDIE_FIELDS}
    first_month: dict[str, int | None] = {f: None for f in FREDDIE_FIELDS}
    n_rows = 0

    fh = _open_text(q.performance)
    reader = pd.read_csv(
        fh, sep=DELIMITER, header=None, names=PERFORMANCE_COLUMNS,
        usecols=FREDDIE_USECOLS, dtype=str, keep_default_na=False,
        na_filter=False, chunksize=FREDDIE_CHUNK,
    )
    for chunk in reader:
        n_rows += len(chunk)
        mrp = pd.to_numeric(chunk["monthly_reporting_period"], errors="coerce")
        yr = (mrp // 100).astype("Int64")
        vc = yr.value_counts()
        for y, c in vc.items():
            totals[int(y)] = totals.get(int(y), 0) + int(c)
        for f in FREDDIE_FIELDS:
            nonblank = chunk[f].str.strip() != ""
            if nonblank.any():
                fm = int(mrp[nonblank].min())
                if first_month[f] is None or fm < first_month[f]:
                    first_month[f] = fm
                vv = yr[nonblank].value_counts()
                for y, c in vv.items():
                    pop[f][int(y)] = pop[f].get(int(y), 0) + int(c)
        print(f"  rows {n_rows:>12,}  elapsed {time.time()-t0:6.1f}s", flush=True)
    reader.close()
    fh.close()

    years = sorted(totals)
    birth_year: dict[str, int | None] = {}
    for f in FREDDIE_FIELDS:
        by = None
        for y in years:
            if totals[y] and pop[f].get(y, 0) / totals[y] >= 0.001:
                by = y
                break
        birth_year[f] = by

    out = {
        "vintage": FREDDIE_VINTAGE,
        "performance_rows": n_rows,
        "years": years,
        "loan_months_by_year": {str(y): totals[y] for y in years},
        "populated_by_year": {
            f: {str(y): pop[f].get(y, 0) for y in years} for f in FREDDIE_FIELDS},
        "first_populated_month": first_month,
        "birth_year_ge_0p1pct": birth_year,
        "elapsed_s": round(time.time() - t0, 1),
    }
    print(f"[freddie] done in {out['elapsed_s']}s; {n_rows:,} loan-months, "
          f"window {years[0]}-{years[-1]}")
    print(f"{'field':<36}{'first pop. month':>18}{'birth year':>12}")
    for f in FREDDIE_FIELDS:
        print(f"{f:<36}{str(first_month[f]):>18}{str(birth_year[f]):>12}")
    return out


# --------------------------------------------------------------------------- #
# (5) UK EPC — populated share by lodgement year, sampled per year file       #
# --------------------------------------------------------------------------- #
EPC_CANDIDATES = [
    "uprn", "uprn_source", "tenure", "lodgement_datetime", "report_type",
    "energy_tariff", "mains_gas_flag", "photo_supply",
    "fixed_lighting_outlets_count", "low_energy_fixed_lighting_outlets_count",
    "mechanical_ventilation", "floor_height", "unheated_corridor_length",
    "construction_age_band",
    "address", "current_energy_rating",          # controls, expected always-on
]
EPC_USECOLS = ["lodgement_date"] + EPC_CANDIDATES
EPC_CHUNK = 250_000
EPC_KEEP_CHUNKS = (0, 4)     # head sample + one interior sample per year file


def check_epc() -> dict:
    t0 = time.time()
    files = sorted(EPC_DIR.glob("certificates-*.csv"))
    print(f"\n[epc] {len(files)} year files under {EPC_DIR}", flush=True)
    totals: dict[int, int] = {}
    pop: dict[str, dict[int, int]] = {f: {} for f in EPC_CANDIDATES}
    sampled_rows = 0

    for path in files:
        kept = 0
        reader = pd.read_csv(
            path, usecols=EPC_USECOLS, dtype=str, keep_default_na=False,
            na_filter=False, chunksize=EPC_CHUNK, engine="c",
        )
        for i, chunk in enumerate(reader):
            if i > max(EPC_KEEP_CHUNKS):
                break
            if i not in EPC_KEEP_CHUNKS:
                continue
            kept += len(chunk)
            yr = pd.to_numeric(chunk["lodgement_date"].str[:4], errors="coerce"
                               ).astype("Int64")
            vc = yr.value_counts()
            for y, c in vc.items():
                totals[int(y)] = totals.get(int(y), 0) + int(c)
            for f in EPC_CANDIDATES:
                nonblank = chunk[f].str.strip() != ""
                if nonblank.any():
                    vv = yr[nonblank].value_counts()
                    for y, c in vv.items():
                        pop[f][int(y)] = pop[f].get(int(y), 0) + int(c)
        reader.close()
        sampled_rows += kept
        print(f"  {path.name}: sampled {kept:,} rows "
              f"(elapsed {time.time()-t0:6.1f}s)", flush=True)

    years = sorted(y for y in totals if totals[y] >= 1_000)
    share = {f: {y: (pop[f].get(y, 0) / totals[y]) for y in years}
             for f in EPC_CANDIDATES}
    birth_year: dict[str, int | None] = {}
    for f in EPC_CANDIDATES:
        by = None
        for y in years:
            if share[f][y] >= 0.01:
                by = y
                break
        birth_year[f] = by
    mid_window = {f: by for f, by in birth_year.items()
                  if by is not None and by > min(years)}

    out = {
        "sampling": f"chunks {EPC_KEEP_CHUNKS} of {EPC_CHUNK:,} rows per year file "
                    "(head + interior); shares are sample-based, full-file "
                    "matrices are a G1 deliverable",
        "sampled_rows": sampled_rows,
        "years_kept_min_1000_rows": years,
        "sample_rows_by_year": {str(y): totals[y] for y in years},
        "populated_share_by_year": {
            f: {str(y): round(share[f][y], 4) for y in years}
            for f in EPC_CANDIDATES},
        "birth_year_ge_1pct": birth_year,
        "mid_window_births": mid_window,
        "elapsed_s": round(time.time() - t0, 1),
    }
    print(f"[epc] done in {out['elapsed_s']}s; sampled {sampled_rows:,} rows; "
          f"years {years[0]}-{years[-1]}")
    print(f"{'field':<42}{'birth year (>=1%)':>20}")
    for f in EPC_CANDIDATES:
        print(f"{f:<42}{str(birth_year[f]):>20}")
    return out


# --------------------------------------------------------------------------- #
# (2) HMDA — 2017 vs 2018 field census on the DC samples                      #
# --------------------------------------------------------------------------- #
HMDA_2017 = RAW / "hmda" / "hmda_2017_dc_all-records_labels.csv"
HMDA_2018 = RAW / "hmda" / "hmda_2018_dc_lar.csv"

# Documented renames/redefinitions across the 2018 rule (2017 name -> 2018 name).
# These are NOT field births; classifying them as continuations is conservative
# (it can only shrink the birth count).
HMDA_RENAME_MAP = {
    "as_of_year": "activity_year",
    "respondent_id": "lei",                       # identifier regime change
    "loan_amount_000s": "loan_amount",            # units changed ($000 -> $)
    "applicant_income_000s": "income",
    "msamd": "derived_msa-md",
    "state_abbr": "state_code",                   # 2018 state_code = 2-letter
    "census_tract_number": "census_tract",        # 7-digit -> 11-digit
    "applicant_ethnicity": "applicant_ethnicity-1",   # single -> 1..5 split
    "co_applicant_ethnicity": "co-applicant_ethnicity-1",
    "applicant_race_1": "applicant_race-1",
    "applicant_race_2": "applicant_race-2",
    "applicant_race_3": "applicant_race-3",
    "applicant_race_4": "applicant_race-4",
    "applicant_race_5": "applicant_race-5",
    "co_applicant_race_1": "co-applicant_race-1",
    "co_applicant_race_2": "co-applicant_race-2",
    "co_applicant_race_3": "co-applicant_race-3",
    "co_applicant_race_4": "co-applicant_race-4",
    "co_applicant_race_5": "co-applicant_race-5",
    "applicant_sex": "applicant_sex",
    "co_applicant_sex": "co-applicant_sex",
    "denial_reason_1": "denial_reason-1",
    "denial_reason_2": "denial_reason-2",
    "denial_reason_3": "denial_reason-3",
    "population": "tract_population",
    "minority_population": "tract_minority_population_percent",
    "hud_median_family_income": "ffiec_msa_md_median_family_income",
    "tract_to_msamd_income": "tract_to_msa_income_percentage",
    "number_of_owner_occupied_units": "tract_owner_occupied_units",
    "number_of_1_to_4_family_units": "tract_one_to_four_family_homes",
    "owner_occupancy": "occupancy_type",
}
HMDA_MISSING_TOKENS = {"", "NA", "N/A"}
HMDA_HEADLINE_NEW = [
    "interest_rate", "rate_spread", "loan_term", "property_value",
    "debt_to_income_ratio", "combined_loan_to_value_ratio", "applicant_age",
    "total_loan_costs", "origination_charges", "discount_points",
    "lender_credits", "intro_rate_period", "loan_to_value_ratio",
]


def check_hmda() -> dict:
    print("\n[hmda] 2017 vs 2018 DC field census", flush=True)
    df17 = pd.read_csv(HMDA_2017, dtype=str, keep_default_na=False, na_filter=False)
    df18 = pd.read_csv(HMDA_2018, dtype=str, keep_default_na=False, na_filter=False)

    cols17_all = list(df17.columns)
    cols17 = [c for c in cols17_all if "_name" not in c
              and c not in ("agency_abbr",)]          # label duplicates dropped
    cols18 = list(df18.columns)

    mapped17 = {HMDA_RENAME_MAP.get(c, c) for c in cols17}
    set18 = set(cols18)
    born_2018 = sorted(set18 - mapped17)
    died_2018 = sorted(c for c in cols17
                       if HMDA_RENAME_MAP.get(c, c) not in set18)
    continued = sorted(mapped17 & set18)

    def pop_share(df: pd.DataFrame, col: str) -> float:
        v = df[col].str.strip()
        return float((~v.isin(HMDA_MISSING_TOKENS)).mean())

    exempt_share = {}
    new_pop = {}
    for c in HMDA_HEADLINE_NEW:
        if c in df18.columns:
            new_pop[c] = round(pop_share(df18, c), 4)
            exempt_share[c] = round(float((df18[c].str.strip() == "Exempt").mean()), 4)

    out = {
        "pre_year": 2017, "post_year": 2018, "state": "DC",
        "records_2017": len(df17), "records_2018": len(df18),
        "fields_2017_file_total": len(cols17_all),
        "fields_2017_code_fields": len(cols17),
        "fields_2018": len(cols18),
        "renames_mapped_not_births": len(
            [c for c in cols17 if HMDA_RENAME_MAP.get(c, c) != c
             and HMDA_RENAME_MAP.get(c, c) in set18]),
        "fields_continued": len(continued),
        "fields_born_2018": len(born_2018),
        "fields_born_2018_derived_convenience": len(
            [c for c in born_2018 if c.startswith("derived_")]),
        "fields_born_2018_list": born_2018,
        "fields_died_2018": len(died_2018),
        "fields_died_2018_list": died_2018,
        "headline_new_field_populated_share_2018_dc": new_pop,
        "headline_new_field_exempt_share_2018_dc": exempt_share,
        "note": "2017 file is the CFPB historic labels release; *_name label "
                "duplicates and agency_abbr excluded from the code-field count. "
                "Renames/redefinitions classified as continuations "
                "(conservative for the birth count).",
    }
    print(f"  2017: {out['records_2017']:,} records, "
          f"{out['fields_2017_code_fields']} code fields "
          f"({out['fields_2017_file_total']} incl. label columns)")
    print(f"  2018: {out['records_2018']:,} records, {out['fields_2018']} fields")
    print(f"  continued {out['fields_continued']}, born 2018 "
          f"{out['fields_born_2018']}, died {out['fields_died_2018']}")
    print(f"  new-field populated shares (DC 2018): {new_pop}")
    return out


# --------------------------------------------------------------------------- #
# (3) FRANCE DPE — the July 2021 explicit re-versioning, via data-fair API    #
# --------------------------------------------------------------------------- #
ADEME_BASE = "https://data.ademe.fr/data-fair/api/v1/datasets"
DPE_DATASETS = {
    "dpe-france": "DPE Logements (avant juillet 2021)",
    "dpe03existant": "DPE Logements existants (depuis juillet 2021)",
    "dpe02neuf": "DPE Logements neufs (depuis juillet 2021)",
    "dpe-tertiaire": "DPE tertiaire (avant juillet 2021)",
    "dpe01tertiaire": "DPE Tertiaire (depuis juillet 2021)",
}
DPE_NEW_SELECTED = [
    "numero_dpe", "date_etablissement_dpe", "date_reception_dpe",
    "date_visite_diagnostiqueur", "modele_dpe", "version_dpe",
    "dpe_remplace", "numero_dpe_remplace", "etiquette_dpe", "etiquette_ges",
    "conso_5_usages_par_m2_ep", "emission_ges_5_usages_par_m2",
    "surface_habitable_logement", "annee_construction", "periode_construction",
    "type_batiment", "classe_altitude", "zone_climatique_",
    "type_energie_principale_chauffage", "ubat_w_par_m2_k",
    "qualite_isolation_enveloppe", "adresse_ban", "code_postal_ban",
    "identifiant_ban",
]


def _get_json(url: str, timeout: int = 60):
    req = urllib.request.Request(url, headers={"User-Agent": "UK39-stage0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def _year_agg(dataset: str, date_field: str = "date_etablissement_dpe",
              interval: str = "year", lo: str = "2006-01-01",
              hi: str = "2026-12-31") -> dict[str, int]:
    qs = urllib.parse.quote(f"{date_field}:[{lo} TO {hi}]")
    url = (f"{ADEME_BASE}/{dataset}/values_agg?field={date_field}"
           f"&interval={interval}&agg_size=60&qs={qs}")
    d = _get_json(url)
    key_len = 4 if interval == "year" else 7
    return {a["value"][:key_len]: a["total"] for a in d["aggs"] if a["total"] > 0}


def _exists_count(dataset: str, field: str) -> int:
    url = f"{ADEME_BASE}/{dataset}/lines?size=0&qs=_exists_:{urllib.parse.quote(field)}"
    return int(_get_json(url)["total"])


def check_dpe() -> dict:
    t0 = time.time()
    print("\n[dpe] ADEME data-fair API census", flush=True)

    info = {}
    for ds, title in DPE_DATASETS.items():
        d = _get_json(f"{ADEME_BASE}/{ds}?select=id,title,count,dataUpdatedAt")
        info[ds] = {"title": title, "count": d.get("count"),
                    "dataUpdatedAt": d.get("dataUpdatedAt")}
        print(f"  {ds}: {d.get('count'):,} records")

    schema_old = _get_json(f"{ADEME_BASE}/dpe-france/schema")
    schema_new = _get_json(f"{ADEME_BASE}/dpe03existant/schema")
    old_names = [f["key"] for f in schema_old]
    new_names = [f["key"] for f in schema_new]
    overlap = sorted(set(old_names) & set(new_names))

    yearly = {}
    for ds in ("dpe-france", "dpe03existant", "dpe02neuf",
               "dpe-tertiaire", "dpe01tertiaire"):
        yearly[ds] = _year_agg(ds)
        time.sleep(0.1)
    monthly_2021 = {
        "dpe-france": _year_agg("dpe-france", interval="month",
                                lo="2021-01-01", hi="2021-12-31"),
        "dpe03existant": _year_agg("dpe03existant", interval="month",
                                   lo="2021-01-01", hi="2021-12-31"),
    }

    pop_old = {}
    for f in old_names:
        pop_old[f] = _exists_count("dpe-france", f)
        time.sleep(0.05)
    pop_new = {}
    for f in DPE_NEW_SELECTED:
        if f in new_names:
            pop_new[f] = _exists_count("dpe03existant", f)
            time.sleep(0.05)

    out = {
        "api": ADEME_BASE, "retrieved": RETRIEVED,
        "datasets": info,
        "schema_fields_old_register": len(old_names),
        "schema_fields_new_register": len(new_names),
        "field_name_overlap_exact": len(overlap),
        "field_name_overlap_list": overlap,
        "records_by_year": yearly,
        "records_by_month_2021_logements": monthly_2021,
        "populated_total_old_register_all_fields": pop_old,
        "populated_total_new_register_selected_fields": pop_new,
        "elapsed_s": round(time.time() - t0, 1),
    }
    print(f"  old register {len(old_names)} fields; new register "
          f"{len(new_names)} fields; exact-name overlap {len(overlap)}")
    print(f"[dpe] done in {out['elapsed_s']}s")
    return out


# --------------------------------------------------------------------------- #
# (4) NETHERLANDS EP-ONLINE — document the wall, no account created          #
# --------------------------------------------------------------------------- #
EPONLINE_PROBES = [
    "https://public.ep-online.nl/api/v5/Mutatiebestand/DownloadInfo",
    "https://public.ep-online.nl/api/v5/PandEnergielabel/AdresseerbaarObject/0363010000998532",
]


def check_eponline() -> dict:
    print("\n[nl] EP-Online access probe (no key, no account)", flush=True)
    probes = []
    for url in EPONLINE_PROBES:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "UK39-stage0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                status, body = r.status, r.read(300).decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            status, body = e.code, e.read(300).decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            status, body = None, repr(e)
        probes.append({"url": url, "status": status, "body_head": body})
        print(f"  {status}  {url}")
    out = {
        "probes": probes,
        "verdict": "BLOCKED user-side: every EP-Online bulk/detail endpoint "
                   "requires an API key. The key is free, instant and "
                   "self-service (epbdwebservices.rvo.nl) but creating it is an "
                   "account action the programme reserves to the user "
                   "(WAVE3-REPLICATION section 9, named unblock). No open "
                   "mirror carries field-level population history.",
        "documented_event": "NTA 8800 methodology switch, 1 January 2021: "
                            "labels registered from 2021-01-01 are calculated "
                            "under NTA 8800 (kWh/m2/yr primary fossil energy); "
                            "earlier labels under the EI/EPC methodologies. "
                            "Verifiable the moment the key exists.",
    }
    return out


# --------------------------------------------------------------------------- #
# Table 1 prototype + JSON assembly                                           #
# --------------------------------------------------------------------------- #
def build_table1(res: dict) -> list[dict]:
    rows: list[dict] = []
    fr = res.get("freddie")
    if fr:
        for f in ("borrower_assistance_status_code", "payment_deferral_flag",
                  "estimated_loan_to_value", "delinquency_due_to_disaster"):
            rows.append({
                "register": "Freddie Mac SFLLD", "country": "US",
                "event_type": "field birth (silent, mid-panel)",
                "field_or_event": f,
                "first_populated_observed": fr["first_populated_month"].get(f),
                "birth_year": fr["birth_year_ge_0p1pct"].get(f),
                "evidence": "populated loan-months by calendar year, vintage "
                            + fr["vintage"],
            })
    hm = res.get("hmda")
    if hm:
        rows.append({
            "register": "HMDA LAR", "country": "US",
            "event_type": "schema expansion (documented, 2018 rule)",
            "field_or_event": f"{hm['fields_born_2018']} fields born at once",
            "first_populated_observed": 2018,
            "birth_year": 2018,
            "evidence": f"{hm['fields_2017_code_fields']} code fields (2017) -> "
                        f"{hm['fields_2018']} (2018), DC census",
        })
    ep = res.get("epc")
    if ep:
        for f, by in sorted(ep["mid_window_births"].items(), key=lambda x: x[1]):
            if f in ("address", "current_energy_rating"):
                continue
            rows.append({
                "register": "UK EPC (E&W domestic)", "country": "UK",
                "event_type": "field birth (mid-window)",
                "field_or_event": f,
                "first_populated_observed": by,
                "birth_year": by,
                "evidence": "populated share by lodgement year (sampled)",
            })
    dp = res.get("dpe")
    if dp:
        rows.append({
            "register": "France DPE (ADEME)", "country": "FR",
            "event_type": "register re-versioning (explicit, July 2021)",
            "field_or_event": f"{dp['schema_fields_old_register']} fields -> "
                              f"{dp['schema_fields_new_register']} fields",
            "first_populated_observed": "2021-07",
            "birth_year": 2021,
            "evidence": "two published generations; monthly handover counts 2021",
        })
    nl = res.get("eponline")
    if nl:
        rows.append({
            "register": "EP-Online", "country": "NL",
            "event_type": "methodology switch (documented, NTA 8800)",
            "field_or_event": "NTA 8800 switch 2021-01-01",
            "first_populated_observed": "BLOCKED (API key, user-side)",
            "birth_year": 2021,
            "evidence": "documented event; data check awaits the named unblock",
        })
    return rows


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    RESULTS.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)

    res: dict = {}
    if JSON_OUT.exists():
        res = json.loads(JSON_OUT.read_text()).get("checks", {})

    if which in ("hmda", "all"):
        res["hmda"] = check_hmda()
    if which in ("dpe", "all"):
        res["dpe"] = check_dpe()
    if which in ("nl", "all"):
        res["eponline"] = check_eponline()
    if which in ("epc", "all"):
        res["epc"] = check_epc()
    if which in ("freddie", "all"):
        res["freddie"] = check_freddie()

    table1 = build_table1(res)
    with open(TABLE1_OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(table1[0].keys()))
        w.writeheader()
        w.writerows(table1)
    print(f"\nwrote {TABLE1_OUT} ({len(table1)} rows)")

    payload = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "script": "05-paper-workspaces/UK39-field-birthdays/code/00_stage0.py",
        "retrieval_date": RETRIEVED,
        "checks": res,
        "table1_rows": table1,
        "raw_file_hashes": {
            p.name: {"bytes": p.stat().st_size, "sha256": sha256_file(p)}
            for p in sorted((RAW / "hmda").glob("*")) if p.is_file()
        },
    }
    JSON_OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"wrote {JSON_OUT}")


if __name__ == "__main__":
    main()
