# UK36 — The Gradient, Replicated: Energy Labels and Household Credit Distress Across Open-Register Countries

**Programme ID:** UK36 (wave 3, selected ten; scout candidate W3A-1 in WAVE3-CREDIT-INTL.md)
**Axis:** Credit (energy x credit risk x data science)
**Tier:** 1 (signature paper of the international credit axis)
**Working title:** Is the Energy-Efficiency Credit Gradient Real? A Four-Country Replication from Open Registers
**Countries:** England and Wales, Scotland, Ireland, France, Netherlands
**Prepared:** 2026-07-23

## The gap

The claim that energy-inefficient homes carry higher household credit risk underwrites green-mortgage products, EBA risk-differential debates and the prudential case for label-linked lending, on the evidence of single-country loan-level studies using restricted data (Guin and Korhonen 2020 for the UK; Billio et al. 2022 for the Netherlands). No study runs one harmonised specification across multiple jurisdictions on fully open registers. France and Ireland have no published label-credit result at all. The replication matrix is the headline; under the programme base rate (three of nine pre-specified headlines overturned, six weakened), a partial or failed replication is the stronger paper.

## Research questions

- RQ1: Does the area-level association between energy-label composition and severe household credit distress (possession claims, personal insolvencies, over-indebtedness filings, registered problem debts) replicate across England and Wales, Scotland, Ireland, France and the Netherlands under one harmonised specification?
- RQ2: How much of each national gradient survives conditioning on deprivation or income composition and heating-fuel mix, and does the surviving share line up with institutional differences (rental share, energy-price pass-through, retrofit-subsidy coverage)?
- RQ3: Did the 2021-24 energy-price crisis steepen the gradient, and did it do so more where price pass-through to households was fastest?

The estimand is the area-level association, stated as such. No household-level claim is made anywhere (ecological inference is a named residual threat, not a footnote).

## Lead datasets

| Leg | Label side | Distress side | Confound layer |
|---|---|---|---|
| E&W | EPC register, on disk (23.5M certificates; LA x year x band x tenure aggregates built in UK04) | MoJ mortgage and landlord possession statistics by local authority, on disk | IMD 2019 (England) and WIMD (Wales) LA composites, on disk; census TS054 tenure |
| Scotland | Scottish EPC register, on disk (quarterly CSVs to 2026Q1, LOCAL_AUTHORITY_LABEL, DATA_ZONE, TENURE, MAIN_FUEL) | Accountant in Bankruptcy personal insolvency statistics by local authority (open publication tables) | SIMD 2020 LA shares; Scottish Government income estimates |
| France | ADEME DPE open data (dpe03existant and predecessors, Licence Ouverte, no registration; aggregation API) | Banque de France surendettement: dossiers deposited per departement (open publication) | INSEE Filosofi median disposable income and poverty rate per departement |
| Netherlands | EP-Online public bulk file (RVO); CBS StatLine energy-label stock tables per municipality as the aggregate route | CBS registered problematic debts per municipality (Schuldenproblematiek in beeld) | CBS municipal income and property-value (WOZ) tables |
| Ireland | CSO Domestic Building Energy Ratings small-area and county quarterly statistics (open, PxStat API); SEAI BER Research Tool microdata is a documented user-side unblock, never assumed | Central Bank of Ireland mortgage arrears (national quarterly); Courts Service possession proceedings (annual, court-office grain in PDF reports) | CSO county incomes (CIA02); Pobal HP deprivation index (small area) |

Non-English sources: original field names and translation mappings recorded in data/raw/MANIFEST.md.

## Nearest neighbours and the delta

1. Guin and Korhonen (2020), Bank of England SWP 852. UK loan-level, restricted lender data. Delta: open data, census scale, multi-jurisdiction, area-level with the estimand stated honestly.
2. Billio, Costola, Pelizzon and Riedel (2022), J. Real Estate Finance and Economics 65(3). Dutch loan-level, restricted RMBS data. Delta: reproducible open-register counterpart across four-plus jurisdictions including two (FR, IE) with no published label-credit result.
3. In-programme UK-11 and UK-3: UK-only fuel-poverty and arrears designs. Delta: cross-country generality test neither attempts.
4. G3 caution carried from the scout file: the truncated scan did not confirm the absence of a Central Bank of Ireland Economic Letter joining BER to arrears, nor a Banque de France bulletin joining DPE to surendettement. Both must be cleared at G3 before any first claim; if either exists the positioning shifts to first cross-country replication, which survives.

## Pre-specified attack (G2 rule: attack before headline)

The abstract carries one number per country: the conditional gradient (distress-rate ratio, worst-band vs best-band areas). Attack first:

1. Deprivation composition. Low-label areas are poor areas. The gradient is reported with and without deprivation-decile x year controls (IMD, SIMD, Pobal HP, INSEE Filosofi, CBS income), and the abstract statistic is the conditional one.
2. Heating-fuel composition (the UK-12 killer). Off-grid and non-metered heating loads both the label and bill exposure. Every register records heating system; the gradient is recomputed within main-fuel strata and the restriction reports the gradient itself, not a neighbouring statistic.

Named residual threat: ecological inference (estimand stated as area-level); outcome heterogeneity across countries (possessions, insolvencies, surendettement and registered problem debts are a family of severe-distress margins; the claim is replication of sign and robustness pattern, never magnitude equality; cross-country comparison is a replication table, never a pooled regression).

## Method sketch

Harmonise labels to a common physical scale (kWh/m2/yr bands, not letter grades; the crosswalk is a released artefact). Area panels (LA / datazone-aggregate / departement / municipality x year, 2015-2026). Negative-binomial distress-rate models with region x year fixed effects, deprivation deciles, heating-fuel shares; crisis-window interactions for RQ3. Coverage honesty: certificates exist only for transacted, rented or subsidised dwellings; every national estimate carries a coverage-selection bound built from census dwelling-stock benchmarks. Instrument changes (FR DPE July 2021 reform and 2024 small-dwelling adjustment, UK RdSAP revisions, NL NTA 8800) are dated and never pooled silently.

**Released artefact:** the label crosswalk plus the harmonised area-level panel (aggregates only).

**Target ladder:** Nature Energy, then Energy Economics, then Ecological Economics.

## Guardrails

- Public data only; no accounts, no walls. SEAI registration is a user-side unblock; the Irish leg runs on the CSO fallback or is honestly reported thin.
- Downloads capped around 2 GB; streaming aggregates for register-scale files (the 68GB lesson); raw files gitignored under data/raw/ with MANIFEST.md.
- Real printed numbers only; least-favourable-cut abstract; MDEs for any null.
- No causal claim anywhere; no greenium or price-capitalisation estimates (excluded list).
- House style: 0 em dashes, British spelling, no emphasis in docs.

## Stage gates

- G0 (this gate): identification checks on real data. (1) Finest open geography per country with both a label distribution and a distress outcome; (2) join-key match rates at that geography; (3) cell counts and distress base rates (power); (4) confound layer availability per country. Honest verdict on which countries clear all four.
- G1: harmonised panel build (label crosswalk, coverage benchmarks, instrument-change dating); EPBD-style threshold tabulation not required here.
- G2: headline gradient per country, then the pre-specified attack (deprivation, fuel mix) before any headline is written.
- G3: mandatory novelty re-scan by topic and data source, clearing the two central-bank in-house checks (CBI BER x arrears, BdF DPE x surendettement).
- G4: manuscript with least-favourable-cut abstract, verified references, red team.
- G5: docx build, response-to-referee pack, artefact release recipe.
