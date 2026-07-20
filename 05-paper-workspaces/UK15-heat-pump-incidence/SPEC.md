# UK-15 - Who Gets the Grant? A Census-Scale Measurement of Heat Pump Diffusion and Subsidy Incidence from 24 Million Energy Certificates

Candidate code E6 (NEXT-WAVE-ENERGY.md) - Pillar P3 (heat/distributional) - Sector: energy
Tier 1 (lead dataset on disk) - Identification risk: low (measurement-first)
Status: STAGE-0 GATE (G0 scaffold + G1 opened 2026-07-20)
Target ladder: Ecological Economics -> Energy Policy -> Energy Economics

## The gap

The Boiler Upgrade Scheme (BUS) pays 7,500 pounds per air-source heat pump with no
income test. DESNZ publishes monthly official statistics (voucher applications,
redemptions, local-authority breakdowns) and has said distributional monitoring will
come from a commissioned evaluation, that is, it does not exist publicly. Nesta's grey
analyses show uptake skews to average-priced rural properties; one adjacent academic
paper (2024, open access) models heat pumps as a crisis intervention. No census-scale,
property-level measurement of who actually gets subsidised heat pumps exists. Yet the
EPC register (on disk, 23.5M domestic certificates for England and Wales with UPRN,
tenure, floor area, heat source and certificate-update lodgements) records heat pump
installations as new lodgements, joinable to IMD deprivation, Land Registry prices and
off-gas status. The programme already solved the EPC-at-scale problem (the UK-4
71-second streaming aggregate); this paper is largely a new query against owned
infrastructure.

## Research questions

- RQ1: What is the property-level profile of GB heat pump adoption 2008-2026
  (EPC-lodgement census): deprivation decile, property value, tenure, off-gas status,
  prior EPC band, archetype, and how has the profile shifted across subsidy regimes
  (RHI -> BUS)?
- RQ2: What fraction of the diffusion is subsidy-visible (BUS/RHI volumes vs
  EPC-observed installs, a coverage validation of the official statistics in both
  directions), and where do unsubsidised installs concentrate?
- RQ3: What is the implied incidence of BUS spending across the property-value and
  deprivation distributions (regressivity measurement), and how does it compare with
  ECO's targeting gradient (r = 0.70 against deprivation, from UK-11)?

## Lead datasets (verified 2026-07-20)

- EPC registers, England and Wales: full domestic register on disk at
  02-datasets/data/raw/epc/ (certificates-2012.csv .. certificates-2026.csv, 68 GB,
  ~23.5M certificates; mainheat_description, main_fuel, lodgement_date, tenure, uprn,
  local_authority, postcode all present). Non-domestic register also on disk (not
  needed here).
- Boiler Upgrade Scheme official statistics: DESNZ monthly Excel release (official
  statistics since Feb 2025), open download from gov.uk. May 2026 edition in
  data/raw/ (tables: national monthly M1.1, region x month M1.2, LA cumulative Q1.2,
  LA x financial year A1.7, rural/urban 1.5, on/off-gas 1.6). Note found at Stage-0:
  LA x month is NOT published; the finest LA grain is LA x financial year.
- Scottish domestic EPC register: quarterly CSV extracts 2016Q2-2026Q1, open direct
  download from statistics.gov.scot (no registration), archive in data/raw/
  (scotland_domestic_epc_to_2026Q1.7z, 190 MB compressed). Field-compatible
  (MAINHEAT_DESCRIPTION, MAIN_FUEL, TENURE, DATA_ZONE for SIMD joins, UPRN).
- IMD 2019 LSOA (File 7), ONSPD postcode-LSOA lookup, Land Registry Price Paid
  2015-2026: already on disk in UK04-green-redlining/data/raw/ (programme
  infrastructure, reused read-only).
- MCS Data Dashboard: open aggregate visualisations only (MID microdata is not open);
  used for cross-validation of national volumes, never as a unit-level source.
- Xoserve/DESNZ off-gas postcode list: open download, deferred to G1 completion (the
  EPC mains_gas_flag field provides an interim on/off-gas proxy; BUS table 1.6 gives
  the official on/off-gas split for cross-checking).

## Nearest neighbours and the delta

1. "Evaluating the social benefits and network costs of heat pumps as an energy
   crisis intervention" (2024, open access): modelling exercise, not an adoption
   census.
2. Nesta BUS analyses ("One year in", grey literature): descriptive LA-level
   correlations with house prices and wages; not peer-reviewed, not property-level.
3. Meles and Ryan (2022) and the European heat-pump-adoption literature:
   survey/regional data, other countries.

Delta: first census-scale property-level measurement of GB heat pump diffusion and
the first subsidy-incidence quantification; doubles as an independent coverage
validation of the official statistics in both directions (the programme's validation
grammar). The EPC-lodgement-as-install-detector methodology, with false-positive and
false-negative bounds, is itself a documented measurement contribution. Citation
discipline: NEED's existing EPC linkages are cited carefully; the claim is openness
and property-level coverage, never first linkage.

## Method sketch (measurement-first)

Identify heat-pump lodgements in the certificate-update stream (mainheat_description
plus main_fuel; Welsh-language descriptions handled; new-dwelling lodgements separated
from retrofit lodgements via transaction_type; validate the detector against BUS LA
totals before scaling). Join UPRN/postcode -> LSOA IMD, price paid, off-gas. Compute
adoption rates per 1,000 dwellings by deprivation decile and value band with CIs;
concentration curves and Kakwani-style incidence indices for BUS-era installs;
regime split (RHI era, BUS era, unsubsidised residual). Descriptive incidence
measurement only; no causal claims about what the subsidy caused. The paper measures
where the money landed.

## Guardrails (programme rules, all inherited)

- Public data only; direct open downloads; no accounts, no walls. Raw payloads
  gitignored; DATA-MANIFEST.md is the provenance record.
- Measurement-first: every headline is a measured quantity with an uncertainty
  statement, not a model claim. No causal language for the incidence results.
- MDE reporting for any null (if a gradient is claimed absent, report the minimum
  detectable gradient at the achieved n).
- Class-conditional discipline on rare events: heat-pump lodgements are ~1% of
  certificates; all detector performance numbers are reported conditional on the
  positive class (precision/recall against BUS-validated volumes), never as raw
  accuracy.
- The detector's false-positive and false-negative bounds are quantified and carried
  through every downstream table (EPC lodgement is voluntary outside
  sale/rental/grant triggers; undercount is structural and must be bounded, not
  ignored).
- Every number from a deterministic, seeded Python pipeline (shared venv); RESULTS.md
  is the single source of truth; independent QA audit before manuscript numbers.
- House style: 0 em dashes, British spelling, no bold or italic emphasis, .docx via
  the shared converter, verified references, three-referee red team before completion.

## Stage gates

- G0 scaffold: this file, workspace tree. DONE 2026-07-20.
- G1 data-real: lead datasets downloaded and load-verified in pandas;
  DATA-MANIFEST.md written. BUS May 2026 xlsx and Scottish register: DONE 2026-07-20;
  off-gas postcode list and any BUS back-editions: on G1 completion.
- Stage-0 identification gate (named checks from the E6 proposal, run by
  code/00_stage0.py against the real files):
  (i) validate the EPC heat-pump detector against BUS LA totals on three LAs before
  scaling (grain note: LA x financial year is the published grain, plus all-LA
  cross-section correlation and national monthly series);
  (ii) confirm heat-source field consistency across EPC schema vintages
  (RdSAP changes, 2012-2026 annual files, fill rates and detector hit rates by year);
  (iii) check the Scottish register's field compatibility if GB-wide framing is
  claimed (real files, both an early and a recent vintage).
  Verdict written to results/stage0.json and STAGE0.md. No pipeline build before the
  verdict.
- G2 results-real: full pipeline + QA audit; the abstract-carrying statistic (the
  incidence index) named and attacked first.
- G3 draft: references verified, nearest-neighbour delta stated in the introduction.
- G4 .docx via the shared converter.
- G5 red-teamed (three referees) + revisions. Then commentary and programme report
  updates.

## Novelty watch-item

The commissioned DESNZ BUS evaluation could land during drafting. Mitigation: speed,
plus the property-level census margin no evaluation contractor publishes openly.
Re-scan the literature at G3.
