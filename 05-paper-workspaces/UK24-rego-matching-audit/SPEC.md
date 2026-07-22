# UK-24. Green on Paper, Grey at Night: Temporal Matching and the Information Content of Britain's Renewable Electricity Claims

Candidate code E5 (NEXT-WAVE-ENERGY.md) - Pillar: energy retail and
greenwashing disclosure (P1-adjacent, the misreporting and divergence theme) -
Tier 2 - Identification risk: low (measurement) - Status: STAGE-0 BLOCKED
(G0 scaffold complete, G1 partially satisfied on one open compliance year) -
Added 2026-07-21.

Target ladder: Energy Policy, then Ecological Economics, then Energy Economics.
A Nature Energy analysis-format long shot exists if the headline distribution is
stark. A short single-year methodological note (the 2010-11 proof of concept, see
the Stage-0 verdict) is a possible letters-outlet fallback.

## The gap

Every Great Britain electricity supplier discloses an annual fuel mix (Fuel Mix
Disclosure, a DESNZ data table) and can label a tariff "100% renewable" by
redeeming annually matched Renewable Energy Guarantees of Origin (REGOs) that
cost pounds per customer. The temporal-matching critique, that annual
certificates hide the half-hourly gap between a green claim and the grey
consumption it is set against, has an accounting-principles literature and a
24/7 carbon-free-energy modelling literature, but no empirical supplier-level
audit of the GB market exists. Nobody has measured, supplier by supplier, how far
each "100% renewable" portfolio's generation profile actually sits from its
customers' consumption profile, half-hour by half-hour. The ingredients are
public: Ofgem's REGO and Renewable Electricity Register public reports identify
accredited stations and redemptions per supplier; station technology plus
BM-registered metered output (Elexon) or technology profiles (PV_Live, NESO wind)
give generation timing; settlement profile classes give demand timing. The
parsing and access friction of the Ofgem register is precisely the kind of moat
the programme exploits.

## Research questions

- RQ1: For each GB supplier's disclosed renewable portfolio, what is the
  half-hourly matching score (the fraction of claimed-green consumption actually
  coincident with the portfolio's generation), and how heterogeneous is it across
  suppliers making an identical "100%" claim?
- RQ2: How much of the market's claimed renewable supply relies on unbundled
  REGOs against own or contracted generation, and how has the mix shifted across
  2018 to 2026 as REGO prices moved from pence to pounds per certificate?
- RQ3: What would quarterly or hourly matching requirements (the direction of the
  EU and US debate) do to the distribution of claimable percentages: who survives
  an hourly standard and who does not?

## Lead datasets (verified 2026-07-21; see DATA-MANIFEST.md)

- Ofgem REGO redemption and Renewable Electricity Register public reports:
  accredited stations, REGO issuance by station, transfers and redemption by
  supplier per compliance period. One historic compliance year (2010-11) is on
  disk at full station-supplier-month granularity (24.3 million REGOs redeemed,
  23 suppliers, 1,050 stations). The current open path for the remaining years is
  the RER public reports, published twice weekly to a SharePoint, with access
  instructions issued on request by emailing renewable.enquiry@ofgem.gov.uk.
  Access friction is the moat and, for now, the blocker (see Stage-0 verdict).
- Fuel Mix Disclosure data tables: DESNZ, annual per-supplier disclosure
  (percentage renewable, nuclear, gas, coal, other, plus carbon and waste), a
  gov.uk collection. Open download; on disk for the 2023-24 and 2024-25 tables.
  This is the supplier claim side and is open for many years.
- Generation timing: Elexon B1610 per-BMU half-hourly metered output (open API,
  on disk for a sample settlement period) and the Elexon BM unit registry (3,035
  units, fuel type, capacity, lead party); PV_Live GSP0 national solar half-hourly
  series (Sheffield Solar, open) and NESO historic and embedded wind series (open,
  reusable from the UK-14 workspace) for technology profiles.
- OSUKED power-station dictionary: an open station-name to settlement-BMU
  crosswalk (277 major stations, 271 with a BMU id) that bridges named stations to
  metered feeds.

## Nearest neighbours and the delta

1. Scholta and Blaschke (2025), temporal matching as an accounting principle for
   green electricity claims: the accounting-principle argument, no GB
   supplier-level empirics.
2. Riepin and Brown and the 24/7 carbon-free-energy literature (2023 to 2025):
   system modelling of hourly-matching costs, prospective, not an audit.
3. GB grey, legal and consumer-group commentary on REGO greenwashing (Pinsent
   Masons, Good Energy, consumer analyses): assertion-level, no measurement.

Delta: the first empirical supplier-level temporal-matching audit of an entire
national retail market on open registry data, converting a rhetorical
greenwashing debate into a measured, ranked, reproducible statistic. It coheres
with the programme's misreporting and divergence pillar (the disclosed against
independent theme, in an energy-retail key). Full G3 nearest-neighbour searches
remain mandatory before the manuscript claims novelty.

## Method sketch (measurement-first)

Build the supplier to station REGO redemption map per compliance year (the
station is the accreditation number, which additionally encodes technology and
region in its code letters, so a technology and country tag is available even
before the accredited-station register is joined). Assign each station a
half-hourly generation profile: metered where BM-registered (B1610), technology
profile scaled elsewhere (PV_Live for solar, NESO regional wind for wind, a flat
baseload for landfill gas and sewage gas), with the approximation error bounded
explicitly on the metered subset and reported as a stated contribution. Construct
supplier demand profiles from settlement profile classes and disclosed volumes.
Compute matching scores under annual, quarterly and hourly standards. Rank, bound
and publish the artefact (a supplier-year matching-score table plus an open
pipeline). No behavioural or causal claim: the paper measures the information
content of a disclosure regime.

## Guardrails (programme rules, all inherited)

- Public data only; direct open downloads; no account, no login, no bypass of any
  wall or CAPTCHA. The Ofgem RER SharePoint access is a documented user-side step
  (an email to Ofgem), not something this pipeline will circumvent.
- Measurement-first framing; the matching-score artefact is the product; no causal
  or behavioural claim anywhere.
- Measurement-uncertainty reporting is a first-class contribution: the embedded
  technology-profile approximation is bounded on the metered subset, and every
  matching score is carried with the approximation band, never as a point alone.
  On the 2010-11 population, 68.9 per cent of redemption rows are embedded-typical
  technologies (landfill gas, sewage gas, small hydro, solar, biogas), so the
  approximation applies to the majority of stations and its bound is load-bearing.
- MDE for every null: if suppliers making identical claims cannot be separated at
  the achievable profile resolution, the smallest matching-score gap the design
  could detect is stated.
- Class-conditional discipline on the thin tail: unbundled-only suppliers and
  small suppliers are the rare, high-interest classes; all distributional results
  are carried with per-class counts visible, never rates alone.
- Vintage discipline: register snapshots are dated; the compliance-year definition
  (April to March) is fixed; every number from a deterministic, seeded Python
  pipeline in the shared venv; RESULTS.md the single source of truth; independent
  QA before any manuscript number.
- House style: 0 em dashes, British spelling, no bold or italic emphasis, .docx
  via the shared converter, verified references, three-referee red team before
  submission.

## Stage gates

- G0 scaffold: this file, workspace tree, novelty framing. DONE 2026-07-21.
- G1 data-real: lead datasets on disk, loadable, manifest written, join and
  approximation feasibility measured. PARTIAL: one open compliance year (2010-11)
  fully on disk and characterised; generation-timing infrastructure present;
  REMAINING and BLOCKING is the >=5-year station-level redemption map plus the
  accredited-station register, both behind the Ofgem RER user-side gate.
- G2 results-real: pipeline plus QA audit; the abstract-carrying statistic (the
  cross-supplier spread in half-hourly matching scores among identical "100%"
  claimants) named and attacked first: profile-approximation error, unbundled
  against contracted attribution, compliance-year edge effects, supplier demand
  profile-class assumptions.
- G3 draft: full nearest-neighbour search rerun; references verified.
- G4 manuscript .docx via the shared converter.
- G5 three-referee red team, revisions, submission pack.

## Stage-0 verdict

BLOCKED (2026-07-21). The design provably exists in the data for one open
compliance year: 23 suppliers, 1,050 stations, monthly resolution, 24.3 million
REGOs redeemed, with technology and region assignable straight from the
accreditation code, and all generation-timing infrastructure (Elexon B1610, BM
unit registry, OSUKED bridge, PV_Live) present and loadable. A single-year,
technology-profile-resolution matching audit is therefore executable now on fully
open on-disk data as a thin proof of concept. The paper as specified is BLOCKED:
check (i) requires at least five compliance years and RQ2 needs the recent 2018 to
2026 price-era years, of which only one (and a 2010-11 one at that) is open on
disk; and the accredited-station register that check (ii) needs to pin the metered
subset by name and capacity sits behind the same gate. The named user-side unblock
is an email to renewable.enquiry@ofgem.gov.uk for RER public-report SharePoint
access, from which the station-level issuance and redemption reports and the
accredited-station register for recent compliance years are obtainable; the open
fallback to test is Wayback Machine reconstruction of the decommissioned
renewablesandchp.ofgem.gov.uk public reports. See STAGE0.md and results/stage0.json.
