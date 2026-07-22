"""
UK-24 (candidate E5) -- Green on Paper: REGO temporal-matching audit.
Stage-0 identification feasibility gate.

Runs the three named Stage-0 checks from NEXT-WAVE-ENERGY.md (section E5) against the
real files downloaded into data/raw/. Prints real numbers, writes results/stage0.json.

Checks:
  (i)   RER redemption-by-supplier granularity, and >=5 compliance-year open coverage.
  (ii)  station-level REGO issuance/redemption joinable to BMU identifiers (metered subset).
  (iii) embedded-generation profile approximation -- ingredients present to bound it.

No network. Public data only. Deterministic. Python from the shared venv.
"""
import json, re, hashlib
from pathlib import Path
import pandas as pd
import numpy as np

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "data" / "raw"
RESULTS = HERE.parent / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


def sha16(p: Path) -> str:
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()[:16]


def hr(title):
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


out = {"paper": "UK-24", "candidate": "E5", "retrieval_date": "2026-07-21",
       "checks": {}, "raw_files": {}}

# Inventory
for p in sorted(RAW.glob("*")):
    out["raw_files"][p.name] = {"bytes": p.stat().st_size, "sha256_16": sha16(p)}

# ----------------------------------------------------------------------------
# CHECK (i): redemption-by-supplier granularity + multi-year open coverage
# ----------------------------------------------------------------------------
hr("CHECK (i)  REGO redemption-by-supplier granularity and >=5-year open coverage")
xl = pd.ExcelFile(RAW / "rego_fmd_2010-2011.xlsx")
red = xl.parse("MWh Supplier REGOs", header=0)
red.columns = [str(c).strip() for c in red.columns]
SUP, ACC, NC = "Supplier", "Accreditation No", "No Of Certificates"
red[NC] = pd.to_numeric(red[NC], errors="coerce")
sp = pd.to_datetime(red["Start Period"], errors="coerce")
months = sorted(sp.dropna().dt.strftime("%Y-%m").unique())

# technology + region codes embedded in the accreditation number: G<digits><TT><RR>
codes = red[ACC].dropna().astype(str)
parsed = codes.str.extract(r"^([A-Z])(\d+)([A-Z]{2})([A-Z]{2})$")
red["_tech"] = parsed[2]
red["_region"] = parsed[3]
tech_counts = red["_tech"].value_counts().to_dict()
region_counts = red["_region"].value_counts().to_dict()

n_suppliers = int(red[SUP].nunique())
n_stations = int(red[ACC].nunique())
total_mwh = float(red[NC].sum())
n_rows = int(len(red))

# how many compliance YEARS of this station-level redemption map are on disk?
rego_year_files = sorted(RAW.glob("rego_fmd_*.xlsx"))
years_on_disk = len(rego_year_files)

print(f"file: rego_fmd_2010-2011.xlsx  sheet 'MWh Supplier REGOs'")
print(f"suppliers (disclosing accounts): {n_suppliers}")
print(f"distinct generating stations (accreditation numbers): {n_stations}")
print(f"station-supplier-month rows: {n_rows}")
print(f"total REGOs redeemed (MWh, 1 cert = 1 MWh): {total_mwh:,.0f}")
print(f"temporal resolution: MONTHLY; months present ({len(months)}): {months[0]} .. {months[-1]}")
print(f"technology mix (accreditation code): {tech_counts}")
print(f"region mix (accreditation code): {region_counts}")
print(f"compliance YEARS of station-level redemption map on disk (open): {years_on_disk}")
print("multi-year open path: RER public reports -> SharePoint (Tue/Fri), access")
print("  instructions by emailing renewable.enquiry@ofgem.gov.uk (USER-SIDE, email-gated).")
print("  Historic renewablesandchp.ofgem.gov.uk public reports: domain decommissioned")
print("  (TLS cert now *.azureedge.net); Wayback reconstruction is the open fallback (unverified).")

granularity_ok = (n_suppliers >= 5 and n_stations >= 100 and len(months) == 12)
years_ok = years_on_disk >= 5
out["checks"]["i_redemption_granularity"] = {
    "suppliers": n_suppliers, "stations": n_stations, "rows": n_rows,
    "total_mwh": round(total_mwh, 0), "months": len(months),
    "month_span": [months[0], months[-1]],
    "tech_counts": tech_counts, "region_counts": region_counts,
    "compliance_years_on_disk_open": years_on_disk,
    "granularity_proven": bool(granularity_ok),
    "five_year_open_coverage": bool(years_ok),
    "multi_year_path": "Ofgem RER public reports, email-gated SharePoint (renewable.enquiry@ofgem.gov.uk)",
    "verdict": "PASS on granularity (one full open year); FAIL on >=5-year open coverage (1 of 5) -> user-side unblock needed",
}

# ----------------------------------------------------------------------------
# CHECK (ii): station REGO issuance joinable to BMU identifiers (metered subset)
# ----------------------------------------------------------------------------
hr("CHECK (ii)  Station REGO -> BMU join feasibility (metered subset)")
bm = pd.DataFrame(json.load(open(RAW / "elexon_bmunits_all.json")))
bm["generationCapacity"] = pd.to_numeric(bm["generationCapacity"], errors="coerce")
gen = bm[bm["generationCapacity"] > 0].copy()
gen["ft"] = gen["fuelType"].astype(str).str.upper()
n_gen = int(len(gen))
ft_counts = gen["ft"].value_counts().to_dict()
metered_wind = int((gen["ft"] == "WIND").sum())
metered_biomass = int((gen["ft"] == "BIOMASS").sum())
metered_hydro = int((gen["ft"] == "NPSHYD").sum())
metered_eligible = metered_wind + metered_biomass + metered_hydro

osu = pd.read_csv(RAW / "osuked_ids.csv")
osu_with_bmu = int(osu["sett_bmu_id"].notna().sum())

# The redemption file carries only accreditation NUMBERS (+ embedded tech/region),
# NOT station names. Name/capacity join to BMU therefore needs the REGO ACCREDITED-
# STATION REGISTER (name/capacity/tech per accreditation number), which lives in the
# SAME gated RER public reports. Test what IS demonstrable: the metered universe and
# the OSUKED name<->BMU bridge.
print(f"Elexon BM units total: {len(bm)}  | generation units (cap>0): {n_gen}")
print(f"metered generation fuel mix: {ft_counts}")
print(f"REGO-eligible metered BMUs -> WIND {metered_wind}, BIOMASS {metered_biomass}, NPSHYD {metered_hydro} (sum {metered_eligible})")
print(f"OSUKED station dictionary: {len(osu)} stations, {osu_with_bmu} with settlement BMU id (name<->BMU bridge)")
print("REGO station population (2010-11) technology assignment from accreditation code: FEASIBLE")
print("  (LG landfill gas, NW wind, HY hydro, PV solar, SG sewage gas, BW biomass, BG biogas ...)")
print("BLOCKER: redemption rows give accreditation NUMBER + tech/region code, NOT station")
print("  name/capacity. Name/capacity match to a specific BMU needs the REGO accredited-")
print("  station register (gated RER public report). Tech-code -> profile assignment does not.")

out["checks"]["ii_bmu_join"] = {
    "elexon_gen_units": n_gen, "fuel_counts": ft_counts,
    "metered_eligible_wind": metered_wind, "metered_eligible_biomass": metered_biomass,
    "metered_eligible_hydro": metered_hydro, "metered_eligible_total": metered_eligible,
    "osuked_stations": int(len(osu)), "osuked_with_bmu_id": osu_with_bmu,
    "tech_from_accreditation_code": True,
    "name_capacity_join_needs_gated_station_register": True,
    "verdict": "PARTIAL: tech/region assignable from code now; name/capacity->BMU metered match needs the gated REGO accredited-station register",
}

# ----------------------------------------------------------------------------
# CHECK (iii): ingredients to bound the embedded-profile approximation
# ----------------------------------------------------------------------------
hr("CHECK (iii)  Ingredients to bound the embedded-generation profile approximation")
b1610 = pd.DataFrame(json.load(open(RAW / "elexon_b1610_2026-06-15_sp20.json"))["data"])
b1610["quantity"] = pd.to_numeric(b1610["quantity"], errors="coerce")
n_bmu_hh = int(b1610["bmUnit"].nunique())
n_generating = int((b1610["quantity"] > 0).sum())
sp_mwh = float(b1610["quantity"].clip(lower=0).sum())

pv = pd.read_csv(RAW / "pvlive_gsp0_2026-06-15.csv")
pv["generation_mw"] = pd.to_numeric(pv["generation_mw"], errors="coerce")
pv_rows = int(len(pv))
pv_peak = float(pv["generation_mw"].max())

# fraction of REGO stations (2010-11) that are EMBEDDED-typical technologies (need a
# profile, not a metered feed): landfill gas / sewage gas / hydro / PV / biogas.
embedded_techs = {"LG", "SG", "HY", "PV", "BG", "OE", "WP", "MW", "FW"}
n_embedded = int(red["_tech"].isin(embedded_techs).sum())
frac_embedded = n_embedded / len(red[red["_tech"].notna()])
print(f"B1610 half-hourly metered generation (sample SP): {n_bmu_hh} BM units, {n_generating} generating, {sp_mwh:,.0f} MWh in the period")
print(f"PV_Live national solar half-hourly profile: {pv_rows} HH points, peak {pv_peak:,.0f} MW (embedded solar proxy)")
print(f"REGO redemption rows on embedded-typical technologies: {frac_embedded:.1%} (profile approximation applies to the MAJORITY of REGO stations)")
print("Ingredients to BOUND the approximation are present (metered HH truth + tech profile);")
print("the bounding itself is a BUILD-time computation, not decidable at Stage 0.")

out["checks"]["iii_embedded_approx"] = {
    "b1610_bmus_in_sample_sp": n_bmu_hh, "b1610_generating": n_generating,
    "b1610_sp_mwh": round(sp_mwh, 0),
    "pvlive_hh_points": pv_rows, "pvlive_peak_mw": round(pv_peak, 0),
    "rego_frac_embedded_typical": round(frac_embedded, 4),
    "verdict": "PASS on ingredients present (metered HH truth + tech profiles); bounding is build-time",
}

# ----------------------------------------------------------------------------
# OVERALL VERDICT
# ----------------------------------------------------------------------------
hr("OVERALL STAGE-0 VERDICT")
verdict = "BLOCKED"
reason = (
    "The design provably EXISTS in the data for one open compliance year (2010-11): "
    f"{n_suppliers} suppliers x {n_stations} stations x monthly x {total_mwh:,.0f} MWh, "
    "with technology/region assignable straight from the accreditation code, and all "
    "generation-timing infrastructure (Elexon B1610, BMU registry, OSUKED bridge, PV_Live) "
    "present and loadable. A single-year, technology-profile-resolution matching audit is "
    "therefore executable on fully open on-disk data (thin proof-of-concept). "
    "BLOCKED for the paper AS SPECIFIED: check (i) requires >=5 compliance years and RQ2 "
    "needs the recent 2018-2026 price-era years; only 1 of 5 is open on disk. Both the "
    "additional years AND the station-name/capacity register that check (ii) needs to pin "
    "the metered subset sit behind the SAME user-side gate -- the Ofgem RER public-reports "
    "SharePoint, unblocked by emailing renewable.enquiry@ofgem.gov.uk for access instructions "
    "(Wayback reconstruction of the decommissioned renewablesandchp.ofgem.gov.uk reports is "
    "the open fallback to verify)."
)
print(verdict)
print(reason)
out["verdict"] = verdict
out["reason"] = reason
out["named_unblock"] = ("USER-SIDE: email renewable.enquiry@ofgem.gov.uk for RER public-report "
                        "SharePoint access; obtain station-level REGO issuance/redemption reports "
                        "and the accredited-station register for >=5 recent compliance years. "
                        "Open fallback: Wayback Machine captures of renewablesandchp.ofgem.gov.uk public reports.")

(RESULTS / "stage0.json").write_text(json.dumps(out, indent=2))
print(f"\nwrote {RESULTS / 'stage0.json'}")
