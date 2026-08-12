> WITHDRAWN CLAIM QUOTED AS THE CLAIM UNDER TEST. The string below is the claim this code tests and refutes. It is not asserted here. See attacks/WITHDRAWN.txt.

# UK-15 (candidate E6) - Stage-0 identification gate

Run 2026-07-20 by code/00_stage0.py against the real files (no samples, no
simulation). Full numbers in results/stage0.json; intermediates in
data/processed/hp_la_month.csv and data/processed/ew_year_stats.csv; run log in
results/stage0_run.log.

## Verdict: PASS

The design exists in the data. All three named checks pass, and the two
structural additions (prior-certificate observability, LA join-key match) pass
with room to spare. Two scope notes are recorded below; neither blocks the build.

## Check (i): detector vs BUS local-authority totals

Detector: mainheat_description contains "heat pump" (or Welsh "pwmp gwres"),
new-dwelling lodgements excluded via transaction_type, BUS era = lodgement date
2022-05-23 to 2026-03-31 (matching the Q1.2 table cutoff).

- Published grain note: BUS statistics publish no LA x month table. The finest
  grains are LA cumulative (Q1.2, to March 2026), LA x financial year (A1.7) and
  national monthly (M1.1). Validation therefore ran on LA cumulative for the
  cross-section, plus the national monthly series.
- LA join: all 318 BUS local authorities matched to EPC local_authority codes
  (match rate 1.000).
- National totals: 83,378 EPC heat-pump lodgements (BUS era, retrofit) vs 79,704
  BUS heat-pump redemptions paid; ratio 1.046. The EPC stream also contains
  unsubsidised and RHI-legacy installs, and misses subsidised installs that never
  relodge, so a ratio near 1 is a coincidence of offsetting flows, not a claim of
  one-to-one coverage; RQ2 measures both directions.
- Cross-section over 318 LAs: Pearson r = 0.842 (log: 0.711), Spearman
  rho = 0.711.
- Named three-LA validation (top three by BUS redemptions):
  Cornwall 2,947 EPC vs 2,934 BUS (ratio 1.004); North Yorkshire 2,726 vs 1,928
  (1.414, the 2023 LA reorganisation makes this the noisiest of the three);
  Wiltshire 1,492 vs 1,511 (0.987).
- National monthly series: 49 overlapping months, Pearson r = 0.736 at lag 0
  (best lag 0 within 0-6 months).

## Check (ii): heat-source field consistency across schema vintages

- mainheat_description fill rate is 1.000 in every annual file 2012-2026
  (23,568,263 certificates streamed).
- The detector fires in every year: 7,459 (2012) to 64,596 (2025); overall
  378,981 heat-pump certificates (1.61% of the register), of which 181,170 are
  new-dwelling lodgements and 197,811 retrofit-candidate lodgements.
> WITHDRAWN claim quoted as the claim under test; refuted here, not asserted. See attacks/WITHDRAWN.txt.
- Subtypes resolvable throughout: 342,027 air source, 32,849 ground source,
  431 community, 363 Welsh-language descriptions (detector extended to cover
  them).
- uprn fill: 97.3% to 99.2% by year; the property-level join key holds.
- Bonus structure found: transaction_type directly tags subsidy context among
  retrofit heat-pump lodgements ("rhi application" 31,008, "eco assessment"
  10,875, "fit application" 5,476), which gives RQ2 a second, independent
  subsidy-visibility margin.

## Check (iii): Scottish register compatibility (GB framing)

- Open direct download from statistics.gov.scot, no registration: 40 quarterly
  CSVs, Q2 2016 to Q1 2026.
- All 40 files carry every required field (MAINHEAT_DESCRIPTION, MAIN_FUEL,
  TENURE, LOCAL_AUTHORITY_LABEL, DATA_ZONE, LODGEMENT_DATE,
  CURRENT_ENERGY_RATING, POSTCODE); none missing.
- Detector fires in both vintages tested: Q2 2016, 33,421 rows, 372 heat pumps
  (1.11%), mainheat fill 1.000; Q1 2026, 51,471 rows, 2,780 heat pumps (5.40%),
  mainheat fill 1.000.
- GB-wide framing is available. Caveats for the build: Scottish coverage starts
  2016 Q2 (not 2012), deprivation joins use SIMD data zones (not English IMD
  LSOAs), and BUS covers England and Wales only, so the incidence RQ3 is
  England-and-Wales; Scotland enters the diffusion census (RQ1) only.

## Structural additions

- Prior-certificate observability (the certificate-update install detector and
  the prior-EPC-band margin): of 81,267 BUS-era heat-pump UPRNs, 70.9% have an
  earlier certificate and 51.8% have an earlier non-heat-pump certificate. The
  property-level switch is directly observable for half the BUS-era population,
  comfortably above the 30% floor set in the gate.
- Lodgement span actually on disk: 2012-2026, not 2008-2026 as the proposal
  hoped. RQ1's window trims to 2012-2026, which still gives a pre-RHI baseline
  (domestic RHI opened April 2014).

## Scope notes carried into the SPEC

1. Validation grain is LA cumulative / LA x financial year, not LA x month;
   the manuscript must say so when describing the coverage validation.
2. RQ1 window is 2012-2026 (England and Wales) and 2016-2026 (Scotland).
3. The incidence measurement (RQ3) is England and Wales; Scotland appears in the
   diffusion census only.
4. EPC lodgement is voluntary outside sale/rental/grant triggers; the detector's
   false-negative bound (installs never relodged) is a headline methodological
   deliverable, not a footnote, and the near-1 national ratio must never be
   presented as coverage.

## Gate decision

Proceed to G1 completion (off-gas postcode list, BUS back-editions if wanted)
and G2 pipeline build. The abstract-carrying statistic is the BUS-era incidence
index across the property-value and deprivation distributions; attack it first.
