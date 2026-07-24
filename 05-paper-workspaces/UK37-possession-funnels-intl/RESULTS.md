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
two pre-specified attacks), `08_support.py` (funnel matrices and panels),
`09_us_km.py` (censoring-aware Kaplan-Meier US delay signature, added at
revision to replace the completer-conditional median as the headline US
delay statistic). Machine-readable outputs: `results/fhfa_extract.json`,
`results/ie_orders.json`, `results/us_leg.json`, `results/crosswalk.json`,
`results/cbi_reconciliation.json`, `results/headline.json`,
`results/attack.json`, `results/support.json`, `results/us_km.json`;
processed tables under `data/processed/`.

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
- the US judicial over non-judicial delay signature at matched D180
  severity, on the Freddie loan-level panel (Ghent and Kudlyak 2011
  classification, five ambiguous states held out), measured censoring-aware:
  the Kaplan-Meier median time from D180 entry to completed forced sale over
  ALL D180 loans, right-censoring the majority that never complete
  (`results/us_km.json`), with the completion-flow hazard and the restricted-
  mean survival time carried as censoring-robust magnitudes. The plain median
  among completers only (21 vs 11 months, `results/us_leg.json`) is retained
  as a completer-conditional sensitivity, not the headline.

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

The US companion signature: at matched D180 severity judicial states resolve
forced sales more slowly than non-judicial states, measured censoring-aware
on the Freddie loan-level panel (`results/us_km.json`). The Kaplan-Meier
median time from D180 entry to completed forced sale, computed over ALL D180
loans with the majority that never complete right-censored, is 125 months in
judicial states against 102 in non-judicial (delay ratio 1.23, direct
bootstrap of the ratio 95% 1.13 to 1.32). Because under half of D180 loans
ever complete a forced sale, the KM median sits deep in the sparse right tail
and is fragile: across the four classification cuts it spans 1.07 to 1.35,
and at the least-favourable cut its bootstrap interval touches 1 (0.98 to
1.15), so the KM median alone does not separate the regimes at every
classification. The judicial-slower SIGN is nonetheless robust, corroborated
at every cut with intervals excluding the null by three censoring-robust
magnitudes: the completion hazard (90 vs 131 completions per 1,000 post-D180
loan-years, judicial/non-judicial 0.66 to 0.74, so non-judicial completes
1.36x to 1.51x faster), the restricted mean survival time to a common
horizon (judicial 4 to 9 per cent longer time-in-default, ratio 1.04 to
1.09) and the 40th-percentile time-to-completion (judicial 1.6x to 2.1x
longer). The level gap is modest: P(forced sale | ever D180) = 0.309 (Wilson
0.306 to 0.312, 24,628 of 79,790) judicial against 0.363 (0.360 to 0.367,
33,320 of 91,685) non-judicial, a level difference of -5.5 points. The
new least-favourable defensible delay magnitude, replacing the old "at least
1.75x" (which was the completer-conditional median ratio, not a censoring-
aware statistic), is the completion-flow form: non-judicial states complete
forced sales at least 1.36x as fast as judicial states (1.45x at baseline).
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
granted are Circuit Court only; the Circuit Court carries 78 to 94 per
cent of incoming possession cases across the years with a published
jurisdiction split (78 per cent in 2017, 94 per cent in 2024; recomputed
from `ie_orders.json` checks.c3_open_csv, min 3,055/3,941 = 77.5 per cent in
2017) and the High Court publishes no granted split. This is the
granularity limit the G1 gate demanded be pinned, and it is now a
documented feature of the released panel rather than an open question.

## Finding 3 - the US delay signature (sign robust; magnitude modest under censoring)

The delay statistic is now censoring-aware. For every D180 loan the pipeline
builds a (duration, event) pair -- months from D180 entry to completed forced
sale if it completes (terminal_zb in {02,09}), else right-censored at the
last observed performance month -- and estimates the Kaplan-Meier survival
S(t) by hand per regime, reading off the KM median time-to-completion
(smallest t with S(t) <= 0.5). The delay ratio is bootstrapped DIRECTLY
(resample loans within each regime, SEED=0, 2,000 draws), giving a real
interval on the ratio rather than the degenerate integer-month component CIs
of the completer-only statistic (`code/09_us_km.py`, `results/us_km.json`;
grid is whole months, the granularity floor on every median below).

Primary (KM median, direct-bootstrap 95% CI on the ratio):

| scheme | KM median jud (mo) | non-jud | KM delay ratio | boot95 | completions/1,000 loan-yr jud/non-jud (ratio) |
|---|---:|---:|---:|---|---|
| S0 baseline (ambiguous out) | 125 | 102 | 1.23 | 1.13 to 1.32 | 90 / 131 (0.69) |
| S1 practice convention (MD judicial, rest non-judicial) | 125 | 117 | 1.07 | 0.98 to 1.15 | 90 / 122 (0.74) |
| S2 all five ambiguous to judicial | 138 | 102 | 1.35 | 1.24 to 1.47 | 87 / 131 (0.66) |
| S3 all five to non-judicial | 125 | 117 | 1.07 | 0.98 to 1.15 | 90 / 122 (0.74) |
| S4 excluding COVID-era D180 entries (2020Q2-2021Q4) | 65 | 30 | 2.17 | 2.06 to 2.23 | 110 / 172 (0.64) |
| S5 GFC-era entries only (2007-2012) | 59 | 24 | 2.46 | 2.38 to 2.61 | 109 / 179 (0.61) |

The KM median is reached in both arms at every scheme (S(t) does dip below
0.5), but at the baseline and the two symmetric ambiguous cuts it sits deep
in the sparse right tail -- only about 56 to 58 per cent of D180 loans ever
complete under KM, so the curve barely crosses one-half -- which is why the
median ratio is modest (1.23 at baseline) and, at the least-favourable
classification cut (S1/S3), its 95 per cent interval touches 1. The COVID-
excluded and GFC-only windows have far higher completion probability, so
their medians are reached early and the ratio is larger (2.17, 2.46).

The judicial-slower SIGN is robust; three censoring-robust magnitudes agree
at every classification cut with intervals excluding the null:
- completion hazard (the same flow-over-stock unit as the Irish and E&W
  legs): 90 (judicial) vs 131 (non-judicial) completions per 1,000 post-D180
  loan-years at baseline, ratio 0.66 to 0.74 across cuts, i.e. non-judicial
  states complete forced sales 1.36x to 1.51x faster;
- restricted mean survival time to a common ~23-year horizon (280 months at
  baseline): judicial 152.2 vs non-judicial 142.9 months in the unresolved
  post-D180 state, ratio 1.04 to 1.09 (bootstrap 95% excludes 1 at every
  cut);
- 40th-percentile time-to-completion (a lower quantile reached in both arms
  and not tail-fragile): judicial 61 vs non-judicial 31 months at baseline,
  ratio 1.6x to 2.1x.

Least-favourable defensible magnitude: the old "at least 1.75x" was the
completer-conditional median ratio and is dropped as the headline. The new
least-favourable magnitude is the completion-flow form -- non-judicial states
complete forced sales at least 1.36x as fast as judicial states (1.45x at
baseline, 1/0.69) -- with the KM median delay ratio 1.23 (1.13 to 1.32) at
baseline as the direct time-ratio, understood to be tail-fragile.

Completer-conditional sensitivity (NOT censoring-aware, retained from
`results/us_leg.json`): among loans that completed, the plain median D180-to-
completion was 21 months judicial vs 11 non-judicial (ratio 1.91), spanning
1.75 to 2.00 across the six schemes. This conditions on completion and so
overstates the ratio relative to the censoring-aware KM median; it is a
sensitivity, not the headline.

The post-D180 completion intensity of 90 (judicial) and 131 (non-judicial)
per 1,000 loan-years of post-D180 exposure is 27 to 40 times Ireland's 3.3
per 1,000 deep-arrears cases and about twice England and Wales. The
classification table with a statutory anchor per state ships as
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
  survival medians and per-exposure intensities travel. The delay statistic
  is a censoring-aware Kaplan-Meier median time-to-completion over ALL D180
  loans (`code/09_us_km.py`), not the completer-only median of `03`
  (`results/us_leg.json`), which is retained as a completer-conditional
  sensitivity; the KM median is on a whole-month grid (the granularity floor)
  and, because under half of D180 loans ever complete, sits in the sparse
  right tail and is tail-fragile, so the completion hazard, the restricted-
  mean survival time and a lower-quantile time-to-completion are carried as
  censoring-robust magnitudes and the judicial-slower sign rests on those.
  Severity matching for the US is at D180 (ever 180+ days delinquent); a
  >720dpd US cut would need the monthly performance strings, which are on
  disk but out of this gate's scope, and is recorded as a G3 extension.
- The Irish orders-granted stage is Circuit Court only (78 to 94 per cent
  of incoming possession cases, recomputed from `ie_orders.json`
  checks.c3_open_csv); not-granted is unpublished for 2018; the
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
- Determinism: SEED=0; the resampling is the completer-median bootstrap in
  03 and the direct delay-ratio bootstrap in 09 (both `np.random.default_rng(0)`);
  a second run of each reproduced its results file byte-identically
  (checksummed, including `results/us_km.json`). Measured runtimes: 01 1.2s,
  02 2.6s, 03 12.5s, 04 0.7s, 05 0.8s, 06 1.0s, 07 0.9s, 08 1.0s, 09 15s.
