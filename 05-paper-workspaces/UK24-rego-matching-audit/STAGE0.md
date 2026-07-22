# UK-24 (E5) Stage-0 report: REGO temporal-matching audit

Run 2026-07-21 by code/00_stage0.py against the real files in data/raw/. Every
number below is printed by that script and mirrored in results/stage0.json. No
network, public data only, shared venv.

## Verdict: BLOCKED

The design provably exists in the data for one open compliance year, and every
piece of the generation-timing machinery is present and loadable, so this is not a
FAIL. It is BLOCKED because the paper as specified needs at least five compliance
years of station-level redemption (and the accredited-station register), and those
sit behind a user-side Ofgem gate. One open year is on disk, and it is a 2010-11
year, not one of the recent price-era years RQ2 turns on. A thin single-year proof
of concept is executable now; the specified multi-year audit is not.

## Check (i): redemption-by-supplier granularity and multi-year open coverage

Source on disk: rego_fmd_2010-2011.xlsx, sheet "MWh Supplier REGOs" (the 2010-11
Fuel Mix Disclosure REGO redemption report).

- Suppliers (disclosing accounts): 23
- Distinct generating stations (accreditation numbers): 1,050
- Station-supplier-month rows: 5,626
- Total REGOs redeemed (1 certificate = 1 MWh): 24,346,520
- Temporal resolution: monthly, all 12 months April 2010 to March 2011 present
- Technology mix from the accreditation code: landfill gas 2,225, wind 1,479,
  hydro 1,178, biomass 271, sewage gas 215, offshore/marine wind 88, other 86,
  solar 49, biogas 25, plus small tails
- Region mix from the accreditation code: England 3,399, Scotland 1,680, Wales
  511, Northern Ireland 35

This is exactly the granularity RQ1 needs: supplier to station to month to MWh,
with a technology and country tag readable straight off the accreditation number
without any further join. On this axis the check PASSES.

The blocking sub-part is coverage. Compliance years of this station-level
redemption map on disk (open): 1. The paper needs at least five, and RQ2 needs the
recent 2018 to 2026 years. The current open path to the other years is the Ofgem
Renewable Electricity Register public reports, uploaded twice weekly (Tuesday and
Friday) to a SharePoint, with access instructions issued on request by emailing
renewable.enquiry@ofgem.gov.uk. That is a user-side step. The historic
renewablesandchp.ofgem.gov.uk public-report site is decommissioned (its TLS
certificate now resolves to an azureedge.net CDN wildcard, not the host), so the
old direct downloads are gone; Wayback Machine reconstruction is the open fallback
and is unverified.

## Check (ii): station REGO issuance joinable to BMU identifiers

- Elexon BM units total: 3,035; generation units (capacity greater than zero):
  1,652
- Metered generation fuel mix (top): wind 228, other 69, CCGT 60, hydro (NPSHYD)
  22, OCGT 20, pumped storage 16, biomass 13, nuclear 12, coal 6, plus
  interconnectors
- REGO-eligible metered BM units (wind, biomass, hydro): 263
- OSUKED station dictionary: 277 stations, 271 with a settlement BMU id, a ready
  station-name to BMU bridge (biased to large stations)

Two findings. First, technology and region are assignable to every REGO station
now, from the accreditation code, so profile-based generation timing does not need
the station register. Second, the redemption rows carry the accreditation number
and its code, not the station name or capacity, so pinning which specific stations
are BM-registered (the metered subset, where B1610 replaces a profile) needs the
REGO accredited-station register that maps accreditation number to name, capacity
and technology. That register is in the same gated RER public reports. This check
is therefore PARTIAL: the profile route is open now, the metered-refinement route
is gated.

## Check (iii): ingredients to bound the embedded-profile approximation

- B1610 half-hourly metered generation, sample settlement period 2026-06-15 SP20:
  9,110 BM units returned, 725 generating, 14,138 MWh in the period. Half-hourly
  metered truth per BM unit is confirmed present.
- PV_Live GSP0 national solar half-hourly series: 49 half-hourly points across a
  day, peak 11,473 MW. An embedded-solar profile source is confirmed present.
- Share of 2010-11 redemption rows on embedded-typical technologies (landfill gas,
  sewage gas, small hydro, solar, biogas and similar): 68.9 per cent.

The ingredients to bound the approximation (metered half-hourly truth against a
technology profile) are present, so this check PASSES on ingredients. The bounding
itself is a build-time computation, not a Stage-0 decision. The 68.9 per cent
figure is the reason the bound matters: the technology-profile approximation
applies to the majority of REGO stations, so it is a central measurement, not a
footnote.

## What would move this to PASS

Obtain at least five compliance years (ideally 2018-19 through 2024-25) of the
station-level REGO redemption-by-supplier report and the accredited-station
register, via the named user-side unblock (email renewable.enquiry@ofgem.gov.uk
for RER SharePoint access instructions), or verify and harvest a Wayback
reconstruction of the old renewablesandchp.ofgem.gov.uk public reports. With those
in hand, checks (i) and (ii) both clear and the full multi-year, cross-price-era
audit becomes buildable; check (iii) is already satisfied.

## Tooling note

The shared venv has no PDF library (pypdf and PyPDF2 both absent) and installing is
disallowed under the shared-venv rule. The DESNZ FMD data-table PDFs (fmd_2024.pdf,
fmd_2025.pdf) and the Ofgem cover letters were not machine-parsed at Stage 0; the
FMD per-supplier percentages are the claim side and are needed only at build time,
where the gov.uk FMD collection provides them openly. No Stage-0 check depends on
PDF text.
