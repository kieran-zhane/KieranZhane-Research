# UK-41. Certified Catastrophes: The CatNat Register, Firm Survival, and the Credit Footprint of Compensated Disasters in France

> STATUS NOTE, added 13 August 2026. This file is the pre-registration scaffold as
> written at G0 and it is deliberately NOT rewritten, because a pre-specification
> edited after the results is no longer one. Read it as a historical record. Much
> of what it plans was subsequently overturned or dropped by adversarial protocol
> v2: the address-artefact arm is no longer a result (rounds 1 and 2), the
> insolvency arm is retired for want of an admissible test, the RQ4
> administrative-lag audit is removed, and the target ladder named below is
> superseded. The live position is RESULTS.md, the governing adjudication is
> attacks/V2-RUN.md, and the strings that must not be reinstated are in
> attacks/WITHDRAWN.txt.


Candidate code GC-4 (wave 3 climate global scout), with W3R-5 (SIRENE dual-address
artefact test) folded in as the pre-specified measurement-artefact arm per the
WAVE3-INDEX merge note. Axis: physical risk / credit. Tier 1-2. Identification risk:
moderate. Status: SCAFFOLD (G0) plus Stage-0 gate run. Added 2026-07-23.
Working title: "Certified Catastrophes: The CatNat Register, Firm Survival, and the
Credit Footprint of Compensated Disasters in France".
Countries: FR. Target ladder: Journal of Financial Stability, then Journal of Banking
and Finance, then Global Environmental Change (distributional or chronic-drought
framing). The address-artefact arm, if split out at G3, has its own ladder inherited
from W3R-5: Data & Policy, then JBES, then Economics Letters.

## The gap

France runs the world's oldest and most complete state disaster-certification
register: since 1982 every commune-level natural-catastrophe recognition (arrete
CatNat: flood, drought, storm) is a dated legal act, archived in the open GASPAR
base, and certification is the legal trigger for the mandatory CatNat insurance
regime's compensation. France also publishes what the UK cannot: a firm register
(SIRENE) that retains closed establishments with their cessation state, and an open
insolvency event record (BODACC procedures collectives). The three-way join of
certified event by establishment by failure has never been built. It yields the
first census-scale measurement of firm failure after state-certified disasters in a
regime where compensation is universal by law. Because SIRENE records both the legal
seat (siege) and the physical establishment address in one register, the same build
carries the W3R-5 experiment: estimate exposure twice, once on siege and once on
etablissement, and measure the address-join artefact within-register.

## Research questions

- RQ1: Across four decades and thousands of certified events, what is the measured
  excess failure (procedures collectives) and establishment-closure margin among
  exposed firms in certified communes, at what horizon and in which sectors.
- RQ2: Does the compensated regime mute the failure response relative to comparable
  uncompensated shocks, exploiting refused certification requests if the refusal
  record is usable, else severity-matched uncertified neighbour communes, stated
  associationally.
- RQ3: Heterogeneity policy can act on: drought (subsidence, the fastest-growing
  CatNat peril) versus flood; firm age, size and sector from SIRENE structure
  (accounts are not open at scale and mechanism claims are capped accordingly);
  repeat-certification communes.
- RQ4: Measurement service results, two of them: (a) how much of measured disaster
  impact in firm data is a timing artefact of the certification process
  (certification dates versus event dates, both in GASPAR); (b) the W3R-5 arm: what
  share of establishment exposure is misassigned when the join uses the siege
  address, and does the insolvency gradient estimated on siege joins differ from the
  etablissement join on the same firms.

## Lead datasets (verified open in the wave-3 scout session, 2026-07-23)

- GASPAR arretes de catastrophe naturelle: files.georisques.fr bulk export
  (gaspar.zip, about 9.6 MB, vintage 2026-07-08 at Stage-0), per-declaration rows
  with commune INSEE code, peril, event start and end dates, arrete and JO dates,
  coverage July 1982 onward. Licence Ouverte. No registration.
- SIRENE (INSEE) monthly stock files via data.gouv.fr, vintage 2026-07-01 at
  Stage-0: StockEtablissement (parquet 2.19 GB, about 41M establishment rows
  including closed ones with current state, both siege flag and establishment
  address with INSEE commune code) and StockUniteLegale (parquet 700 MB, about 29M
  legal units). Etalab licence, no registration. Stage-0 access route: HTTP range
  reads of selected parquet columns to stay under the byte cap.
- BODACC (DILA) annonces commerciales via the OpenDataSoft portal, familleavis
  collective (procedures collectives: sauvegarde, redressement, liquidation), about
  3.3M records at Stage-0 with SIREN in the registre field, tribunal, judgment
  nature and date. Licence Ouverte 2.0. Historical depth by year is a Stage-0
  enumeration item. No registration for API and exports.
- Georisques hazard layers (AZI, PPRI, TRI zonage) for within-commune exposure
  conditioning; open; exact layer choice deferred to G1 (not a Stage-0 item).

## Nearest neighbours and the delta

1. Banque de France WP 1022 (de l'Estoile, Kerdelhue, Verdier, December 2025),
   digital-twin simulation of flood exposure propagated to LGD and PD. Delta: they
   model potential losses ex ante; UK-41 measures realised failures ex post against
   the certification register, and can test their exposure rankings against
   outcomes. The key verified neighbour: the space is live, the realised-outcome
   census unoccupied.
2. UK-9 (this programme, queued): UK storms and small-firm survival. Delta:
   different jurisdiction and a register class the UK lacks (legal certification
   plus retained closures); a deliberate cross-country pair.
3. International disasters-and-firms literature (US county designs, Rehse et al.,
   insurance-payout studies): none has a state certification register with a refusal
   margin at 40-year national coverage. Delta: the register itself.
4. UK-1a (this programme, complete): the address-join artefact result the W3R-5 arm
   generalises. Delta: within-register dual-address test that the UK cannot run.

MANDATORY at G3 (binding per WAVE3-INDEX): a thorough French-language sweep (CCR,
Banque de France, CEPII, INSEE work on CatNat and firm outcomes). This candidate
carries the wave's highest crowding uncertainty precisely because the data is good.

## The pre-specified attack (from the scout file, binding at G2)

The abstract-carrying statistic is the excess-failure estimate after certified
events. The two obvious confounds are attacked before any construction defence:

1. Certification endogeneity. Certification requires a commune request and a
   severity finding, so certified communes are selected on damage. The RQ2 refusal
   design addresses it head-on if usable; otherwise every headline number is
   presented as failure after certified events (a measurement claim about the
   compensated-event population), never the effect of disasters.
2. Exposure misassignment. Commune-level treatment on establishment-level outcomes,
   conditioned by Georisques zonage within commune, with the coarseness bounded and
   reported. The W3R-5 arm makes this attack a contribution: the siege versus
   etablissement wedge is measured, not assumed away, and the concentration filter
   threshold (mandataires judiciaires' office addresses accumulating debtor
   addresses, the UK-1a mechanism exported) is fixed before any gradient is
   estimated.

## Method sketch

Event-study hazard framework at establishment level around certified event dates
(staggered, modern staggered-DiD estimators, certified-population caveat);
class-conditional evaluation (failures are rare); MDE for every null; the RQ4
administrative-lag audit; the WP1022 confrontation as a companion table; the UK-1a
battery replicated verbatim on the SIRENE join plus the within-register wedge.
Released artefact: the CatNat x SIRENE x BODACC build recipe and event-level
aggregate panel.

## Guardrails (programme rules, all inherited)

- Public data only; no accounts, no walls, no CAPTCHA bypass; any block documented,
  not worked around. Polite identifying headers on all requests.
- Downloads capped at about 2 GB; Stage-0 uses the GASPAR bulk file, parquet column
  range-reads for SIRENE, and a filtered BODACC export window; bytes accounted in
  the manifest.
- Raw payloads under data/raw/ (gitignored) with MANIFEST.md recording source URL,
  retrieval date, bytes, sha256, licence, coverage, and the French field names with
  their translation mapping.
- Every number from a deterministic, seeded Python pipeline in the shared venv;
  SEED=0; results/stage0.json then RESULTS.md as the single source of truth.
- Altitude discipline: measurement claims about the compensated-event population
  unless the refusal margin survives Stage-0 and G2.
- House style: 0 em dashes, British spelling, no emphasis, verified references,
  three-referee red team before submission, .docx via the shared converter.

## Stage gates

- G0 scaffold: this file, folder structure in place.
- Stage-0 gate (this session, before any build), the five named identification
  checks on real downloaded data:
  (1) CatNat: the certification-act register (commune x peril x date, 1982 onward)
      downloads from the open source and parses; count of acts and communes.
  (2) SIRENE: bulk open data loads; confirm both address concepts (siege versus
      etablissement) populate and that dissolved establishments are retained (the
      constraint-removal claim versus Companies House).
  (3) BODACC: insolvency records download and join to SIRENE by SIREN, at what
      match rate; parsed depth by calendar year.
  (4) Three-way join: for a seeded sample of communes with certification acts,
      establishment-level exposure and subsequent insolvency are measurable, and
      the share of establishments misplaced if the siege address were used instead
      is computed (the address-artefact arm's raw material).
  (5) Refused-certification observability: are refusals visible in the open
      register or only grants (RQ2 lives or dies here).
  Honest verdict PASS / MARGINAL / BLOCKED / FAIL in STAGE0.md.
- G1 data-real: full build (all-commune CatNat panel, establishment census with
  history files for closure dating across the 2017 SIRENE 3 break, BODACC
  full-depth pull, Georisques zonage layers), manifest complete.
- G2 results-real: the abstract-carrying statistic computed and attacked first via
  the two pre-specified confounds; the W3R-5 wedge estimated with the
  concentration filter fixed in advance; QA audit; RESULTS.md populated.
- G3 draft: full manuscript; the mandatory French-language nearest-neighbour sweep;
  reference verification pass; decision whether the address-artefact arm stays a
  section or splits to its own W3R-5 paper.
- G4 formatted .docx via the shared converter plus visual abstract.
- G5 red-teamed by three referee personas for the Journal of Financial Stability;
  response-to-reviewers documented; only then submission-ready.

## Honest risk (from the scout file)

Highest crowding uncertainty in the wave (the G3 French-language sweep could kill
the headline claim). The refusal record may not be public in usable form, demoting
RQ2 to severity-matched neighbours. Commune-level treatment is coarse. Firm-level
financials are not attachable at scale, capping mechanism claims. Multi-decade
BODACC depth may start in the 2000s, shortening the census against the register's
1982 ambition. The 2017 SIRENE 3 break must be treated as a field-history census
item before any pre-2017 closure claim.
