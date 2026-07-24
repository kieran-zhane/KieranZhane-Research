# UK-37 RESULTS - matched-severity dispossession intensity in three enforcement systems (G1+G2)

All numbers below are computed by the pipeline in `code/` on real downloaded
data (provenance in `data/raw/MANIFEST.md`). Nothing is estimated, assumed or
carried over from Stage 0 without recomputation. Run 2026-07-24, SEED=0,
deterministic; the only stochastic element is the seeded bootstrap on the US
medians.

Scripts, run in order: `01_fhfa_tables.py` (FHFA PDF tables to
machine-readable, identities verified), `02_ie_orders_transcribe.py` (Irish
orders granted from eight annual report PDFs, page-level provenance),
`03_us_classification.py` (judicial classification pinned, US leg under six
schemes), `04_severity_crosswalk.py` (the balance-to-days crosswalk with
bounds), `05_cbi_reconciliation.py` (CBI repossession cell-omission
reconciliation), `06_headline.py` (the named statistic), `07_attack.py` (the
two pre-specified attacks), `08_support.py` (funnel matrices and panels).
Machine-readable outputs: `results/fhfa_extract.json`, `results/ie_orders.json`,
`results/us_leg.json`, `results/crosswalk.json`,
`results/cbi_reconciliation.json`, `results/headline.json`,
`results/attack.json`, `results/support.json`; processed tables under
`data/processed/`.

Scope carried from Stage 0 and binding on the abstract: the matched-severity
funnel is a THREE-system claim (Ireland, England and Wales, United States).
Spain has no public account-level arrears stock and enters as a
flows-and-events panel only.

---

## The statistic named before the attack

Fixed in `code/06_headline.py` before any attack was run: the
matched-severity dispossession intensity, 2024, per 1,000 deep-arrears
cases, in the three systems with a public arrears-severity stock, and its
two abstract-carrying compressions:

- the England and Wales over Ireland intensity ratio: MLAR new lender
  possessions per 1,000 MLAR arrears cases (Q4 stock, UK, regulated plus
  non-regulated) over Irish completed repossessions including voluntary
  surrender per 1,000 accounts more than 90 days past due (Q4 stock,
  PDH+BTL, banks plus non-banks);
- the US judicial over non-judicial delay ratio at matched D180 severity
  (median months from D180 entry to completed forced sale), on the Freddie
  loan-level panel, Ghent and Kudlyak (2011) classification with the five
  ambiguous states held out.

## Finding 1 (headline) - the gap survives both attacks; matching on severity widens it

2024, counts beside rates as the small-count rule requires:

| system | dispossessions | deep-arrears stock | per 1,000 | 95% CI |
|---|---:|---:|---:|---|
| Ireland (>90dpd) | 109 | 32,694 | 3.33 | 2.74 to 4.02 (Poisson) |
| England and Wales (all MLAR arrears cases) | 8,209 | 183,658 | 44.70 | 43.74 to 45.67 (Poisson) |

The named gap: England and Wales dispossesses at 13.4 times the Irish rate
per deep-arrears case (95% CI 11.1 to 16.2, conditional-binomial). In 2025
the same construction gives Ireland 4.80 per 1,000 (127 repossessions),
England and Wales 55.59, gap 11.6x (9.7 to 13.8).

Attack outcome: SURVIVES. The severity-matching attack widens the gap in
every matched cell (14.0x to 28.7x in 2024); the stock-flow convention grid
never takes the like-for-like ratio below 13.4x in 2024 or 11.6x in 2025.
Under the standing least-favourable-cut rule the abstract quotes the gap as
at least 11.6x (the 2025 year cut at the Q4 convention), with 13.4x as the
2024 point and the matched-severity range above it.

The US companion signature: judicial states delay dispossession relative to
non-judicial states by 1.91x at matched severity (median 21 months from
D180 to completed forced sale, bootstrap 95% 20 to 21, against 11 months,
11 to 12) with only a modest level gap: P(forced sale | ever D180) = 0.309
(Wilson 0.306 to 0.312, 24,628 of 79,790) judicial against 0.363 (0.360 to
0.367, 33,320 of 91,685) non-judicial, a level difference of -5.5 points.
Across every defensible classification of the five ambiguous states the
delay ratio spans 1.75 to 1.91; the abstract quotes at least 1.75x.
Conduct-regulated Ireland shows level compression (dispossession rarely
happens); the US judicial cell shows delay (it happens later): the paper's
predicted two-signature contrast, computed.

## Attack 1 - severity-mix matching (the composition confound)

The confound: 57.9 per cent of Ireland's >90dpd stock is more than 720 days
past due (2024Q4); the E&W arrears stock is far shallower. If deep cases
resist dispossession everywhere, the unmatched 13.4x could be composition,
not enforcement. Recomputed at matched depth via the published crosswalk
(balance share b implies at least b/m months past due, m = annuity payment
share of balance; central case r = 4 per cent, 20 years remaining,
m = 0.606 per cent per month; grid r = 2 to 6 per cent, 10 to 25 years):

| matched severity | E&W cut (MLAR bands) | IE per 1,000 | E&W per 1,000 | E&W/IE | 95% CI |
|---|---|---:|---:|---:|---|
| >90dpd | >=1.5% of balance (loose) | 3.33 | 46.5 | 14.0 | 11.6 to 16.9 |
| >90dpd | >=2.5% (tight) | 3.33 | 58.0 | 17.4 | 14.4 to 21.0 |
| >90dpd | >=5.0% (grid-max) | 3.33 | 83.9 | 25.2 | 20.8 to 30.4 |
| >180dpd | >=2.5% (loose) | 3.82 | 58.0 | 15.2 | 12.6 to 18.3 |
| >180dpd | >=5.0% (tight) | 3.82 | 83.9 | 22.0 | 18.2 to 26.5 |
| >180dpd | >=7.5% (grid-max) | 3.82 | 109.8 | 28.7 | 23.8 to 34.7 |
| >720dpd | >=10% (only cut) | 5.76 | 138.2 | 24.0 | 19.9 to 29.0 |

E&W denominators are band counts excluding cases already in possession; the
numerator on both sides is all completed dispossessions attributed to the
matched stock (the same upper-bound convention for both systems). 2025
repeats the pattern (12.2x to 25.5x). The attack runs in the wrong
direction for the critic: deeper E&W arrears cases face HIGHER possession
intensity (138 per 1,000 in the 10%+ band), so matching Ireland's depth
widens the gap. At the deepest matched cell, per 1,000 cases more than two
years in arrears, England and Wales completes 138 dispossessions a year
and Ireland 5.8. Outcome: SURVIVES, strengthened.

The crosswalk direction is conservative by construction: a balance band
maps to a minimum days past due (partial payment lengthens time past due at
a given balance share), so the E&W matched denominators if anything include
shallower loans, understating the E&W intensity and the gap. The >=10 per
cent cut sits at about 500dpd equivalent under the central case (274 to 718
across the grid), the only available cut for the >720dpd match; its bias
direction is the same conservative one.

## Attack 2 - stock-flow consistency (the UK-16 lesson)

Both intensities recomputed as annual flow over stock under a common
convention grid: denominator quarter Q1 to Q4, four-quarter mean, and
prior-year Q4; E&W arrears stock including versus excluding in-possession
cases; Irish numerator including versus excluding voluntary surrender.
MLAR new possessions include voluntary possession, so voluntary-in is the
like-for-like scope on both sides:

- 2024: like-for-like cells span 13.4x to 14.9x; the least favourable is
  the named Q4 convention itself (13.4x).
- 2025: 11.6x to 13.7x; least favourable 11.6x (9.7 to 13.8).
- Dropping voluntary surrender from the Irish numerator only (56 of 109 in
  2024) pushes the ratio up, to 30.7x at the extreme; it is reported as a
  scope sensitivity, not used.

No convention brings the two systems within an order of magnitude of each
other. Outcome: SURVIVES. The convention floor, 11.6x, is the abstract's
least favourable number.

## Finding 2 - the Irish funnel leaks at every stage, measured with the G1 transcription

Per 1,000 accounts more than 90 days past due, 2024: 141 are in legal
proceedings (stock), 35 new possession proceedings are lodged in the year,
4.3 possession orders are granted (Circuit Court) and 3.3 dispossessions
complete, of which 1.6 on foot of an order. England and Wales, per 1,000
MLAR arrears cases in the same year: 126 court claims, 80 orders, 45
dispossessions. Ireland's enforcement pipeline is not empty; it is
saturated and non-converting.

The orders-granted series, transcribed at G1 from the annual report PDFs
with page-level provenance (`results/ie_orders.json`), every value
machine-extracted, all seven cross-vintage restatements agreeing:

| year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Circuit Court possession orders granted | 1,088 | 878 | 700 | 443 | 125 | 82 | 208 | 212 | 141 |
| orders not granted | 1,904 | 1,153 | n/p | 902 | 335 | 353 | 340 | 169 | 158 |

Orders granted fell 87 per cent from 2016 to 2024 while the deep-arrears
stock remained the largest in Europe. P(order granted | case decided) =
0.472 (Wilson 0.416 to 0.528) in 2024, and granted plus not-granted equals
the Circuit Court resolved-by-court count exactly in every year except
2020, where the published table itself is internally short by 20 cases
(recorded, not smoothed). Not-granted is unpublished for 2018. Orders
granted are Circuit Court only; the Circuit Court carries 83 to 94 per
cent of incoming possession cases across 2017-2024 (94 per cent in 2024)
and the High Court publishes no granted split. This is the
granularity limit the G1 gate demanded be pinned, and it is now a
documented feature of the released panel rather than an open question.

## Finding 3 - the US delay signature is robust to the classification, the COVID window and the era

`results/us_leg.json`, 5,350,000 loans, six schemes:

| scheme | P(compl D180) jud | non-jud | delay ratio | per-1,000 loan-years jud/non-jud |
|---|---:|---:|---:|---|
| S0 baseline (ambiguous out) | 0.309 | 0.363 | 1.91 | 90 / 131 |
| S1 practice convention (MD judicial, rest non-judicial) | 0.305 | 0.356 | 1.75 | 89 / 126 |
| S2 all five ambiguous to judicial | 0.301 | 0.363 | 1.91 | 87 / 131 |
| S3 all five to non-judicial | 0.309 | 0.351 | 1.75 | 90 / 122 |
| S4 excluding COVID-era D180 entries (2020Q2-2021Q4) | 0.377 | 0.457 | 1.91 | 110 / 172 |
| S5 GFC-era entries only (2007-2012) | 0.444 | 0.541 | 2.00 | 108 / 179 |

The post-D180 completion intensity, the same flow-over-stock unit as the
Irish and E&W legs, is 90 (judicial) and 131 (non-judicial) per 1,000
loan-years of post-D180 exposure: 27 to 40 times Ireland's 3.3 per 1,000
deep-arrears cases and about twice England and Wales. The classification
table with a statutory anchor per state ships as
`data/processed/us_state_classification.csv` (21 judicial states per Ghent
and Kudlyak 2011 table 1; ambiguous set {HI, MA, MD, NE, RI} with the
contested statutes named per state).

## Finding 4 - the whole-Enterprise US book confirms the loan-level arm (G1 extraction)

FHFA tables 1(i) and 4, machine-extracted with internal identities exact
(third-party plus foreclosure sales equals the published combined row in
all 17 quarters; delinquency buckets sum to the published total within
rounding): the combined Fannie plus Freddie book (30.9m loans) completed
12,059 forced sales in 2024 against a mean 60+dpd stock of 230,250, or
52.4 per 1,000 60+dpd loans (46.9 to 62.7 across 2022-2025), with 343
foreclosure starts per 1,000. On the population book, at a shallower
severity grain, the US completes forced sales at 16 times Ireland's
deep-arrears intensity and slightly above England and Wales; the loan-level
matched-severity figures in Finding 3 are consistent with the population
aggregates.

## Finding 5 - Spain converts filings to evictions at a collapsing rate (flows panel)

Mortgage evictions practised per same-year filing: 0.31 (2013), 0.43
(2015), 0.82 (2019), 0.34 (2021), 0.27 (2023), 0.22 (2024), 0.14 (2025).
Filings 23,164 and mortgage evictions 5,073 in 2024. The Spanish system
initiates at scale and completes at a falling rate, consistent with the
moratoria overlays (RDL 6/2012, RDL 27/2012, Ley 1/2013, successive
COVID-era and cost-of-living extensions); with no public arrears stock the
severity-matched intensity cannot be computed, which is exactly why Spain
sits outside the three-system claim.

## Finding 6 - Ireland's shadow stock inside the courts

Of in-court possession cases past their first hearing, 39.7 per cent are
more than two years past it and 23.6 per cent more than five years
(2024Q4; 38.0 and 18.5 per cent at 2025Q4 on a larger base of 5,039).
Combined with Finding 2, the Irish funnel's compression is not queue
congestion at entry: cases enter, sit for years, and exit without
dispossession.

## Finding 7 - the CBI cell-omission reconciliation (G1 item, closed)

The published possession-stock identity (end = begin + on-order +
voluntary - disposed, per entity-format cell) balances exactly in only
42.5 per cent of the 186 fully-populated cells (max residual 260,
mean absolute 9.3): the CSV's own full cells carry timing and
reclassification noise, so the identity can bound but not adjudicate
individual absences. Of 58 partially-populated cells, 24 are
zero-consistent and 34 carry a residual the absent cell would absorb
(suppression-type). Reconstructing those residuals bounds the annual
repossession flows: the largest annual understatement is 78 properties
(2018); in the headline years the bound is 1 property (109 to 110 in 2024,
127 to 128 in 2025), so the headline is unaffected at two decimal places.
Verdict: absent cells are a mix, not pure zero-omission; the reported
flows are used and the upper bounds are carried in
`results/cbi_reconciliation.json`.

---

## Provenance, caveats and known limits

- Data. Ireland: CBI arrears and repossessions open CSV (CC BY 4.0,
  2009Q3-2026Q1, latest complete quarter 2025Q4) and Courts Service open
  CSVs (CC BY 4.0, 2017-2024) plus eight annual report PDFs downloaded at
  G1 (about 59 MB; URLs, bytes, sha256 in MANIFEST.md). England and Wales:
  UK-16's MLAR table 1.7 (77 quarters, footnote-marker parser) and MoJ
  court CSV, on disk. US: Freddie SFLLD shared sample (5.35m loans, 107
  origination quarters) and the FHFA 1Q2026 report PDF. Spain: INE and
  CGPJ series pulled 2026-07-23, already final vintages. No registration,
  no login, no wall anywhere.
- The E&W severity bands are balance-based; the crosswalk to days is
  annuity arithmetic, not loan-level validation, because no public UK
  loan-level arrears data exists. Every matched figure is therefore quoted
  across the crosswalk grid (r 2 to 6 per cent, 10 to 25 remaining years),
  and the attack table shows the gap at every defensible cut; the mapping
  and its bounds ship in `data/processed/severity_crosswalk.csv`.
- The dispossession numerators are not published by severity band in
  either aggregate system, so matched intensities attribute all completed
  dispossessions to the matched stock on both sides alike. The figures are
  upper bounds in both systems under the same convention; the RATIO is
  biased only insofar as the numerator severity mix differs between
  systems, and the direction of any such bias is against Ireland's
  numerator (its dispossessions come from its deeper stock), which would
  again widen, not narrow, the gap.
- Ireland counts accounts, MLAR counts loan accounts on cases, both
  include BTL; Ireland's numerator includes voluntary surrender and
  abandonment, as does MLAR's possession count (voluntary possession);
  MoJ court rows are England and Wales while MLAR is UK, and stage ratios
  mixing the two scopes are labelled where used (Finding 2).
- The US leg is the Freddie 30-year fixed conventional book, 50k per
  origination quarter; counts are sample-scaled and only probabilities,
  medians and per-exposure intensities travel. Severity matching for the
  US is at D180 (ever 180+ days delinquent); a >720dpd US cut would need
  the monthly performance strings, which are on disk but out of this
  gate's scope, and is recorded as a G3 extension.
- The Irish orders-granted stage is Circuit Court only (83 to 94 per cent
  of incoming possession cases); not-granted is unpublished for 2018; the
  2020 published table is internally short by 20 cases. Orders granted in
  year Y do not resolve to repossessions in year Y (pipeline lag), so
  stage ratios are same-year cross-sections, not cohort probabilities:
  the public aggregates cannot support entry-cohort funnels for Ireland
  or E&W, which is the standing limit on RQ1's cohort form (the SPEC's
  third attack) and is stated rather than approximated.
- Small counts. Ireland's 2024 numerator is 109 properties; every Irish
  rate carries its exact Poisson interval and the cross-system ratio a
  conditional-binomial interval. Nothing in the headline rests on a cell
  smaller than 82 (the 2021 orders trough, reported descriptively).
- 2026Q1 exists in both CBI (partial vintage) and MLAR; no 2026 figure is
  used in any headline or attack cell.
- Determinism: SEED=0; the bootstrap in 03 is the only resampling; a
  second end-to-end run reproduced every results file byte-identically
  (checksummed). Measured runtimes: 01 1.2s, 02 2.6s, 03 12.5s, 04 0.7s,
  05 0.8s, 06 1.0s, 07 0.9s, 08 1.0s.
