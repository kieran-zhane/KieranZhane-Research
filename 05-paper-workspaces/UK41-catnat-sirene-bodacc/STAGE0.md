# UK-41 Stage-0 gate: CatNat x SIRENE x BODACC

> STATUS NOTE, added 13 August 2026. This file is the Stage-0 gate record as run on
> 2026-07-23 and it is deliberately NOT rewritten. Several of the design elements
> it clears were later overturned or dropped by adversarial protocol v2, including
> the address-artefact arm and the whole insolvency estimand; the RQ4
> administrative-lag material it flags is removed from the paper. The live position
> is RESULTS.md and the governing adjudication is attacks/V2-RUN.md.


Run 2026-07-23, code/00_stage0.py, SEED=0, shared venv. All numbers below are
printed pipeline outputs; the machine-readable record is results/stage0.json and
the seeded-commune table is results/stage0_seeded_communes.csv. Total network
usage 692,465,079 bytes counted (0.69 GB against the 2 GB cap; one aborted
establishment read added at most about 0.3 GB more, uncounted).

## Verdict: PASS

The three-register design exists in the open data at census scale, and the folded
W3R-5 address-artefact arm has its raw material measured. Two pre-specified
demotions bind from today: the refusal quasi-experiment (RQ2's sharp arm) is not
in the open register, and BODACC insolvency depth starts in 2008, not 1982. Both
fallbacks were written into the spec before the run and neither touches the
headline census design (RQ1, RQ3, RQ4).

## Check 1. CatNat register downloads and parses: PASS

- gaspar.zip (9,621,641 bytes, vintage 2026-07-08) from files.georisques.fr,
  Licence Ouverte, no registration.
- catnat_gaspar_2026-07-08.csv parses cleanly (utf-8, semicolon): 247,701
  certification acts at commune x peril x episode grain.
- 34,699 unique communes with at least one act; event start dates 1982-08-15 to
  2026-05-09, the full forty-four year register.
- Peril mix: floods and mudflows 139,788 acts; drought (subsidence) 43,570;
  ground movement 31,742; storm 16,025; the drought margin RQ3 needs is the
  second-largest class.
- RQ4 administrative-lag raw material computes immediately: arrete signature
  minus event start has median 40 days, IQR 4 to 156, p95 808 days (n 247,391).
  The certification clock is long-tailed, so the timing-artefact audit is both
  feasible and necessary.

## Check 2. SIRENE dual address concepts and retained closures: PASS

- StockEtablissement parquet (vintage 2026-07-01) read by HTTP range requests:
  43,700,154 establishment rows, 385,811,015 bytes fetched for the four census
  columns across all 353 row groups.
- Dissolved establishments are retained, the constraint-removal claim against
  Companies House verified at full scale: 26,903,164 closed (F) rows kept with
  state against 16,796,990 active (A), a 61.6 per cent closed share.
- Both address concepts populate. Every row carries the establishment's own
  physical address (INSEE commune code populated on 99.2 per cent of a 354,070
  row three-row-group sample; 43,332,661 rows with commune code at census
  scale), and the siege flag identifies the legal-seat establishment:
  29,417,328 siege rows giving exactly one siege commune per SIREN.
- Closure dating exists for the survival design: dateDebut (current-period
  start, which for closed rows is the closure period) is populated on 96.9 per
  cent of sampled closed rows, spanning 1960 to 2028 (the out-of-range 2028
  values are register artefacts to census at G1 alongside the 2017 SIRENE 3
  break).
- Legal-unit file: 29,803,585 units, 13,080,910 ceased retained with state.
- Bonus for G1 verified in the schema: identifiantAdresseEtablissement (BAN
  address identifier) and Lambert coordinates are in the open stock file, which
  upgrades the within-commune exposure conditioning planned with Georisques
  layers.

## Check 3. BODACC downloads and joins to SIRENE by SIREN: PASS

- Open portal depth by parution year, familleavis collective: 2008 through 2026,
  annual counts 117,866 to 206,358, total 3,313,763 notices. Free reuse under
  Licence Ouverte 2.0, no account.
- 2024 window export: 175,892 notices, 104,656,581 bytes. 93.82 per cent carry a
  parsable 9-digit SIREN in the registre field (the remainder are mostly
  personal-name records without a printed registration).
- Judgment natures parse from the jugement JSON: opening of liquidation
  (43,452), closure for insufficiency of assets (44,964), opening of
  receivership (18,981), conversion to liquidation (12,590), and so on; event
  typology for the hazard model is available directly.
- Match rate of the 124,999 unique 2024 debtor SIRENs into SIRENE: 99.98 per
  cent to StockUniteLegale and 99.98 per cent to at least one establishment
  row. The join is near-perfect; the three-register spine holds.

## Check 4. Three-way join and the siege misplacement share: PASS

- 88.08 per cent of French establishments sit in a commune that has ever had a
  CatNat act, and 92.88 per cent of matched 2024 insolvency debtors have at
  least one establishment in an ever-certified commune. Consequence recorded
  for design: ever-treated status is close to universal after forty-four years,
  so identification must run on event timing, peril and repeat exposure, never
  on treated-versus-never-treated.
- Establishment exposure at event grain is measurable: 22,272,258 establishment
  rows sit in the 10,433 communes with a 2016-2023 flood act.
- The W3R-5 wedge raw material, measured nationally: 22.79 per cent of
  establishment rows in those flood-certified communes belong to a legal unit
  whose siege is in a different commune; restricted to active establishments
  the misplacement share is 7.62 per cent. A siege-address join misassigns
  about one active establishment in thirteen, and far more among closed ones
  (the closed-row figure uses the current siege location and must be redone
  against the historic stock files at G1 before it is quoted as the wedge).
- Seeded sample (SEED=0, 25 communes from 10,081 eligible with a 2016-2023
  flood act and at least 50 establishments): 24,756 establishments (9,877
  active, 14,879 closed); misplaced-if-siege 22.17 per cent all rows, 7.41 per
  cent active; 112 of the 124,972 matched 2024 debtors have an establishment in
  these 25 communes, with per-commune counts 0 to 28 (results/
  stage0_seeded_communes.csv). One publication year against 25 communes already
  yields three-figure event counts; the full 2008-2026 record against all
  certified communes is orders of magnitude larger, so the failure margin is
  measurable at census scale, though sparse commune-level cells (9 of 25 at
  zero in one year) confirm the class-conditional and MDE discipline is
  mandatory.

## Check 5. Refused certifications observable: the refusal arm FAILS at register level

- The open catnat export has no decision field: grants only. No member file of
  gaspar.zip carries refus, non-reconnu or decision fields, and a data.gouv.fr
  catalogue search (top 20 hits for catastrophe naturelle) surfaces no refusals
  dataset.
- Consequence, exactly as pre-specified: RQ2's refusal quasi-experiment is cut
  at Stage-0; the fallback is severity-matched uncertified neighbour communes,
  stated associationally, and every headline stays a measurement claim about
  the compensated-event population.
- Recovery route recorded but unverified: the arrete texts published in the
  Journal Officiel list non-recognised communes in their annexes, so a
  Legifrance text-mining arm could rebuild the refusal margin; that is a G1
  decision, not a Stage-0 assumption, and the paper must not promise it.

## Demotions and cautions carried forward

1. RQ2 sharp arm demoted (check 5); causal ambition cut at Stage-0 per spec.
2. Failure outcomes start 2008 (BODACC portal depth), not 1982: the 1982-2007
   acts support the closure margin (SIRENE retains old closures) but not the
   insolvency margin. The pre-2008 census is closure-only; state plainly.
3. The closed-establishment misplacement share conflates current siege with
   siege-at-closure; the historic stock files (StockEtablissementHistorique,
   verified present at the same data.gouv resource, 1.2 GB) are the G1 fix.
4. Near-universal ever-certification (88.08 per cent) forbids
   treated-versus-untreated framing; event-time designs only.
5. The 6.18 per cent of BODACC notices without a parsable SIREN are
   disproportionately natural persons; the estimand must be stated as
   registered-entity insolvency.

## Verification pass (same day, independent re-computation)

code/01_stage0_verify.py re-derived every load-bearing number above from the
on-disk raw and processed data without network access: both raw-file sha256
hashes, the 247,701-act CatNat parse, the 43,700,154-row establishment census
with its 26,903,164 retained closures, the BODACC window (175,892 notices,
124,999 unique SIRENs, 99.98 per cent match), the misplacement shares to six
decimal places, and the SEED=0 draw reproducing the identical 25 communes.
All 37 checks match; the printed log is the verification record. One method
nuance recorded for G1: the misplacement shares count establishments whose
SIREN has no siege row in the census as misplaced (string-cast missing values),
which is conservative-in-reverse for the all-rows figure; the active-rows
figure of 7.62 per cent is barely affected because active legal units almost
always carry a siege row, but the G1 rebuild on the historic stock files must
handle the no-siege case explicitly before any wedge is quoted.

## Byte and provenance accounting

gaspar.zip 9,621,641 bytes (sha256 1a97380e...); BODACC 2024 export 104,656,581
bytes (sha256 aa536e6d...); SIRENE UL range reads 192,375,842 bytes; SIRENE
establishment range reads 385,811,015 bytes; total counted 692,465,079 bytes.
Sources, licences, vintages and the French-to-English field mapping are in
data/raw/MANIFEST.md.
