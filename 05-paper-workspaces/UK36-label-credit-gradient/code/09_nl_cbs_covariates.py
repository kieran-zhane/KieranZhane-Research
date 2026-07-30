#!/usr/bin/env python3
"""
09_nl_cbs_covariates.py  --  UK36 label-credit-gradient, Netherlands leg.

DATA ACQUISITION ONLY. No analysis, no regression, no report writing.

Downloads three CBS StatLine open-data tables via the OData v3 API:

  TABLE 1  70072ned   Regionale kerncijfers Nederland
                      -> gemeente ("GM...") x annual ("....JJ00") 2015-2024,
                         population / households / mean WOZ value / household income
  TABLE 2  84948NED   Woningen; hoofdverwarmingsinstallaties, regio 2017-2022
                      -> gemeente x heating-installation type x year
  TABLE 3  86059NED   Gebieden in Nederland 2025   (gemeente code/name lookup)
           85755NED   Gebieden in Nederland 2024   (gemeente code/name lookup)

Constraints honoured:
  * stdlib only (urllib, json, hashlib, os, time, random) + pandas for the
    summary tables; no pip installs.
  * SEED = 0, deterministic ordering everywhere.
  * idempotent: a download is skipped when its output file already exists and
    is non-empty.
  * 1.0 s sleep between HTTP calls; User-Agent "UK36-research/1.0".
  * no git, no shelling out.
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

import pandas as pd

# ----------------------------------------------------------------------------
# configuration
# ----------------------------------------------------------------------------

SEED = 0
random.seed(SEED)

BASE = "https://opendata.cbs.nl/ODataApi/odata"
USER_AGENT = "UK36-research/1.0"
SLEEP_SECONDS = 1.0
HTTP_TIMEOUT = 120

WORKSPACE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(WORKSPACE, "data", "raw", "netherlands")
RESULTS_DIR = os.path.join(WORKSPACE, "results")
INVENTORY_PATH = os.path.join(RESULTS_DIR, "nl_cbs_fetch.json")

YEARS = list(range(2015, 2025))  # 2015..2024 inclusive

# measures named explicitly in the task brief for 70072ned
CORE_MEASURES_70072 = [
    "TotaleBevolking_1",
    "TotaalParticuliereHuishoudens_82",
    "GemiddeldeWOZWaardeVanWoningen_98",
]

# ----------------------------------------------------------------------------
# http helpers
# ----------------------------------------------------------------------------

_LAST_CALL = [0.0]


def _pace() -> None:
    """Guarantee >= SLEEP_SECONDS between outbound HTTP calls."""
    elapsed = time.monotonic() - _LAST_CALL[0]
    if _LAST_CALL[0] and elapsed < SLEEP_SECONDS:
        time.sleep(SLEEP_SECONDS - elapsed)
    _LAST_CALL[0] = time.monotonic()


def http_json(url: str) -> dict:
    _pace()
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf-8"))


def odata_url(table: str, entity: str, **params) -> str:
    q = {"$format": "json"}
    q.update({k: v for k, v in params.items() if v})
    return f"{BASE}/{table}/{entity}?" + urllib.parse.urlencode(q)


def fetch_all(url: str) -> list:
    """Fetch an OData collection, following odata.nextLink until exhausted."""
    rows: list = []
    page = 0
    while url:
        payload = http_json(url)
        chunk = payload.get("value", [])
        rows.extend(chunk)
        page += 1
        nxt = payload.get("odata.nextLink")
        if not nxt:
            break
        if nxt.startswith("http"):
            url = nxt
        else:
            url = f"{BASE}/{nxt}"
        if "$format=" not in url and "%24format=" not in url:
            url += ("&" if "?" in url else "?") + "$format=json"
        print(f"      page {page}: {len(chunk)} rows (cumulative {len(rows)}), following nextLink")
    return rows


def table_title(table: str) -> str:
    try:
        info = http_json(odata_url(table, "TableInfos"))["value"]
        return info[0].get("Title", "") if info else ""
    except Exception as exc:  # pragma: no cover - informational only
        print(f"    [warn] TableInfos for {table} failed: {exc}")
        return ""


# ----------------------------------------------------------------------------
# file / inventory helpers
# ----------------------------------------------------------------------------


def sha256_of(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def already_done(path: str) -> bool:
    return os.path.exists(path) and os.path.getsize(path) > 0


def write_json(path: str, obj) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1, sort_keys=False)
        fh.write("\n")


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


INVENTORY: list = []


def record(table: str, title: str, url: str, path: str, n_rows: int, note: str = "") -> None:
    INVENTORY.append(
        {
            "table_id": table,
            "title": title,
            "source_url": url,
            "output_path": path,
            "row_count": n_rows,
            "sha256": sha256_of(path),
            "retrieved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "note": note,
        }
    )


# ----------------------------------------------------------------------------
# DataProperties introspection
# ----------------------------------------------------------------------------


def data_properties(table: str) -> list:
    return http_json(odata_url(table, "DataProperties"))["value"]


def group_paths(props: list) -> dict:
    """
    Map property ID -> full ancestor TopicGroup path.

    The DataProperties list interleaves TopicGroup rows (Key empty/null) with
    their member Topic rows.  CBS also exposes a real ParentID/ID hierarchy, so
    we resolve the group path through ParentID (exact) rather than by carrying
    the last-seen group title down (which mis-attributes nested groups).  A
    last-seen fallback is retained for tables that do not populate ParentID.
    """
    by_id = {p["ID"]: p for p in props if p.get("ID") is not None}
    paths = {}
    last_seen = []
    for p in props:
        if p.get("ParentID") is not None or p.get("Type") == "TopicGroup":
            parts, cur, guard = [], p.get("ParentID"), 0
            while cur is not None and cur in by_id and guard < 50:
                parts.append(by_id[cur].get("Title") or "")
                cur = by_id[cur].get("ParentID")
                guard += 1
            path = " > ".join(reversed(parts))
        else:
            path = " > ".join(last_seen)
        paths[p["ID"]] = path
        if p.get("Type") == "TopicGroup":
            last_seen = [p.get("Title") or ""]
    return paths


def print_data_properties(table: str, props: list, paths: dict) -> None:
    print(f"\n--- DataProperties for {table}: every Key with its TopicGroup path ---")
    print(f"{'TYPE':<14} {'KEY':<46} {'GROUP PATH':<78} TITLE | UNIT")
    for p in props:
        key = p.get("Key") or ""
        if p.get("Type") == "TopicGroup":
            key = "(TopicGroup, Key=null)"
        print(
            f"{p.get('Type',''):<14} {key:<46} {paths.get(p['ID'],''):<78} "
            f"{p.get('Title','')} | {p.get('Unit')}"
        )
    print(f"--- end DataProperties for {table} ({len(props)} rows) ---\n")


def select_income_measures(props: list, paths: dict) -> tuple:
    """
    Identify household-income measures in 70072ned from group path + title.

    Returns (chosen_keys, justification_records, missing_notes).
    """
    topics = [p for p in props if p.get("Type") == "Topic"]

    def full(p):
        gp = paths.get(p["ID"], "")
        return (gp + " > " + (p.get("Title") or "")).strip(" >")

    chosen, why, missing = [], [], []

    def take(role, pred):
        hits = [p for p in topics if pred(p)]
        if not hits:
            missing.append(role)
            print(f"  [MISSING] no measure found for role: {role}")
            return
        p = hits[0]
        chosen.append(p["Key"])
        why.append(
            {
                "role": role,
                "key": p["Key"],
                "group_path": paths.get(p["ID"], ""),
                "title": p.get("Title"),
                "unit": p.get("Unit"),
                "justification_text": full(p),
            }
        )
        print(f"  [CHOSEN] {role}: {p['Key']}")
        print(f"           {full(p)}  [unit: {p.get('Unit')}]")

    lo = lambda p: (paths.get(p["ID"], "") + " " + (p.get("Title") or "")).lower()

    # household count excl. students -- the denominator the income figures use
    take(
        "households_excl_students_count",
        lambda p: p["Key"] == "ParticuliereHuishoudensExclStudenten_125",
    )
    # average standardised disposable income (all private households)
    take(
        "avg_standardised_disposable_income",
        lambda p: "gemiddeld gestandaardiseerd inkomen" in paths.get(p["ID"], "").lower()
        and "excl. studenten" in (p.get("Title") or "").lower(),
    )
    # average disposable income (non-standardised), for cross-check
    take(
        "avg_disposable_income",
        lambda p: "gemiddeld besteedbaar inkomen" in paths.get(p["ID"], "").lower()
        and "excl. studenten" in (p.get("Title") or "").lower(),
    )
    # median standardised disposable income -- searched for, may not exist
    take(
        "median_standardised_disposable_income",
        lambda p: "mediaan" in lo(p) and "inkomen" in lo(p) and "vermogen" not in lo(p),
    )
    # low income / below the low-income threshold, % of households
    take(
        "low_income_share",
        lambda p: any(
            t in lo(p)
            for t in ("laag inkomen", "lage-inkomensgrens", "lage inkomensgrens",
                      "onder de lage", "armoede", "sociale minimum", "sociaal minimum")
        ),
    )
    return chosen, why, missing


# ----------------------------------------------------------------------------
# TABLE 1 -- 70072ned
# ----------------------------------------------------------------------------


def do_70072ned() -> dict:
    table = "70072ned"
    out = os.path.join(RAW_DIR, "cbs_70072ned_gemeente_kerncijfers.json")
    print("=" * 100)
    print(f"TABLE 1  {table}  Regionale kerncijfers Nederland")
    print("=" * 100)

    props = data_properties(table)
    paths = group_paths(props)
    print_data_properties(table, props, paths)

    print("Income-measure selection for 70072ned:")
    income_keys, why, missing = select_income_measures(props, paths)

    measures = CORE_MEASURES_70072 + income_keys
    print(f"\nMeasures requested ({len(measures)}): {measures}")

    period_clause = " or ".join(f"Perioden eq '{y}JJ00'" for y in YEARS)
    flt = f"startswith(RegioS,'GM') and ({period_clause})"
    sel = ",".join(["RegioS", "Perioden"] + measures)
    url = odata_url(table, "TypedDataSet", **{"$filter": flt, "$select": sel})

    if already_done(out):
        print(f"  [skip] {out} already exists and is non-empty")
        rows = load_json(out)
    else:
        print(f"  GET {url}")
        rows = fetch_all(url)
        rows = sorted(rows, key=lambda r: (r.get("RegioS", ""), r.get("Perioden", "")))
        write_json(out, rows)
        print(f"  wrote {len(rows)} rows -> {out}")

    record(table, table_title(table), url, out, len(rows),
           note="gemeente (GM*) x annual (JJ00) 2015-2024")

    # ---- coverage summary (printed, not written to any report file) --------
    df = pd.DataFrame(rows)
    print(f"\n  distinct GM gemeente codes: {df['RegioS'].nunique()}")
    print(f"  periods present: {sorted(df['Perioden'].unique())}")
    df["year"] = df["Perioden"].str[:4]
    cols = [c for c in measures if c in df.columns]
    tab = df.groupby("year")[cols].count()
    tab.insert(0, "n_rows", df.groupby("year").size())
    print("\n  non-null observation counts by year:")
    print(tab.to_string())

    return {"income_justification": why, "income_missing": missing, "rows": len(rows)}


# ----------------------------------------------------------------------------
# TABLE 2 -- 84948NED
# ----------------------------------------------------------------------------


def do_84948NED() -> dict:
    table = "84948NED"
    out = os.path.join(RAW_DIR, "cbs_84948NED_hoofdverwarming.json")
    print("\n" + "=" * 100)
    print(f"TABLE 2  {table}  Woningen; hoofdverwarmingsinstallaties, regio 2017-2022")
    print("=" * 100)

    # discover entity sets -> dimension names
    sets = [x.get("name") for x in http_json(f"{BASE}/{table}?$format=json")["value"]]
    reserved = {"TableInfos", "UntypedDataSet", "TypedDataSet", "DataProperties", "CategoryGroups"}
    dims = [s for s in sets if s not in reserved]
    print(f"  entity sets: {sets}")
    print(f"  discovered dimensions: {dims}")

    props = data_properties(table)
    paths = group_paths(props)
    print_data_properties(table, props, paths)

    # print every category of every dimension (heating dimension in particular)
    heat_dim = next((d for d in dims if "verwarming" in d.lower()), None)
    categories = {}
    for d in dims:
        cats = http_json(odata_url(table, d))["value"]
        categories[d] = [{"Key": c.get("Key"), "Title": c.get("Title")} for c in cats]
        print(f"  dimension {d}: {len(cats)} categories")
        if d == heat_dim or d != "RegioS":
            for c in cats:
                print(f"      {str(c.get('Key')):<12} {c.get('Title')}")

    # CBS rejects any single TypedDataSet query whose result exceeds 10 000
    # records ("HTTP 500: The given query is not allowed on this table").
    # 342 gemeenten x 10 heating types x 6 years ~ 20 500 rows, so the download
    # is split one request per period; each period is ~3 400 rows.
    periods = [c["Key"] for c in categories.get("Perioden", [])]
    url = odata_url(
        table, "TypedDataSet",
        **{"$filter": "startswith(RegioS,'GM') and Perioden eq '<each period>'"},
    )
    if already_done(out):
        print(f"  [skip] {out} already exists and is non-empty")
        rows = load_json(out)
    else:
        rows = []
        for per in periods:
            purl = odata_url(
                table, "TypedDataSet",
                **{"$filter": f"startswith(RegioS,'GM') and Perioden eq '{per}'"},
            )
            print(f"  GET period {per}")
            chunk = fetch_all(purl)
            print(f"    {len(chunk)} rows")
            rows.extend(chunk)
        rows = sorted(
            rows,
            key=lambda r: (r.get("RegioS", ""), r.get("Perioden", ""),
                           r.get("TypeVerwarmingsinstallatie", "")),
        )
        write_json(out, rows)
        print(f"  wrote {len(rows)} rows -> {out}")

    record(table, table_title(table), url, out, len(rows),
           note="gemeente (GM*) only, all periods, all heating-installation types")

    df = pd.DataFrame(rows)
    print(f"\n  distinct GM regions: {df['RegioS'].nunique()}")
    print(f"  periods present: {sorted(df['Perioden'].unique())}")
    if "TypeVerwarmingsinstallatie" in df.columns:
        print("  rows per heating type:")
        print(df["TypeVerwarmingsinstallatie"].value_counts().sort_index().to_string())

    return {"categories": categories, "heating_dimension": heat_dim, "rows": len(rows)}


# ----------------------------------------------------------------------------
# TABLE 3 -- 86059NED / 85755NED
# ----------------------------------------------------------------------------


def do_gebieden(table: str, filename: str) -> dict:
    out = os.path.join(RAW_DIR, filename)
    print("\n" + "=" * 100)
    print(f"TABLE 3  {table}  Gebieden in Nederland")
    print("=" * 100)

    props = data_properties(table)
    paths = group_paths(props)
    print_data_properties(table, props, paths)

    keys = {p.get("Key") for p in props if p.get("Type") == "Topic"}
    want = [k for k in ("Code_1", "Naam_2") if k in keys]
    print(f"  Code_1/Naam_2 present: {want}")

    regios_url = odata_url(table, "RegioS")
    if already_done(out):
        print(f"  [skip] {out} already exists and is non-empty")
        payload = load_json(out)
        rows = payload.get("TypedDataSet", [])
        used_url = payload.get("typeddataset_url", regios_url)
    else:
        regios = fetch_all(regios_url)
        print(f"  RegioS dimension: {len(regios)} categories")

        if want:
            sel = ",".join(["RegioS"] + want)
            used_url = odata_url(table, "TypedDataSet", **{"$select": sel})
            try:
                print(f"  GET {used_url}")
                rows = fetch_all(used_url)
            except Exception as exc:
                print(f"  [warn] $select failed ({exc}); falling back to full TypedDataSet")
                used_url = odata_url(table, "TypedDataSet")
                rows = fetch_all(used_url)
        else:
            used_url = odata_url(table, "TypedDataSet")
            print(f"  Code_1/Naam_2 absent; GET full {used_url}")
            rows = fetch_all(used_url)

        rows = sorted(rows, key=lambda r: str(r.get("RegioS", "")))
        payload = {
            "table_id": table,
            "regios_url": regios_url,
            "typeddataset_url": used_url,
            "RegioS": sorted(regios, key=lambda c: str(c.get("Key", ""))),
            "TypedDataSet": rows,
        }
        write_json(out, payload)
        print(f"  wrote {len(rows)} TypedDataSet rows -> {out}")

    record(table, table_title(table), used_url, out, len(rows),
           note="dict payload: RegioS dimension list + TypedDataSet (Code_1, Naam_2); "
                "row_count counts TypedDataSet rows")
    return {"rows": len(rows)}


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------


def main() -> None:
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)
    print(f"UK36 NL CBS covariate fetch | SEED={SEED} | raw dir: {RAW_DIR}\n")

    r1 = do_70072ned()
    r2 = do_84948NED()
    do_gebieden("86059NED", "cbs_86059NED_gebieden_2025.json")
    do_gebieden("85755NED", "cbs_85755NED_gebieden_2024.json")

    inventory = {
        "script": os.path.abspath(__file__),
        "seed": SEED,
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "api": "CBS StatLine OData v3 (https://opendata.cbs.nl/ODataApi/odata)",
        "user_agent": USER_AGENT,
        "years_requested_70072ned": YEARS,
        "income_measure_selection_70072ned": r1["income_justification"],
        "income_roles_not_available_70072ned": r1["income_missing"],
        "heating_dimension_84948NED": r2["heating_dimension"],
        "dimension_categories_84948NED": r2["categories"],
        "files": INVENTORY,
    }
    write_json(INVENTORY_PATH, inventory)

    print("\n" + "=" * 100)
    print("INVENTORY")
    print("=" * 100)
    for f in INVENTORY:
        print(f"  {f['table_id']:<10} rows={f['row_count']:<8} sha256={f['sha256'][:16]}  {f['output_path']}")
    print(f"\nwrote inventory -> {INVENTORY_PATH}")
    print("DONE")


if __name__ == "__main__":
    main()
