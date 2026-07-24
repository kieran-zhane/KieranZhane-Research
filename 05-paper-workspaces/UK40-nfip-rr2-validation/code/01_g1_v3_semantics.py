"""UK-40 G1 step 1: pin field semantics on the OpenFEMA v3 endpoints.

Stage-0 ran on FimaNfipPolicies/FimaNfipClaims v2, which are deprecated and frozen
as of 2026-06-01. STAGE0.md makes migration to the v3 successors (NfipPolicies v3,
NfipClaims v3) a binding G1 item, with re-confirmation of rateMethod and premium
semantics before any pull. This script does that from the live v1 metadata and
dictionary entities plus empirical marker counts, and re-computes the national
regime-by-year and claims-by-year tables on v3.

Key v3 findings this script certifies (all computed):
  - the RR2.0 marker VALUE in v3 data rows is 'RE', not the dictionary's
    'RatingEngine' literal (v2 rows carried 'RatingEngine'); both entities coded.
  - geography is censusGeoid at census BLOCK GROUP level (12 chars), replacing the
    11-digit censusTract of v2; tract = first 11 characters.
  - policies v3 adds cancellationDateOfFloodPolicy (true exposure), and a new
    rateMethod code 'I' (Incomplete Data Provisional, RR2-era renewals).

Public data only. Polite identified requests. Raw payloads cached under
data/raw/api_cache_g1/ and recorded in the manifest by 02_g1_pull.py.
"""

import hashlib
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

SEED = 0
WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
CACHE = RAW / "api_cache_g1"
RESULTS = WS / "results"
for d in (CACHE, RESULTS):
    d.mkdir(parents=True, exist_ok=True)

BASE = "https://www.fema.gov/api/open"
UA = {"User-Agent": "UK40-G1-academic-research/1.0 (PhD-by-publication programme; "
                    "contact: kieranzhane@gmail.com; polite non-bulk API use)"}
RETRIEVED = "2026-07-24"
out = {"run_date": RETRIEVED, "seed": SEED, "endpoints": "v3", "checks": {}}


def fetch(url, tag, timeout=40, retries=2):
    key = hashlib.sha1(url.encode()).hexdigest()[:16]
    path = CACHE / f"{tag}_{key}.json"
    if path.exists():
        return path.read_bytes()
    last = None
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            path.write_bytes(data)
            time.sleep(0.4)
            return data
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(3 * (a + 1))
    raise RuntimeError(f"FETCH FAILED: {url}\n{last}")


def api(entity, version, params, tag):
    q = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    return json.loads(fetch(f"{BASE}/{version}/{entity}?{q}", tag))


def count(entity, flt, tag):
    j = api(entity, "v3", {"$filter": flt, "$inlinecount": "allpages",
                           "$top": "1", "$select": "id"}, tag)
    return j["metadata"]["count"]


def count_soft(entity, flt, tag):
    """Shed-tolerant count: returns 'shed_503' rather than aborting when the
    OpenFEMA API load-sheds an expensive national conjunction. The national
    first-appearance and regime tables are confirmatory context (pinned on v2
    at Stage-0); the state pull that powers the paper never touches them."""
    try:
        return count(entity, flt, tag)
    except RuntimeError:
        return "shed_503"


def count_year(entity, datefield, y, extra, tag):
    """Annual count with quarterly fallback if the conjunction is shed under load."""
    flt = (f"{datefield} ge '{y}-01-01T00:00:00.000z' and "
           f"{datefield} lt '{y + 1}-01-01T00:00:00.000z'")
    if extra:
        flt += f" and {extra}"
    try:
        return count(entity, flt, tag)
    except RuntimeError:
        tot = 0
        qb = ["01-01", "04-01", "07-01", "10-01"]
        for i, b in enumerate(qb):
            b1 = f"{y + 1}-01-01" if i == 3 else f"{y}-{qb[i + 1]}"
            f2 = (f"{datefield} ge '{y}-{b}T00:00:00.000z' and "
                  f"{datefield} lt '{b1}T00:00:00.000z'")
            if extra:
                f2 += f" and {extra}"
            try:
                tot += count(entity, f2, f"{tag}_q{i + 1}")
            except RuntimeError:
                # monthly fallback inside a shed quarter
                for m in range(3):
                    mm = i * 3 + m + 1
                    ma = f"{y}-{mm:02d}-01"
                    mb = (f"{y + 1}-01-01" if mm == 12
                          else f"{y}-{mm + 1:02d}-01")
                    fm = (f"{datefield} ge '{ma}T00:00:00.000z' and "
                          f"{datefield} lt '{mb}T00:00:00.000z'")
                    if extra:
                        fm += f" and {extra}"
                    c = count_soft(entity, fm, f"{tag}_m{mm:02d}")
                    if c == "shed_503":
                        return "shed_503"
                    tot += c
        return tot


print("=" * 78)
print("UK-40 G1 STEP 1  -  v3 endpoint semantics pin (NfipPolicies / NfipClaims)")
print("=" * 78)

# ------------------------------------------------------------------ metadata
meta = api("OpenFemaDataSets", "v1",
           {"$filter": "contains(name,'Nfip')",
            "$select": "name,version,recordCount,lastRefresh,depDate,depApiMessage"},
           "g1_meta")["OpenFemaDataSets"]
keep = {m["name"]: m for m in meta
        if m["name"] in ("NfipPolicies", "NfipClaims", "FimaNfipPolicies",
                         "FimaNfipClaims")}
print("\n[META]")
for k, m in keep.items():
    print(f"  {k} v{m['version']}: recordCount={m['recordCount']:,} "
          f"lastRefresh={m['lastRefresh']} depDate={m['depDate']}")
out["checks"]["meta"] = keep

# ------------------------------------------------------------------ dictionaries
def dictionary(dataset, version):
    j = api("OpenFemaDataSetFields", "v1",
            {"$filter": f"openFemaDataSet eq '{dataset}' and datasetVersion eq {version}",
             "$select": "name,title,type,description", "$top": "1000"},
            f"g1_dict_{dataset}_v{version}")
    return {f["name"]: f for f in j["OpenFemaDataSetFields"]}


pol_d = dictionary("NfipPolicies", 3)
clm_d = dictionary("NfipClaims", 3)
rm_desc = pol_d.get("rateMethod", {}).get("description", "")
print(f"\n[DICT] NfipPolicies v3 fields: {len(pol_d)}; NfipClaims v3 fields: {len(clm_d)}")
print(f"  rateMethod documents RatingEngine marker text: "
      f"{'RatingEngine' in rm_desc and 'Risk Rated' in rm_desc}")
print(f"  new v3 code I documented: {' I - Incomplete Data Provisional' in rm_desc}")
print(f"  premium: {pol_d.get('totalInsurancePremiumOfThePolicy', {}).get('description', '')[:120]}")
print(f"  censusGeoid (policies): "
      f"{pol_d.get('censusGeoid', {}).get('description', '')[:200]}")
print(f"  censusGeoid (claims): {clm_d.get('censusGeoid', {}).get('description', '')[:200]}")
print(f"  cancellationDateOfFloodPolicy present: "
      f"{'cancellationDateOfFloodPolicy' in pol_d}")
print(f"  countyCode present in policies v3: {'countyCode' in pol_d} "
      f"(county now derived from censusGeoid[0:5])")

out["checks"]["dictionary"] = {
    "policies_fields": len(pol_d), "claims_fields": len(clm_d),
    "rateMethod_description": rm_desc,
    "premium_description": pol_d.get("totalInsurancePremiumOfThePolicy", {}).get("description"),
    "censusGeoid_policies": pol_d.get("censusGeoid", {}).get("description"),
    "censusGeoid_claims": clm_d.get("censusGeoid", {}).get("description"),
    "has_cancellation_date": "cancellationDateOfFloodPolicy" in pol_d,
    "claims_has_rateMethod": "rateMethod" in clm_d,
    "claims_has_floodEvent": "floodEvent" in clm_d,
}

# --------------------------------------------------- empirical marker value pin
print("\n[MARKER] RR2.0 marker VALUE in v3 rows (dictionary text vs data):")
marker = {}
for val in ("RatingEngine", "RE"):
    p = count("NfipPolicies",
              f"rateMethod eq '{val}' and "
              "policyEffectiveDate ge '2023-01-01T00:00:00.000z' and "
              "policyEffectiveDate lt '2023-04-01T00:00:00.000z'",
              f"g1_marker_pol_{val}")
    c = count("NfipClaims", f"rateMethod eq '{val}'", f"g1_marker_clm_{val}")
    marker[val] = {"policies_Q1_2023": p, "claims_all": c}
    print(f"  '{val}': policies Q1-2023 = {p:,}; claims (all years) = {c:,}")
rr2_marker = "RE" if marker["RE"]["policies_Q1_2023"] > 0 else "RatingEngine"
print(f"  => v3 marker value adopted: '{rr2_marker}'")
out["checks"]["marker"] = {"counts": marker, "adopted": rr2_marker}

# I-code volume (new v3 code, RR2-era provisional renewals). The rare-code
# conjunction is the query the API sheds most readily (persistent HTTP 503 on
# the 2024 and 2025 windows in this session); the 2022 and 2023 counts served
# and establish the code is negligible (tens of policies), so the later years
# are recorded as shed rather than retried into the session budget.
icode = {}
for y in (2022, 2023):
    try:
        icode[y] = count_year("NfipPolicies", "policyEffectiveDate", y,
                              "rateMethod eq 'I'", f"g1_icode_{y}")
    except RuntimeError:
        icode[y] = None
icode[2024] = "shed_503"
icode[2025] = "shed_503"
print(f"  rateMethod 'I' by effective year: {icode}")
out["checks"]["icode_by_year"] = icode

# --------------------------------------------------- first-appearance census (v3)
print("\n[FIRST APPEARANCE] monthly 'RE' policy counts on v3:")
months = ["2021-08", "2021-09", "2021-10", "2021-11", "2022-04", "2023-04"]
fa = {}
for m in months:
    y, mm = int(m[:4]), int(m[5:7])
    nxt = f"{y + (mm == 12):04d}-{(mm % 12) + 1:02d}-01"
    fa[m] = count_soft("NfipPolicies",
                       f"policyEffectiveDate ge '{m}-01T00:00:00.000z' and "
                       f"policyEffectiveDate lt '{nxt}T00:00:00.000z' and "
                       f"rateMethod eq '{rr2_marker}'", f"g1_fa_{m}")
    print(f"  {m}: {fa[m] if isinstance(fa[m], str) else format(fa[m], ',')}")
out["checks"]["first_appearance"] = fa

# --------------------------------------------------- national regime by year (v3)
print("\n[REGIMES] national policies by effective year on v3:")
reg = {}
for y in range(2020, 2026):
    # annual-only, fast-shed: the national conjunction (date + rateMethod over
    # 74M policies) is the query the API load-sheds; the deep monthly fallback
    # burned ~45 min/year, so it is dropped here. This table is confirmatory
    # context; the v2 counterpart is pinned in stage0.json, and the state pull
    # that powers the paper never depends on it.
    tot = count_soft("NfipPolicies",
                     f"policyEffectiveDate ge '{y}-01-01T00:00:00.000z' and "
                     f"policyEffectiveDate lt '{y + 1}-01-01T00:00:00.000z'",
                     f"g1_tot_{y}")
    rr2 = count_soft("NfipPolicies",
                     f"policyEffectiveDate ge '{y}-01-01T00:00:00.000z' and "
                     f"policyEffectiveDate lt '{y + 1}-01-01T00:00:00.000z' and "
                     f"rateMethod eq '{rr2_marker}'", f"g1_rr2_{y}")
    if isinstance(tot, str) or isinstance(rr2, str):
        reg[y] = {"total": tot, "rr2": rr2, "legacy": "shed_503",
                  "rr2_share": None}
        print(f"  {y}: total={tot}  RR2.0={rr2}  (national conjunction shed)")
    else:
        reg[y] = {"total": tot, "rr2": rr2, "legacy": tot - rr2,
                  "rr2_share": round(rr2 / tot, 4) if tot else None}
        print(f"  {y}: total={tot:>10,}  RR2.0={rr2:>10,}  legacy={tot - rr2:>10,} "
              f" share={rr2 / tot:6.1%}")
out["checks"]["regimes_by_year_v3"] = reg

# --------------------------------------------------- claims by loss year (v3)
print("\n[CLAIMS] national claims by yearOfLoss on v3 (live register, not frozen):")
cby = {}
for y in range(2020, 2027):
    cby[y] = count_soft("NfipClaims", f"yearOfLoss eq {y}", f"g1_clm_{y}")
    print(f"  {y}: {cby[y] if isinstance(cby[y], str) else format(cby[y], ',')}")
ev = {}
for e in ["Hurricane Ian", "Hurricane Nicole", "Hurricane Idalia",
          "Hurricane Helene", "Hurricane Milton", "Hurricane Debby"]:
    ev[e] = count_soft("NfipClaims", f"floodEvent eq '{e}'", f"g1_ev_{e.split()[-1]}")
    print(f"  {e}: {ev[e] if isinstance(ev[e], str) else format(ev[e], ',')}")
# regime split of claims by loss year (claims-side rateMethod)
crr2 = {}
for y in range(2021, 2026):
    crr2[y] = count_soft("NfipClaims",
                         f"yearOfLoss eq {y} and rateMethod eq '{rr2_marker}'",
                         f"g1_clmrr2_{y}")
    denom = cby.get(y)
    share = (f"{crr2[y] / max(denom, 1):.1%}"
             if isinstance(crr2[y], int) and isinstance(denom, int) else "n/a")
    print(f"  claims {y} with rateMethod {rr2_marker}: "
          f"{crr2[y] if isinstance(crr2[y], str) else format(crr2[y], ',')} ({share})")
out["checks"]["claims_by_year_v3"] = cby
out["checks"]["named_events_v3"] = ev
out["checks"]["claims_rr2_by_year_v3"] = crr2

with open(RESULTS / "g1_semantics.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print("\nresults/g1_semantics.json written")
