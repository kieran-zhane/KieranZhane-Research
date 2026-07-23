# UK35. The Unstable Label: Test-Retest Reliability of Europe's Energy Certificates

Programme ID: UK35 (wave 3 selection of W3A-4, WAVE3-CREDIT-INTL.md candidate 4)
Working title: Does the Label Measure the Building or the Assessor? Repeat-Certificate Reliability in Four National Energy-Performance Registers
Axis: Measurement (multi-register audit)
Tier: 1
Identification risk: low (measurement audit; no causal claim anywhere)
Prepared: 2026-07-23

## Countries and registers

1. England and Wales: domestic EPC register, on disk (02-datasets/data/raw/epc, certificates-2012..2026, about 25M rows). Stable key: UPRN.
2. Scotland: domestic EPC register quarterly extracts, on disk (UK15 workspace, scotland_epc, 40 quarterly files 2016 to 2026 Q1). Stable key: OSG_REFERENCE_NUMBER (One Scotland Gazetteer UPRN). Stage-0 finding: the published extract series retains one certificate per dwelling (at most 9 repeated OSG_UPRN across 1.5M rows over ten years), so repeat pairs are structurally absent from the open publication; recovery is a G1 archival or register-team task, documented in STAGE0.md.
3. France: ADEME DPE open data (data.ademe.fr, Licence Ouverte / Etalab 2.0, no registration). Post-July-2021 method: dataset dpe03existant (15.28M rows at Stage-0). Pre-July-2021 method: dataset dpe-france (10.73M rows). Keys: identifiant_ban (BAN address identifier) with type_batiment restriction for single-dwelling addresses. Stage-0 finding: the explicit replacement key numero_dpe_remplace does not resolve in the open data (replaced certificates are purged from dpe03existant; 0 of 13,797 sampled links resolved and a five-number register-wide probe found none), so pairing rests on the BAN key.
4. Netherlands: EP-Online (RVO) national label register. Stage-0 finding: every data endpoint of the public REST API (v5) requires a free personal API key; no anonymous bulk route exists. User-side unblock, documented below. Optional fifth register (Ireland SEAI BER) is likewise a documented user-side unblock and is not load-bearing.

## Gap

Rental bans (France: G banned from January 2025, F from 2028, E from 2034; England: EPC C proposed for the PRS by 2030), the EPBD 2024/1275 stock trajectories and green mortgage products all treat the energy label as a property of the dwelling. Every register contains the natural experiment that tests this assumption: dwellings certified more than once. Consumer-association audits in France show the phenomenon is real at small N; no census-scale, cross-register test-retest measurement exists. The absence of any cross-register EPC reliability audit is the paper's claim and must be re-confirmed at G3 by topic and data source.

## Research questions

RQ1: What is the test-retest distribution of label class for same-dwelling repeat-certificate pairs with unchanged recorded characteristics, per register (E&W, Scotland, France; Netherlands if unblocked)?
RQ2: How does instability decompose by dwelling type, interval length, method vintage (FR July 2021 reform and 2024 small-dwelling adjustment; UK RdSAP revisions; NL NTA 8800 switch) and assessor effects where assessor identifiers exist?
RQ3: What does measured noise imply at the statutory cliff edges: how many dwellings lie within one noise band of the French rental-ban thresholds, the proposed English C threshold, and the EPBD worst-43 per cent boundary?

## Lead datasets

- E&W EPC register: on disk, verified this session. Fields used at Stage-0: uprn, lodgement_date, current_energy_rating, report_type, transaction_type.
- Scotland EPC register: on disk, verified this session. Two header rows per file; fields OSG_REFERENCE_NUMBER, LODGEMENT_DATE (ISO), CURRENT_ENERGY_RATING, TYPE_OF_ASSESSMENT.
- France ADEME: dpe03existant and dpe-france, open API verified this session; per-departement bulk sampling within the download cap; replacement linkage field numero_dpe_remplace present in schema but purged of its targets in the open data (STAGE0.md check 1), so the BAN address key is the working key.
- Netherlands EP-Online: API key gated (user-side unblock). The open RIVM derivative (energielabels_2025.zip, 3.4 GB) is a current-label snapshot and cannot support repeat pairs; it is not a substitute.
- Policy thresholds (for RQ3, later gates): EPBD 2024/1275; loi Climat et Resilience ban dates; UK PRS EPC C proposal.

## Nearest neighbours and the delta

1. Hardy and Glew (2019, Energy Policy), analysis of errors in the E&W EPC database; Crawley et al. (2019) on EPC uncertainty. UK-only, error typology and distributional uncertainty. Delta: census-scale repeat-pair test-retest design, multiple registers, cross-country, plus the statutory-threshold exposure translation. G3 must scan 2020 to 2026 successors.
2. French DPE reliability grey literature (consumer-association mystery-shopper audits, small N). Delta: the full open register, millions of pairs, assessor decomposition where identifiers exist.
3. UK-12 (in programme, withdrawn): label versus metered consumption; killed by the off-gas confound and a false novelty claim. Boundary stated hard: UK35 never touches metered consumption. It is an internal-consistency audit of the instrument itself (label versus label, same dwelling), a design UK-12's post-mortem specifically leaves open.
4. No cross-register, multi-country EPC reliability audit found in the wave-3 scan; this absence is the paper's claim and the mandatory G3 re-scan must confirm it by topic and data source.

## Pre-specified attack (from the scout file, binding at G2)

The abstract carries the share of no-recorded-change repeat pairs that switch class. Attack first, before any construction defence:

1. Unrecorded genuine renovation: works done between certificates without a register trace masquerade as noise. The headline statistic must be computed on short-interval pairs (12 months or less) and on characteristics-identical pairs (same recorded fabric, heating, floor area), and the statistic on those restrictions is what goes in the abstract.
2. Method-vintage changes masquerading as noise: a pair straddling the FR July 2021 reform or an RdSAP revision measures the reform, not the assessor. Within-method pairs only for the headline; cross-method pairs reported separately as the instrument-change measurement.

Named selection honesty: repeat certification is triggered by sale, rental and retrofit. The pair population is selected; the estimand is characterised UK-1a style; no claim is made about never-recertified stock.

## Guardrails

- No metered consumption anywhere (UK-12 boundary).
- No causal claim anywhere; transition matrices, kappa, decompositions and threshold-adjacency mass only.
- Instrument changes are dated objects of study, never pooled silently: FR July 2021 re-versioning and 2024 adjustment, UK RdSAP revisions, NL NTA 8800 switch.
- Public data only; the NL and IE registers enter only if the user performs the documented unblocks.
- Streaming-aggregate discipline on the 21 GB E&W register; SEED 0 for every sampled computation; downloads capped at about 2 GB for this candidate.
- Abstract statistic on the least favourable defensible cut (short-interval, within-method, characteristics-identical pairs).

## Stage gates

- G0 (this document plus STAGE0.md): pairing keys exist and repeat pairs are identifiable at scale in at least three registers; short-interval disagreement is computable; FR and NL instrument breaks locatable. Verdict in STAGE0.md.
- G1: full pair-construction build per register; characteristics-identical restriction implemented; method-vintage partition tables; coverage and selection characterisation of the pair population.
- G2: headline statistic under the pre-specified attack (short-interval, within-method, characteristics-identical); directional bias tests; assessor decomposition where identifiers exist; the attack is run before any headline is written down.
- G3: mandatory novelty re-scan by topic and data source (Hardy and Glew successors 2020 to 2026; any cross-register reliability audit; French administrative or DGALN/ADEME internal audits).
- G4: RQ3 threshold-adjacency translation with Monte Carlo reclassification at each statutory boundary; released artefact assembled (per-register transition matrices and reliability-at-threshold tables).
- G5: red team, least-favourable-cut abstract, verified references, docx build.

## User-side unblocks (documented, never assumed)

1. EP-Online free personal API key (ep-online.nl request form, instant issue per RVO documentation): unlocks the NL register bulk file and mutation feed. On unblock, first check whether the bulk file retains superseded labels; if it holds only current labels the NL leg needs the mutation feed history instead.
2. SEAI BER Research Tool light registration: optional fifth register (Ireland); CSO small-area aggregates are the open fallback but do not support pair construction.
