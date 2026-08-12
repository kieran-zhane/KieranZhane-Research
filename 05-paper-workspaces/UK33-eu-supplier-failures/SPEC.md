# UK33 / INT-1 (+W3R-4) : The European Supplier-Failure Census

Working title: "One Crisis, Many Regimes: A Cross-Jurisdiction Census of Europe's
2021-22 Retail Energy Supplier Failure Wave".

Candidate codes INT-1 (WAVE3-ENERGY-INTL.md) merged with W3R-4
(WAVE3-REPLICATION.md), per the WAVE3-INDEX.md merge note: W3R-4's
backward-priced-rigidity mechanism test is this paper's out-of-sample mechanism
arm, not a separate paper. Workspace UK33-eu-supplier-failures.
Pillar: energy. Axis: international generalisation of UK-2.
Tier 1 (wave-3 flagship). Identification risk: low (measurement first).
Status: G0 scaffold plus Stage-0 run 2026-07-23 against real downloaded data;
verdict MARGINAL, see STAGE0.md and results/stage0.json.

Target ladder: Energy Economics, then Energy Policy, then Utilities Policy.
Ambition: Nature Energy (analysis format) if the census plus incidence gradient
is stark. Keep the paper measurement-led; the mechanism arm stays at
ordering/incidence altitude with exact permutation inference, never
regression-causal.

## Countries

GB (anchor, owned via UK-2), NL, CZ, ES, DE, FR, plus BE-Flanders events and
count-level entries elsewhere (AT, DK, IT counts from official documents where
open). The mechanism arm adds regime points rather than new census arms where a
jurisdiction's registry is aggregate only.

## The gap

The 2021-22 gas shock produced retail supplier failures across Europe under
radically different revenue rules, at the same moment. The academic literature
holds GB-only work (including this programme's UK-2), single-country case
studies (Czech), and regulator qualitative accounts. A dedicated live pass on
2026-07-23 found no academic cross-country census, no harmonised failure
registry, and no comparative test of any failure mechanism. The EU's 2024
Electricity Market Design reform (mandatory hedging supervision, mandatory SoLR
designation) legislated on grey literature. The census artefact is the citable
reference either way the mechanism test lands.

## Research questions

RQ1 (census): how many licensed retail energy suppliers failed or exited per
European jurisdiction, 2018-2026, under which legal mechanism (insolvency,
licence revocation or return, SoLR transfer, voluntary exit), affecting how many
customers, at which dates. Released as a harmonised registry with per-country
provenance and a graded confidence field.

RQ2 (mechanism replication, the W3R-4 arm): does cross-jurisdiction failure
incidence line up with each regime's backward-priced revenue rigidity exposure
at the crisis onset, the UK-2 mechanism generalised out of sample. The exposure
is the lag between wholesale costs and permitted or contracted revenue: GB cap
(six-month lag), FR TRV and the bouclier (frozen regulated tariff), DE/NL/CZ
fixed-price contract books funded on spot (contract-length lag), ES PVPC
(spot-indexed, near-zero lag). The pre-registered expectation from UK-2: the
design-free momentum term carries the signal; rule-specific residuals do not.

RQ3 (who paid): socialisation mechanisms compared, per failed customer and per
national customer base (GB SoLR levy and Bulb SAR, DE Ersatzversorgung price
shocks, CZ DPI tariffs, NL curator recoveries and customer losses).

RQ4 (regime response): did jurisdictions with worse failure experience adopt
stricter post-crisis rules, and does the reform pattern match the mechanism
evidence (DE three-month exit-notice rule from the 2022 Osterpaket is already
documented in the Monitoringbericht on disk).

## Lead datasets (as verified at Stage-0, 2026-07-23, all on disk in data/raw)

- GB: Ofgem-based failure census, owned, UK-2 workspace (56 failure events
  1999-2025, 51 with customer counts; quarterly census panel; cap periods;
  wholesale monthly).
- NL: ACM licence-holder register page carrying the withdrawn (ingetrokken)
  licences with dates for electricity and gas, parsed from the register HTML.
- CZ: ERU's own named ceased-supplier lists (electricity and gas) with DPI end
  dates and licence cancellation dates, recovered from the Wayback snapshot of
  ERU's public page (the live page renders the list client-side); ERU press
  releases for the Bohemia Energy group event (approx 900,000 delivery points)
  and the 2017 ENWOX precedent.
- ES: BOE full-text title searches (se inhabilita; traspaso de (los) clientes;
  comercializador de referencia) plus five full order texts, giving the
  disqualification and customer-transfer order series 2012-2023.
- DE (weak link, stated plainly): BNetzA Monitoringbericht 2022 (546 pages, on
  disk) carrying the aggregate bound: around 38 suppliers whose customers were
  involuntarily switched in electricity in 2021, around 950,000 customers. The
  named DE list is a bounded reconstruction at G1 from insolvency notices and
  press-verifiable names; the aggregate count bounds its completeness.
- FR: CRE fourniture de secours framework deliberations (2021-315, 2022-211)
  and the Q4 2021 retail observatory documenting the November-December 2021
  failure and the switch of several thousand sites into secours; the failing
  supplier is not named in regulator files on disk (named attribution is G1
  work; Legifrance blocks non-browser clients, documented).
- BE-Flanders: VREG news pages (Wayback snapshots): Vlaamse Energieleverancier
  bankruptcy 7 December 2021; Watz grid-access termination 21 December 2021.
- Mechanism arm: Ember European wholesale monthly day-ahead prices (open CSV,
  2015 onward, all six jurisdictions plus GB); SMARD open API verified as the DE
  cross-check; GB cap and wholesale series owned in UK-2.
- Cross-country layers at build: ACER/CEER MMR PDFs, Bruegel fiscal-intervention
  dataset, Eurostat retail prices (verified open by the scout pass; re-confirm
  URLs at G1).

## Nearest neighbours and the delta

1. UK-2 (owned): GB-only; this paper is its designed out-of-sample test.
2. ACER/CEER Market Monitoring Reports 2022-2025: official qualitative accounts,
   no harmonised registry, no mechanism test.
3. Czech case-study literature on Bohemia Energy; GB commentary (Littlechild):
   single-jurisdiction.
Delta: first harmonised cross-jurisdiction failure census (released) [WITHDRAWN at v2, register D8],
first comparative mechanism test, first cross-country socialisation-cost
accounting [both equally withdrawn at v2: superlatives not falsifiable by
computation on this data. The delta the paper now claims is a harmonised
registry published with its measured recall. Do not reinstate.]
The G3 nearest-neighbour re-scan is mandatory by topic and data source
("supplier of last resort", "Ersatzversorgung", "dodavatel posledni instance",
"fourniture de secours", "comercializador de referencia", "retail market exit").

## The pre-specified attack (G2 discipline, named now, from the scout file)

The abstract-carrying statistic is the cross-regime incidence gradient (failures
per licensed supplier and per customer, against rigidity exposure). Attack it
first with:
1. Event-definition harmonisation: "failure" vs "exit" vs "revocation" differ by
   legal system. Compute the gradient under a narrow definition (insolvency and
   SoLR events only) and a broad one (any involuntary exit) and require the
   ordering to survive both. The Stage-0 registry already carries an event_type
   field for this.
2. Denominators: supplier counts differ by two orders of magnitude (GB approx 70
   licensed vs DE more than 1,000 active). Report per-supplier and per-customer
   incidence; never let the headline rest on one.
3. Fiscal-intervention confounding: price freezes and subsidies (coded from the
   Bruegel dataset) mechanically altered the squeeze; report the gradient
   conditional on intervention intensity.
With 10-15 jurisdictions this is small-N comparative measurement: ordering and
incidence claims with exact permutation inference only. MDE arithmetic
accompanies any null. From W3R-4, the exported horse race: in every market test
whether a rule-specific residual carries signal beyond the design-free momentum
benchmark; the pre-registered expectation is that it does not, and the rule
matters only through the lag it imposes.

## Guardrails (programme rules, inherited)

Public data only; no accounts, no walls crossed (see MANIFEST.md access notes).
Measurement first; no causal headline. Event classification from primary
regulatory records before any incidence number, shipped as an appendix with a
graded confidence field. Customer counts carry a per-event source grade; press
numbers are marked as press. Licence-withdrawal dates are not failure dates:
where a register stamps the administrative withdrawal, the registry keeps both
the event date proxy and the register date, and window analyses state which is
in use. Dual event definitions everywhere. Non-English sources keep original
field names with the translation map in the manifest. Every number from a
deterministic seeded Python pipeline (shared venv); results files are the single
source of truth. British spelling, no em dashes, verified references. Honest
null with MDE arithmetic for the small-N mechanism test.

## Stage gates

G0 scaffold: this SPEC, workspace tree. Done 2026-07-23.

G1 data-real: harmonised registry first cut built from downloaded primary
sources; identification checks run; STAGE0.md and results/stage0.json written
with an honest verdict. Done 2026-07-23, verdict MARGINAL. The four named
checks: (1) named failure events per jurisdiction with dates and coverage
against the EC E-000053/2022 tally; (2) customer-count attachability; (3)
backward-priced exposure constructibility for at least three regimes; (4) GB
anchor loads from UK-2. What is thin is named in STAGE0.md: the DE named list
(aggregate bound only), NL and ES customer counts (0 per cent attached at
Stage-0), the FR named attribution, the BE third event, and the CZ live page
being client-side rendered (Wayback snapshot used; a browser-render or archive
crawl at G1 completes it).

G2 results-real: full registry (all mechanisms, customers, socialisation),
regime coding table, incidence analysis with permutation inference, the
momentum-vs-rule-residual horse race, the named attack battery run first; an
independent QA audit.

G3 draft: references verified; the mandatory nearest-neighbour re-scan; delta
re-stated.

G4 manuscript to .docx via the shared converter (native OMML, house style).

G5 three-referee red team plus revisions; programme report updated.
